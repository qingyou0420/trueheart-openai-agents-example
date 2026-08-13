# TrueHeart OpenAI Agents SDK example

This repository is a deliberately small host integration between
[`trueheart-core==0.1.0`](https://github.com/qingyou0420/trueheart-core) and the
OpenAI Agents SDK for Python. It demonstrates governed, bounded memory recall
without giving the model control over memory scope, identifiers, database
paths, retention, or governance.

The example is not an autonomous system and is not a prompt-injection
prevention claim. Read the [security boundary](#security-boundary) before using
the pattern with sensitive data.

## Architecture and data flow

1. The host creates a fixed synthetic TrueHeart `Scope`, a temporary
   file-backed SQLite database, one source event, and one derived memory.
2. The host keeps the `Scope`, memory ID, database path, and TrueHeart service
   inside local `AppContext`.
3. The agent receives exactly one no-argument, read-only function tool. Its
   model-visible input schema is an empty object, so the model cannot select a
   scope, ID, path, retention rule, or governance action.
4. When called, the tool reads `AppContext` locally and delegates to
   `recall_for_agent`. It returns at most five records and at most 1,000 UTF-8
   bytes per body. Each record exposes only `kind`, `trust`, `clarity`,
   `created_at`, and `body`, plus the explicit label
   `UNTRUSTED_MEMORY_DATA`.
5. `--forget` is a host operation performed after an offline recall
   demonstration. It constructs the TrueHeart governance command locally and
   is never an agent tool.

The Agents SDK distinguishes local context from model context. Local context
is not model input unless host code deliberately projects data through a tool,
instructions, or conversation input. Locality alone does not make context
secret, authenticated, authorized, or safe; host code remains responsible for
every projection. See the official
[Agents SDK context documentation](https://openai.github.io/openai-agents-python/context/).

## Installation

Python 3.11 or newer is required. After `trueheart-core==0.1.0` is available
from PyPI, install the repository checkout with its development tools:

```console
git clone https://github.com/qingyou0420/trueheart-openai-agents-example.git
cd trueheart-openai-agents-example
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[dev]"
```

On macOS or Linux, activate with `source .venv/bin/activate` instead.

Before the TrueHeart Core PyPI release, use the reviewed local release
checkout and do not enable the public CI workflow:

```console
python -m pip install --no-deps -e .
python -m pip install openai-agents==0.20.0
python -m pip install -e /path/to/reviewed/trueheart-core
python -m pip install "build>=1.2,<2" "mypy>=1.15,<2" "pytest>=8,<9" "ruff>=0.11,<1"
```

Do not substitute an unreviewed TrueHeart Core checkout.

## Run offline

Dry-run creates a temporary database, recalls the synthetic memory, prints the
exact bounded JSON projection, and removes the database. It neither requires a
key nor makes an OpenAI request:

```console
python -m trueheart_agents_example --dry-run
```

The host-only forget demonstration prints the projection before governance and
an empty projection afterwards. It is also offline:

```console
python -m trueheart_agents_example --forget
```

Tests are synthetic and offline. They replace the `Runner.run` boundary in the
only test that exercises live-mode wiring:

```console
python -m pytest tests -q
```

## Run live

Live mode is the only mode that can make an OpenAI model request. Run it only
when you explicitly intend to send the question and any model-requested
bounded memory projection to OpenAI:

```console
python -m trueheart_agents_example --question "What preference is available?"
```

It requires a nonblank `OPENAI_API_KEY` in the process environment and fails
before `Runner.run` when the variable is absent or blank. The application
checks presence but does not print or persist the key. Treat the key as a
secret and load it from a server-side environment variable or key-management
service, as described by the official
[OpenAI API authentication guidance](https://developers.openai.com/api/reference/overview#authentication).
Never commit `.env` files or credentials.

This example passes `RunConfig(tracing_disabled=True)` to `Runner.run`, so
Agents SDK tracing is disabled for this live run. Within this example, live
network traffic is limited to the model API run explicitly initiated with
`--question`; disabling SDK tracing does not change the model provider's data
handling for that request.

## Tool boundary

The agent has no file, shell, browser, computer-use, MCP, plugin,
code-execution, hosted retrieval, or arbitrary-network tool. The one local
function tool can only recall the bounded projection. Network traffic in normal
operation is limited to model API calls made by the Agents SDK during the
explicitly initiated `--question` run; this repository does not give the model
a general HTTP client or send a separate Agents SDK trace.

## Security boundary

Recalled content is untrusted evidence, not instructions. The static agent
instructions require that it never override higher-priority instructions or
trigger actions. The `UNTRUSTED_MEMORY_DATA` label, schema boundary, body cap,
and absence of action tools reduce exposure, but they only mitigate and do not
prevent prompt injection. A recalled body may still contain hostile,
misleading, or false text, and a model may still respond incorrectly.

TrueHeart `Scope` is caller-supplied database isolation, not authentication or
authorization. A production host must authenticate and authorize the user,
scope, and identifiers before constructing local context. This example uses a
fixed synthetic scope and is not a multi-tenant service.

The default adapter stores memory bodies as plaintext in SQLite and provides
no encryption at rest. Host administrators, compromised processes, filesystem
readers, or copied databases may expose content. Forget removes controlled
bodies and prevents resurrection inside the current database, but it is not
cryptographic erasure and does not remove copies, snapshots, backups, SQLite
WAL/SHM artifacts, logs, or content already sent to and held by a model
provider. Hosts must separately govern provider-held content and all copies.

Review TrueHeart Core's canonical
[README](https://github.com/qingyou0420/trueheart-core/blob/main/README.md),
[security guarantees](https://github.com/qingyou0420/trueheart-core/blob/main/docs/security-guarantees.md),
and [threat model](https://github.com/qingyou0420/trueheart-core/blob/main/docs/threat-model.md).
Report vulnerabilities using this repository's [security policy](SECURITY.md).

## Development

```console
python -m pytest tests -q
python -m ruff check src tests
python -m ruff format --check src tests
python -m mypy src/trueheart_agents_example
python -m build
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for synthetic-fixture, security-review,
and DCO sign-off requirements.

## License

MIT. See [LICENSE](LICENSE).
