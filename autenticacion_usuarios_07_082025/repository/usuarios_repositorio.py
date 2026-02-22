import reflex as rx
from datetime import datetime, timedelta

from ..models.modelos_db import Persona,Usuario,UsuarioTieneRol,Rol,UsuarioOauth
from ..models.modelos_join import PersonaUsuarioRol
from ..backend.conexion import engine
from sqlmodel import Session, select,and_,or_
from typing import List
from uuid import UUID, uuid4

#from ..config import configuracion
from rxconfig import config
SUPER_ADMIN=config.SUPER_ADMIN

def selcionar_todos_los_usuarios():
    with Session(engine) as session:
        query=select



def cargar_usuario_repositorio(consulta_busqueda:str,pagina_actual:int,items_por_pagina:int):

        with Session(engine) as sesion:
            # consulta = select(Persona,Usuario,UsuarioTieneRol,Rol).where(and_(
            #     Persona.id==Usuario.persona_id
            #     ,Usuario.id==UsuarioTieneRol.usuario_id
            #     ,UsuarioTieneRol.rol_id==Rol.id
            #     ,UsuarioTieneRol.esta_eliminado==False
            #     ,Persona.esta_eliminado==False))

            consulta = select(Persona,Usuario,UsuarioTieneRol,Rol).where(and_(
                Persona.id==Usuario.persona_id
                ,Usuario.id==UsuarioTieneRol.usuario_id
                ,UsuarioTieneRol.rol_id==Rol.id
                ,or_(UsuarioTieneRol.esta_eliminado==False , UsuarioTieneRol.registro_id==None)
                ,or_(Persona.esta_eliminado==False , Persona.registro_id==None)))
            
            if consulta_busqueda:
                busqueda = f"%{consulta_busqueda}%"
                consulta = consulta.where(
                    #Usuario.tipo_usuario.ilike(busqueda) | 
                    Usuario.correo.ilike(busqueda)
                )
            # if not len(consulta)==0:
            #     return 
            #self.total_usuarios = len(sesion.exec(consulta).all())
            
            consulta = consulta.offset(
                (pagina_actual - 1) * items_por_pagina
            ).limit(items_por_pagina)
            
            return sesion.exec(consulta).all()

# ###############  creando usuario
# def crear_y_obtener_usuario_de_oauth_google_repositorio(info:dict):
#      with Session(engine) as sesion:
#                 ###############
#                 lista_usuario_oauthh = sesion.exec(
#                     select(UsuarioOauth,Usuario).join(Usuario).where(
#                         (UsuarioOauth.auth_google_id == info["sub"]) |
#                         (Usuario.correo == info["email"])
#                     )
#                 ).all()
#             #################
#                 # usuario_oauth = sesion.exec(
#                 #     select(UsuarioOauth).where(
#                 #         UsuarioOauth.auth_google_id == info["sub"]
#                 #     )
#                 # ).first()
#                 #uuu:Usuario
#                 #uuu=usuario_oauth
#                 if not lista_usuario_oauthh:
#                     print("********************************************")
#                     print(lista_usuario_oauthh)
#                     print("********************************************")
                    
#                     #####################################################
#                     fecha_de_registro=datetime.now()
#                     perona_nueva=Persona(ci=info["email"],
#                                         nombres=info["email"].split("@")[0],
#                                         paterno="Paterno",
#                                         materno="Materno",
#                                         genero="Sin definir"
#                                         ,esta_eliminado=False
#                                         ,fecha_registro=fecha_de_registro
#                                         ,esta_modificado=False
#                                         )
#                     sesion.add(perona_nueva)
#                     persona_reciente = sesion.query(Persona).filter(Persona.ci == info["email"]).first()
                        
                        
#                     usuario_Nuevo=Usuario(foto_perfil=None, 
#                                         persona_id=persona_reciente.id,
#                                         correo=info["email"],
#                                         contrasena="",
#                                         esta_activo=True
                                        
#                                         ,esta_eliminado=False
#                                         # ,fecha_registro=fecha_de_registro
#                                         # ,esta_modificado=False
                                       
#                                         )
#                     sesion.add(usuario_Nuevo)
#                     sesion.commit()

#                         # asignando id de quien modifico el tipo de usuario

#                     usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == info["email"]).first()
#                     usuario_reciente.registrador_id=usuario_reciente.id
                    
