import os

import redis
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

REDIS_HOST = os.environ.get("REDIS_HOST", "redis")
REDIS_PORT = int(os.environ.get("REDIS_PORT", 6379))
redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)


@app.get("/health")
def health():
    return {"status": "healthy"}


def fizzbuzz(number: int) -> int | str:
    if number % 15 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return number


class FizzBuzzResponse(BaseModel):
    number: int
    result: int | str


@app.get("/fizzbuzz/{number}", response_model=FizzBuzzResponse)
def fizzbuzz_endpoint(number: int):
    return {"number": number, "result": fizzbuzz(number)}


@app.get("/count")
def count():
    updated_count = redis_client.incr("count")
    return {"count": updated_count}
