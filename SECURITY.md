# Security Policy

## Scope

This repository contains contribution-planning documentation, templates, and public links. It is not intended to store credentials, private source code, customer data, or confidential maintainer communications.

## Reporting

For a suspected vulnerability in this repository, do not publish secrets, exploit details, or personal data in a public issue. Use GitHub's private vulnerability reporting feature if enabled; otherwise contact the repository Owner through an appropriate private GitHub channel.

No response-time or remediation SLA is promised.

## Contributor requirements

- Never commit access tokens, passwords, private keys, cookies, recovery codes, or API credentials.
- Do not place private personal data or confidential maintainer communications in the ledger.
- Use synthetic examples only.
- Use least privilege for GitHub access and integrations.
- Review third-party actions, packages, and services before introducing them.
- Do not automate mass issue creation, mass PR submission, or unreviewed repository writes.
- Report security checks honestly; this policy is not a security audit or certification.

## Upstream security issues

Follow each upstream project's security policy. Do not disclose an unpatched vulnerability in a public issue or PR. Do not test against systems without authorization.

## Exposed credential response

If a credential is accidentally exposed, revoke or rotate it at the issuing service immediately, review relevant access logs, and remove the exposure as appropriate. Deleting a commit alone does not make a leaked credential safe.
