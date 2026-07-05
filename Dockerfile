# # Stage 1: The Build Environment (Named "builder")

FROM python:3.11 AS builder

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt
COPY ./requirements-dev.txt /code/requirements-dev.txt

RUN pip install --no-cache-dir -r /code/requirements-dev.txt

COPY ./app  /code/app
COPY ./tests /code/tests

ENV PYTHONPATH=/code

RUN ruff check app tests
RUN pytest tests

# Stage 2: The Slim Runtime Environment (Named "runtime")

FROM python:3.11-slim AS runtime

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir -r /code/requirements.txt

COPY --from=builder /code/app /code/app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]