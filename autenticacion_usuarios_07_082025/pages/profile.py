"""The profile page."""

import reflex as rx

from ..backend.estado_auth import EstadoAutenticacion
from ..backend.estado_usuarios import EstadoGestionUsuarios
from ..backend.form_edit_user_state import  FormEditUserState
from ..components.profile_input import profile_input
#from ..templates import template

from ..views.navbar_usuarios import  navbar_para_usuarios


from ..components.card_edit_user import form_select,editar_tipo_de_usuario_form, field_form_component_general_numeric_celular,field_form_component_general_email,field_form_component_general_numeric_ci,field_form_component_general

class Profile(rx.Base):
    name: str = ""
    email: str = ""
    notifications: bool = True


class ProfileState(rx.State):
    profile: Profile = Profile(name="Admin", email="", notifications=True)

    def handle_submit(self, form_data: dict):
        self.profile = Profile(**form_data)
        return rx.toast.success("Profile updated successfully", position="top-center")

    def toggle_notifications(self):
        self.profile.notifications = not self.profile.notifications

#@template(route="/profile", title="Profile")
#@rx.page(route="/perfil", on_load=EstadoAutenticacion.verificar_auth)

def perfil_de_usuario() -> rx.Component:
    """The profile page.

    Returns:
        The UI for the profile page.

    """
    return rx.vstack(
        #navbar_para_usuarios(),
        rx.flex(
            rx.vstack(
                rx.hstack(
                    rx.icon("square-user-round"),
                    rx.heading("Informacion Personal", size="5"),
                    align="center",
                ),
                rx.text("Actualice su información personal.", size="3"),
                width="100%",
            ),
            
            editar_perfil_de_usuario_form(),
            # rx.form.root(
            #     rx.vstack(
            #         profile_input(
            #             "Name",
            #             "name",
            #             "Admin",
            #             "text",
            #             "user",
            #             ProfileState.profile.name,
            #         ),
            #         profile_input(
            #             "Email",
            #             "email",
            #             "user@reflex.dev",
            #             "email",
            #             "mail",
            #             ProfileState.profile.email,
            #         ),
            #         rx.button("Update", type="submit", width="100%"),
            #         width="100%",
            #         spacing="5",
            #     ),
            #     on_submit=ProfileState.handle_submit,
            #     reset_on_submit=True,
            #     width="100%",
            #     max_width="325px",
            # ),
            width="100%",
            spacing="4",
            flex_direction=["column", "column", "row"],
        ),
        rx.divider(),
        rx.flex(
            rx.vstack(
                rx.hstack(
                    rx.icon("bell"),
                    rx.heading("Notificaciones", size="5"),
                    align="center",
                ),
                rx.text("Administra tu configuración de notificaciones.", size="3"),
            ),
            rx.checkbox(
                "Recibir nuevas publicaciones de cursos",
                size="3",
                checked=ProfileState.profile.notifications,
                on_change=ProfileState.toggle_notifications(),
            ),
            width="100%",
            spacing="4",
            justify="between",
            flex_direction=["column", "column", "row"],
        ),
        spacing="6",
        width="100%",
        max_width="1000px",
    )

########################## card editar usuario

