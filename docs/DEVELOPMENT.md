# Local Development

This guide takes you from a clean clone to a running Grail API with all quality
checks passing locally. Every command below is part of the actual toolchain in
this repository; nothing here is aspirational. The toolchain and testing
conventions are defined in [docs/ARCHITECTURE.md](ARCHITECTURE.md) §25
(Development Standards) and §23 (Testing Strategy).

> Grail is in the M0 engineering-foundation phase. The only runtime capability
> today is the `GET /health` liveness endpoint; see [README.md](../README.md) for
> the broader picture.

## Prerequisites

- **[uv](https://docs.astral.sh/uv/)** — the only tool you install by hand. It
  manages the Python interpreter, the virtual environment, and all dependencies.
- **Python 3.13** — you do *not* need to install this yourself. The required
  version is pinned in [`.python-version`](../.python-version), and `uv` fetches
  and uses it automatically.
- **Git**, and `curl` for the health check below (optional — any HTTP client works).

Install uv (see the [official instructions](https://docs.astral.sh/uv/getting-started/installation/)
for other platforms):

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Set up

Clone the repository and create a reproducible environment:

```bash
git clone https://github.com/mishaivchenko/grail.git
cd grail
uv sync
```

`uv sync` reads [`pyproject.toml`](../pyproject.toml) and the locked
[`uv.lock`](../uv.lock), provisions a Python 3.13 interpreter, creates a `.venv/`,
and installs the project together with its development dependencies (Ruff,
Pyright, pytest, HTTPX) — exactly the versions CI uses. This single command fully
reproduces the development environment.

You do not need to activate the virtual environment: prefix commands with
`uv run`, which executes them inside the project environment.

## Configure

Configuration is loaded from environment variables at startup, all prefixed with
`GRAIL_`. Every variable has a sensible development default, so this step is
**optional** for local work. To customize, copy the template and edit it:

```bash
cp .env.example .env
```

`.env` is git-ignored and must never contain real secrets. See the variable
reference in [README.md](../README.md#configuration) and the configuration
rationale in [docs/ARCHITECTURE.md](ARCHITECTURE.md) §26.2.

## Run the application

Start the development server with autoreload:

```bash
uv run uvicorn grail.interfaces.http.app:app --reload
```

The API listens on `http://localhost:8000`. In another terminal, verify it is
alive:

```bash
curl http://localhost:8000/health
# → {"status":"ok"}
```

Interactive API documentation is available at `http://localhost:8000/docs` while
the server runs. Stop the server with `Ctrl+C`.

## Run the tests

```bash
uv run pytest
```

Tests live under `tests/`. Configuration and conventions (strict markers, the
intended future test layout) are described in
[CONTRIBUTING.md](../CONTRIBUTING.md#testing) and
[docs/ARCHITECTURE.md](ARCHITECTURE.md) §23.

## Quality checks

Grail uses **Ruff** for formatting and linting and **Pyright** for strict static
type checking. You can run them individually:

```bash
uv run ruff format .          # auto-format
uv run ruff format --check .  # verify formatting (CI mode)
uv run ruff check .           # lint
uv run pyright                # strict type checking
```

### The aggregate check (recommended)

Rather than remembering each command, run the single aggregate that **CI itself
runs**:

```bash
uv run bash scripts/agent-verify.sh
```

[`scripts/agent-verify.sh`](../scripts/agent-verify.sh) is the one source of
truth for verification. It runs documentation-consistency checks plus Ruff,
Pyright, and pytest, activating each check automatically as its tooling lands in
the repository. The GitHub Actions workflow
([`.github/workflows/ci.yml`](../.github/workflows/ci.yml)) invokes this exact
script, so a clean local run means the same checks will pass in CI. Run it before
every commit.

## Troubleshooting

- **`uv: command not found`** — uv is not installed or not on your `PATH`.
  Reinstall it (see [Prerequisites](#prerequisites)) and restart your shell.
- **A command fails with a missing package or import error** — your environment
  is stale. Re-run `uv sync`.
- **`Address already in use` on startup** — port 8000 is taken. Stop the other
  process, or pass `--port 8001` to `uvicorn`.
- **CI fails but local checks passed (or vice versa)** — make sure you ran the
  aggregate `uv run bash scripts/agent-verify.sh`, not just a subset, and that
  `uv sync` is up to date with `uv.lock`.

## Related documentation

| Document | Purpose |
| --- | --- |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Workflow, branch/commit conventions, Definition of Done |
| [AGENTS.md](../AGENTS.md) | Engineering contract for coding agents |
| [docs/ARCHITECTURE.md](ARCHITECTURE.md) | Toolchain (§25) and testing (§23) standards |
| [docs/ROADMAP.md](ROADMAP.md) | Milestones and sequencing |
