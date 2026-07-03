from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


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
