
import json
import psycopg
from psycopg.rows import dict_row
from pydantic import BaseModel, Field


class Tools:

    class Valves(BaseModel):
        DB_HOST: str = Field(default="tally-postgres")
        DB_PORT: int = Field(default=5432)
        DB_NAME: str = Field(default="tally_db")
        DB_USER: str = Field(default="skmc_readonly")
        DB_PASSWORD: str = Field(
            default="", description="PostgreSQL read-only user password"
        )

    def __init__(self):
        self.valves = self.Valves()

    async def get_database_schema(self) -> str:
        """
        Discover all accessible public database tables and columns.
        Use this before generating SQL queries.
        """
        try:
            async with await psycopg.AsyncConnection.connect(
                host=self.valves.DB_HOST,
                port=self.valves.DB_PORT,
                dbname=self.valves.DB_NAME,
                user=self.valves.DB_USER,
                password=self.valves.DB_PASSWORD,
                connect_timeout=10,
                row_factory=dict_row,
            ) as conn:

                async with conn.transaction():
                    await conn.execute("SET TRANSACTION READ ONLY")

                    cursor = await conn.execute("""
                        SELECT
                            table_name,
                            column_name,
                            data_type
                        FROM information_schema.columns
                        WHERE table_schema = 'public'
                        ORDER BY table_name, ordinal_position
                    """)

                    rows = await cursor.fetchall()

                schema = {}

                for row in rows:
                    table = row["table_name"]
                    schema.setdefault(table, [])
                    schema[table].append(
                        {"column": row["column_name"], "type": row["data_type"]}
                    )

                return json.dumps(schema, indent=2, default=str)

        except Exception as e:
            return f"Schema discovery failed: {str(e)}"

    async def run_readonly_query(self, query: str) -> str:
        """
        Execute one read-only SQL query against SKMC PostgreSQL.
        Maximum 1000 returned rows.
        """

        try:
            sql = query.strip()

            if not sql:
                return "Error: SQL query is empty."

            sql = sql.rstrip(";").strip()

            if ";" in sql:
                return "Error: Only one SQL statement is allowed."

            first_word = sql.split(None, 1)[0].upper()

            if first_word not in ("SELECT", "WITH", "EXPLAIN"):
                return "Blocked: Only SELECT, WITH or EXPLAIN " "queries are allowed."

            async with await psycopg.AsyncConnection.connect(
                host=self.valves.DB_HOST,
                port=self.valves.DB_PORT,
                dbname=self.valves.DB_NAME,
                user=self.valves.DB_USER,
                password=self.valves.DB_PASSWORD,
                connect_timeout=10,
                row_factory=dict_row,
            ) as conn:

                async with conn.transaction():

                    await conn.execute("SET TRANSACTION READ ONLY")
                    await conn.execute("SET LOCAL statement_timeout = '15000ms'")
                    await conn.execute("SET LOCAL search_path = public")

                    cursor = await conn.execute(sql)

                    if cursor.description is None:
                        return "Error: Query did not return tabular data."

                    rows = await cursor.fetchmany(1001)

                    truncated = len(rows) > 1000
                    rows = rows[:1000]

                    columns = [col.name for col in cursor.description]

                    result = {
                        "database": "tally_db",
                        "user": "skmc_readonly",
                        "read_only": True,
                        "columns": columns,
                        "returned_rows": len(rows),
                        "truncated": truncated,
                        "data": rows,
                    }

                    return json.dumps(result, indent=2, default=str)

        except Exception as e:
            return f"SQL execution failed: {str(e)}"
