
from ..models.modelos_join import PersonaUsuarioRol
from ..models.modelos_db import Persona, Usuario, UsuarioTieneRol, Rol, UsuarioOauth
from uuid import UUID, uuid4
from typing import List
from ..repository.usuarios_repositorio import actualizar_datos_de_usuario,obtener_persona_usuario_por_parametro_correo,cargar_usuario_repositorio,obtener_usuario_actual_por_ouath_google_repositorio
def selcionar_todos_los_usuarios():
    pass

def obtener_usuario_por_parametro_servicio(correo:str):
     if len(correo)<0:
          return None
     return obtener_persona_usuario_por_parametro_correo(correo=correo)

def cargar_usuario_servicio(consulta_busqueda:str,pagina_actual:int,items_por_pagina:int):

            consulta_p_u = cargar_usuario_repositorio(consulta_busqueda=consulta_busqueda
                                                      ,pagina_actual=pagina_actual
                                                      ,items_por_pagina=items_por_pagina)
            #self.usuarios = sesion.exec(consulta).all()
            usuarios: List[PersonaUsuarioRol] = []
            for P,U,UTR,R in consulta_p_u:
                # print("--------------------------------")
                # print(P)
                # print(U)
                # print("---------------------------------")
                if R.tipo_usuario!='superadministrador':
                    usuarios.append(PersonaUsuarioRol(
                    id_persona=P.id
                    ,ci_persona=P.ci
                    ,nombres_persona=P.nombres
                    ,paterno_persona=P.paterno
                    ,materno_persona=P.materno
                    ,genero_persona=P.genero
                    ,celular_persona=P.celular
                    # datos de usuario
                    ,correo_usuario=U.correo
                    ,esta_activo_usuario=U.esta_activo

                    ,esta_eliminado_usuario=U.esta_eliminado
                    
                    #tipo de usuario
                    ,tipo_usuario_rol=R.tipo_usuario

                    ))
            
            # print("*************************")

            # print(self.usuarios)
            # print("*************************")
            return usuarios    



#####################  creando usuaarios
def obtener_usuaro_actual_por_oauth_google_servicio(info:dict):
    persona_usuario=obtener_usuario_actual_por_ouath_google_repositorio(info)
    if not (persona_usuario is None):
        print("servicios autenticacion...\n\n\n\n")
        return persona_usuario
    print(" servicio de autenticacion NONEEEEEEEEE")
    return None

def actualizar_datos_personales_profile_service(persona_editada:Persona, id_editor:UUID):
    return actualizar_datos_de_usuario(persona_editada=persona_editada,usuario_id_iditor=id_editor)