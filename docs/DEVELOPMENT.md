# Local development

[Documentation map](README.md) · [Contributing](../CONTRIBUTING.md)

The current application exposes `GET /health`. No database, worker, marketplace account,
or model key is required. The [architecture](ARCHITECTURE.md) describes future capabilities.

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

Invalid environment or log level values fail application creation with a validation error.
Database configuration becomes operational with persistence. `.env` is ignored by Git.
Keep credentials out of commits, examples, and generated documentation. Use environment
variables or mounted files when needed.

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
fixture in [`conftest.py`](../tests/conftest.py). Future test categories appear in
[architecture §23](ARCHITECTURE.md#23-testing-strategy).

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
