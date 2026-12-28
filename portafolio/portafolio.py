import reflex as rx
from portafolio import data
from portafolio.styles.styles import (
    BASE_STYLE,
    MAX_WIDTH,
    PAGE_BACKGROUND,
    STYLESHEETS,
    EmSize,
    Size,
)
from portafolio.views.about import about
from portafolio.views.footer import footer
from portafolio.views.header import header
from portafolio.views.info import info
from portafolio.views.projects import projects
from portafolio.views.tech_stack import tech_stack

DATA = data.data


def index() -> rx.Component:
    return rx.box(
        rx.center(
            # rx.theme_panel(),
            rx.vstack(
                header(DATA),
                about(DATA.about),
                tech_stack(DATA.technologies),
                projects("Proyectos", DATA.projects),
                info("Experiencia", DATA.experience),
                info("Formación", DATA.training),
                rx.divider(),
                footer(DATA),
                spacing=Size.MEDIUM.value,
                padding_x=EmSize.MEDIUM.value,
                padding_y=EmSize.BIG.value,
                max_width=MAX_WIDTH,
                width="100%"
            )
        ),
        background=PAGE_BACKGROUND,
        min_height="100vh",
        width="100%"
    )


app = rx.App(
    enable_state=False,
    stylesheets=STYLESHEETS,
    style=BASE_STYLE,
    theme=rx.theme(
        appearance="dark",
        accent_color="blue",
        gray_color="slate",
        radius="large"
    )
)

title = DATA.title
description = DATA.description
image = DATA.image

app.add_page(
    index,
    title=title,
    description=description,
    image=image,
    meta=[
        {"name": "og:title", "content": title},
        {"name": "og:description", "content": description},
        {"name": "og:image", "content": image}
    ]
)
