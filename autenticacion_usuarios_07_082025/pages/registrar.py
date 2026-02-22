# """The overview page of the app."""

# import reflex as rx

# from ..views.navbar import navbar
# from ..components.mensajes.mensaje_bienvenida import mensaje_bienvinida


# from .google_auth import oauth




# def formulario_registro_usuario() -> rx.Component:

#     return rx.card(
#         rx.vstack(
#             rx.flex(
#                 rx.hstack(
#                     rx.badge(
#                         rx.icon(tag="user-plus", size=32),
#                         color_scheme="blue",
#                         radius="full",
#                         padding="0.65rem",
#                     ),
#                     rx.heading(
#                         "Crear una cuenta",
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
#                         "¿Ya estás registrado?",
#                         size="3",
#                         text_align="left",
#                     ),
#                     rx.link("Iniciar sesión", href="/login", size="3"),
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
#                     placeholder="user@gmail.com",
#                     type="email",
#                     size="3",
#                     width="100%",
#                 ),
#                 justify="start",
#                 spacing="2",
#                 width="100%",
#             ),
#             rx.vstack(
#                 rx.text(
#                     "Contraseña",
#                     size="3",
#                     weight="medium",
#                     text_align="left",
#                     width="100%",
#                 ),
#                 rx.input(
#                     rx.input.slot(rx.icon("lock")),
#                     placeholder="Ingrese su contraseña",
#                     type="password",
#                     size="3",
#                     width="100%",
#                 ),
#                 justify="start",
#                 spacing="2",
#                 width="100%",
#             ),
#             rx.vstack(
#                 rx.text(
#                     "Confirmar contraseña",
#                     size="3",
#                     weight="medium",
#                     text_align="left",
#                     width="100%",
#                 ),
#                 rx.input(
#                     rx.input.slot(rx.icon("lock")),
#                     placeholder="Ingrese su contraseña",
#                     type="password",
#                     size="3",
#                     width="100%",
#                 ),
#                 justify="start",
#                 spacing="2",
#                 width="100%",
#             ),
#             rx.box(
#                 rx.checkbox(
#                     "Acepto los términos y condiciones",
#                     default_checked=True,
#                     spacing="2",
#                 ),
#                 width="100%",
#             ),
#             rx.button("Registrar", size="3", width="100%",on_click=rx.redirect("/")),
#             rx.hstack(
#                 rx.divider(margin="0"),
#                 rx.text(
#                     "O continuar con",
#                     white_space="nowrap",
#                     weight="medium",
#                 ),
#                 rx.divider(margin="0"),
#                 align="center",
#                 width="100%",
#             ),
#             ####################################
#             # rx.button(
#             #     rx.icon(tag="google"),
#             #     "Iniciar sesión con Google",
#             #     variant="outline",
#             #     size="3",
#             #     width="100%",
#             # ),
#             oauth(),

#             spacing="6",
#             width="100%",
#         ),
#         size="4",
#         max_width="28em",
#         width="100%",
#     )

# def registrar() -> rx.Component:
#     return rx.vstack(
#         navbar(),
#         rx.flex(
#             rx.box(mensaje_bienvinida(), width=["100%", "100%", "100%", "50%"]),
#             formulario_registro_usuario(),(),
            
#             spacing="6",
#             width="100%",
#             flex_direction=["column-reverse", "column-reverse", "column-reverse", "row"],
#         ),
#         height="100vh",
#         bg=rx.color("accent", 1),
#         width="100%",
#         spacing="6",
#         padding_x=["1.5em", "1.5em", "3em"],
#         padding_y=["1em", "1em", "2em"],
#     )
    