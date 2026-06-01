# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.x     | ✅ Yes    |

## Reporting a Vulnerability

If you discover a security vulnerability in AquaAlert, please **do not** open a public issue.

Instead, report it privately by emailing the maintainer or opening a confidential issue on the GitLab repository.

Please include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

We will respond within **72 hours** and aim to patch critical issues within **7 days**.

## Security Best Practices for Deployment

- Never commit your `.env` file
- Change the default `SECRET_KEY` and `ADMIN_PASSWORD` before deploying
- Use HTTPS in production
- Rotate credentials regularly
