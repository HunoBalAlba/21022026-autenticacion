import reflex as rx
from ..backend.estado_auth import EstadoAutenticacion
from ..backend.estado_usuarios import EstadoGestionUsuarios
from ..backend.recuperar_contrasena import EstadoRecuperacion

from rxconfig import config
GOOGLE_CLIENT_ID=config.GOOGLE_CLIENT_ID

from ..backend.react_oauth_google import (
    GoogleOAuthProvider,
    GoogleLogin,
)



def formulario_login() -> rx.Component:
    return rx.form(
        rx.card(
            rx.vstack(
                rx.flex(
                    rx.hstack(
                        rx.badge(
                            rx.icon(tag="rectangle-ellipsis", size=32),
                            color_scheme="blue",
                            radius="full",
                            padding="0.65rem",
                        ),
                        rx.heading(
                        "Inicia sesión en tu cuenta",
                            size="6",
                            as_="h2",
                            text_align="left",
                            width="100%",
                        ),
                        align="center",
                        justify="center",
                    ),
                    
                    rx.hstack(
                        rx.text(
                            "¿Eres nuevo aquí?",
                            size="3",
                            text_align="left",
                        ),
                        # rx.link(
                        #     "Crear una cuenta",
                        #     href="/login",
                        #     on_click=EstadoRecuperacion.habilitar_form_registrar(),
                        # ),
                        rx.link("Crear una cuenta", href="/login", size="3",on_click=EstadoRecuperacion.habilitar_form_registrar()),
                        spacing="2",
                        opacity="0.8",
                        width="100%",
                    ),
                    direction="column",
                    justify="start",
                    spacing="4",
                    width="100%",
                ),
                rx.vstack(
                    rx.text(
                        "Dirección de correo electrónico",
                        size="3",
                        weight="medium",
                        text_align="left",
                        width="100%",
                    ),
                    rx.input(
                        rx.input.slot(rx.icon("user")),
                        placeholder="user@outlook.es",
                        id="correo",
                        required=True,
                        type="email",
                        size="3",
                        width="100%",
                    ),
                    justify="start",
                    spacing="2",
                    width="100%",
                ),
                rx.vstack(
                    rx.hstack(
                        rx.text(
                            "Contraseña",
                            size="3",
                            weight="medium",
                        ),
                        
                        rx.link(
                            "¿Has olvidado tu contraseña?",
                            href="/login",
                            size="3",
                            on_click=EstadoRecuperacion.habilitar_form_recuperar_contrasena(),
                        ),
                        justify="between",
                        width="100%",
                    ),
                    rx.input(
                        rx.input.slot(rx.icon("lock")),
                        placeholder="Ingrese su contraseña",
                        id="contrasena",
                        type="password",
                        size="3",
                        width="100%",
                        required=True,
                    ),
                    spacing="2",
                    width="100%",
                ),
                # rx.cond(
                #     EstadoAutenticacion.error_login!='',
                #         rx.text(
                #         EstadoAutenticacion.error_login,
                #         color="red"
                #     ),
                # ),

                
                rx.button(
                    "Iniciar Sesión",
                    type_="submit",
                    width="100%"
                ),
                #rx.button("Iniciar sesión", size="3", width="100%",on_click=rx.redirect("/")),
                #rx.button("Iniciar sesión", size="3", width="100%",on_click=EstadoAutenticacion.login),
                rx.hstack(
                    rx.divider(margin="0"),
                    rx.text(
                        "O continuar con",
                        white_space="nowrap",
                        weight="medium",
                    ),
                    rx.divider(margin="0"),
                    align="center",
                    width="100%",
                ),
                rx.hstack(
                    rx.box(
                        GoogleOAuthProvider.create(
                            GoogleLogin.create(
                                on_success=EstadoAutenticacion.login_registrar_google
                            ),
                            client_id=GOOGLE_CLIENT_ID
                        )
                    ),
                    width="100%",
                    align="center",
                    justify="center"
                ),
                
                spacing="6",
                width="100%",
            ),
            size="4",
            max_width="28em",
            width="100%",
        ),
        on_submit=lambda form_data: EstadoAutenticacion.login,
    )
################################################


# def oauth():
#     return rx.vstack(
#         rx.button(
#             "Iniciar sesión con Google",
#             #on_click=rx.redirect("/protected"),
#             variant="outline",
#             size="3",
#             width="100%",  
#         ),
#     ),



def timer_display():
    return rx.cond(
            EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
            rx.fragment(
                rx.text(f"Código válido por: {EstadoRecuperacion.format_time} segundos"),
                rx.progress(
                    value=EstadoRecuperacion.progress_value,
                    color_scheme=EstadoRecuperacion.progress_color,
                    width="100%",
                    height="5px",
                ),
            ),
            # rx.fragment(
            #     rx.cond(
            #         ~EstadoRecuperacion.token_enviado,
            #         rx.fragment(
            #             rx.text("Ingrese su correo y solicite un código"),
            #         ),
            #     ),
                
                
            # ),
            
        ),
    #     spacing="2",
    # )


