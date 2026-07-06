# webapp-demo

A small, stateless FastAPI REST API with two endpoints. No database, no auth, no frontend — built as a learning project for practicing Docker/CI-CD/Kubernetes on top of a trivial app.

## Endpoints

- `GET /health` — returns `{"status": "healthy"}` with HTTP 200.
- `GET /fizzbuzz/{number}` — returns `{"number": <int>, "result": <string|int>}` with HTTP 200. Applies the FizzBuzz rule (multiples of 3 → `"Fizz"`, multiples of 5 → `"Buzz"`, multiples of both → `"FizzBuzz"`, otherwise the number itself). A non-integer path segment (e.g. `/fizzbuzz/abc`) returns HTTP 422.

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