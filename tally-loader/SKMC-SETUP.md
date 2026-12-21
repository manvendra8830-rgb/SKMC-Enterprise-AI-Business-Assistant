# SKMC Tally Loader
## Setup, Configuration and Reproduction Guide

### 1. Project Overview

SKMC Tally Loader is the data-import component of the SKMC Enterprise AI Business Assistant.

It transfers accounting data from Tally Prime into a PostgreSQL database using the Tally Database Loader utility.

The imported data is stored in PostgreSQL and can subsequently be accessed by the SKMC business assistant through its read-only database connection.

**Main responsibilities:**
- Connect to Tally Prime.
- Export accounting data.
- Load data into PostgreSQL.
- Support full and incremental synchronization.
- Maintain loader execution logs.

The loader is a data integration component. It does not perform AI-based business analysis.

### 2. Technology Stack

| Component | Technology |
|---|---|
| Operating System | Windows |
| Runtime | Node.js 22 |
| Containerization | Docker |
| Accounting Software | Tally Prime |
| Database | PostgreSQL 16 |
| Loader | Tally Database Loader |
| Data Format | Tally XML and SQL |

### 3. Project Directory Structure

```text
tally-loader/
│
├── src/
│   ├── database.mts
│   ├── definition.mts
│   ├── index.mts
│   ├── logger.mts
│   ├── server.mts
│   ├── tally.mts
│   ├── utility.mts
│   └── tsconfig.json
│
├── dist/
│   └── Compiled JavaScript files
│
├── docs/
│   └── Loader documentation
│
├── platform/
│   ├── duckdb/
│   ├── google-bigquery/
│   ├── mysql/
│   ├── postgresql/
│   └── powershell/
│
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── package.json
├── package-lock.json
├── config.example.json
├── tally-export-config.yaml
├── tally-export-config-incremental.yaml
├── database-structure.sql
├── database-structure-incremental.sql
├── README.md
├── LICENSE
└── SKMC-SETUP.md
```

### 4. Prerequisites

Install or configure the following:

1. Windows 10 or later.
2. Docker Desktop.
3. Node.js 22.
4. Tally Prime.
5. PostgreSQL 16.
6. Access to the required Tally company.

Ensure Docker Desktop is running before executing Docker commands.

### 5. Database Configuration

The SKMC database component uses PostgreSQL.

Default configuration values:

| Setting | Value |
|---|---|
| Database | tally_db |
| Database port | 5432 |
| Database host used by supplied Compose configuration | host.docker.internal |
| Tally XML port | 9000 |

The supplied Compose configuration uses `host.docker.internal` to reach services running on the Windows host.

If PostgreSQL is accessed through a separate Docker container on a shared Docker network, the PostgreSQL container hostname can be used instead.

Actual database credentials must be configured locally.

Never store actual database passwords in GitHub.

### 6. Configure Tally Loader

Create a local configuration file from the safe example:

```cmd
copy config.example.json config.json
```

Open the new file:

```cmd
notepad config.json
```

Configure the following fields according to the actual environment:

- Database technology.
- Database server.
- Database port.
- Database schema.
- Database username.
- Database password.
- Tally server.
- Tally XML port.
- Tally company.
- Synchronization date range.
- Synchronization mode.

Use only configuration values supported by the original Tally Database Loader documentation.

The example file contains placeholders and must be reviewed before execution.

**Security:** `config.json` is a local runtime file and must never be committed to GitHub.

### 7. Tally Prime Configuration

Before synchronization:

1. Start Tally Prime.
2. Open the required company.
3. Enable the Tally XML/HTTP server.
4. Confirm the configured server port.
5. Ensure the loader can reach the Tally server.

The default Tally XML server port is 9000.

### 8. Install Dependencies

If running the loader directly through Node.js, install production dependencies:

```cmd
npm ci --omit=dev
```

Run this command from the `tally-loader` directory.

For Docker-based execution, dependency installation is handled by the Dockerfile.

### 9. Build Docker Image

Open Windows CMD in the `tally-loader` directory.

Build the loader image:

```cmd
docker build -t tally-loader:local .
```

The Dockerfile installs production dependencies and copies the required runtime files.

### 10. Docker Network Configuration

The loader must communicate with both Tally Prime and PostgreSQL.

The supplied Compose file uses:

```text
host.docker.internal
```

This hostname allows a Docker container to access services running on the Windows host.

If PostgreSQL runs in a separate Docker container, configure a shared Docker network and use the PostgreSQL container hostname in the loader configuration and connection arguments as appropriate.

For SKMC deployment, verify network connectivity before running the loader.

### 11. Execute Data Synchronization

Ensure these files and directories exist locally:

- `config.json`
- `csv`
- `import-log.txt`
- `error-log.txt`

Run the loader using:

```cmd
docker compose -f compose.yaml run --rm tally-loader
```

The loader is designed to execute as a one-time synchronization job.

Its container may exit after execution. Check the output and logs to determine whether synchronization completed successfully.

### 12. Full and Incremental Synchronization

**Full Synchronization**

Used to perform a full data synchronization according to the configured loader options.

**Incremental Synchronization**

Used to synchronize data incrementally according to the configured incremental export definitions.

Relevant files:

- `tally-export-config.yaml`
- `tally-export-config-incremental.yaml`
- `database-structure.sql`
- `database-structure-incremental.sql`

Follow the original loader documentation for the exact synchronization options.

### 13. Security Guidelines

The following information must never be uploaded to the public or private GitHub repository:

- Actual `config.json`.
- Database passwords.
- API keys and access tokens.
- Private company records.
- Tally exports containing business data.
- CSV exports.
- Runtime logs.
- Database backups.
- Local database volumes.
- Node.js dependency folders.

Use `config.example.json` for sharing configuration structure.

Always verify `.gitignore` and `.dockerignore` before committing or building the project.

### 14. Troubleshooting

**Problem: PostgreSQL connection failed**

Check:
- PostgreSQL container status.
- Database hostname and port.
- Database username and password.
- Docker network connectivity.
- Database permissions.

**Problem: Tally connection failed**

Check:
- Tally Prime is running.
- Required company is open.
- XML server is enabled.
- Port 9000 is reachable.

**Problem: Configuration file missing**

Check that `config.json` exists in the loader directory and contains valid JSON.

**Problem: Docker image build failed**

Check:
- Docker Desktop status.
- Dockerfile.
- `package.json`.
- `package-lock.json`.
- Required source and runtime files.

**Problem: Loader container exits**

The loader performs a one-time job. Check execution output and logs before deciding whether the operation failed.

### 15. License and Attribution

This project includes the original Tally Database Loader source code.

The original MIT License is retained in the `LICENSE` file, including its original copyright notice.

Refer to the original project README and documentation for upstream functionality and usage details.

---

**Project:** SKMC Enterprise AI Business Assistant

**Component:** Tally Loader

**Purpose:** Tally Prime to PostgreSQL data integration

**Documentation:** SKMC Tally Loader Setup and Reproduction Guide