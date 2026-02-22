import reflex as rx

#from ..backend.table_state_users import TableStateUsers

from typing import Union, List
#from ..backend.user_state import UserState
from ..backend.form_edit_user_state import FormEditUserState
from ..backend.estado_auth import EstadoAutenticacion
#from ..views.card_inscribir_a_cursos import event_form

#crear_usuario_form

# def editar_perfil_de_usuario_form() -> rx.Component:
#     return rx.card(
#     #return rx.flex(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="pencil", size=32),
#                     color_scheme="blue",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.heading(
#                         "Editar Usuarios",
#                         size="4",
#                         weight="bold",
#                     ),
#                     rx.text(
#                         "Modificar datos de usuario",
#                         size="2",
#                     ),
#                     spacing="1",
#                     height="100%",
#                 ),
#                 height="100%",
#                 spacing="4",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.form.root(
#                 rx.flex(
                                        
#                     rx.flex(
#                             field_form_component_general_numeric_ci("* Cedula de Identidad",
#                             "Ingrese su cedula de identidad","EL CI ya existe","ci",
#                                                         FormEditUserState.set_ci,FormEditUserState.ci),

#                             field_form_component_general("* Nombres","Ingrese sus Nombres","Ingrese un nombre válido","nombre",
#                                                         FormEditUserState.set_nombre,FormEditUserState.nombre_tienen_numeros,True,FormEditUserState.nombre),

#                         spacing="3",
#                         flex_direction=[
#                             "column",
#                             "row",
#                             "row",
#                         ],
#                     ),
#                     rx.flex(
#                         field_form_component_general("* Primer Apellido","Ingrese su Primer Apellido","Ingrese un Apellido válido","paterno",
#                                                         FormEditUserState.set_paterno,FormEditUserState.paterno_tienen_numeros,True,FormEditUserState.paterno),
#                         field_form_component_general("Segundo Apellido","Ingrese su segundo Apellido","Ingrese un Apellido válido","materno",
#                                                         FormEditUserState.set_materno,FormEditUserState.materno_tienen_numeros,False,FormEditUserState.materno),

#                         spacing="3",
#                         flex_direction=[
#                             "column",
#                             "row",
#                             "row",
#                         ],
#                     ),

#                     rx.flex(
#                         field_form_component_general_email("Correo Electrónico","lasin_info@mail.com","Ingrese un correo electrónico válido","email",
#                                                         FormEditUserState.set_email,FormEditUserState.email_format_invalid,False,FormEditUserState.email,True),
#                         field_form_component_general_numeric_celular("* Numero de celular","Ingrese un número de celular","Ingrese un número de telefono válido","celular",
#                                                         FormEditUserState.set_celular,FormEditUserState.invalid_celular,FormEditUserState.celular),

#                         spacing="3",
#                         flex_direction=[
#                             "column",
#                             "row",
#                             "row",
#                         ],
#                     ),
#                     #rx.flex(
                       
      
#                     #),
#                     rx.cond(
#                             #FormEditUserState.error_save_user & FormEditUserState.validate_fields,
#                             FormEditUserState.validate_fields,
#                             rx.callout(
#                                 "Credenciales incrrectas",
#                                 icon="triangle_alert",
#                                 color_scheme="red",
#                                 role="alert",
#                                 style={"margin_top": "10px"}
#                             ),
#                         ),
#                     rx.alert_dialog.action(
#                     rx.form.submit(
#                         rx.cond(
#                                     True,
#                                     #rx.chakra.spinner(color="red",size="xs"),
#                                     rx.button(
#                                         "Actualizar Usuario",
#                                         disabled=FormEditUserState.validate_fields,
#                                         #width="30vw"
#                                     ),
#                                 ),
#                         as_child=True, 
#                     ),
#                     ),
#                     ############################


#                     ##############################3
#                     direction="column",
#                     spacing="2",
#                     width="100%",
#                 ),
                
#                 #on_submit=lambda form_data: rx.window_alert(
#                 #    form_data.to_string()
#                 #),
#                 on_submit=FormEditUserState.editar_user(),
#                 #reset_on_submit=True,
#                 width="100%",
#                 #reset_on_submit=False,
                
#             ),
#             #width="90%",
#             width="100%",
#             #width="400px",
#             direction="column",
#             spacing="4",
#             ustify='center',
#             align='center',

#             #####
#             #width="100%",
#             #width="400px",
#             #collapsible=True,

#             ####################
            
#         ),
#         #size="3",
#     #)
# ###########################################################

