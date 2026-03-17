import logging
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.operations import add, subtract, multiply, divide

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()
templates = Jinja2Templates(directory="templates")


class Numbers(BaseModel):
    a: float
    b: float


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/add")
async def add_numbers(numbers: Numbers):
    logger.info(f"Adding {numbers.a} and {numbers.b}")
    return {"result": add(numbers.a, numbers.b)}


@app.post("/subtract")
async def subtract_numbers(numbers: Numbers):
    logger.info(f"Subtracting {numbers.b} from {numbers.a}")
    return {"result": subtract(numbers.a, numbers.b)}


@app.post("/multiply")
async def multiply_numbers(numbers: Numbers):
    logger.info(f"Multiplying {numbers.a} and {numbers.b}")
    return {"result": multiply(numbers.a, numbers.b)}


@app.post("/divide")
async def divide_numbers(numbers: Numbers):
    logger.info(f"Dividing {numbers.a} by {numbers.b}")
    return {"result": divide(numbers.a, numbers.b)}