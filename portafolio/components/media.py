import reflex as rx
from portafolio.components.icon_button import icon_button
from portafolio.data import Media
from portafolio.styles.styles import Size


def media(data: Media) -> rx.Component:
    return rx.flex(
        icon_button(
            "mail",
            f"mailto:{data.email}",
            data.email,
            True
        ),
        rx.hstack(
            icon_button(
                "file-text",
                data.cv,
                "CV"
            ),
            icon_button(
                "devicon-github-original",
                data.github,
                "GitHub"
            ),
            icon_button(
                "devicon-linkedin-plain",
                data.likedin,
                "LinkedIn"
            ),
            spacing=Size.SMALL.value,
            wrap="wrap"
        ),
        spacing=Size.SMALL.value,
        flex_direction=["column", "column", "row"],
        align_items=["center", "center", "flex-start"]
    )
