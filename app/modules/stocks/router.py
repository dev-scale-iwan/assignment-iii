from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
from .prompt import SYSTEM_PROMPT
from app.utils.openai import client
import markdown

template = Jinja2Templates("templates")
stocks_router = APIRouter(prefix="")

@stocks_router.get("/")
def get_stocks_route(request: Request):
    return template.TemplateResponse("index.html", {"request": request})

@stocks_router.post("/analysis")
def stock_analysis(request: Request, company = Form(None)):
    
    res = client.chat.completions.create(
        model="qwen/qwen3-vl-30b-a3b-thinking",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": company}
        ],
        extra_body={"reasoning": {"enabled": True}}
    )
    
    result = res.choices[0].message.content
    html_content = markdown.markdown(result)
    
    return template.TemplateResponse("stocks.html", {"request": request, "analysis": html_content})