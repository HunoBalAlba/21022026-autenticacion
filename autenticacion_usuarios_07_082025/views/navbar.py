import reflex as rx


def navbar():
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
                    rx.heading("LASIN", size="7"),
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

            rx.vstack(
                   rx.hstack(
                       rx.hstack(
                    #rx.logo(),
                    rx.button(rx.icon(tag="home", size=28),variant="ghost",on_click=rx.redirect("/")),
                    rx.button(rx.icon(tag="file-question", size=28),variant="ghost"),
                    #map-pinned
                    rx.button(rx.icon(tag="map-pinned", size=28),variant="ghost"),
                    align="center",
                    spacing="3",
                ),
                #rx.logo(),
                rx.button(rx.icon(tag="log-in", size=28),rx.text("Iniciar Sesión"),variant="outline",on_click=rx.redirect("/login")),
                rx.color_mode.button(),
                align="center",
                spacing="3",
                ),
                
            ),
            
            spacing="2",
            flex_direction=["column", "column", "row"],
            align="center",
            width="100%",
            top="0px",
        ),
           