def formulario_registro_usuario() -> rx.Component:

    return rx.card(
        rx.vstack(
            rx.flex(
                rx.hstack(
                    rx.badge(
                        rx.icon(tag="user-plus", size=32),
                        color_scheme="blue",
                        radius="full",
                        padding="0.65rem",
                    ),
                    rx.heading(
                        "Crear una cuenta",
                        size="6",
                        as_="h2",
                        text_align="left",
                        width="100%",
                    ),
                    align="center",
                    justify="center",
                ),
                
                rx.hstack(
                    rx.text(
                        "¿Ya estás registrado?",
                        size="3",
                        text_align="left",
                    ),
                    
                    rx.link("Iniciar sesión", href="/login", size="3",on_click=EstadoRecuperacion.habilitar_form_login()),
                    spacing="2",
                    opacity="0.8",
                    width="100%",
                ),
                direction="column",
                justify="start",
                spacing="4",
                width="100%",
            ),
            rx.vstack(
                rx.text(
                    "Dirección de correo electrónico",
                    size="3",
                    weight="medium",
                    text_align="left",
                    width="100%",
                ),
                rx.input(
                    rx.input.slot(rx.icon("user")),
                    placeholder="user@outlook.es",
                    on_change=EstadoRecuperacion.set_correo,
                    disabled=EstadoRecuperacion.token_enviado | EstadoRecuperacion.enviando_correo,
                    value=EstadoRecuperacion.correo,
                    type="email",
                    size="3",
                    width="100%",
                    required=True,
                ),
                justify="start",
                spacing="2",
                width="100%",
            ),
                rx.hstack(
                    rx.cond(
                        EstadoRecuperacion.enviando_correo,
                                                   
                            rx.button(
                                rx.spinner(),
                                "Enviando...",
                                disabled=True,
                                variant="outline",size="3",
                                width="100%",
                                justify="center",
                            ),
                       
                        rx.button(
                            "Enviar código de verificación",
                            disabled=EstadoRecuperacion.token_enviado,
                            on_click=EstadoRecuperacion.registrar_enviar_token_verificacion,
                            variant="outline",size="3",
                            width="100%",
                            justify="center",
                        ),
                    ),
                    width="100%",
                ),
                timer_display(),  # Agregamos el temporizador aquí
                rx.cond(
                    EstadoRecuperacion.enviando_correo,
                    rx.text(EstadoRecuperacion.mensaje_proceso),
                ),
                rx.hstack(
                    rx.input(
                        rx.input.slot(rx.icon("hash")),
                        placeholder="Código",
                        on_change=EstadoRecuperacion.set_token,
                        disabled= EstadoRecuperacion.token_verificado |~ EstadoRecuperacion.token_enviado,
                        value=EstadoRecuperacion.token,
                        type="email",
                        size="3",
                        
                        width="100%",
                        required=True,
                    ),
                    rx.button(
                        "Verificar código",
                        on_click=EstadoRecuperacion.verificar_token_registro_cuenta,
                        
                        disabled=EstadoRecuperacion.token_verificado | ~EstadoRecuperacion.token_enviado,
                        variant="outline",size="3"
                        #disabled=EstadoRecuperacion.token_verificado,
                    ),
                    # rx.button(
                    #     "Enviar código (58)",variant="outline",size="3"
                    # ),
                
                ),
                
            # Paso 3: Cambiar contraseña
            rx.cond(
                EstadoRecuperacion.token_verificado,
                rx.vstack(
                    rx.vstack(
                        rx.text(
                            "Contraseña",
                            size="3",
                            weight="medium",
                            text_align="left",
                            width="100%",
                        ),
                        rx.input(
                            rx.input.slot(rx.icon("lock")),
                            placeholder="Ingrese su contraseña",
                            type="password",
                            on_change=EstadoRecuperacion.set_nueva_contrasena,
                            size="3",
                            width="100%",
                            required=True,
                        ),
                        justify="start",
                        spacing="2",
                        width="100%",
                    ),
                    rx.vstack(
                        rx.text(
                            "Confirmar contraseña",
                            size="3",
                            weight="medium",
                            text_align="left",
                            width="100%",
                        ),
                        rx.input(
                            rx.input.slot(rx.icon("lock")),
                            placeholder="Ingrese su contraseña",
                            type="password",
                            on_change=EstadoRecuperacion.set_confirmar_contrasena,
                            size="3",
                            required=True,
                            width="100%",
                        ),
                        justify="start",
                        spacing="2",
                        width="100%",
                    ),
                    rx.box(
                        rx.checkbox(
                            "Acepto los términos y condiciones",
                            default_checked=True,
                            spacing="2",
                        ),
                        width="100%",
                    ),
                    rx.button("Crear cuenta", size="3", width="100%",on_click=EstadoRecuperacion.crear_contrasena),
                    width="100%",
                ),
                
            ),
            rx.hstack(
                rx.divider(margin="0"),
                rx.text(
                    "O continuar con",
                    white_space="nowrap",
                    weight="medium",
                ),
                rx.divider(margin="0"),
                align="center",
                width="100%",
            ),
            ####################################
            # rx.button(
            #     rx.icon(tag="google"),
            #     "Iniciar sesión con Google",
            #     variant="outline",
            #     size="3",
            #     width="100%",
            # ),
            rx.vstack(
                rx.box(
                            GoogleOAuthProvider.create(
                                GoogleLogin.create(
                                    on_success=EstadoAutenticacion.login_registrar_google
                                ),
                                client_id=GOOGLE_CLIENT_ID
                            )
                        ),
                width="100%",
                align="center",
                justify="center"
            ),
            
            #oauth(),

            spacing="6",
            width="100%",
        ),
        size="4",
        max_width="28em",
        width="100%",
    )

