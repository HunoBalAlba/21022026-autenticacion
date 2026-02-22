
from ..utils.autenticacion import crear_token_acceso, verificar_token
from datetime import datetime, timedelta
from rxconfig import config
JWT_TOKEN_EXPIRA_MINUTOS=config.JWT_TOKEN_EXPIRA_MINUTOS

def obtener_token_de_autenticacion_service(datos_usuario:dict)->str:
    return crear_token_acceso(datos_usuario, timedelta(minutes=JWT_TOKEN_EXPIRA_MINUTOS))

def verificar_token_service(token:str)->dict:
    return verificar_token(token=token)