
# import reflex as rx

# from ..views.navbar import navbar
# from ..components.mensajes.mensaje_bienvenida import mensaje_bienvinida


# def formulario_olvidado_contraseña() -> rx.Component:
#     return rx.card(
#         rx.vstack(
#             rx.flex(
#                 rx.hstack(
#                     rx.badge(
#                         rx.icon(tag="file-lock", size=32),
#                         color_scheme="blue",
#                         radius="full",
#                         padding="0.65rem",
#                     ),
#                     rx.heading(
#                         "Restablecer contraseña",
#                         size="6",
#                         as_="h2",
#                         text_align="left",
#                         width="100%",
#                     ),
#                     align="center",
#                     justify="center",
#                 ),
                
#                 rx.text("Ingresa tu dirección de correo electrónico y te enviaremos un código de verificación para restablecer tú contraseña"),
                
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

#                 rx.hstack(
#                     rx.input(
#                         rx.input.slot(rx.icon("hash")),
#                         placeholder="Código",
#                         type="email",
#                         size="3",
#                         width="100%",
#                     ),
#                     rx.button(
#                         "Enviar código (58)",variant="outline",size="3"
#                     ),
                
#                 ),
                

            
            
#             rx.button("Continuar", size="3", width="100%", on_click= rx.redirect("/restablecer_c")),
            
#             rx.vstack(
#                 rx.link("Iniciar sesión", href="/login", size="3"),
#                 justify="end",
#                 spacing="2",
#                 width="100%",
#             ),

#             spacing="6",
#             width="100%",
#         ),
#         size="4",
#         max_width="28em",
#         width="100%",
#     )

# def olvidado_c() -> rx.Component:
#     return rx.vstack(
#         navbar(),
#         rx.flex(
#             rx.box(mensaje_bienvinida(), width=["100%", "100%", "100%", "50%"]),
#             formulario_olvidado_contraseña(),(),
            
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
    