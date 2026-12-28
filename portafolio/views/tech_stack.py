import reflex as rx
from portafolio.components.heading import heading
from portafolio.data import Technology
from portafolio.styles.styles import CARD_STYLE, Size


def tech_category(category: str, technologies: list[Technology]) -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.heading(
                category,
                as_="h3",
                size=Size.DEFAULT.value,
                color="var(--blue-11)"
            ),
            rx.flex(
                *[
                    rx.badge(
                        rx.box(
                            class_name=technology.icon,
                            font_size="22px"
                        ),
                        rx.text(technology.name),
                        size="2",
                        variant="soft"
                    )
                    for technology in technologies
                ],
                wrap="wrap",
                spacing=Size.SMALL.value
            ),
            spacing=Size.SMALL.value,
            align_items="start",
            width="100%"
        ),
        width="100%",
        height="100%",
        size="2",
        style=CARD_STYLE
    )


def tech_stack(technologies: dict[str, list[Technology]]) -> rx.Component:
    return rx.vstack(
        heading("Tecnologías"),
        rx.grid(
            *[
                tech_category(category, techs)
                for category, techs in technologies.items()
            ],
            grid_template_columns=["1fr", "1fr", "repeat(2, 1fr)"],
            spacing=Size.DEFAULT.value,
            width="100%"
        ),
        spacing=Size.DEFAULT.value,
        width="100%"
    )
