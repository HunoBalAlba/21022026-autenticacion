import reflex as rx

from ..backend.estado_auth import EstadoAutenticacion
from ..views.navbar_usuarios import  navbar_para_usuarios

def _tabs_trigger(text: str, icon: str, value: str):
    return rx.tabs.trigger(
        rx.hstack(
            rx.icon(icon, size=24),
            rx.heading(text, size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        value=value,
    )

@rx.page(
    route="/index_a",
    on_load=EstadoAutenticacion.verificar_auth
)
def index_a() -> rx.Component:
    return rx.vstack(
        navbar_para_usuarios(),
        rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger("Inicio", "home", value="inicio"),
                _tabs_trigger("Cursos", "shapes", value="cursos"),

                _tabs_trigger("Usuarios", "users", value="usuarios"),
                _tabs_trigger("Pagos", "circle-dollar-sign", value="pagos"),

                _tabs_trigger("Horario", "calendar-clock", value="horario"),
                _tabs_trigger("Mas", "package-plus", value="mas"),
            ),
            rx.tabs.content(
                rx.heading("Inicio"),
                margin_top="1em",
                value="inicio",
            ),
            rx.tabs.content(
                rx.heading("Cursos"),
                margin_top="1em",
                value="cursos",
            ),


            rx.tabs.content(
                rx.heading("usuarios"),
                margin_top="1em",
                value="usuarios",
            ),
            rx.tabs.content(
                rx.heading("pagos"),
                margin_top="1em",
                value="pagos",
            ),


            rx.tabs.content(
                rx.heading("horario"),
                margin_top="1em",
                value="horario",
            ),
            rx.tabs.content(
                rx.heading("mas"),
                margin_top="1em",
                value="mas",
            ),


            default_value="inicio",
            width="100%",
        ),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em", "5em"],
        padding_y=["1.25em", "1.25em", "2em"],
    )