###############################################################

def formulario_recuperar_contrasena() -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.flex(

                rx.hstack(
                    rx.badge(
                        rx.icon(tag="file-lock", size=32),
                        color_scheme="blue",
                        radius="full",
                        padding="0.65rem",
                    ),
                    rx.heading(
                        "Restablecer contraseña",
                        size="6",
                        as_="h2",
                        text_align="left",
                        width="100%",
                    ),
                    align="center",
                    justify="center",
                ),
                rx.cond(
                    ~EstadoRecuperacion.token_verificado,
                    rx.text("Ingresa tu dirección de correo electrónico y te enviaremos un código de verificación para restablecer tú contraseña"),
                ),
                
                
                direction="column",
                justify="start",
                spacing="4",
                width="100%",
            ),
                            # Paso 1: Ingresar correo
            rx.cond(
                    #True,
                ~EstadoRecuperacion.token_verificado,
                rx.fragment(
                    rx.vstack(
                        rx.text(
                            "Dirección de correo electrónico",
                            size="3",
                            weight="medium",
                            text_align="left",
                            width="100%",
                        ),
                        rx.input(
                            rx.input.slot(rx.icon("user")),
                            placeholder="user@gmail.com",
                            on_change=EstadoRecuperacion.set_correo,
                            disabled=EstadoRecuperacion.token_enviado | EstadoRecuperacion.enviando_correo,
                            value=EstadoRecuperacion.correo,
                            type="email",
                            required=True,
                            size="3",
                            width="100%",
                        ),
                        justify="start",
                        spacing="2",
                        width="100%",
                    ),
                    rx.hstack(
                        rx.cond(
                            EstadoRecuperacion.enviando_correo,
                                                            
                                rx.button(
                                    rx.spinner(),
                                    "Enviando...",
                                    disabled=True,
                                    variant="outline",size="3",
                                    width="100%",
                                    justify="center",
                                ),
                                
                            rx.button(
                                "Enviar código",
                                disabled=EstadoRecuperacion.token_enviado,
                                on_click=EstadoRecuperacion.enviar_token_recuperacion,
                                variant="outline",size="3",
                                width="100%",
                                justify="center",
                            ),
                        ),
                        width="100%",
                    ),
                    timer_display(),  # Agregamos el temporizador aquí
                    rx.cond(
                        EstadoRecuperacion.enviando_correo,
                        rx.text(EstadoRecuperacion.mensaje_proceso),
                    ),
                ),
            ),
            # Paso 2: Verificar token
            rx.cond(
                #True,
                EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
                
                    rx.hstack(
                        rx.input(
                            rx.input.slot(rx.icon("hash")),
                            placeholder="Código",
                            on_change=EstadoRecuperacion.set_token,
                            disabled= EstadoRecuperacion.token_verificado |~ EstadoRecuperacion.token_enviado,
                            value=EstadoRecuperacion.token,
                            size="3",
                            required=True,
                            width="100%",
                        ),
                        rx.button(
                            "Verificar código",variant="outline",size="3",
                            on_click=EstadoRecuperacion.verificar_token,
                    
                            disabled=EstadoRecuperacion.token_verificado | ~EstadoRecuperacion.token_enviado,
                        ),
                    
                    ),
                
            ),
            # Paso 3: Cambiar contraseña
            
            rx.cond(
                EstadoRecuperacion.token_verificado,
                rx.vstack(
                    #rx.heading("Restablecer contraseña"),
                    rx.vstack(
                        rx.text(
                            "Nueva Contraseña",
                            size="3",
                            weight="medium",
                            text_align="left",
                            width="100%",
                        ),
                        rx.input(
                            rx.input.slot(rx.icon("lock")),
                            placeholder="Nueva contraseña",
                            type="password",
                            on_change=EstadoRecuperacion.set_nueva_contrasena,
                            size="3",
                            required=True,
                            width="100%",
                        ),
                        justify="start",
                        spacing="2",
                        width="100%",
                    ),
                    rx.vstack(
                        rx.text(
                            "Confirmar nueva contraseña",
                            size="3",
                            weight="medium",
                            text_align="left",
                            width="100%",
                        ),
                        rx.input(
                            rx.input.slot(rx.icon("lock")),
                            placeholder="confirmar nueva contraseña",
                            type="password",
                            on_change=EstadoRecuperacion.set_confirmar_contrasena,
                            size="3",
                            required=True,
                            width="100%",
                        ),
                        justify="start",
                        spacing="2",
                        width="100%",
                    ),
                    # rx.box(
                    #     rx.checkbox(
                    #         "Acepto los términos y condiciones",
                    #         default_checked=True,
                    #         spacing="2",
                    #     ),
                    #     width="100%",
                    # ),
                    rx.button("Restablecer contraseña", size="3", width="100%",on_click=EstadoRecuperacion.cambiar_contrasena),
                    width="100%",
                ),
                
            ),
                          
            
            #rx.button("Continuar", size="3", width="100%", on_click= rx.redirect("/restablecer_c")),
            
            rx.vstack(
                rx.link("Iniciar sesión", href="/login", size="3", on_click=EstadoRecuperacion.habilitar_form_login(),),
                justify="end",
                spacing="2",
                width="100%",
            ),

            spacing="6",
            width="100%",
        ),
        size="4",
        max_width="28em",
        width="100%",
    )


