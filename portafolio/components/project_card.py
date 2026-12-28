import reflex as rx
from portafolio.components.icon_button import icon_button
from portafolio.data import Info
from portafolio.styles.styles import CARD_STYLE, IMAGE_HEIGHT, Size


def project_image(info: Info) -> rx.Component:
    # Si el proyecto no tiene imagen, se muestra un bloque azul con el icono
    if info.image != "":
        return rx.image(
            src=info.image,
            height=IMAGE_HEIGHT,
            width="100%",
            object_fit="cover"
        )
    return rx.center(
        rx.icon(info.icon, size=44, color="var(--blue-11)"),
        height=IMAGE_HEIGHT,
        width="100%",
        background="linear-gradient(135deg, var(--blue-6), var(--blue-3))"
    )


def project_card(info: Info) -> rx.Component:
    return rx.card(
        rx.inset(
            project_image(info),
            side="top",
            pb=Size.DEFAULT.value
        ),
        rx.flex(
            rx.heading(
                info.title,
                as_="h3",
                size="6"
            ),
            rx.text(
                info.description,
                size=Size.SMALL.value,
                color_scheme="gray"
            ),
            rx.flex(
                *[
                    rx.badge(
                        rx.box(class_name=technology.icon),
                        technology.name,
                        variant="soft"
                    )
                    for technology in info.technologies
                ],
                wrap="wrap",
                spacing=Size.SMALL.value
            ) if info.technologies else rx.fragment(),
            rx.spacer(),
            rx.hstack(
                icon_button(
                    "link",
                    info.url,
                    "Ver"
                ) if info.url != "" else rx.fragment(),
                icon_button(
                    "devicon-github-original",
                    info.github,
                    "Código"
                ) if info.github != "" else rx.fragment(),
                spacing=Size.SMALL.value
            ),
            direction="column",
            spacing=Size.SMALL.value,
            flex="1"
        ),
        width="100%",
        height="100%",
        size="2",
        style={
            **CARD_STYLE,
            "display": "flex",
            "flex_direction": "column",
        }
    )
