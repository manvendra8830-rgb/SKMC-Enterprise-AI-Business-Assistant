# SKMC Open WebUI Configuration

## Runtime Version

SKMC currently uses the following verified Open WebUI Docker image:

- **Version:** `0.14.0`
- **Image:** `ghcr.io/open-webui/open-webui`
- **Pinned image digest:** `sha256:e395a16445712837b23b3ac3a23b9c02040a06b0db9fb9a6b95e68893ee5ee6c`
- **Container name:** `open-webui`
- **Local URL:** `http://localhost:3000`

Use the pinned digest for reproducible deployment. Do not use the floating `main` tag when deploying this verified version.

The separately cloned Open WebUI source currently reports version `0.14.3`. It is not the source build of the running `0.14.0` container. Keep this distinction clear.

## SKMC Configuration Files

| File | Purpose |
|---|---|
| `skmc-system-prompt.md` | SKMC business assistant system instructions |
| `skmc_postgresql_reader.py` | Read-only PostgreSQL access tool |
| `ai-provider.example` | AI provider configuration template |

## AI Provider

- Provider: CommandCode
- API endpoint: `https://api.commandcode.ai/provider/v1`
- Model display name: DeepSeek V4 Flash (latest)
- Configure actual API credentials securely in Open WebUI.

## Database Connection

- Database: `tally_db`
- Database user: `skmc_readonly`
- Docker hostname: `tally-postgres`
- Port: `5432`
- Access: Read-only

## Security

- Never commit API keys, passwords, tokens or session identifiers.
- Never commit actual Tally company records or database dumps.
- Never commit Open WebUI's private database, uploads or Docker volumes.
- Keep real credentials in secure local configuration.
- Use environment variables or secure secret management for deployment.

## Important

This folder contains SKMC-specific configuration files. It does not contain the complete Open WebUI application source code or private runtime data.

Preserve Open WebUI's original licence and branding requirements when distributing or deploying the application.