
import reflex as rx
from google.oauth2.id_token import verify_oauth2_token
import json
import time

from google.auth.transport import requests
# from rxconfig import config

# from .react_oauth_google import (
#     GoogleOAuthProvider,
#     GoogleLogin,
# )

#CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "")
#CLIENT_ID = "738311891574-45k1r9j17nd37mlhjbtffhq5dpltjdsd.apps.googleusercontent.com"

CLIENT_ID = "738311891574-45k1r9j17nd37mlhjbtffhq5dpltjdsd.apps.googleusercontent.com"

class StateGoogleOauth(rx.State):
    id_token_json: str = rx.LocalStorage()

    def on_success(self, id_token: dict):
        self.id_token_json = json.dumps(id_token)

    @rx.var(cache=True)
    def tokeninfo(self) -> dict[str, Any]:  # noqa: F821
        try:
            return verify_oauth2_token(
                json.loads(self.id_token_json)[
                    "credential"
                ],
                requests.Request(),
                CLIENT_ID,
            )
        except Exception as exc:
            if self.id_token_json:
                print(f"Error verifying token: {exc}")
        return {}

    def logout(self):
        self.id_token_json = ""

    @rx.var
    def token_is_valid(self) -> bool:
        try:
            return bool(
                self.tokeninfo
                and int(self.tokeninfo.get("exp", 0))
                > time.time()
            )
        except Exception:
            return False

    @rx.var(cache=True)
    def protected_content(self) -> str:
        if self.token_is_valid:
            return f"This content can only be viewed by a logged in User. Nice to see you {self.tokeninfo['name']}"
        return "Not logged in."
