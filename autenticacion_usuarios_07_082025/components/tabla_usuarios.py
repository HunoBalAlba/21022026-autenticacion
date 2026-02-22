import reflex as rx
from ..backend.estado_usuarios import EstadoGestionUsuarios
from ..backend.estado_auth import EstadoAutenticacion
from ..backend.form_edit_user_state import FormEditUserState
from uuid import UUID, uuid4

from .card_edit_user import form_select,editar_tipo_de_usuario_form, field_form_component_general_numeric_celular,field_form_component_general_email,field_form_component_general_numeric_ci,field_form_component_general

def tabla_usuarios():
    return rx.vstack(
        rx.hstack(
            rx.input(
                placeholder="Buscar usuarios...",
                value=EstadoGestionUsuarios.consulta_busqueda,
                on_change=EstadoGestionUsuarios.set_consulta_busqueda,
            ),
            rx.button(
                "Buscar",
                on_click=EstadoGestionUsuarios.cargar_usuarios,
            ),
        ),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    rx.table.column_header_cell("Nombres Apellidos"),
                    rx.table.column_header_cell("correo"),
                    rx.table.column_header_cell("tipo_usuario"),
                    rx.table.column_header_cell("celular"),
                    
                    rx.table.column_header_cell("Esta activo"),
                    rx.table.column_header_cell("Esta Eliminado"),
                    # rx.table.column_header_cell("esta modificado"),
                    
                    rx.table.column_header_cell("Acciones"),
                    
                ),
            ),
            rx.table.body(
                rx.foreach(
                    EstadoGestionUsuarios.usuarios,
                    lambda persona_usuario: rx.table.row(
                        
                        rx.table.cell(f"{persona_usuario.nombres_persona} {persona_usuario.paterno_persona} {persona_usuario.materno_persona}"),
                        rx.table.cell(persona_usuario.correo_usuario),
                        rx.table.cell(persona_usuario.tipo_usuario_rol),
                        rx.table.cell(persona_usuario.celular_persona),
                        rx.table.cell(persona_usuario.esta_activo_usuario),
                        rx.table.cell(persona_usuario.esta_eliminado_usuario),
                        # #rx.table.cell(usuario.fecha_creacion.strftime("%m/%d/%Y, %H:%M:%S")),
                        # #rx.table.cell(usuario.fecha_creacion.strftime("%Y-%m-%d")),
                        # #rx.table.cell(usuario.nom), #now.strftime("%m/%d/%Y, %H:%M:%S")
                        # rx.table.cell(persona_usuario.usuario.contrasena), #now.strftime("%m/%d/%Y, %H:%M:%S")
                        # rx.table.cell(persona_usuario.usuario.fecha_registro), #now.strftime("%m/%d/%Y, %H:%M:%S")
                        # rx.table.cell(persona_usuario.usuario.registrador_id), #now.strftime("%m/%d/%Y, %H:%M:%S")
                        # rx.table.cell(persona_usuario.usuario.esta_modificado), #now.strftime("%m/%d/%Y, %H:%M:%S")
                        
                        rx.table.cell(
                            rx.hstack(
                                rx.cond(
                                    (persona_usuario.esta_eliminado_usuario==False) & (persona_usuario.id_persona!=EstadoAutenticacion.usuario_actual.id_persona ),
                                    rx.fragment(
                                        rx.cond(
                                            EstadoAutenticacion.usuario_actual.tipo_usuario_rol=='administrador',
                                            rx.fragment(
                                                delete_user_dialogo_component(persona_id=persona_usuario.id_persona
                                                            ,nombre= persona_usuario.nombres_persona
                                                            ,paterno=persona_usuario.paterno_persona
                                                            ,materno=persona_usuario.materno_persona
                                                            ,ci=persona_usuario.ci_persona
                                                            ,username=persona_usuario.correo_usuario
                                                            ,email=persona_usuario.correo_usuario
                                                            ,celular=persona_usuario.celular_persona
                                                            ,tipo_u=persona_usuario.tipo_usuario_rol),
                                            ),
                                        ),
                                        
                                    ),
                                ),
                                rx.cond(
                                    persona_usuario.esta_eliminado_usuario==True,
                                    rx.fragment(
                                        rx.cond(
                                            EstadoAutenticacion.usuario_actual.tipo_usuario_rol=='administrador',
                                            rx.fragment(
                                                desbloquear_user_dialogo_component(persona_id=persona_usuario.id_persona
                                                            ,nombre= persona_usuario.nombres_persona
                                                            ,paterno=persona_usuario.paterno_persona
                                                            ,materno=persona_usuario.materno_persona
                                                            ,ci=persona_usuario.ci_persona
                                                            ,username=persona_usuario.correo_usuario
                                                            ,email=persona_usuario.correo_usuario
                                                            ,celular=persona_usuario.celular_persona
                                                            ,tipo_u=persona_usuario.tipo_usuario_rol),
                                            ),
                                        ),
                                        
                                    ),
                                ),
                                rx.cond(
                                    (EstadoAutenticacion.usuario_actual.tipo_usuario_rol=='administrador') |( EstadoAutenticacion.usuario_actual.tipo_usuario_rol=='superadministrador'),
                                    rx.fragment(
                                        rx.cond(
                                            persona_usuario.id_persona!=EstadoAutenticacion.usuario_actual.id_persona,
                                            rx.fragment(
                                                edit_user_dialogo_component_administrador(persona_id=persona_usuario.id_persona
                                                            ,nombre= persona_usuario.nombres_persona
                                                            ,paterno=persona_usuario.paterno_persona
                                                            ,materno=persona_usuario.materno_persona
                                                            ,ci=persona_usuario.ci_persona
                                                            ,username=persona_usuario.correo_usuario
                                                            ,email=persona_usuario.correo_usuario
                                                            ,celular=persona_usuario.celular_persona
                                                            ,tipo_u=persona_usuario.tipo_usuario_rol),
                                            ),
                                        ),
                                        
                                    ),
                                ),
                                rx.cond(
                                    True,
                                    rx.fragment(
                                        rx.cond(
                                            persona_usuario.id_persona==EstadoAutenticacion.usuario_actual.id_persona ,
                                            rx.fragment(
                                                edit_user_dialogo_component(persona_id=persona_usuario.id_persona
                                                            ,nombre= persona_usuario.nombres_persona
                                                            ,paterno=persona_usuario.paterno_persona
                                                            ,materno=persona_usuario.materno_persona
                                                            ,ci=persona_usuario.ci_persona
                                                            ,username=persona_usuario.correo_usuario
                                                            ,email=persona_usuario.correo_usuario
                                                            ,celular=persona_usuario.celular_persona
                                                            ,tipo_u=persona_usuario.tipo_usuario_rol),
                                            ),
                                        ),
                                        
                                    ),
                                ),

                                
                                
                            
                            ),
                            # rx.button(
                            #     f"Eliminar{persona_usuario.correo_usuario}",
                            #     color_scheme="red",
                            #     on_click=lambda: EstadoGestionUsuarios.eliminar_usuario_en_pruebas(
                            #         persona_usuario.correo_usuario
                            #     ),
                            # ),
                        ),#user-pen
                    ),
                )
            ),
        ),
    )


