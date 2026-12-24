# Security Policy

Copyright 2026 Sherlock

## Supported versions

Until tagged releases exist, only the current `main` branch is supported.

## Reporting a vulnerability

Do not publish credentials, private data, or exploitable vulnerability details in a public issue. Use GitHub private vulnerability reporting where enabled. If unavailable, contact the repository owner privately before public disclosure.

Include the affected commit, impact, safe reproduction steps, and suggested mitigation. Never include real secrets.

## Security principles

- Never commit access tokens, passwords, private keys, or personal data.
- Use least-privilege credentials and repository secrets.
- Treat downloaded datasets, model files, and serialized checkpoints as untrusted inputs.
- Verify provenance, integrity, and compatibility before loading external artifacts.
- Review and update dependencies and GitHub Actions.
