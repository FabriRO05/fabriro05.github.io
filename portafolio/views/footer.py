from datetime import datetime

import reflex as rx
from portafolio.components.media import media
from portafolio.data import Data
from portafolio.styles.styles import Size


def footer(data: Data) -> rx.Component:
    return rx.vstack(
        rx.text(
            f"© {datetime.now().year} {data.name}",
            color_scheme="gray",
            size=Size.SMALL.value
        ),
        media(data.media),
        spacing=Size.SMALL.value,
        align="center",
        width="100%"
    )
