import reflex as rx
from portafolio.styles.styles import Size


def heading(text: str, h1=False) -> rx.Component:
    if h1:
        return rx.heading(
            text,
            as_="h1",
            size=Size.BIG.value,
            letter_spacing="-0.02em"
        )

    # Titulo de seccion con una barra azul a la izquierda
    return rx.hstack(
        rx.box(
            width="4px",
            height="1.2em",
            background="var(--blue-9)",
            border_radius="4px"
        ),
        rx.heading(
            text,
            as_="h2",
            size=Size.MEDIUM.value
        ),
        align="center",
        spacing=Size.SMALL.value
    )
