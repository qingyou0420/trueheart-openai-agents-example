# Security policy

## Supported versions

Security fixes are considered for the latest 0.1.x release. This policy may
change as the example matures.

## Report a vulnerability

Use GitHub private vulnerability reporting for sensitive reports:

1. Open this repository's **Security** tab.
2. Select **Advisories** and **Report a vulnerability**.
3. Provide the affected version, impact, relevant platform details, and the
   smallest synthetic reproducer that demonstrates the problem.

Never submit tokens, credentials, API keys, real prompts or conversations,
memory bodies, databases, SQLite WAL/SHM files, logs, customer data, or other
sensitive material. Do not post vulnerability details in a public issue,
discussion, pull request, or commit. No response or remediation SLA is
promised.

## Security boundary

This example intentionally exposes one no-argument, read-only recall tool. It
does not expose scope, IDs, paths, retention, governance, file, shell, browser,
computer-use, MCP, plugin, code-execution, or arbitrary-network capabilities to
the model. Live mode can send the user's question and model-requested bounded
memory projection to OpenAI; tests, `--dry-run`, and `--forget` are offline.
This example passes `RunConfig(tracing_disabled=True)`, which disables Agents
SDK tracing for the live run. Its live network traffic is therefore limited to
the explicitly initiated model API run; this does not change provider-side
handling of the model request.

Memory content remains untrusted. Labels, bounds, static instructions, and the
absence of action tools mitigate but do not prevent prompt injection. TrueHeart
`Scope` is not authentication or authorization. SQLite bodies are plaintext
and not encrypted at rest. Forget is not cryptographic erasure and cannot
remove copied databases, snapshots, backups, WAL/SHM artifacts, logs, or
provider-held content.

Before using the pattern with sensitive data, review the
[TrueHeart Core security guarantees](https://github.com/qingyou0420/trueheart-core/blob/main/docs/security-guarantees.md)
and [threat model](https://github.com/qingyou0420/trueheart-core/blob/main/docs/threat-model.md).
