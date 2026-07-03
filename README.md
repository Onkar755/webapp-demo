# webapp-demo

A small, stateless FastAPI REST API with two endpoints. No database, no auth, no frontend — built as a learning project for practicing Docker/CI-CD/Kubernetes on top of a trivial app.

## Endpoints

- `GET /health` — returns `{"status": "healthy"}` with HTTP 200.
- `GET /fizzbuzz/{number}` — returns `{"number": <int>, "result": <string|int>}` with HTTP 200. Applies the FizzBuzz rule (multiples of 3 → `"Fizz"`, multiples of 5 → `"Buzz"`, multiples of both → `"FizzBuzz"`, otherwise the number itself). A non-integer path segment (e.g. `/fizzbuzz/abc`) returns HTTP 422.

## Setup

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

The app runs at `http://localhost:8000`. Interactive API docs (Swagger UI) are available at `http://localhost:8000/docs`.

Example requests:

```bash
curl localhost:8000/health
curl localhost:8000/fizzbuzz/15
```

## Test

```bash
pytest -v
```

If your shell has a `python` alias that doesn't point at this project's venv, use `python3 -m pytest -v` instead to guarantee the venv's interpreter is used.

## Lint

```bash
ruff check .
```
