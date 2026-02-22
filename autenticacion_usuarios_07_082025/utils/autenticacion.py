from datetime import datetime, timedelta
import pytz
import time
from jose import jwt,ExpiredSignatureError,JWTError
#from jose import ExpiredSignatureError, JWTError
#from ..config import configuracion
from rxconfig import config
JWT_TOKEN_EXPIRA_MINUTOS=config.JWT_TOKEN_EXPIRA_MINUTOS
JWT_CLAVE_SECRETA=config.JWT_CLAVE_SECRETA
JWT_ALGORITMO=config.JWT_ALGORITMO

def crear_token_acceso(datos: dict, expira_delta: timedelta = None) -> str:
    to_encode = datos.copy()
    expira = datetime.now(pytz.timezone("America/La_paz")) + (expira_delta or timedelta(
        minutes=JWT_TOKEN_EXPIRA_MINUTOS
    ))
    # expira = datetime.utcnow() + (expira_delta or timedelta(
    #     minutes=JWT_TOKEN_EXPIRA_MINUTOS
    # ))
    ###########
    
    # print("**********************")
    # print(JWT_TOKEN_EXPIRA_MINUTOS)
    # print(datos)
    # print(JWT_CLAVE_SECRETA)
    # print(JWT_ALGORITMO)
    print("**********************")
    print(f" expira  :: {expira}")
    to_encode.update({"exp": expira})
    return jwt.encode(
        to_encode,
        JWT_CLAVE_SECRETA,
        algorithm=JWT_ALGORITMO
    )

def verificar_token(token: str) -> dict:
    print("**********************             verificar_token")
    print(JWT_TOKEN_EXPIRA_MINUTOS)
    print(token)
    print(JWT_CLAVE_SECRETA)
    print(JWT_ALGORITMO)
    print("**********************            ******************")
    try:
        payload = jwt.decode(
            token,
            JWT_CLAVE_SECRETA,
            algorithms=[JWT_ALGORITMO]
        )
        return payload
    except ExpiredSignatureError:
        print("El token ha expirado")
        return None
    except JWTError:
        print("Token inválido")
        return None
    
################
def token_expirado(token: str) -> bool:
    try:
        payload = jwt.decode(
            token,
            JWT_CLAVE_SECRETA,
            algorithms=[JWT_ALGORITMO],
            options={"verify_exp": False}  # No verificar expiración automáticamente
        )
        # Verifica manualmente el campo 'exp'
        return int(payload.get("exp", 0)) <= int(time.time())
    except Exception:
        return True  # Si hay error, lo tratamos como expirado
# def verificar_token(token: str) -> dict:
#     #print(f" token :: {token}")
#     try:
#         payload = jwt.decode(
#             token,
#             JWT_CLAVE_SECRETA,
#             algorithms=[JWT_ALGORITMO]
#         )
#         return payload
#     except Exception:
#         return None
    
# def token_expirado(token: str) -> bool:
#     try:
#         jwt.decode(token, JWT_CLAVE_SECRETA, algorithms=[JWT_ALGORITMO])
        
#         return False  # El token NO ha expirado
#     except ExpiredSignatureError:
#         return True  # El token ha expirado
#     except Exception:
#         return True  # Otro error, tratar como expirado o inválido
    


# def verificar_token_expirado(token: str) -> dict:
#     print("**********************")
#     print(JWT_TOKEN_EXPIRA_MINUTOS)
#     print(token)
#     print(JWT_CLAVE_SECRETA)
#     print(JWT_ALGORITMO)
#     print("**********************")
#     try:
#         payload = jwt.decode(
#             token,
#             JWT_CLAVE_SECRETA,
#             algorithms=[JWT_ALGORITMO]
#         )
#         return payload
#     except ExpiredSignatureError:
#         # El token ha expirado
#         return None
#     except JWTError:
#         # El token no es válido por otra razón
#         return None


    # print("**********************")
    #     print(JWT_TOKEN_EXPIRA_MINUTOS)
    #     print(token)
    #     print(JWT_CLAVE_SECRETA)
    #     print(JWT_ALGORITMO)
    #     print("**********************")