# Local development

[Documentation map](README.md) · [Contributing](../CONTRIBUTING.md)

The current HTTP application exposes `GET /health`. Running it and the deterministic tests
requires no database, worker, marketplace account, or model key. The OLX adapter and model
gateway are standalone components. The [architecture](ARCHITECTURE.md) describes target capabilities.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git.
- Network access for the first interpreter and dependency download.
- `curl` or another HTTP client for manual checks.

uv provisions Python from [`.python-version`](../.python-version), currently 3.13.
[`pyproject.toml`](../pyproject.toml) declares `>=3.13`. The development pin is the
reproducible default. Compatibility with every later version has yet to be established.

## Set up

```bash
git clone https://github.com/mishaivchenko/grail.git
cd grail
uv sync --frozen
```

This installs the project and development tools from `uv.lock` into `.venv`, matching CI.
Prefix commands with `uv run` without activating the shell environment. Use ordinary
`uv sync` when intentionally resolving dependency changes and review the lockfile diff.

## Configuration

All settings have development defaults. To customize, copy the template if `.env` is absent.

```bash
cp -n .env.example .env
```

[`Settings`](../src/grail/config/settings.py) reads `GRAIL_` environment variables and an
optional `.env` in the working directory. Environment variables override `.env` values.
Validation runs at application creation. Settings are cached for the process lifetime.
Restart after changing settings. Unknown fields are ignored and empty values are retained.

| Variable | Default | Validation | Current effect |
| --- | --- | --- | --- |
| `GRAIL_APP_NAME` | `Grail` | String | FastAPI title |
| `GRAIL_ENVIRONMENT` | `development` | `development`, `staging`, `production` | Stored label, environment-specific behavior pending |
| `GRAIL_LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` | Stored preference, logging setup pending |
| `GRAIL_DATABASE_URL` | Unset (`None`) | Optional string | Placeholder, URL validation and connection pending |
| `GRAIL_MODEL_BASE_URL` | `http://127.0.0.1:11434/v1` | String, no URL-format validation | OpenAI-compatible inference endpoint |
| `GRAIL_MODEL_ID` | `qwen3:4b-instruct` | String | Model requested from the endpoint |
| `GRAIL_MODEL_API_KEY` | Unset (`None`) | Optional string | Bearer token when non-empty |

Invalid environment or log level values fail application creation with a validation error.
Database configuration becomes operational with persistence. `.env` is ignored by Git.
Keep credentials out of commits, examples, and generated documentation. Use environment
variables or mounted files when needed.

The three model settings configure the gateway in [the smoke script](../scripts/smoke_model_gateway.py).
The HTTP application does not invoke the gateway. Defaults target local Ollama with Qwen. Use
a running compatible endpoint and an installed model for live checks.

## Run the application

```bash
uv run uvicorn grail.interfaces.http.app:app --reload
```

In another terminal:

```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

The server listens on `http://localhost:8000`. Health reports liveness only. Open
`http://localhost:8000/docs` for the generated API UI or `http://localhost:8000/openapi.json`
for its machine-readable contract. Stop with `Ctrl+C`.

## Run the tests

```bash
uv run pytest
```

[`test_health.py`](../tests/test_health.py) contains two smoke tests using the TestClient
fixture in [`conftest.py`](../tests/conftest.py). The [OLX adapter tests](../tests/adapters/olx/)
use fixtures and mocked HTTP responses. [Model gateway tests](../tests/test_model_gateway.py)
mock the inference transport. See [architecture §23](ARCHITECTURE.md#23-testing-strategy).

For an optional live model smoke check against the configured endpoint:

```bash
uv run python scripts/smoke_model_gateway.py
```

This sends real inference requests for text, structured output, and tool-call proposals.
It is separate from the deterministic test suite. See [spike 0002](spikes/0002-model-gateway-qwen.md)
for observed behavior and limitations.

## Quality checks

```bash
uv run bash scripts/agent-verify.sh
```

CI invokes the same aggregate. It runs documentation checks, Ruff, Pyright, and pytest
when the tools are available. Import-boundary checks activate if `lint-imports` and
`.importlinter` exist. Use `uv sync --frozen` first and inspect output for skipped checks.
Individual commands:

```bash
uv run ruff format .          # modifies formatting
uv run ruff format --check .  # checks formatting
uv run ruff check .
uv run pyright
uv run pytest
bash scripts/check-docs.sh
```

The documentation checker covers ADR index consistency and relative links to Markdown
files. For anchor, HTML, and semantic review, see [documentation maintenance](DOCUMENTATION.md).

## Troubleshooting

- **`uv: command not found`** — install uv or fix `PATH`, then restart the shell.
- **Missing package/import** — run `uv sync --frozen` from the repository root.
- **Port occupied** — stop the conflicting process or pass `--port 8001`; adjust the health URL.
- **Startup validation error** — compare environment and `.env` values with the table.
- **CI differs from local results** — synchronize the locked environment, run the aggregate,
  and compare output and platform.