def editar_tipo_de_usuario_form() -> rx.Component:
    return rx.card(
    #return rx.flex(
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
                    
                    rx.form.submit(
                        rx.cond(
                                    True,
                                    #rx.chakra.spinner(color="red",size="xs"),
                                    rx.button(
                                        "Actualizar Usuario",
                                        disabled=FormEditUserState.validate_fields_tipo_usuario,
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
                on_submit=FormEditUserState.editar_usuario_tipo_de_usuatio(),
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

def boton_inscribir_a_cursos()->rx.Component:
    #rx.redirect("/g_usuarios")
    return rx.button("Inscrir a cursos",on_click=rx.redirect(
            "/g_cursos"
        ),)
def boton_agregar_otro_usuario()->rx.Component:
    #rx.redirect("/g_usuarios")
    return rx.button("Agregar nuevo usuario",on_click=FormEditUserState.reset_de_atributos)

def boton_editar_ultimo_usuario_adicionado()->rx.Component:
    #rx.redirect("/g_usuarios")
    return rx.button("Editar",on_click=FormEditUserState.reset_de_atributos)

def create_user_dialogo_component()->rx.Component:
    #print(" +++++++*********************************************************")
    #obtener_lista_años()
    #print(" +++++++++++++++++++++++++++++++++++++               *************")
    FormEditUserState.reset_de_atributos
    #FormEditUserState.reset_de_ci_save
        
    return rx.dialog.root(
        rx.dialog.trigger(rx.button('Crear Usuario',size='2')),
        rx.dialog.content(
            rx.flex(
                #rx.dialog.title('Crear usuarioooo'),
                #https://reflex.dev/docs/recipes/content/forms/
                #https://reflex.dev/docs/recipes/auth/signup-form/
                #https://reflex.dev/docs/recipes/others/chips/
                #create_user_form(),
                
                #contact_form(),
                #crear_usuario_form(),
                justify='center',
                align='center',
                direction='column',
            ),
            rx.flex(
                rx.dialog.close(
                    rx.button('cancelar',color_scheme='gray',variant='soft'),
                ),
                spacing="3",
                margin_top="16px",
                justify="end",
                
            ),
            style={'width':'400px'}
            #style={'width':'300px'}
        ),
       
    )


#############################################################################3 
######################################################### state para el manejo de ci u validadcion si exixte o no

class TextfieldControlled(rx.State):
    text: str = "Hello World!"


def controlled_example():
    return rx.vstack(
        rx.heading(TextfieldControlled.text),
        rx.input(
            placeholder="Search here...",
            value=TextfieldControlled.text,
            on_change=TextfieldControlled.set_text,
        ),
    )

################################################3333   crear etiquetas para el formulario
"""
def login()->rx.Component:
    return rx.vstack(
        rx.cond( ~LoginState.estado,         

            #return rx.section(
            rx.section(
                #menu_opciones_de_usuario("gato",25),
                #rx.section(
                rx.flex(
                    #
                    rx.image(src='/logo_i.png',width="300px",border_radius="15px,50px"),
                    rx.heading('Inicio de Sesión'),
                    rx.form.root(
                        rx.flex(
                            field_form_component_general("Usuario","Ingrese su cedula de identidad","Ingrese un nombre de usuario válido","username",
                                                        LoginState.set_username,LoginState.user_invalid_cedula_identidad),

                            #field_form_component_general("Usuario","Ingrese su correo","Ingrese un correo válido","username",
                            #                            LoginState.set_username,LoginState.user_invalid),

                            field_form_component("Contraseña","Ingrese su contraseña","password",
                                                LoginState.set_password,"password"),

                            rx.form.submit(
                                rx.cond(
                                    LoginState.loader,
                                    rx.chakra.spinner(color="red",size="xs"),
                                    rx.button(
                                        "Iniciar sesión",
                                        disabled=LoginState.validate_fields,
                                        width="30vw"
                                    ),
                                ),
                                as_child=True,
                            ),
                            direction="column",
                            justify="center",
                            align="center",
                            spacing="2",
                        ),
                        rx.cond(
                            LoginState.error,
                            rx.callout(
                                "Credenciales incrrectas",
                                icon="triangle_alert",
                                color_scheme="red",
                                role="alert",
                                style={"margin_top": "10px"}
                            ),
                        ),
                        on_submit=LoginState.loginService,
                        reset_on_submit=True,
                        width="90%",
                    ),
                    width="100%",
                    direction="column",
                    align="center",
                    justify="center",
                ),
                #style=style_section,
                justify="center",
                width="100%",

            ),
        rx.cond(
            LoginState.estado,
            rx.text("para iniciar de nuevo, debe cerrar esta sesion."),

        ),
        ),
        justify="center",
        width="100%",
    )
"""

def field_form_component(label:str,placeholder:str,name_var:str,
                         on_change_function,type_field:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(  #rx.input.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name_var,
                    type=type_field,
                    required=True,

                ),
                as_child=True,
            ),
            rx.form.message(
                "El Campo no puede ser nulo",
                match="valueMissing",
                color="red",
            ),
            direction="column",
            spacing="2",
            align="stretch",
        ),
        name=name_var,
        #width="30vw"
        width="100%",

    )
def field_form_component_ci(label:str,placeholder:str,name_var:str,
                         on_change_function,type_field:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    #rx.input.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name_var,
                    type=type_field,
                    required=True,

                ),
                as_child=True,
            ),
            rx.form.message(
                "El Campo no puede ser nulo",
                match="valueMissing",
                color="red",
            ),
            direction="column",
            spacing="2",
            align="stretch",
        ),
        name=name_var,
        #width="30vw"
        width="100%",
    )

