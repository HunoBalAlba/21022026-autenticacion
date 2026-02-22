import reflex as rx
from typing import Optional
from datetime import datetime, timedelta
import asyncio

from sqlmodel import select,Session,and_
from ..models.modelos_db import Usuario,UsuarioOauth,Persona,UsuarioTieneRol,Rol
from ..models.modelos_join import  PersonaUsuarioRol
from google.oauth2.id_token import verify_oauth2_token
from google.auth.transport import requests
from rxconfig import config
JWT_TOKEN_EXPIRA_MINUTOS=config.JWT_TOKEN_EXPIRA_MINUTOS

from ..backend.conexion import engine
from ..service.usuarios_servicios import obtener_usuaro_actual_por_oauth_google_servicio
#from ..service.obtener_token_autenticacion import obtener_token_de_autenticacion_service,verificar_token_service

from ..utils.autenticacion import crear_token_acceso, verificar_token,token_expirado
#from ..config import configuracion
from rxconfig import config
GOOGLE_CLIENT_ID=config.GOOGLE_CLIENT_ID

class EstadoAutenticacion(rx.State):
    """Estado para autenticación y registro."""
    #token: str = rx.LocalStorage("")
    usuario_actual: Optional[PersonaUsuarioRol] = None
    error_login: str = ""
    error_registro: str = ""
    #########################################33
    token_jwt: str = ""
    payload: dict = {}

    def login_jwt(self, usuario: str):
        # Genera el token con los datos del usuario
        self.token_jwt = crear_token_acceso({"sub": usuario})

    @rx.event
    def verificar_jwt(self):
        # Verifica el token y guarda el payload si es válido
        self.payload = verificar_token(self.token_jwt) or {}
    #@rx.event
    def obtener_usuario_actual(self)->PersonaUsuarioRol:
        return self.usuario_actual
    
    
    # #@rx.event
    # def verificar_token_autenticacion(self):
    #     yield (token_expirado(token=self.token))

    # @rx.event
    # async def registro_local(self, datos_formulario: dict,usuario_aactual:Usuario):
    #     """Registro con credenciales locales."""
    #     try:
            
    #         with Session(engine) as sesion:
    #             #print("se ha conectado correctamente ")
    #             # Verificar si el usuario ya existe
    #             usuario_existente = sesion.exec(
    #                 select(Usuario).where(
    #                     (Usuario.correo == datos_formulario["email"]) #|
    #                     #(Usuario.nombre_usuario == datos_formulario["nombre_usuario"])
    #                 )
    #             ).first()
    #             #print("verificando si el usuario existe : ...")
    #             if usuario_existente:
    #                 self.error_registro = "Usuario o email ya registrado"
    #                 return
    #             #print("ingresando a crear usuario")
    #             # Crear nuevo usuario
    #             ########################################################################################
    #             # nuevo_usuario = Usuario(
    #             #     nombre_completo=datos_formulario["nombre_completo"],
    #             #     nombre_usuario=datos_formulario["nombre_usuario"],
    #             #     email=datos_formulario["email"],
    #             #     contrasena_hash=Usuario.hashear_contrasena(
    #             #         datos_formulario["contrasena"]
    #             #     )
    #             # )

    #             perona_nueva=Persona(ci=datos_formulario["email"],
    #                                  nombres=datos_formulario["nombre_completo"],
    #                                  paterno="Paterno",
    #                                  materno="Materno",
    #                                  genero="Sin definir"
    #                                  ### detalles del registro
    #                                  ,esta_eliminado=False
    #                                  ,fecha_registro=datetime.now()
    #                                  ,esta_modificado=False
    #                                  ,registrador_id=datos_formulario["email"]
    #                                  ,registro_id="")
    #             sesion.add(perona_nueva)
    #             sesion.commit()
    #             persona_reciente = sesion.query(Persona).filter(Persona.ci == datos_formulario["email"]).first()
    #             persona_reciente.ci=""   
                    
    #             usuario_Nuevo=Usuario(tipo_usuario="Estudiante", 
    #                                   persona_id=persona_reciente.id,
    #                                   correo=datos_formulario["email"],
    #                                   contrasena=Usuario.hashear_contrasena(
    #                                         datos_formulario["contrasena"]
    #                                     ),
    #                                   esta_activo=True
                                      
    #                                   )
    #             sesion.add(persona_reciente)
    #             sesion.add(usuario_Nuevo)

    #             sesion.commit()
    #             sesion.refresh(persona_reciente)

    #                 # asignando id de quien modifico el tipo de usuario

    #             usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == datos_formulario["email"]).first()
    #             usuario_reciente.administrador_id=usuario_reciente.id



    #             uuu=usuario_reciente
    #             ###########################################################################################
    #             sesion.add(usuario_reciente)
    #             sesion.commit()
    #             sesion.refresh(usuario_reciente)
    #             #print("se ha adicionado un usuario")
                
    #             # Iniciar sesión automáticamente
    #             self.token = crear_token_acceso(
    #                 #{"sub": usuario_reciente.nombre_usuario} #datos_formulario["nombre_completo"]
    #                 {"sub": uuu.correo} 
    #             )
    #             self.usuario_actual = uuu
    #             return rx.redirect("/panel")
                
    #     except Exception as e:
    #         #print("rrrrrrrrrrrrrrrrrrrrrrrrrrrr       ",str(e))
    #         self.error_registro = f"Error en el registro: {str(e)}"

    # @rx.event
    # async def registro_google(self, token_id: dict):
    #     """Registro con Google OAuth."""
    #     try:
    #         info = verify_oauth2_token(
    #             token_id["credential"],
    #             requests.Request(),
    #             GOOGLE_CLIENT_ID
    #         )
    #         #print("                    info         ")
    #         #print(str(info))
            
    #         # with Session(engine) as sesion:
    #         #     # Verificar si el usuario ya existe
    #         #     lista_usuario_oauthh = sesion.exec(
    #         #         select(UsuarioOauth,Usuario).join(Usuario).where(
    #         #             (UsuarioOauth.auth_google_id == info["sub"]) |
    #         #             (Usuario.correo == info["email"])
    #         #         )
    #         #     ).all()
    #         #     usuario_reciente:Usuario
    #         #     u_oo:UsuarioOauth

    #         #     #print("................................................")
    #         #     #print(lista_usuario_oauthh)
    #         #     #print(str(lista_usuario_oauthh))
    #         #     #print("................................................")
    #         #     if lista_usuario_oauthh:
    #         #         #print("por verdad")
    #         #         for u_oauth, uu in lista_usuario_oauthh:
    #         #             usuario_reciente=uu
    #         #             u_oo=u_oauth
    #         #             #print("UUUssuario oauth :", u_oauth, "usuario:", uu)
    #         #         if uu.esta_eliminado==True:
    #         #             return rx.toast.warning(f"La cuenta {info["email"]} ha sido eliminado de la base de datos")
    #         #         if not u_oo.auth_google_id:
    #         #             # Vincular cuenta existente con Google
    #         #             #print("    Vincular cuenta existente con Google  ++++++++++++++++++++++ ")
    #         #             u_oo.auth_google_id = info["sub"]
    #         #             sesion.add(u_oo)
    #         #             #usuario.foto_perfil = info.get("picture")
    #         #             sesion.commit()
    #         #     else:
    #         #         #print("Crear nuevo usuario+++++++++++++++  por falso  +++++++++++++++++")
    #         #         # Crear nuevo usuario
    #         #             #################
    #         #         # print("***************#################**")
    #         #         # print(lista_usuario_oauthh)
    #         #         # print("**************#################*******")
                    
    #         #         #####################################################
    #         #         fecha_de_registro=datetime.now()
    #         #         perona_nueva=Persona(ci=info["email"],
    #         #                             nombres=info["email"].split("@")[0],
    #         #                             paterno="Paterno",
    #         #                             materno="Materno",
    #         #                             genero="Sin definir"
    #         #                             ,esta_eliminado=False
    #         #                             ,fecha_registro=fecha_de_registro
    #         #                             ,esta_modificado=False
    #         #                             )
    #         #         sesion.add(perona_nueva)
    #         #         persona_reciente = sesion.query(Persona).filter(Persona.ci == info["email"]).first()
                        
                        
    #         #         usuario_Nuevo=Usuario(foto_perfil=None, 
    #         #                             persona_id=persona_reciente.id,
    #         #                             correo=info["email"],
    #         #                             contrasena="",
    #         #                             esta_activo=True
                                        
    #         #                             ,esta_eliminado=False
    #         #                             # ,fecha_registro=fecha_de_registro
    #         #                             # ,esta_modificado=False
                                       
    #         #                             )
    #         #         sesion.add(usuario_Nuevo)
    #         #         sesion.commit()

    #         #             # asignando id de quien modifico el tipo de usuario

    #         #         usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == info["email"]).first()
    #         #         usuario_reciente.registrador_id=usuario_reciente.id
                    
    #         #          #asignando rol a usuario                      Usuario.tipo_usuario.ilike(busqueda)
    #         #         nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario=='estudiante')).first()
    #         #         print(type(nuevo_rol))

    #         #         nueva_asignacion=UsuarioTieneRol(usuario_id=usuario_reciente.id
    #         #                                          ,rol_id=nuevo_rol.id

    #         #                                          ,esta_eliminado=False
    #         #                                          ,fecha_registro=fecha_de_registro
    #         #                                          ,esta_modificado=False
    #         #                                          ,registrador_id=usuario_reciente.id
    #         #                                          )
    #         #         sesion.add(nueva_asignacion)
    #         #         ###################################################33
    #         #         usuario_oauth_n = UsuarioOauth(
    #         #             usuario_id=usuario_reciente.id,
    #         #             nombre_completo=info["email"].split("@")[0],
    #         #             #email=info["email"],
    #         #             auth_google_id=info["sub"],
    #         #             fecha_registro=fecha_de_registro
    #         #         )


    #         #         sesion.add(usuario_reciente)
    #         #         sesion.add(usuario_oauth_n)
    #         #         sesion.commit()
    #         #         sesion.refresh(usuario_reciente)

    #         #     #######################   eparando usuarios  ##########

    #         #         # for u_oauth, uu in usuario_oauth:
    #         #         #     uuu=uu
    #         #         #     u_oo=u_oauth
    #         #         #     print("     ------         Usuario oauth :", u_oauth, "usuario:", uu)

    #         self.token = crear_token_acceso(
    #                 {"sub": usuario_reciente.correo}
    #             )
    #         self.usuario_actual = usuario_reciente
    #         return rx.redirect("/panel")
                
    #     except Exception as e:
    #         print("-------------**********************************************************-------")
    #         print(str(e))
    #         print("------------**********************************************************--------")
    #         self.error_registro = f"Error en registro con Google: {str(e)}"
    #         return rx.redirect("/registro")
    #     ###########################################################################################

    # @rx.event
    # async def login(self, form_data:dict):
    #     try:
    #         nombre_usuario=form_data["nombre_usuario"],
    #         contrasena=form_data["contrasena"]
    #         # with rx.session() as sesion:
    #         #     usuario = sesion.exec(
    #         #         select(Usuario).where(Usuario.nombre_usuario == nombre_usuario)
    #         #     ).first()
                
    #         if contrasena=="admin123":
    #                 self.token = crear_token_acceso(
    #                     {"sub": "hugo"}
    #                 )
    #                 self.usuario_actual = Usuario(nombre_usuario="hugo")
    #                 return rx.redirect("/panel")
    #         else:
    #                 self.error_login = "Credenciales inválidas"
    #                 return rx.redirect("/login")
    #     except Exception as e:
    #         self.error_login = "Error del servidor"
    #         return rx.redirect("/login")
    # #@rx.event(background=True)
    # async def cierre_de_sesion_automatico(self):
    #     print(f" Esperar {10*JWT_TOKEN_EXPIRA_MINUTOS} segundos..........................................")
            
    #     async with self:
    #         await asyncio.sleep(10*JWT_TOKEN_EXPIRA_MINUTOS)
    #         #self.error_login=''
    #         self.cerrar_sesion()
    #         print("la sesion se ha cerrado ....!")
    @rx.event
    async def login(self, form_data:dict):
        try:
            correo=form_data["correo"],
            contrasena=form_data["contrasena"]
            # with Session(engine) as sesion:
            #     usuario = sesion.exec(
            #         select(Usuario).where(Usuario.correo == correo)
            #     ).first()
                ###################         ----------------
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
                # print("...................................................................")
                # print(persona_usuario)
                # print(persona_usuario.correo_usuario)
                # print("...................................................................")
                # #return persona_usuario
                # ########################## -------------------------
                
                if usuario and usuario.verificar_contrasena(contrasena):
                    self.login_jwt(usuario=str(persona_usuario.id_usuario))
                    # self.token = obtener_token_de_autenticacion_service(
                    #     {"sub": str(persona_usuario.id_usuario)}
                    # )
                    self.usuario_actual = persona_usuario
                    #yield rx.toast.warning("¡Código expirado! Solicite uno nuevo.")
                    yield rx.redirect("/index_a")
                else:
                    self.error_login = "Credenciales inválidas"
                
                    yield rx.toast.error("¡Credenciales inválidas.")
                    return
                    #return rx.redirect("/login")
        except Exception as e:
            #print("**************************************************                 Error del servidor")
            #print(str(e))
            self.error_login = "Error del servidor"
            
            yield rx.toast.warning("¡Error del servidor.")
            return


    @rx.event(background=True)
    async def login_registrar_google(self, token_id: dict):
        async with self:
            try:
            
                info = verify_oauth2_token(
                    token_id["credential"],
                    requests.Request(),
                    GOOGLE_CLIENT_ID
                )
                
                #yield rx.toast.warning(f"La cuenta {info["email"]} ha sido eliminado de la base de datos")
                uuu_actual = obtener_usuaro_actual_por_oauth_google_servicio(info)
                print(uuu_actual,"usuario actual******")
                if (uuu_actual is None):
                    yield rx.toast.warning(f"La cuenta {info["email"]} ha sido bloqueada temporalmente, para mas informacion comuniquese con el administrador del LASIN")
                    return
                self.login_jwt(usuario=str(uuu_actual.id_usuario))
                # self.token = obtener_token_de_autenticacion_service(
                #         {"sub":str(uuu_actual.id_usuario)}
                #     )
                print("el token guardado en el cliente")
                print(self.token_jwt)
                #print(f"id usuario actual {uuu_actual.id_usuario}")
                print(type(uuu_actual))
                print("----------------------------------------------")
                #async with self:
                self.usuario_actual = uuu_actual
                yield rx.redirect("/index_a")
                return
                    
            except Exception as e:
                print("--------------- error al momento de aautenticarse -----")
                print(str(e))
                print("--------------------")
                
                self.error_login = "Error en autenticación con Google"
                yield rx.redirect("/login")
                return

    @rx.event
    async def cerrar_sesion(self):
        self.token_jwt = ""
        self.usuario_actual = None
        return rx.redirect("/login")

    #@rx.event(background=True)
    async def verificar_auth(self):
        #print(f" tenemos que Esperar {10*JWT_TOKEN_EXPIRA_MINUTOS} segundos..............*********************")
        if not self.esta_autenticado :
            return rx.redirect("/login")
            # print(self.token)
            # if verificar_token(token=self.token) is None:
            #     print("token ha  expirado")
            #     print(self.token)
            #     return rx.redirect("/login")
            # print("el token es valido")
            # print(self.token)
        # async with self:
        #     yield self.cierre_de_sesion_automatico()
            
    @rx.event
    async def actualizar_perfil(self):
        return rx.redirect("/login")
        
    #@rx.var
    #@rx.event(background=True)
    @rx.var
    def esta_autenticado(self) -> bool:
        
        
        print("+++++++++++++++++++++++++++++++++++     esta autenticado ++++++++++++++++")
        print(f"self.token_jwt ::{self.token_jwt}")
        #print(f"self.usuario_actual ::{self.usuario_actual}")
        print(f"verificar_token_expirado(self.token) :::  {token_expirado(self.token_jwt)}")
        # if token_expirado(self.token_jwt):
        #     self.cerrar_sesion()
        #     return False
        #payload = verificar_token_service(self.token)
        self.verificar_jwt()
        print("Payload decodificado:: ", self.payload)
        print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
        #async with self:

        return bool(self.token_jwt and self.usuario_actual and not token_expirado(self.token_jwt) ) #and  self.verificar_token_autenticacion()