#                      #asignando rol a usuario                      Usuario.tipo_usuario.ilike(busqueda)
#                     nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario=='estudiante')).first()
#                     print(type(nuevo_rol))

#                     nueva_asignacion=UsuarioTieneRol(usuario_id=usuario_reciente.id
#                                                      ,rol_id=nuevo_rol.id

#                                                      ,esta_eliminado=False
#                                                      ,fecha_registro=fecha_de_registro
#                                                      ,esta_modificado=False
#                                                      ,registrador_id=usuario_reciente.id
#                                                      )
#                     sesion.add(nueva_asignacion)
#                     ###################################################33
#                     usuario_oauth_n = UsuarioOauth(
#                         usuario_id=usuario_reciente.id,
#                         nombre_completo=info["email"].split("@")[0],
#                         #email=info["email"],
#                         auth_google_id=info["sub"],
#                         fecha_registro=fecha_de_registro
#                     )


#                     sesion.add(usuario_reciente)
#                     sesion.add(usuario_oauth_n)
#                     sesion.commit()
#                     sesion.refresh(usuario_reciente)
#                 ####################
#                     # print(".......................................")
#                     # print(lista_usuario_oauthh)
#                     # print(".......................................")
                    
#                 # Verificar si el usuario ya existe
#                 lista_usuario_oauthh = sesion.exec(
#                     select(Persona,Usuario,UsuarioOauth,UsuarioTieneRol,Rol).join(Usuario).where(
#                         (UsuarioOauth.auth_google_id == info["sub"]) |
#                         (Usuario.correo == info["email"])
#                     )
#                 )
                
#                 return lista_usuario_oauthh



