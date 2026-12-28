from enum import Enum
import reflex as rx

MAX_WIDTH = "1000px"
IMAGE_HEIGHT = "170px"

# Fondo general: color liso del tema
PAGE_BACKGROUND = "var(--slate-1)"

# Estilo comun de las tarjetas
CARD_STYLE = {
    "background": "var(--slate-2)",
    "border": "1px solid var(--slate-5)",
    "transition": "border-color 0.2s ease, transform 0.2s ease",
    "_hover": {
        "border_color": "var(--blue-8)",
    },
}


class EmSize(Enum):
    DEFAULT = "1em"  # 16px
    MEDIUM = "2em"
    BIG = "4em"


class Size(Enum):
    ZERO = "0"
    SMALL = "2"  # 8px
    DEFAULT = "4"  # 16px/1em
    MEDIUM = "6"  # 32px
    BIG = "8"  # 48px


STYLESHEETS = [
    "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/devicon.min.css",
    "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
]

BASE_STYLE = {
    "font_family": "Inter, sans-serif",
    rx.button: {
        "--cursor-button": "pointer"
    },
}
