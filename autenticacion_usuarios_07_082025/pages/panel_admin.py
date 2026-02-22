import reflex as rx
from ..backend.estado_auth import EstadoAutenticacion
from ..backend.estado_usuarios import EstadoGestionUsuarios
from ..components.tabla_usuarios import tabla_usuarios
from ..components.formularios import formulario_crear_usuario


from ..backend.form_edit_user_state import  FormEditUserState
@rx.page(
    route="/panel",
    on_load=[EstadoAutenticacion.verificar_auth, EstadoGestionUsuarios.cargar_usuarios]
)
def panel_admin():
    return rx.vstack(
        rx.hstack(
            rx.heading(f"Usuario: {EstadoAutenticacion.usuario_actual.tipo_usuario_rol} "),
            rx.heading(f"Bienvenido : {EstadoAutenticacion.usuario_actual.nombres_persona}"),
            
            rx.spacer(),
            rx.button(
                "Editar Perfil",
                #on_click=rx.redirect("/profile"),
                on_click=FormEditUserState.cargar_usuario_actual_editar(EstadoAutenticacion.usuario_actual),
            ),
            rx.button(
                "Cerrar Sesión",
                on_click=EstadoAutenticacion.cerrar_sesion,
            ),
            width="100%",
            padding="4",
        ),
        rx.cond(
            True,
            #EstadoAutenticacion.usuario_actual.es_admin,
            rx.vstack(
                rx.heading("Crear Nuevo Usuario", size="3"),
                formulario_crear_usuario(),
                #rx.text("formulario_crear_usuario()"),
                rx.divider(),
                rx.heading("Gestión de Usuarios", size="3"),
                tabla_usuarios(),
            ),
            rx.text("No tienes permisos de administrador"),
        ),
        padding="4",
    )