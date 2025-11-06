import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from calc_func import result
from pathlib import Path

app = FastAPI()
templates = Jinja2Templates(directory="templates")

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/submit")
def submit_form(request: Request, expression: str = Form(...)):

    number = []
    operator = []

    num = ""

    for char in expression:
        if char.isdigit():
            num += char
        else:
            if num != "":
                number.append(num)
                num = ""
            if char in "+-*/":
                operator.append(char)

    if num != "":
        number.append(num)

    output = result(number, operator)

    context = {"request": request,
               "expression": expression,
               "output": output}

    return templates.TemplateResponse("result.html", context)
