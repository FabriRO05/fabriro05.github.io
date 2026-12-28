import reflex as rx
from portafolio.components.icon_badge import icon_badge
from portafolio.components.icon_button import icon_button
from portafolio.data import Info
from portafolio.styles.styles import CARD_STYLE, Size


def info_detail(info: Info) -> rx.Component:
    """Tarjeta para Experiencia y Formación."""
    return rx.card(
        rx.hstack(
            icon_badge(info.icon),
            rx.vstack(
                rx.flex(
                    rx.vstack(
                        rx.text.strong(info.title, size="4"),
                        rx.text(
                            info.subtitle,
                            color="var(--blue-11)",
                            weight="medium"
                        ),
                        spacing="1",
                        align="start"
                    ),
                    rx.badge(
                        info.date,
                        variant="soft",
                        size="2"
                    ) if info.date != "" else rx.fragment(),
                    justify="between",
                    align_items=["flex-start", "flex-start", "center"],
                    flex_direction=["column", "column", "row"],
                    spacing=Size.SMALL.value,
                    width="100%"
                ),
                rx.text(
                    info.description,
                    size=Size.SMALL.value,
                    color_scheme="gray"
                ),
                icon_button(
                    "shield-check",
                    info.certificate,
                    "Ver certificado"
                ) if info.certificate != "" else rx.fragment(),
                spacing=Size.SMALL.value,
                align="start",
                width="100%"
            ),
            spacing=Size.DEFAULT.value,
            align="start",
            width="100%"
        ),
        width="100%",
        size="3",
        style=CARD_STYLE
    )
