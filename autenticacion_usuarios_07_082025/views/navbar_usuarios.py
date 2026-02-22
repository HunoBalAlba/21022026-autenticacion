import reflex as rx

from ..components.notificacion import notification
from ..backend.estado_auth import EstadoAutenticacion
from ..backend.form_edit_user_state import FormEditUserState

def avatar_usuario():
    return rx.flex(
    rx.avatar(src="/logo.jpg", fallback="RU", size="9"),
    rx.text("Reflex User", weight="bold", size="4"),
    rx.text("@reflexuser", color_scheme="gray"),
    rx.button(
        "Edit Profile",
        color_scheme="indigo",
        variant="solid",
    ),
    direction="column",
    spacing="1",
)
def herramientas_user_popover():
    return rx.popover.root(
        rx.popover.trigger(
            rx.button( rx.icon(tag="grip"),variant="ghost")
        ),
        rx.popover.content(
            rx.flex(
                rx.text("Herramientas de acceso directo"),
                rx.popover.close(
                    rx.button(
                        rx.vstack(
                            rx.icon(tag="house-plug", size=28),
                            rx.text("Panel de Usuario"),
                            align="center",
                            justify="center"
                        ),
                        
                        variant="ghost",
                        on_click=rx.redirect("/index_a")),
                ),
                # rx.popover.close(
                #     rx.button(rx.icon(tag="home", size=28),variant="ghost",on_click=rx.redirect("/index_a")),
                # ),
                direction="column",
                spacing="3",
            ),
        ),
    )




def opciones_usuario_popover():
    return rx.popover.root(
    rx.popover.trigger(
        rx.button(
            rx.avatar(src="/avatar_b.png", fallback="RU", size="3"),
            #rx.avatar(src="/logo_i.png", fallback="RU", size="5"),
            variant="ghost",
            
            ),
    ),
    rx.popover.content(
        rx.flex(
            rx.button(rx.icon(tag="log-in", size=28),rx.text("Cerrar Sesión"),variant="outline",
                      on_click=EstadoAutenticacion.cerrar_sesion,
                      #on_click=rx.redirect("/login")
                      ),
            rx.popover.close(
                rx.button(
                    rx.icon(tag="file-cog", size=28),
                    rx.text("Configuracion"),
                    variant="outline",
                    #on_click=rx.redirect("/profile"),
                    on_click=FormEditUserState.cargar_usuario_actual_editar(EstadoAutenticacion.usuario_actual),
                ),
            ),
            rx.color_mode.button(),
            
            rx.text("Simple Example"),

            # rx.popover.close(
            #     rx.button("Close"),
            # ),
            direction="column",
            spacing="3",
        ),
    ),
)


######################### lista de notificaciones
def song(title, initials: str, genre: str):
    return rx.card(
        rx.flex(
            rx.flex(
                rx.avatar(fallback=initials),
                rx.flex(
                    rx.text(title, size="2", weight="bold"),
                    rx.text(
                        genre, size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                rx.icon(tag="ellipsis-vertical"),
                align_items="center",
            ),
            justify="between",
        )
    )


def lisata_song():
    return rx.card(
        rx.flex(
            # rx.input(
            #     rx.input.slot(
            #         rx.icon(tag="search"),
            #     ),
            #     placeholder="Search songs...",
            # ),
            rx.flex(
                song("The Less I Know", "T", "Rock"),
                song("Breathe Deeper", "ZB", "Rock"),
                song("Let It Happen", "TF", "Rock"),
                song("Borderline", "ZB", "Pop"),
                song("Lost In Yesterday", "TO", "Rock"),
                song("Is It True", "TO", "Rock"),
                direction="column",
                spacing="1",
            ),
            direction="column",
            spacing="3",
        ),
        style={"maxWidth": 500},
    )
def lista_notificacion_gral():
    return lisata_song()

def lista_notificacion_mensages():
    return lisata_song()

###################################################################33333 notificaciones

def notificacion_user_popover():
    return rx.popover.root(
        rx.popover.trigger(
            notification("bell", "cyan", 12)
        ),
        rx.popover.content(
            rx.flex(
                rx.text("Recientes"),
                lista_notificacion_gral(),
                rx.popover.close(
                    rx.button("Close"),
                ),
                direction="column",
                spacing="3",
            ),
        ),
    )

def notificacion_mensajes_user_popover():
    return rx.popover.root(
        rx.popover.trigger(
            notification("message-square-text", "plum", 6),
        ),
        rx.popover.content(
            rx.flex(
                rx.text("Ultimos mensajes"),
                lista_notificacion_mensages(),
                rx.popover.close(
                    rx.button("Close"),
                ),
                direction="column",
                spacing="3",
            ),
        ),
    )

#################################################

def navbar_para_usuarios():
    return rx.flex(

            # rx.badge(
            #     #rx.icon(tag="mails", size=28),
            #     #rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
            #     rx.image(src='/text_lasin.png',width="150px",border_radius="15px,50px"),
            #     #rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),        
                
                
            #     radius="large",
            #     align="center",
            #     color_scheme="blue",
            #     variant="surface",
            #     #padding="0.65rem",
            #     padding="0rem",
            # ),
            #rx.image(src='/logo_i.png',width="150px",border_radius="15px,50px"),     
            #rx.image(src='/text_lasin.png',width="150px"),
            rx.hstack(
                #rx.image(src="/logo_i.png", height="38px"),
                
                rx.badge(
                    rx.icon(tag="brain-circuit", size=38),#shapes
                    #rx.icon(tag="shapes", size=38),#shapes
                    radius="full",
                    align="center",
                    #color_scheme="orange",
                    variant="surface",
                ),
                rx.flex(
                    rx.heading(f"LASIN", size="7"),
                rx.badge(
                    rx.text("Laboratorio Superior de Informática",),
                    radius="full",
                    align="center",
                    
                    color_scheme="gray",
                    variant="surface",
                ),
                align="center",
                spacing="1",
                flex_direction=["column", "column", "column", "row"],
                ),
                
                align="center",
            ),
            rx.spacer(),

            rx.hstack(
                rx.flex(
                    notificacion_user_popover(),
                    notificacion_mensajes_user_popover(),
                    spacing="4",
                    width="100%",
                    wrap="nowrap",
                    justify="end",
                ),
            ),

            rx.hstack(
                herramientas_user_popover(),
                opciones_usuario_popover(),
                #avatar_usuario(),
                
                align="center",
                spacing="3",
                
                
            ),
            
            spacing="2",
            flex_direction=["column", "column", "row"],
            align="center",
            width="100%",
            top="0px",
        ),
           