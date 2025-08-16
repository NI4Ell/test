"""
Главное приложение для извлечения названий продуктов с веб-сайтов мебельных магазинов
"""

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from parser import get_page_text
from ner_model import extract_products

app = FastAPI(title="Извлечение товаров с мебельных сайтов")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Главная страница с формой для ввода URL"""
    return templates.TemplateResponse("index.html", {"request": request, "products": None})


@app.post("/extract", response_class=HTMLResponse)
async def extract(request: Request, url: str = Form(...)):
    """Извлечение товаров с указанного URL"""
    try:
        text = get_page_text(url)
        if not text:
            return templates.TemplateResponse("index.html", {
                "request": request,
                "products": [],
                "error": "Не удалось получить текст со страницы"
            })

        products = extract_products(text)

        return templates.TemplateResponse("index.html", {
            "request": request,
            "products": products
        })

    except Exception as e:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "products": [],
            "error": f"Произошла ошибка: {str(e)}"
        })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
