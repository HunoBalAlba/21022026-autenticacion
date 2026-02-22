
import reflex as rx
from ..views.navbar import navbar
from ..components.mensajes.mensaje_bienvenida import mensaje_bienvinida

from ..components.login_registro_auth import login_y_registr_auth

# def formulario_login() -> rx.Component:
#     return rx.card(
#         rx.vstack(
#             rx.flex(
#                 rx.hstack(
#                     rx.badge(
#                         rx.icon(tag="rectangle-ellipsis", size=32),
#                         color_scheme="blue",
#                         radius="full",
#                         padding="0.65rem",
#                     ),
#                     rx.heading(
#                        "Inicia sesión en tu cuenta",
#                         size="6",
#                         as_="h2",
#                         text_align="left",
#                         width="100%",
#                     ),
#                     align="center",
#                     justify="center",
#                 ),
                
#                 rx.hstack(
#                     rx.text(
#                         "¿Eres nuevo aquí?",
#                         size="3",
#                         text_align="left",
#                     ),
#                     rx.link("Crear una cuenta", href="/registrar", size="3"),
#                     spacing="2",
#                     opacity="0.8",
#                     width="100%",
#                 ),
#                 direction="column",
#                 justify="start",
#                 spacing="4",
#                 width="100%",
#             ),
#             rx.vstack(
#                 rx.text(
#                     "Dirección de correo electrónico",
#                     size="3",
#                     weight="medium",
#                     text_align="left",
#                     width="100%",
#                 ),
#                 rx.input(
#                     rx.input.slot(rx.icon("user")),
#                     placeholder="user@reflex.dev",
#                     type="email",
#                     size="3",
#                     width="100%",
#                 ),
#                 justify="start",
#                 spacing="2",
#                 width="100%",
#             ),
#             rx.vstack(
#                 rx.hstack(
#                     rx.text(
#                         "Contraseña",
#                         size="3",
#                         weight="medium",
#                     ),
#                     rx.link(
#                         "¿Has olvidado tu contraseña?",
#                         href="/olvidaste_c",
#                         size="3",
#                     ),
#                     justify="between",
#                     width="100%",
#                 ),
#                 rx.input(
#                     rx.input.slot(rx.icon("lock")),
#                     placeholder="Ingrese du contraseña",
#                     type="password",
#                     size="3",
#                     width="100%",
#                 ),
#                 spacing="2",
#                 width="100%",
#             ),
#             rx.button("Iniciar sesión", size="3", width="100%",on_click=rx.redirect("/")),
            
#             spacing="6",
#             width="100%",
#         ),
#         size="4",
#         max_width="28em",
#         width="100%",
#     )



def login() -> rx.Component:
    return rx.vstack(
        navbar(),
        rx.flex(
            rx.box(mensaje_bienvinida(), width=["100%", "100%", "100%", "50%"]),
            rx.box(rx.center(login_y_registr_auth()), width=["100%", "100%", "100%", "50%"]),
            
            spacing="6",
            width="100%",
            flex_direction=["column-reverse", "column-reverse", "column-reverse", "row"],
        ),
        height="100vh",
        bg=rx.color("accent", 1),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em"],
        padding_y=["1em", "1em", "2em"],
    )
    