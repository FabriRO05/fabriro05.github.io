import reflex as rx
from portafolio.components.heading import heading
from portafolio.components.project_card import project_card
from portafolio.data import Info
from portafolio.styles.styles import Size


def projects(title: str, items: list[Info]) -> rx.Component:
    if not items:
        return rx.fragment()

    return rx.vstack(
        heading(title),
        # 1 columna en celular, 3 en pantallas grandes
        rx.grid(
            *[
                project_card(item)
                for item in items
            ],
            grid_template_columns=["1fr", "1fr", "repeat(3, 1fr)"],
            spacing=Size.DEFAULT.value,
            width="100%"
        ),
        spacing=Size.DEFAULT.value,
        width="100%"
    )