def editar_perfil_de_usuario_form() -> rx.Component:
    return rx.card(
    #return rx.flex(
            # rx.hstack(
            #     rx.badge(
            #         rx.icon(tag="pencil", size=32),
            #         color_scheme="blue",
            #         radius="full",
            #         padding="0.65rem",
            #     ),
            #     rx.vstack(
            #         rx.heading(
            #             "Editar Usuarios",
            #             size="4",
            #             weight="bold",
            #         ),
            #         rx.text(
            #             "Modificar datos de usuario",
            #             size="2",
            #         ),
            #         spacing="1",
            #         height="100%",
            #     ),
            #     height="100%",
            #     spacing="4",
            #     align_items="center",
            #     width="100%",
            # ),
            rx.form.root(
                rx.flex(
                                        
                    rx.flex(
                            field_form_component_general_numeric_ci("Cedula de Identidad",
                            "Ingrese su cedula de identidad","EL CI ya existe","ci",
                                                        FormEditUserState.set_ci,FormEditUserState.ci),

                            field_form_component_general("Nombres","Ingrese sus Nombres","Ingrese un nombre válido","nombre",
                                                        FormEditUserState.set_nombre,FormEditUserState.nombre_tienen_numeros,True,FormEditUserState.nombre),

                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    rx.flex(
                        field_form_component_general("Primer Apellido","Ingrese su Primer Apellido","Ingrese un Apellido válido","paterno",
                                                        FormEditUserState.set_paterno,FormEditUserState.paterno_tienen_numeros,True,FormEditUserState.paterno),
                        field_form_component_general("Segundo Apellido","Ingrese su segundo Apellido","Ingrese un Apellido válido","materno",
                                                        FormEditUserState.set_materno,FormEditUserState.materno_tienen_numeros,False,FormEditUserState.materno),

                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),

                    rx.flex(
                        field_form_component_general_email("Correo Electrónico","lasin_info@mail.com","Ingrese un correo electrónico válido","email",
                                                        FormEditUserState.set_email,FormEditUserState.email_format_invalid,False,FormEditUserState.email,True),
                        field_form_component_general_numeric_celular("Numero de celular","Ingrese un número de celular","Ingrese un número de telefono válido","celular",
                                                        FormEditUserState.set_celular,FormEditUserState.invalid_celular,FormEditUserState.celular),

                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    #rx.flex(
                       
      
                    #),
                    rx.cond(
                            #FormEditUserState.error_save_user & FormEditUserState.validate_fields,
                            FormEditUserState.validate_fields,
                            rx.callout(
                                "Credenciales incrrectas",
                                icon="triangle_alert",
                                color_scheme="red",
                                role="alert",
                                style={"margin_top": "10px"}
                            ),
                        ),
                    # rx.cond(
                    #         #FormEditUserState.error_save_user & FormEditUserState.validate_fields,
                    #         ~FormEditUserState.validate_fields_editar_mi_perfil,
                    #         rx.fragment(
                    #             rx.flex(
                    #                 rx.vstack(
                    #                     rx.hstack(
                    #                         rx.icon("key-square", size=16, stroke_width=1.5),
                    #                         rx.text("Ingrese su Contraseña para guardar cambios"),
                    #                         width="100%",
                    #                         align="center",
                    #                         spacing="2",
                    #                     ),
                    #                     rx.input(
                    #                         placeholder="Contraseña",
                    #                         type="text",
                    #                         default_value="",
                    #                         width="100%",
                    #                         name="contrasena",
                    #                         on_change=FormEditUserState.set_confirmacion_contrasena
                    #                     ),
                    #                     direction="column",
                    #                     spacing="1",
                    #                     width="100%",
                    #                 )
                    #             ),
                    #         )
                    #     ),

                    rx.form.submit(
                        rx.cond(
                                    True,
                                    #rx.chakra.spinner(color="red",size="xs"),
                                    rx.button(
                                        f"Actualizar Datos {FormEditUserState.validate_fields_editar_mi_perfil}  {FormEditUserState.validate_fields}",
                                        disabled=FormEditUserState.validate_fields_editar_mi_perfil,
                                        #width="30vw"
                                    ),
                                ),
                        as_child=True, 
                    ),

                    ############################


                    ##############################3
                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                
                #on_submit=lambda form_data: rx.window_alert(
                #    form_data.to_string()
                #),
                on_submit=FormEditUserState.editar_user_profile(),
                #reset_on_submit=True,
                width="100%",
                #reset_on_submit=False,
                
            ),
            #width="90%",
            width="100%",
            #width="400px",
            direction="column",
            spacing="4",
            ustify='center',
            align='center',

            #####
            #width="100%",
            #width="400px",
            #collapsible=True,

            ####################
            
        ),
        #size="3",
    #)
###########################################################
@rx.page(
    route="/profile",
    #on_load=[EstadoAutenticacion.verificar_auth,EstadoAutenticacion.verificar_token_autenticacion()]
    on_load=EstadoAutenticacion.verificar_auth
    #on_load=[EstadoAutenticacion.verificar_auth,(None if EstadoAutenticacion.usuario_actual is None else FormEditUserState.cargar_usuario_actual_editar(EstadoAutenticacion.usuario_actual))]
)
def ver_mi_perfil():
    return rx.vstack(
        navbar_para_usuarios(),
        perfil_de_usuario(),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em", "5em"],
        padding_y=["1.25em", "1.25em", "2em"],
    )