################### 
def obtener_usuario_actual_por_ouath_google_repositorio(info:dict):
            with Session(engine) as sesion:
                # Verificar si el usuario ya existe
                lista_usuario_oauthh = sesion.exec(
                    select(UsuarioOauth,Usuario).join(Usuario).where(
                        (UsuarioOauth.auth_google_id == info["sub"]) |
                        (Usuario.correo == info["email"])
                    )
                ).all()
                usuario_reciente:Usuario
                u_oo:UsuarioOauth

                # print("................................................")
                # print(lista_usuario_oauthh)
                # print(str(lista_usuario_oauthh))
                # print("................................................")
                if lista_usuario_oauthh:
                    #print("por verdad")
                    for u_oauth, uu in lista_usuario_oauthh:
                        usuario_reciente=uu
                        u_oo=u_oauth
                        #print("UUUssuario oauth :", u_oauth, "usuario:", uu)
                    if uu.esta_eliminado==True:
                        return None
                    if not u_oo.auth_google_id:
                        # Vincular cuenta existente con Google
                        #print("    Vincular cuenta existente con Google  ++++++++++++++++++++++ ")
                        u_oo.auth_google_id = info["sub"]
                        sesion.add(u_oo)
                        #usuario.foto_perfil = info.get("picture")
                        sesion.commit()
                        sesion.refresh(u_oo)
                else:
                    #print("Crear nuevo usuario+++++++++++++++  por falso  +++++++++++++++++")
                    # Crear nuevo usuario
                        #################
                    # print("***************#################**")
                    # print(lista_usuario_oauthh)
                    # print("**************#################*******")
                    
                    #####################################################
                    fecha_de_registro=datetime.now()
                    perona_nueva=Persona(ci=info["email"],
                                        nombres=info["email"].split("@")[0],
                                        paterno="Paterno",
                                        materno="Materno",
                                        genero="Sin definir"
                                        ,esta_eliminado=False
                                        ,fecha_registro=fecha_de_registro
                                        ,esta_modificado=False
                                        )
                    sesion.add(perona_nueva)
                    persona_reciente = sesion.query(Persona).filter(Persona.ci == info["email"]).first()
                        
                        
                    usuario_Nuevo=Usuario(foto_perfil=None, 
                                        persona_id=persona_reciente.id,
                                        correo=info["email"],
                                        contrasena="",
                                        esta_activo=True
                                        
                                        ,esta_eliminado=False
                                        # ,fecha_registro=fecha_de_registro
                                        # ,esta_modificado=False
                                       
                                        )
                    sesion.add(usuario_Nuevo)
                    sesion.commit()

                        # asignando id de quien modifico el tipo de usuario

                    usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == info["email"]).first()
                    usuario_reciente.registrador_id=usuario_reciente.id
                    
                     #asignando rol a usuario                      Usuario.tipo_usuario.ilike(busqueda)
                    if info["email"]==SUPER_ADMIN:
                         nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario=='superadministrador')).first()
                    else:
                         nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario=='estudiante')).first()
                    #print(type(nuevo_rol))

                    nueva_asignacion=UsuarioTieneRol(usuario_id=usuario_reciente.id
                                                     ,rol_id=nuevo_rol.id

                                                     ,esta_eliminado=False
                                                     ,fecha_registro=fecha_de_registro
                                                     ,esta_modificado=False
                                                     ,registrador_id=usuario_reciente.id
                                                     )
                    sesion.add(nueva_asignacion)
                    ###################################################33
                    usuario_oauth_n = UsuarioOauth(
                        usuario_id=usuario_reciente.id,
                        nombre_completo=info["email"].split("@")[0],
                        #email=info["email"],
                        auth_google_id=info["sub"],
                        fecha_registro=fecha_de_registro
                    )


                    sesion.add(usuario_reciente)
                    sesion.add(usuario_oauth_n)
                    sesion.commit()
                    sesion.refresh(usuario_reciente)
                    ###########  extrayendo usuario actual #usuario_reciente
                #print("........................  obteniendo persona usuario rol")
                lista_usuario_oauthh = sesion.exec(
                    select(Persona,Usuario,UsuarioOauth,UsuarioTieneRol,Rol).where(and_(
                         Usuario.correo == info["email"]
                         ,Usuario.persona_id==Persona.id
                         ,Persona.esta_eliminado==False
                         ,UsuarioOauth.usuario_id==Usuario.id
                         ,Usuario.id==UsuarioTieneRol.usuario_id
                         ,Usuario.esta_eliminado==False
                         ,UsuarioTieneRol.rol_id==Rol.id
                         ,UsuarioTieneRol.esta_eliminado==False
                    )
                        #(UsuarioOauth.auth_google_id == info["sub"]) |
                        
                    )
                ).all()
                # print("::::::::::::::::::::::::")
                # print(lista_usuario_oauthh)
                # print("::::::::::::::::::::::::::::::::::")
                #####################################################################################
                persona:Persona
                usuario:Usuario
                usuario_oauht:UsuarioOauth
                u_t_r:UsuarioTieneRol
                rol:Rol
                
                #select(Persona,Usuario,UsuarioOauth,UsuarioTieneRol,Rol).join(Usuario).where(
                     
                #=crear_oauth_google_persona_usuario_con_un_rol_repositorio(info=info)
                # print("................aaaaaaaaaaaaaaaaaaaaaaaaaaa................................")
                # print(lista_usuario_oauthh)
                # print(".........................aaaaaaaaaaaaaaaaaaaaaaaaaaa.......................")
                for P,U,UO,UTR,R in lista_usuario_oauthh:
                    persona=P
                    usuario=U
                    usuario_oauht=UO
                    u_t_r=UTR
                    rol=R
                    #print("++++++++++++  UUUssuario oauth P :", P, "usuario:", U)
                #########################
                persona_usuario=PersonaUsuarioRol(
                        id_persona=persona.id
                        ,ci_persona=persona.ci
                        ,nombres_persona=persona.nombres
                        ,paterno_persona=persona.paterno
                        ,materno_persona=persona.materno
                        ,genero_persona=persona.genero
                        ,celular_persona=persona.celular
                        ### datos de usuario
                        ,id_usuario=usuario.id
                        ,foto_perfil_usuario=usuario.foto_perfil
                        ,correo_usuario=usuario.correo
                        ,esta_activo_usuario=usuario.esta_activo
                        #  tipo de usuario
                        ,tipo_usuario_rol=rol.tipo_usuario

                )
                # print("...................................................................")
                # print(persona_usuario)
                # print("...................................................................")
                return persona_usuario
                #return lista_usuario_oauthh