####################################################################   formulario editar


def edit_user_dialogo_component(persona_id:UUID,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.alert_dialog.root(

        rx.alert_dialog.trigger(
                    rx.icon(
                        "user-round-cog",
                        size=28,
                        color='purple',
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        on_click=lambda:FormEditUserState.cargar_usuario_editar(persona_id
                                                                         ,nombre
                                                                         ,paterno
                                                                         ,materno
                                                                         ,ci
                                                                         ,username
                                                                         ,email
                                                                         ,celular
                                                                         ,tipo_u
                                                                         ,EstadoAutenticacion.usuario_actual),
                    ),
                   
        ),
        rx.alert_dialog.content(
            #rx.alert_dialog.title("Editar Usuario"),
            rx.alert_dialog.description(
                rx.card(

                    rx.hstack(
                        rx.badge(
                            rx.icon(tag="pencil", size=32),
                            color_scheme="blue",
                            radius="full",
                            padding="0.65rem",
                        ),
                        rx.vstack(
                            rx.heading(
                                "Editar Usuarios",
                                size="4",
                                weight="bold",
                            ),
                            rx.text(
                                "Modificar datos de usuario",
                                size="2",
                            ),
                            spacing="1",
                            height="100%",
                        ),
                        height="100%",
                        spacing="4",
                        align_items="center",
                        width="100%",
                    ),
                    rx.form.root(
                        rx.flex(
                                                
                            rx.flex(
                                    field_form_component_general_numeric_ci("Cedula de Identidad",
                                    "Ingrese su cedula de identidad","EL CI ya existe","ci",
                                                                FormEditUserState.set_ci,FormEditUserState.ci),

                                    field_form_component_general("* Nombres","Ingrese sus Nombres","Ingrese un nombre válido","nombre",
                                                                FormEditUserState.set_nombre,FormEditUserState.nombre_tienen_numeros,True,FormEditUserState.nombre),

                                spacing="3",
                                flex_direction=[
                                    "column",
                                    "row",
                                    "row",
                                ],
                            ),
                            rx.flex(
                                field_form_component_general("* Primer Apellido","Ingrese su Primer Apellido","Ingrese un Apellido válido","paterno",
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
                                field_form_component_general_numeric_celular("* Numero de celular","Ingrese un número de celular","Ingrese un número de telefono válido","celular",
                                                                FormEditUserState.set_celular,FormEditUserState.invalid_celular,FormEditUserState.celular),

                                spacing="3",
                                flex_direction=[
                                    "column",
                                    "row",
                                    "row",
                                ],
                            ),
                            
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
                            
                            direction="column",
                            spacing="2",
                            width="100%",
                        ),
                     
                        width="100%",
                       
                    ),
                    #width="90%",
                    width="100%",
                    #width="400px",
                    direction="column",
                    spacing="4",
                    ustify='center',
                    align='center',

                    
                ),
            ),
                    

                                                
                                           
                                
            rx.flex(
                rx.alert_dialog.action(
                    rx.button(
                        "Actualizar Usuario",
                        disabled=FormEditUserState.validate_fields,
                        #width="30vw"
                        on_click=FormEditUserState.editar_user(),
                    ),
                ),
                rx.alert_dialog.cancel(
                    rx.button(
                        "Cerrar",
                        color_scheme="gray",
                        variant="soft",
                        on_click=FormEditUserState.reset_de_atributos,
                    ),
                ),
                #rx.dialog.close(
                    #rx.button("Save"),
                #),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
        ),
        width="200px",
        collapsible=True,
    )

################################

def edit_user_dialogo_component_administrador(persona_id:UUID,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.alert_dialog.root(

        rx.alert_dialog.trigger(
                    rx.icon(
                        "user-pen",
                        size=28,
                        color='indigo',
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        on_click=lambda:FormEditUserState.cargar_usuario_editar(persona_id
                                                                         ,nombre
                                                                         ,paterno
                                                                         ,materno
                                                                         ,ci
                                                                         ,username
                                                                         ,email
                                                                         ,celular
                                                                         ,tipo_u
                                                                         ,EstadoAutenticacion.usuario_actual),
                    ),
                   
        ),
        rx.alert_dialog.content(
           #rx.alert_dialog.title("Editar Usuario"),
        rx.alert_dialog.description(
            rx.card(
                rx.hstack(
                    rx.badge(
                        rx.icon(tag="pencil", size=32),
                        color_scheme="blue",
                        radius="full",
                        padding="0.65rem",
                    ),
                    rx.vstack(
                        rx.heading(
                            "Editar Usuarios",
                            size="4",
                            weight="bold",
                        ),
                        rx.text(
                            "Modificar datos de usuario",
                            size="2",
                        ),
                        spacing="1",
                        height="100%",
                    ),
                    height="100%",
                    spacing="4",
                    align_items="center",
                    width="100%",
                ),
                rx.form.root(
                    rx.flex(
                        
                        
                        field_form_component_general_email("Correo Electrónico","lasin_info@mail.com","Ingrese un correo electrónico válido","email",
                                                            FormEditUserState.set_email,FormEditUserState.email_format_invalid,False,FormEditUserState.email,True),
                            
                        form_select(label="Elija el Tipo de Usuario",lista=FormEditUserState.values,name="tipo_u"
                                    ,on_chage_function=FormEditUserState.set_tipo_u,valor_pordefecto=FormEditUserState.tipo_u),
                        
                        rx.cond(
                                #FormEditUserState.error_save_user & FormEditUserState.validate_fields,
                                FormEditUserState.validate_fields_tipo_usuario,
                                rx.callout(
                                    "Credenciales incrrectas",
                                    icon="triangle_alert",
                                    color_scheme="red",
                                    role="alert",
                                    style={"margin_top": "10px"}
                                ),
                            ),
                        
                        direction="column",
                        spacing="2",
                        width="100%",
                    ),
                    
                    width="100%",
                   
                ),
                #width="90%",
                width="100%",
                #width="400px",
                direction="column",
                spacing="4",
                ustify='center',
                align='center',

                
            ),
        ),
              
            rx.flex(
                rx.alert_dialog.action(
                    rx.button(
                        "Actualizar Usuario",
                        disabled=FormEditUserState.validate_fields_tipo_usuario,
                        #width="30vw"
                        on_click=FormEditUserState.editar_usuario_tipo_de_usuatio(),
                    ),
                ),
                
                rx.alert_dialog.cancel(
                    rx.button(
                        "Cerrar",
                        color_scheme="gray",
                        variant="soft",
                        on_click=FormEditUserState.reset_de_atributos,
                    ),
                ),
                #rx.dialog.close(
                    #rx.button("Save"),
                #),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
        ),
        width="200px",
        collapsible=True,
    )

####################################3

def delete_user_dialogo_component(persona_id:UUID,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
    return rx.dialog.root(
        #rx.dialog.trigger(rx.button(rx.icon('trash-2'))),
        rx.dialog.trigger(
            #rx.button("Eliminar")),
            rx.icon(
                        #"arrow-down-a-z",
                        "traffic-cone",
                        size=28,
                        color='tomato',
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        #on_click=TableStateUsers.toggle_sort,
                    ),),
        rx.dialog.content(
            rx.dialog.title('Bloquear Usuario'),
            #rx.text(f"{LoginState.id_login}"),
            rx.dialog.description(f'está seguro de bloquear al usuario  {username}    corrreo {email}'),
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        'Cancelar',
                        color_scheme='gray',
                        variant='soft'
                    ),
                ),
                rx.dialog.close(
                    
                    rx.button('Confirmar',
                        on_click=EstadoGestionUsuarios.eliminar_usuario_en_pruebas(
                                    email, EstadoAutenticacion.usuario_actual),
                        color_scheme="red",
                        variant="soft",
                    ),

                ),
                spacing="3",
                margin_top="16px",
                justify="end",
            )
        )
    )
########## desbloquear

def desbloquear_user_dialogo_component(persona_id:UUID,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
    return rx.dialog.root(
        #rx.dialog.trigger(rx.button(rx.icon('trash-2'))),
        rx.dialog.trigger(
            #rx.button("Eliminar")),
            rx.icon(
                        #"arrow-down-a-z",
                        "shield-check",
                        size=28,
                        color='lime',
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        #on_click=TableStateUsers.toggle_sort,
                    ),),
        rx.dialog.content(
            rx.dialog.title('Desbloquear Usuario'),
            #rx.text(f"{LoginState.id_login}"),
            rx.dialog.description(f'está seguro de desbloquear al usuario  {username}    corrreo {email}'),
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        'Cancelar',
                        color_scheme='gray',
                        variant='soft'
                    ),
                ),
                rx.dialog.close(
                    
                    rx.button('Confirmar',
                        on_click=EstadoGestionUsuarios.desbloquear_usuario_en_pruebas(
                                    email, EstadoAutenticacion.usuario_actual),
                        color_scheme="red",
                        variant="soft",
                    ),

                ),
                spacing="3",
                margin_top="16px",
                justify="end",
            )
        )
    )