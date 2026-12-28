import reflex as rx
from portafolio.components.heading import heading
from portafolio.styles.styles import CARD_STYLE, Size


def about(description: str) -> rx.Component:
    return rx.vstack(
        heading("Sobre mí"),
        rx.card(
            rx.text(
                description,
                size=Size.DEFAULT.value,
                line_height="1.7"
            ),
            width="100%",
            size="3",
            style=CARD_STYLE
        ),
        spacing=Size.DEFAULT.value,
        width="100%"
    )
