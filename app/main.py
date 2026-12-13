"""Sirve la carta de pizzas y sus archivos estáticos."""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .config import COPY
from .menu import INGREDIENTS, SIZES

# Ruta absoluta del paquete: funciona aunque uvicorn se ejecute desde otra carpeta.
APP_DIR = Path(__file__).resolve().parent

app = FastAPI(title=COPY.page_title, docs_url=None, redoc_url=None)

# StaticFiles convierte /static/... en archivos del disco, sin lógica extra.
app.mount("/static", StaticFiles(directory=APP_DIR / "static"), name="static")

# Jinja busca plantillas dentro de app/templates.
templates = Jinja2Templates(directory=APP_DIR / "templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    """Renderiza la carta con los precios del catálogo."""
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"copy": COPY, "sizes": SIZES, "ingredients": INGREDIENTS},
    )


@app.get("/health", include_in_schema=False)
async def health() -> dict[str, str]:
    """Devuelve ok cuando el proceso está levantado; útil para verificar rápido."""
    return {"status": "ok"}
