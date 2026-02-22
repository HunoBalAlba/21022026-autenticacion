import reflex as rx

def mensaje_registrate()->rx.Component:
    return rx.blockquote(
        "Regístrate  o Inicia Sesión para incribirse a nuestros cursos de actualización.",
        color_scheme="cyan",
    ),