# Contributing

Thank you for helping improve this example. Keep changes narrow, reviewable,
and consistent with its host-owned memory and no-action-tool boundary.

## Before starting

- Open an issue for substantial architecture, dependency, data-flow, tool,
  governance, persistence, or security changes.
- Use only synthetic, deterministic fixtures and temporary databases. Never
  submit credentials, API keys, real prompts or conversations, memory bodies,
  databases, SQLite WAL/SHM files, logs, customer data, or copied private
  material.
- Do not add model-controlled scope, identifiers, paths, retention, governance,
  files, shells, browsers, computer use, MCP, plugins, code execution, or
  arbitrary networking.
- Keep tests and dry-run offline. Tests that exercise live wiring must replace
  the `Runner.run` boundary and prove no OpenAI API call occurs.

## Development workflow

After `trueheart-core==0.1.0` is available from PyPI, install development
dependencies with:

```console
python -m pip install -e ".[dev]"
```

For behavior changes, use test-driven development:

1. Add a behavior-named test using the public boundary and observe the expected
   RED.
2. Make the smallest implementation change and observe GREEN.
3. Refactor only while focused and full suites remain green.

Run every gate with `OPENAI_API_KEY` absent:

```console
python -m pytest tests -q
python -m ruff check src tests
python -m ruff format --check src tests
python -m mypy src/trueheart_agents_example
python -m build
python -m trueheart_agents_example --dry-run
python -m trueheart_agents_example --forget
```

Do not include generated distributions, databases, coverage output, caches,
virtual environments, or editor state.

## Security review

Changes to scope, context projection, tool schemas, prompt-injection handling,
trust, retention, recall, persistence, governance, API-key handling, network
behavior, or CI require explicit security review in the pull request. State:

- the threat and affected trust boundary;
- the control being added or changed;
- how tests prove the control and absence of unexpected network calls;
- the residual risk and the host or provider responsible for it.

Update README and SECURITY documentation when a public boundary changes.

## DCO sign-off

Every commit must include a Developer Certificate of Origin sign-off. Use:

```console
git commit -s -m "your concise subject"
```

The resulting `Signed-off-by: Name <address>` trailer attests that you have the
right to contribute the work under this repository's MIT license. Identify the
compatible source and license of any third-party material; do not submit it
without review.
