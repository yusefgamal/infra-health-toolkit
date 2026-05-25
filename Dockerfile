FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml README.md ./
COPY infra_health ./infra_health
COPY examples ./examples

RUN python -m pip install --no-cache-dir .

ENTRYPOINT ["infra-health"]
CMD ["check", "--config", "examples/healthcheck.yml", "--format", "json"]

