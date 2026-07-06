# webapp-demo

A small, stateless FastAPI REST API. No database, no auth, no frontend — built as a learning project for practicing Docker, CI/CD, and Kubernetes on top of a trivial app. The only stateful piece — a request counter — lives entirely in Redis, so the application process itself never holds state.

## Endpoints

- `GET /health` — returns `{"status": "healthy"}` with HTTP 200.
- `GET /fizzbuzz/{number}` — returns `{"number": <int>, "result": <string|int>}` with HTTP 200. Applies the FizzBuzz rule (multiples of 3 → `"Fizz"`, multiples of 5 → `"Buzz"`, multiples of both → `"FizzBuzz"`, otherwise the number itself). A non-integer path segment (e.g. `/fizzbuzz/abc`) returns HTTP 422.
- `GET /count` — atomically increments a counter in Redis (`INCR`) and returns `{"count": <int>}` with HTTP 200. Redis host/port are configured via the `REDIS_HOST` (default `redis`) and `REDIS_PORT` (default `6379`) environment variables.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
```

## Run

```bash
make run
```

## Lint

```bash
make lint
```

## Test

```bash
make test
```

## Run all quality checks

```bash
make check
```

## Design decisions & trade-offs

**Stateless application, no database.** Every endpoint is a pure function of its input except `/count`, which delegates all state to Redis. This means any number of replicas can run simultaneously with zero coordination between them. Trade-off: nothing beyond a simple counter can be persisted without introducing a real datastore and a migration strategy. → Revisit if a future feature needs to persist structured data.

**Redis client created once, at module scope.** `app/main.py` instantiates a single `redis.Redis` client at import time rather than opening a connection per request; redis-py manages its own connection pool internally, so this is safe and avoids per-request connection overhead. Trade-off: the client is lazy, so a Redis outage isn't detected until the first `/count` call actually fails — `/health` says nothing about Redis's availability. → Revisit if the app needs `/health` to reflect downstream dependency status, or graceful degradation when Redis is unreachable.

**`/count` is tested against a mocked Redis client, not a live one.** CI runs no Redis service container; `redis_client.incr` is monkeypatched in the test suite, so coverage proves the endpoint calls `INCR` and returns what it's given, not that it behaves correctly against a real Redis instance. → Revisit once Compose is wired into CI — at that point, add a real integration test against a live Redis service container.

**Dockerfile is single-stage, not multi-stage.** It started multi-stage, with a `builder` stage that ran `ruff` and `pytest` before producing the slim runtime image. Once GitHub Actions became the enforced quality gate, that in-image testing was redundant, so the Dockerfile was simplified to a single `python:3.11-slim` stage whose only job is producing the runtime artifact. Trade-off: `docker build` alone no longer proves the code is tested — that guarantee now lives entirely in CI. → Revisit if this image ever needs to be built and trusted outside this specific CI pipeline.

**Dependencies are locked with pip-tools, not hand-pinned.** `requirements.in`/`requirements-dev.in` express direct dependencies; `pip-compile` resolves and locks the full transitive tree into `requirements.txt`/`requirements-dev.txt`, which are never hand-edited. Trade-off: reproducibility across machines and CI comes at the cost of an explicit manual step (re-running `pip-compile`) whenever a dependency changes. → Revisit if dependency updates become frequent enough to warrant Dependabot/Renovate automating that step.

**A Makefile is the single source of truth for dev and CI commands.** Both a developer's laptop and the GitHub Actions runner call the exact same `make install` / `make lint` / `make test` targets, so a local pass means the same thing as a CI pass. Trade-off: this assumes `make` is available everywhere the project is touched — true for macOS/Linux/CI, not for Windows without WSL. → Revisit if Windows-native contributors join; a cross-platform task runner (e.g. `nox`, `invoke`) would replace the Makefile.

**CI is an enforced quality gate, not just an advisory check.** Branch protection on `master` requires the `quality-gate` workflow (lint, test, Docker build) to pass before merge. This was verified empirically, not just assumed: a branch with a deliberately broken test was pushed and PR'd, and the workflow — and the branch protection rule — correctly blocked it from being merged.