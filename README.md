# Infrastructure Health Automation Toolkit

Python-based DevOps automation toolkit for checking machine health, service availability, and SSL certificate expiry. It includes a tested CLI, report generation, Docker support, and a CI pipeline.

## Features

- System health checks: CPU, memory, disk, uptime, OS, hostname
- HTTP endpoint checks with latency and status validation
- TCP port checks
- SSL certificate expiry checks
- JSON and Markdown reports
- Exit codes suitable for CI/CD and scheduled jobs
- Unit tests with pytest
- Linting with Ruff and type checking with mypy
- Docker and GitHub Actions workflow

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m infra_health check --config examples/healthcheck.yml --output reports/health.md --format markdown
```

## Example Commands

Run checks and print JSON:

```powershell
python -m infra_health check --config examples/healthcheck.yml --format json
```

Generate a Markdown report:

```powershell
python -m infra_health check --config examples/healthcheck.yml --output reports/health.md
```

Run tests and quality checks:

```powershell
make check
```

If `make` is unavailable:

```powershell
python -m ruff check .
python -m mypy infra_health
python -m pytest
```

## Docker

```powershell
docker build -t infra-health-toolkit .
docker run --rm -v ${PWD}/examples:/app/examples infra-health-toolkit check --config examples/healthcheck.yml --format json
```

## Project Structure

```text
infra_health/
  cli.py              # CLI entrypoint
  config.py           # YAML configuration loader
  models.py           # Result dataclasses and status handling
  report.py           # JSON and Markdown reports
  service_checks.py   # HTTP and TCP checks
  ssl_checks.py       # SSL certificate expiry checks
  system_checks.py    # Local machine health checks
tests/                # Unit tests
examples/             # Example health check config
.github/workflows/ci.yml
```

## DevOps Workflow

1. Update automation logic in `infra_health/`.
2. Add or update tests in `tests/`.
3. Run `make check` locally.
4. Open a pull request.
5. GitHub Actions runs linting, type checking, tests, and Docker build.
6. Merge after checks pass.

