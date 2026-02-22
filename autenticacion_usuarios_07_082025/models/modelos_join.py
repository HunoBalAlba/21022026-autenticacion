
import reflex as rx
from typing import List, Optional
import sqlmodel
from datetime import datetime, timedelta
from uuid import UUID, uuid4
import bcrypt

from sqlmodel import Relationship,Field, create_engine, Session,select
from .modelos_db import Persona, Usuario,Rol

# class PersonaUsuarioRol():
#     # persona:Persona
#     # usuario:Usuario
#     def __init__(self,persona:Persona,usuario:Usuario):
#         self.persona=persona
#         self.usuario=persona
#     def obtener_persona(self)->Persona:
#         return self.persona
#     def obtener_usuario(self)->Usuario:
#         return self.usuario

class PersonaUsuarioRol(rx.Model, table=True):
    id_persona: UUID = Field(default_factory=uuid4, primary_key=True)
    ci_persona: str
    nombres_persona: str
    paterno_persona: str | None = None
    materno_persona: str | None = None
    genero_persona: str
    celular_persona:str
    esta_eliminado_persona: bool = Field(default=False)
    fecha_registro_persona: datetime
    esta_modificado_persona: bool = Field(default=False)
    registrador_id_persona: Optional[UUID] = None
    registro_id_persona: Optional[UUID] = None

    #tabla usuario

    id_usuario: UUID
    foto_perfil_usuario: Optional[bytes] = None
    #persona_id_usuario: UUID = Field(foreign_key="persona.id")
    correo_usuario: str
    contrasena_usuario: str
    esta_activo_usuario: bool

    esta_eliminado_usuario: bool = sqlmodel.Field(default=False)
    # fecha_registro_usuario: datetime
    # esta_modificado_usuario: bool = Field(default=False)
    # registrador_id_usuario: Optional[UUID] =None
    # registro_id_usuario: Optional[UUID] = None


    #  UsuarioTieneRol(rx.Model, table=True):
    id_usuario_tiene_rol: Optional[UUID] = None

    # tabla rol
    id_rol: Optional[UUID] = None
    tipo_usuario_rol: str


