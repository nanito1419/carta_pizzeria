"""Textos y tiempos centralizados para ajustar la réplica sin tocar la plantilla.

Cualquier palabra visible en la página se edita acá: la plantilla solo consume
estos valores. Así se puede probar el estilo antes de definir la marca final.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Copy:
    """Contenido placeholder de la escena principal."""

    page_title: str = "Pizzería — landing animada"
    brand: str = "TU MARCA"
    brand_note: str = "EST. 2026"
    eyebrow: str = "MASAS QUE RESPIRAN"
    title_line_1: str = "PIZZA"
    title_line_2: str = "DE AUTOR"
    subtitle: str = "Ingredientes simples, fuego fuerte y movimiento en cada bocado."
    ingredient_1: str = "TOMATE"
    ingredient_2: str = "ALBAHACA"
    ingredient_3: str = "MOZZARELLA"
    accent_label: str = "ACCIÓN"
    cta_label: str = "PEDIR AHORA"
    footer_note: str = "Reemplazá estos textos en app/config.py"
    replay_label: str = "Volver a ver"


# Instancia única que importa app/main.py y recibe la plantilla.
COPY = Copy()

# Desfases en milisegundos: producen la entrada escalonada del video original.
ANIMATION_STEPS = {
    "brand": 250,
    "eyebrow": 450,
    "title": 650,
    "visual": 850,
    "subtitle": 1050,
    "ingredients": 1250,
    "cta": 1450,
    "footer": 1650,
}
