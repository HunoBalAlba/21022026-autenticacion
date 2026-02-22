import reflex as rx
from ..backend.estado_auth import EstadoAutenticacion
from .formularios import formulario_login,formulario_recuperar_contrasena,formulario_registro_usuario
#from ..config import configuracion

from google.auth.transport import requests
from google.oauth2.id_token import verify_oauth2_token

from ..backend.recuperar_contrasena import EstadoRecuperacion
 
def login_y_registr_auth():
    return rx.center(
        rx.vstack(
            rx.cond(
                EstadoRecuperacion.form_login,
                rx.fragment(
                    #rx.heading("Iniciar Sesión"),
                    formulario_login(),
                    # rx.link(
                    #     "Olvide mi contraseña",
                    #     href="/login",
                    #     on_click=EstadoRecuperacion.habilitar_form_recuperar_contrasena(),
                    # ),
                    # rx.link(
                    #     "Crear Cuenta",
                    #     href="/login",
                    #     on_click=EstadoRecuperacion.habilitar_form_registrar(),
                    # ),
                    # rx.divider(),
                    # rx.text("O continuar con:"),
                    # rx.text(f"{GOOGLE_CLIENT_ID}"),
                    # rx.box(
                    #     GoogleOAuthProvider.create(
                    #         GoogleLogin.create(
                    #             on_success=EstadoAutenticacion.login_google
                    #         ),
                    #         client_id=GOOGLE_CLIENT_ID
                    #     )
                    # ),
                
                ),
            ),

            rx.cond(
                EstadoRecuperacion.form_registrar,
                rx.fragment(
                    rx.vstack(
                        #rx.heading("Registro de Usuario"),
                        #formulario_registro(),
                        formulario_registro_usuario(),
                        # rx.divider(),
                        # rx.text("O registrarse con:"),
                        # rx.text(f"{GOOGLE_CLIENT_ID}"),
                        # rx.box(
                        #     GoogleOAuthProvider.create(
                        #         GoogleLogin.create(
                        #             on_success=EstadoAutenticacion.registro_google
                        #         ),
                        #         client_id=GOOGLE_CLIENT_ID
                        #     )
                        # ),
                        # rx.link(
                        #     "¿Ya tienes cuenta? Inicia sesión",
                        #     href="/login",
                        #     on_click=EstadoRecuperacion.habilitar_form_login(),
                        # ),
                        spacing="4",
                        padding="8",
                        shadow="lg",
                        border_radius="lg",
                    ),
                ),

            ),
            rx.cond(
                EstadoRecuperacion.form_recuperar_contrasena,
                rx.fragment(
                    formulario_recuperar_contrasena(),
                    # rx.link(
                    #     "Iniciar sesion",
                    #     href="/login",
                    #     on_click=EstadoRecuperacion.habilitar_form_login(),
                    # ),
                ),
            ),
            
            spacing="4",
        ),
    )