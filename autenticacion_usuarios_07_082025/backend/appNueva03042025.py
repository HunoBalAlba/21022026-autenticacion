"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config

#from .pages.login_55555 import login
#from .pages.registrar import registrar
#from .pages.olvidaste_contraseña import olvidado_c
#from .pages.restablecer_contraseña import restablecer_c
from .pages.index_a import index_a

from .pages.login import login
from .pages.panel_admin import panel_admin
from .pages.inicio import inicio
from .pages.perfil import perfil
from .pages.profile import ver_mi_perfil
#from .pages.registro import registro

#from .views.email import email_gen_ui
from .views.navbar import navbar

from .components.mensajes.mensaje_bienvenida import mensaje_bienvinida
from .components.lista_cursos import mostrar_cursos_actuales

class State(rx.State):
    """The app state."""

    ...


def index() -> rx.Component:
    return rx.vstack(
        navbar(),
        rx.flex(
            rx.box(mensaje_bienvinida(), width=["100%", "100%", "100%", "30%"]),
            rx.box(mostrar_cursos_actuales(), width=["100%", "100%", "100%", "70%"]),
                        
            spacing="6",
            width="100%",
            flex_direction=["column", "column", "column", "row"],
        ),
        height="100vh",
        bg=rx.color("accent", 1),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em"],
        padding_y=["1em", "1em", "2em"],
    )



app = rx.App(    

    theme=rx.theme(
        appearance="light", radius="large", accent_color="blue"
    ),
)
# app.add_page(
#     index,
#     #on_load=State.load_entries,
#     title="Lasin App",
#     description="plataforma web de seguimiento academico",
# )
app.add_page(index,route="/")
app.add_page(login,route="/login")
#app.add_page(registrar,route="/registrar")

#app.add_page(olvidado_c,route="/olvidaste_c")
#app.add_page(restablecer_c,route="/restablecer_c")

app.add_page(index_a)

#app = rx.App()
#app.add_page(inicio,route="/")
#app.add_page(login,route="/login")
#app.add_page(registro,route="/registro")
app.add_page(panel_admin,route="/panel_admin")
app.add_page(perfil,route="/perfil")
app.add_page(ver_mi_perfil)
#app.add_page(page_recuperar_contrasena)
#app.add_page(page_registrar_email_token)