######################


# def formulario_restablecer_contrasena_222() -> rx.Component:

#     return rx.cond(
#                 EstadoRecuperacion.token_verificado,
#                 rx.vstack(
#                     #rx.heading("Restablecer contraseña"),
#                     rx.vstack(
#                         rx.text(
#                             "Nueva Contraseña",
#                             size="3",
#                             weight="medium",
#                             text_align="left",
#                             width="100%",
#                         ),
#                         rx.input(
#                             rx.input.slot(rx.icon("lock")),
#                             placeholder="Nueva contraseña",
#                             type="password",
#                             on_change=EstadoRecuperacion.set_nueva_contrasena,
#                             size="3",
#                             width="100%",
#                         ),
#                         justify="start",
#                         spacing="2",
#                         width="100%",
#                     ),
#                     rx.vstack(
#                         rx.text(
#                             "Confirmar nueva contraseña",
#                             size="3",
#                             weight="medium",
#                             text_align="left",
#                             width="100%",
#                         ),
#                         rx.input(
#                             rx.input.slot(rx.icon("lock")),
#                             placeholder="confirmar nueva contraseña",
#                             type="password",
#                             on_change=EstadoRecuperacion.set_confirmar_contrasena,
#                             size="3",
#                             width="100%",
#                         ),
#                         justify="start",
#                         spacing="2",
#                         width="100%",
#                     ),
#                     # rx.box(
#                     #     rx.checkbox(
#                     #         "Acepto los términos y condiciones",
#                     #         default_checked=True,
#                     #         spacing="2",
#                     #     ),
#                     #     width="100%",
#                     # ),
#                     rx.button("Restablecer contraseña", size="3", width="100%",on_click=EstadoRecuperacion.cambiar_contrasena),
#                 ),
                
#             ),
            


#######################################################################


def formulario_editar_perfil():
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Correo Electrónico",
                value=EstadoAutenticacion.usuario_actual.correo_usuario,
                id="email",
                type_="email",
                required=True,
                disabled=True
            ),
            rx.input(
                placeholder="Nueva Contraseña (opcional)",
                id="nueva_contrasena",
                type_="password"
            ),
            rx.button(
                "Actualizar Perfil",
                type_="submit",
                width="100%"
            ),
        ),
        on_submit=EstadoAutenticacion.actualizar_perfil,
    )


def formulario_crear_usuario():
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Nombre de Usuario",
                id="nombre_usuario",
                required=True
            ),
            rx.input(
                placeholder="Correo Electrónico",
                id="email",
                type_="email",
                required=True
            ),
            rx.input(
                placeholder="Contraseña",
                id="contrasena",
                type_="password",
                required=True
            ),
            rx.checkbox(
                "Es Administrador",
                id="es_admin"
            ),
            rx.button(
                "Crear Usuario",
                type_="submit",
                #width="100%"
            ),
        ),
        on_submit=lambda form_data,usario_actual=EstadoAutenticacion.usuario_actual: EstadoGestionUsuarios.crear_usuario(form_data,usario_actual),
        
    )