#field_form_component_general_id_persona
def field_form_component_general_id_persona(label:str,placeholder:str,message_validate:str,name:str,
                                 cad:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder="",
                    #on_change=on_change_function,
                    name=name,
                          #required=requerido,
                    hidden=True,
                    max_length=1,
                    size='1',
                    #content_editable=False,
                    #disabled=True,
                    default_value=cad
                ),
                as_child=True
            ),
            
        ),
        name=name,
        ##width="30vw", ########
        width="100%",
    )


def field_form_component_general(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show,requerido:bool,cad:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.hstack(
                rx.icon('user', size=16, stroke_width=1.5),
                rx.form.label(label),
                rx.text.span("*", color="red"),
                width="100%",
                align="center",
                spacing="2",
            ),
            #rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    
                    default_value="" if cad is None else cad.strip(),
                    required=requerido,
                ),
                as_child=True
            ),
            rx.form.message(
                message_validate,
                name=name,
                match="valueMissing",
                force_match=show,
                color="red"
            ),
            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        ##width="30vw", ########
        width="100%",
    )

def field_form_component_general_email(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show,requerido:bool,cad:str,editable:bool)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.hstack(
                rx.icon('mail', size=16, stroke_width=1.5),
                rx.form.label(label),
                rx.text.span("*", color="red"),
                width="100%",
                align="center",
                spacing="2",
            ),
            #rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    required=requerido,
                    default_value="" if cad is None else cad.strip(),
                    disabled=editable
                ),
                as_child=True
            ),
            rx.form.message(
                message_validate,
                name=name,
                match="valueMissing",
                force_match=show,
                color="red"
            ),
            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        ##width="30vw", ########
        width="100%",
    )

def field_form_component_general_numeric_ci(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,ci)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.hstack(
                rx.icon('hash', size=16, stroke_width=1.5),
                rx.form.label(label),
                rx.text.span("*", color="red"),
                width="100%",
                align="center",
                spacing="2",
            ),
            #rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    type="tel",
                    required=True,
                    default_value=ci.strip()
                ),
                as_child=True
            ),
            rx.cond(
                ~FormEditUserState.ci_es_numero_,
                rx.form.message(
                    "Ingrese solo números",
                    name=name,
                    match="valueMissing",
                    force_match=True,
                    color="red"
                ),
            ),
            # rx.cond(
            #     show,
            #     #show,
            #     rx.form.message(
            #         f"Ya existe el usuario con el CI: {FormEditUserState.ci}",
            #         name=name,
            #         match="valueMissing",
            #         force_match=True,
            #         color="red"
            #     ),
            # ),
            

            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        #width="30vw",   #############
        width="100%",
    )

def field_form_component_general_numeric_celular(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show,cad:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.hstack(
                rx.icon('hash', size=16, stroke_width=1.5),
                rx.form.label(label),
                rx.text.span("*", color="red"),
                width="100%",
                align="center",
                spacing="2",
            ),
            #rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    type="tel",
                    required=True,
                    default_value=cad.strip()
                ),
                as_child=True
            ),
            rx.cond(
                FormEditUserState.invalid_celular,
                rx.form.message(
                    "Ingrese solo números",
                    name=name,
                    match="valueMissing",
                    force_match=show,
                    color="red"
                ),
            ),
                        

            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        #width="30vw", #########3
        width="100%",
    )
##################################################### con otro ejemplo de dialog..
def create_user_dialogo_component_222()->rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.trigger(
            rx.button("Delete Users", color_scheme="red"),
        ),
        rx.alert_dialog.content(
            
            rx.inset(
                #contact_form(),
                side="x",
                margin_top="24px",
                margin_bottom="24px",
            ),
            rx.flex(
                rx.alert_dialog.cancel(
                    rx.button(
                        "Cancel",
                        variant="soft",
                        color_scheme="gray",
                    ),
                ),
                
                spacing="3",
                justify="end",
            ),
            style={"max_width": 500},
        ),
    )


###############
def form_select(    label:  str, lista: List, name: str,on_chage_function,valor_pordefecto) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            
                rx.select(
                    lista,
                    #SelectState3.values,
                    value=valor_pordefecto,
                    on_change=on_chage_function,
                    name=name,
                ),
               
            #direction="column",
            #spacing="1",

            direction="column",
            spacing="1",
            align="stretch"
        ),
        #name=name,
        #width="100%",
        #name=name,
        #width="30vw",   #############
        width="100%",
    )
