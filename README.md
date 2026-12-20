# SKMC Enterprise AI Business Assistant

An enterprise-oriented AI business assistant built using Open WebUI and SKMC-specific configurations for read-only PostgreSQL integration with Tally business data.

## Project Overview

This project provides a conversational interface for accessing business information stored in PostgreSQL.

The system is designed to support business intelligence workflows while keeping database access read-only.

## Project Components

### Open WebUI Source
- Version: 0.14.0
- Original upstream license and notices are preserved.
- Runtime image: ghcr.io/open-webui/open-webui:main
- Verified image digest: sha256:e395a16445712837b23b3ac3a23b9c02040a06b0db9fb6a5b95e68893ee5ee6c

### SKMC Configuration
- SKMC business assistant system prompt.
- PostgreSQL read-only integration tool.
- AI provider configuration template.
- Configuration documentation.

## Database Integration

The assistant is designed to query the tally_db PostgreSQL database using a read-only database user.

Never commit real database passwords or credentials.

## AI Provider

Configure the actual API endpoint, model ID and API key securely through the local environment or Open WebUI settings.

## Security

- Never commit .env files, API keys or passwords.
- Never commit private Tally records, database dumps or backups.
- Use read-only database credentials.
- Review all changes before deployment.

## Version and Maintenance

The included Open WebUI source is pinned to version 0.14.0 to match the verified local runtime.

Review upstream changes and compatibility before upgrading.

## Licensing and Attribution

The original Open WebUI license and notice files are retained in open-webui-source.

SKMC-specific configuration files are project materials. Their redistribution and use are subject to applicable ownership and permission requirements.

Open WebUI branding and attribution are retained.