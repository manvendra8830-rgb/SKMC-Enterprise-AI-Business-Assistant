# SKMC PostgreSQL Database Configuration

## 1. Overview

This folder contains the Docker Compose configuration required to reproduce the PostgreSQL database environment for the SKMC Enterprise AI Business Assistant.

PostgreSQL stores business data imported from Tally by the Tally Database Loader.

### Database Configuration

| Setting | Value |
|---|---|
| Database image | PostgreSQL 16 |
| Container name | tally-postgres |
| Database name | tally_db |
| Default administrator | postgres |
| Port | 5432 |
| Data directory | /var/lib/postgresql/data |
| Persistent volume | tally-pgdata |
| Docker network | skmc-ai-network |

## 2. Prerequisites

Install the following on the deployment machine:

- Docker Desktop
- Docker Compose (included with Docker Desktop)
- Windows 10/11 or a compatible operating system

Verify Docker installation:

```cmd
docker --version
docker compose version
```

## 3. Environment Configuration

The `.env.example` file provides a safe configuration template.

For a fresh deployment, create the actual environment file:

```cmd
copy database-config\.env.example database-config\.env
```

Open the file:

```cmd
notepad database-config\.env
```

Replace the placeholder with a strong PostgreSQL password:

```env
POSTGRES_PASSWORD=YOUR_STRONG_PASSWORD
```

Never commit the actual `.env` file or disclose its password.

## 4. Docker Network

The PostgreSQL container uses the external Docker network:

```text
skmc-ai-network
```

Create this network only if it does not already exist:

```cmd
docker network create skmc-ai-network
```

This network allows Open WebUI and other authorized project containers to communicate with PostgreSQL.

## 5. Start PostgreSQL

**Important:** The following command is intended for a fresh deployment machine. Do not run it where an existing `tally-postgres` container, `tally-pgdata` volume, or port 5432 is already in use.

Start PostgreSQL:

```cmd
docker compose --env-file database-config\.env -f database-config\docker-compose.yml up -d
```

Check container status:

```cmd
docker compose --env-file database-config\.env -f database-config\docker-compose.yml ps
```

## 6. Verify PostgreSQL

Check database readiness:

```cmd
docker exec tally-postgres pg_isready -U postgres -d tally_db
```

Open the PostgreSQL command-line interface:

```cmd
docker exec -it tally-postgres psql -U postgres -d tally_db
```

Exit PostgreSQL:

```sql
\q
```

## 7. Persistent Storage

PostgreSQL data is stored in the Docker named volume:

```text
tally-pgdata
```

The volume is mounted inside the container at:

```text
/var/lib/postgresql/data
```

This keeps database files persistent when the container is stopped or recreated.

**Never remove the volume during normal maintenance.**

Do not use:

```cmd
docker compose down -v
```

This command can delete the database volume and its data.

## 8. Application Connectivity

Containers connected to `skmc-ai-network` can access PostgreSQL using:

| Parameter | Value |
|---|---|
| Host | tally-postgres |
| Port | 5432 |
| Database | tally_db |

The PostgreSQL reader in Open WebUI uses this internal Docker hostname.

For the Tally Loader, connect to `tally-postgres:5432` when its container is attached to the same Docker network.

A local application running directly on Windows can use:

```text
Host: localhost
Port: 5432
```

## 9. Security Guidelines

- Never upload real database passwords or `.env` files to GitHub.
- Never commit PostgreSQL data directories, database backups, or private Tally records.
- Use a dedicated read-only database account for AI data access.
- Do not expose PostgreSQL publicly.
- Keep database credentials private.
- Restrict database access to authorized project components.

## 10. Important Deployment Notes

- This configuration describes a reproducible PostgreSQL setup.
- The Compose file uses a pinned PostgreSQL image digest.
- The existing project database and its contents are not included in this repository.
- Tally data must be imported separately using the SKMC Tally Database Loader.
- Database users and permissions must be configured separately.
- Do not run the fresh-deployment commands against an existing database without a migration and backup plan.