#########################  obtener persona ususrio rol
def obtener_persona_usuario_por_parametro_correo(correo:str):
    with Session(engine) as sesion:
                lista_usuario_oauthh = sesion.exec(
                    select(Persona,Usuario,UsuarioTieneRol,Rol).where(and_(
                         Usuario.correo == correo
                         ,Usuario.persona_id==Persona.id
                         ,Persona.esta_eliminado==False
                         
                         ,Usuario.id==UsuarioTieneRol.usuario_id
                         ,Usuario.esta_eliminado==False
                         ,UsuarioTieneRol.rol_id==Rol.id
                         ,UsuarioTieneRol.esta_eliminado==False
                    )
                        #(UsuarioOauth.auth_google_id == info["sub"]) |
                        
                    )
                ).all()
                # print("::::::::::::::::::::::::")
                # print(lista_usuario_oauthh)
                # print("::::::::::::::::::::::::::::::::::")
                #####################################################################################
                persona:Persona
                usuario:Usuario
                #usuario_oauht:UsuarioOauth
                u_t_r:UsuarioTieneRol
                rol:Rol
                
                #select(Persona,Usuario,UsuarioOauth,UsuarioTieneRol,Rol).join(Usuario).where(
                     
                #=crear_oauth_google_persona_usuario_con_un_rol_repositorio(info=info)
                # print("................aaaaaaaaaaaaaaaaaaaaaaaaaaa................................")
                # print(lista_usuario_oauthh)
                # print(".........................aaaaaaaaaaaaaaaaaaaaaaaaaaa.......................")
                for P,U,UTR,R in lista_usuario_oauthh:
                    persona=P
                    usuario=U
                    
                    u_t_r=UTR
                    rol=R
                    #print("++++++++++++  UUUssuario oauth P :", P, "usuario:", U)
                #########################
                persona_usuario=PersonaUsuarioRol(
                        id_persona=persona.id
                        ,ci_persona=persona.ci
                        ,nombres_persona=persona.nombres
                        ,paterno_persona=persona.paterno
                        ,materno_persona=persona.materno
                        ,genero_persona=persona.genero
                        ,celular_persona=persona.celular
                        ### datos de usuario
                        ,id_usuario=usuario.id
                        ,foto_perfil_usuario=usuario.foto_perfil
                        ,correo_usuario=usuario.correo
                        ,esta_activo_usuario=usuario.esta_activo
                        #  tipo de usuario
                        ,tipo_usuario_rol=rol.tipo_usuario

                )
                return persona_usuario

def actualizar_datos_de_usuario(persona_editada:Persona,usuario_id_iditor:UUID):
     with Session(engine) as sesion:
                    # obtener Persona, usuario, rol,
                    consulta = select(Persona
                                      ,Usuario
                                      ,UsuarioTieneRol
                                      ,Rol).where(and_(Persona.id==Usuario.persona_id
                                                       ,Persona.esta_eliminado==False
                                                                     ,Usuario.id==UsuarioTieneRol.usuario_id
                                                                     ,UsuarioTieneRol.rol_id==Rol.id
                                                                     ,UsuarioTieneRol.esta_eliminado==False
                                                                     ,Persona.id==persona_editada.id))
                    consulta_persona_original = sesion.exec(consulta).all()
                    
                    fecha_de_registro=datetime.now()
                    #print(f"fecha de registro : {fecha_de_registro}")
                    persona_original:Persona
                    usuario_original:Usuario
                    u_t_r_original:UsuarioTieneRol
                    rol_original:Rol
                    for P,U,UTR,R in consulta_persona_original:
                        persona_original=P
                        usuario_original=U
                        u_t_r_original=UTR
                        rol_original=R
                        # print("-------------------***********-------------")
                        # print(P)
                        # print(U)
                        # print(UTR)
                        # print(R)
                        # print("----------------------********************-----------")
                    #creamos la copia de la persona
                    persona_copia=Persona(
                        ci=persona_original.ci,
                        nombres=persona_original.nombres,
                        paterno=persona_original.paterno,
                        materno=persona_original.materno,
                        genero=persona_original.genero,
                        celular=persona_original.celular,

                        esta_eliminado=True,
                        fecha_registro=persona_original.fecha_registro,
                        esta_modificado=persona_original.esta_modificado,
                        registrador_id=persona_original.registrador_id,
                        registro_id=persona_original.registro_id
                    )
                    
                    sesion.add(persona_copia)
                    
                    #modificacmos las objetos originales
                    persona_original.ci=persona_editada.ci
                    persona_original.nombres=persona_editada.nombres
                    persona_original.paterno=persona_editada.paterno
                    persona_original.materno=persona_editada.materno
                    persona_original.celular=persona_editada.celular

                    persona_original.esta_eliminado=False
                    persona_original.fecha_registro=fecha_de_registro
                    persona_original.esta_modificado=True
                    persona_original.registrador_id=usuario_id_iditor
                    
                    
                    sesion.add(persona_original)
                    sesion.commit()
                    sesion.refresh(persona_original)