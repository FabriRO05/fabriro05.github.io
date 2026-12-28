import reflex as rx
from portafolio.components.heading import heading
from portafolio.components.media import media
from portafolio.data import Data
from portafolio.styles.styles import Size


def header(data: Data) -> rx.Component:
    return rx.flex(
        rx.avatar(
            src=data.avatar,
            fallback=data.name[:1],
            size=Size.BIG.value,
            radius="full",
            border="3px solid var(--blue-9)",
            flex_shrink="0"
        ),
        rx.vstack(
            rx.badge(
                data.skill,
                size="3",
                variant="soft"
            ),
            heading(data.name, True),
            rx.hstack(
                rx.icon("map-pin", size=16),
                rx.text(data.location, color_scheme="gray"),
                align="center",
                spacing="1"
            ),
            media(data.media),
            spacing=Size.SMALL.value,
            align_items=["center", "center", "flex-start"]
        ),
        flex_direction=["column", "column", "row"],
        align="center",
        text_align=["center", "center", "left"],
        spacing=Size.MEDIUM.value,
        width="100%",
        padding_y=Size.DEFAULT.value
    )
