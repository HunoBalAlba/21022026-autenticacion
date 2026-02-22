
import reflex as rx



def compartir_enlace_dialog() -> rx.Component:
    return rx.vstack(
        rx.menu.root(
            rx.menu.trigger(rx.icon("forward")),
            rx.menu.content(
                
                rx.menu.item(
                    rx.button(
                        'Copy "https://reflex.dev/docs/api-reference/special-events/?q=copy+text" a portapapeles',
                        on_click=rx.set_clipboard("https://reflex.dev/docs/api-reference/special-events/?q=copy+text"),
                        variant="ghost"
                    ),
                ),
            ),
        ),


        align="center",
    )

