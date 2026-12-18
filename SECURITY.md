# Security Policy

## Secret Management
This project enforces a strict policy against committing secrets (API keys, tokens, passwords) to the repository.

### Setting up your environment
Secrets are managed using `.env` files which are ignored by Git. 
To set up your local environment:
1. Copy the example file: `cp .env.example .env`
2. Fill in your actual secrets in the `.env` file.

### Required Pre-commit Hook
To prevent accidental secret leaks, all contributors **must** install the pre-commit hook which scans for secrets using `gitleaks`.

Run the following command after cloning the repository:
```bash
pre-commit install
```
This will automatically scan your staged files for secrets every time you run `git commit`, blocking the commit if any are found.
