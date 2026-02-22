import reflex as rx

def inicio():
    return rx.vstack(
        rx.heading("Bienvenido al Sistema de Gestión de Usuarios"),
        rx.text(
            "Por favor, inicia sesión para acceder al sistema.",
            margin_top="1em"
        ),
        rx.link(
            rx.button("Iniciar Sesión"),
            href="/login",
            margin_top="2em"
        ),
    )