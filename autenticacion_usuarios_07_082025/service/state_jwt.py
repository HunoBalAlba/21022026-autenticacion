import reflex as rx
from ..utils.autenticacion import crear_token_acceso, verificar_token

class State(rx.State):
    token_jwt: str = ""
    payload: dict = {}

    def login(self, usuario: str):
        # Genera el token con los datos del usuario
        self.token_jwt = crear_token_acceso({"sub": usuario})

    def verificar(self):
        # Verifica el token y guarda el payload si es válido
        self.payload = verificar_token(self.token_jwt) or {}