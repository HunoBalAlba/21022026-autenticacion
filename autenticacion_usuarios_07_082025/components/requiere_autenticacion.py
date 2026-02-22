import reflex as rx
from .react_oauth_google import (
    GoogleOAuthProvider,
    GoogleLogin,
)
import functools
from autenticacion_usuarios_07_082025.backend.state_google_oauth import StateGoogleOauth

CLIENT_ID = "738311891574-45k1r9j17nd37mlhjbtffhq5dpltjdsd.apps.googleusercontent.com"

def user_info(tokeninfo: dict) -> rx.Component:
    return rx.hstack(
        rx.avatar(
            name=tokeninfo["name"],
            src=tokeninfo["picture"],
            size="5",
        ),
        rx.vstack(
            rx.heading(tokeninfo["name"], size="5"),
            rx.text(tokeninfo["email"]),
            align_items="flex-start",
        ),
        rx.button("Logout", on_click=StateGoogleOauth.logout),
        padding="10px",
    )


def login() -> rx.Component:
    return rx.vstack(
        GoogleLogin.create(on_success=StateGoogleOauth.on_success),
    )


def require_google_login(page) -> rx.Component:
    @functools.wraps(page)
    def _auth_wrapper() -> rx.Component:
        return GoogleOAuthProvider.create(
            rx.cond(
                StateGoogleOauth.is_hydrated,
                rx.cond(
                    StateGoogleOauth.token_is_valid, page(), login()
                ),
                rx.spinner(),
            ),
            client_id=CLIENT_ID,
        )

    return _auth_wrapper


def index():
    return rx.vstack(
        rx.heading("Google OAuth", size="8"),
        rx.link("Protected Page", href="/protected"),
    )


@rx.page(route="/protected")
@require_google_login
def protected() -> rx.Component:
    return rx.vstack(
        user_info(StateGoogleOauth.tokeninfo),
        rx.text(StateGoogleOauth.protected_content),
        rx.link("Home", href="/"),
    )
