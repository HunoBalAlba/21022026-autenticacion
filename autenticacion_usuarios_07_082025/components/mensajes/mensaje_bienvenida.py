import reflex as rx

def mensaje_bienvinida()-> rx.Component:
    return rx.flex(
        rx.callout(
            "Bienvenido a la plataforma web del Laboratorio Superior de Infórmatica (LASIN), dependiente de la carrera de Informática de la Facultad de Ciencias Puras y Naturales de la Universidad Mayor de San Andrés.",
            icon="info",
            color_scheme="blue",
            #width ="300px",
        ),
        
        #rx.image(src='/logo_i.png',width="200px",border_radius="15px,50px"),
        rx.image(
            src='/logo_i.png',
            width="300px",
            height="auto",
        ),
        rx.callout(
            "El LASIN se encarga de impartir cursos de actualización en tecnología",
            icon="info",
            color_scheme="green",
        ),
        align="center",
        justify="center",
        direction="column",
        spacing="3",
        
        
    )