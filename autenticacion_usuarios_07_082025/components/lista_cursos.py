import reflex as rx

from ..components.mensajes.mensaje_registrate import  mensaje_registrate

#from ..components.mas_opciones_curso import menu_call_dialog
#from ..components.compartir_vinculo_curso import compartir_enlace_dialog


def curso_11(title, initials: str, genre: str,inicio_clases:str):
    return rx.card(
        rx.flex(
            rx.flex(
                rx.avatar(fallback=initials),
                rx.flex(
                    rx.text(title, size="2", weight="bold"),
                    rx.text(
                        genre, size="1", color_scheme="gray"
                    ),
                    rx.text(
                        inicio_clases, size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                #dialog_mostrar_detalles_curso(),

                #rx.icon(tag="square-arrow-out-up-right"),

                align_items="center",
            ),
            justify="between",
        )
    )
def grid_cards_cursos()->rx.Component:
    return rx.grid(
        # rx.foreach(
        #     rx.Var.range(12),
        #     lambda i: card_curso(i),
        # ),


                card_curso("Python I", "PY", "Lunes -viernes 19:00-21:00","20 de Abril, 2025"),
                card_curso("Machine Learning", "ML", "Lunes -viernes 19:00-21:00               gsto","20 de Abril, 2025"),
                card_curso("php mySql", "PHP", "Sábados 08:00-13:00","20 de Abril, 2025"),
                card_curso("Redes", "Red", "Sábados 08:00-13:00","20 de Abril, 2025"),
                card_curso("Word I", "WI", "Lunes -viernes 19:00-21:00","20 de Abril, 2025"),
                card_curso("Word II", "WII", "Lunes -viernes 19:00-21:00","20 de Abril, 2025"),


        gap="1rem",
        grid_template_columns=[
            "1fr",
            "repeat(1, 1fr)",
            "repeat(2, 1fr)",
            "repeat(2, 1fr)",
            "repeat(2, 1fr)",
            "repeat(3, 1fr)",
            #"repeat(4, 1fr)",
        ],
        width="100%",
    )
def card_curso(titulo:str, sub_titulo: str, horario: str,inicio_clases:str)->rx.Component:
    return rx.card(
                rx.inset(
                    rx.image(
                        src="/ml_11.webp",
                        width="100%",
                        height="auto",
                    ),
                    side="top",
                    pb="current",
                ),
                rx.text(
                    sub_titulo,
                ),

                rx.flex(
                    rx.flex(
                        #rx.avatar(fallback=initials),
                        rx.flex(
                            rx.text(titulo, size="5", weight="bold"),
                            rx.text(
                                f"Horario: {horario}", size="1", color_scheme="gray"
                            ),
                            rx.text(
                                f"Inicio de clases: {inicio_clases}", size="1", color_scheme="gray"
                            ),
                            direction="column",
                            spacing="1",
                        ),
                        direction="row",
                        align_items="left",
                        spacing="1",
                    ),
                    rx.flex(
                        dialog_mostrar_detalles_curso(titulo,sub_titulo,horario,inicio_clases),
                        #rx.icon(tag="square-arrow-out-up-right"),

                align_items="center",
            ),
            justify="between",
        ),
            ),

def lista_cursos_buscar():
    return rx.center(
        rx.flex(
            rx.input(
                rx.input.slot(
                    rx.icon(tag="search"),
                ),
                placeholder="Buscar curso...",
            ),
            # rx.flex(
            #     curso("Python I", "PY", "Lunes -viernes 19:00-21:00"),
            #     curso("Machine Learning", "ML", "Lunes -viernes 19:00-21:00"),
            #     curso("php mySql", "PHP", "Sábados 08:00-13:00"),
            #     curso("Redes", "Red", "Sábados 08:00-13:00"),
            #     curso("Word I", "WI", "Lunes -viernes 19:00-21:00"),
            #     curso("Word II", "WII", "Lunes -viernes 19:00-21:00"),
            #     #direction="column",
            #     spacing="1",
            #     #height="600px",
            #     width="100%",
            #     flex_direction=["column", "column", "row"],
            # ),
            grid_cards_cursos(),
            direction="column",
            spacing="3",
        ),
        
        #style={"maxWidth": 600},
        
    )

def mostrar_cursos_actuales()->rx.Component:
    return rx.vstack(
        lista_cursos_buscar(),
        #grid_cards_cursos(),
        mensaje_registrate(),
    )

def dialog_mostrar_detalles_curso(titulo:str, sub_titulo: str, horario: str,inicio_clases:str)->rx.Component:
    return rx.dialog.root(
    rx.dialog.trigger(rx.button( rx.icon(tag="square-arrow-out-up-right"),variant="ghost")),
    rx.dialog.content(
        rx.flex(
            rx.hstack(
                rx.text(
                        "Curso Vigente", size="1", color_scheme="gray"
                    ),
                rx.spacer(),
                rx.icon(tag="thumbs-up",color="cyan"),
                #compartir_enlace_dialog(),
                #rx.icon(tag="forward"),
                #rx.icon(tag="ellipsis-vertical"),
                #menu_call_dialog(),
                #rx.text("enu_call_dialog(),"),
                rx.dialog.close(
                    rx.button(rx.icon(tag="x"), size="3",variant="ghost"),
                ),
                
            ),
            rx.center(card_detalle_curso(titulo,sub_titulo,horario,inicio_clases),),
            #card_detalle_curso(),


            #align="center",
            #justify="center",
            direction="column",
        ),
        
    ),
)

def card_detalle_curso(titulo:str, sub_titulo: str, horario: str,inicio_clases:str)->rx.components:
    return rx.flex(
        rx.flex(
            rx.image(src="/ml_11.webp",width="300px",border_radius="15px,50px"),
            
                rx.text(
                   sub_titulo,
                ),
                rx.heading(titulo),
                rx.button("Inscribirse",on_click=rx.redirect("/login")),
            
            spacing="1",
            align="center",
            justify="center",
            direction="column",
        ),
        rx.flex(
            rx.vstack(
            rx.hstack(
                rx.text(f"Inicio de clases:",color_scheme="gray"),
                rx.text(inicio_clases),
            ),
            
            rx.hstack(
                rx.heading("Inicia en:",size="2"),
                    rx.vstack(
                        rx.badge("20", variant="outline",size="3", color_scheme="gray"),
                        rx.text("Segundos",size="1"),
                    spacing="1",
                    align="center",
                    
                    ),
                    rx.vstack(
                        rx.badge("45", variant="outline",size="3", color_scheme="gray"),
                        rx.text("Minutos",size="1"),
                    spacing="1",
                    align="center",
                    ),
                    rx.vstack(
                        rx.badge("10", variant="outline",size="3", color_scheme="gray"),
                        rx.text("Hora",size="1"),
                    spacing="1",
                    align="center",
                    ),
                    rx.vstack(
                        rx.badge("5", variant="outline",size="3",color_scheme="gray"),
                        rx.text("Dia(s)",size="1"),
                    spacing="1",
                    align="center",
                    ),
                    
                ),
                rx.hstack(
                    rx.text(f"Horario:", color_scheme="gray"),
                    rx.text(horario),
                ),
                ##
            ),
            
            spacing="1",
            align="center",
            justify="center",
            direction="column",
        ),
        
        acordion_contenido(),
        spacing="1",
            align="center",
            justify="center",
            direction="column",
    )

def acordion_contenido()->rx.Component:
    return rx.accordion.root(
    rx.accordion.item(
        header="Contenido del curso",
        content=lista_contenido(),
    ),
    collapsible=True,
    variant="outline",
    orientation="horizontal",
    #width="300px",
    width="100%",
    
)

def lista_contenido()->rx.Component:
    return rx.list(
        rx.list.item(
            rx.icon("dot", color="green"),
            " The Icon component is used to display an icon from a library of icons. This implementation is based on the Lucide Icons where you can find a list of all available icons.",
        ),
        rx.list.item(
            rx.icon("dot", color="red"),
            " To display an icon, specify the tag prop from the list of available icons. Passing the tag as the first children is also supported and will be assigned to the tag prop.",
        ),
        rx.list.item(
            rx.icon("dot", color="grey"), 
            
            rx.list.ordered(
    rx.list.item("Example 11"),
    rx.list.item("Example 22"),
    rx.list.item("Example 33"),
)
        ),
        list_style_type="none",
    )