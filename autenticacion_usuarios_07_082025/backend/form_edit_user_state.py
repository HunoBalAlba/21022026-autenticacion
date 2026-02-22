
from datetime import datetime

#from ..backend.table_state_users import TableStateUsers
#from ..backend.tabs_state_users import TabsState

from ..backend.conexion import engine
from sqlmodel import Session, select,col, asc, or_,desc,and_
from uuid import UUID, uuid4

from ..service.usuarios_servicios import actualizar_datos_personales_profile_service,obtener_usuario_por_parametro_servicio

import asyncio
import reflex as rx
import requests as rq
import re
###
from ..models.modelos_db import Usuario,Persona,UsuarioTieneRol,Rol
from ..models.modelos_join import PersonaUsuarioRol


from ..backend.estado_auth import EstadoAutenticacion


'''
@rx.get("/fast")
async def root():
    return {"message": "Hello World"}


'''
from typing import List, Optional
class FormEditUserState(rx.State):
    ci:str=""
    id: str=""
    ci_save:str=""
    nombre:str=""
    paterno:str=""
    materno:str=""
    celular:str=""
    email:str=""
    tipo_u:str=""
    #####################################
    ci_original:str=""
    nombre_original:str=""
    paterno_original:str=""
    materno_original:str=""
    celular_original:str=""

    #esta_atualizado:bool=False
    #confirmacion_contrasena:str=""


    id_persona_editado:Optional[UUID] = None
    id_usuario_actual_editor:Optional[UUID] = None
    #ci_update:int
    #persona_usuario:PersonaUsuario
    #usuario_:Usuario
    #persona_n:Persona=Persona(nombre="",ci="",fecha_n="",materno="",paterno="",sexo="")
    #usuario_n:Usuario=Usuario(celular="",direccion="",email="",estado="",password="",tipo_u="",username="")

    loader: bool=False
    #error:str=""
    error_update_user:bool=True

    valor_sel_ci_verificado:bool=False
    id_update:str=""

    values: list[str] = ["Administrador", "Estudiante", "Instructor"]
    tipo_u:str="Estudiante"
    tipo_u_original: str = ""

    #user_encontrado:bool=False
    
    ####### campos necesarios para el llenado de formulario de la person o usuario
    @rx.var
    def getCi(self)->str:
        return self.ci
    
 
    @rx.var
    def getNombre(self)->str:
        return self.nombre
    @rx.var
    def getPaterno(self)->str:
        return self.paterno
    @rx.var
    def getMaterno(self)->str:
        return self.materno
    @rx.var
    def getTipoUsuario(self)->str:
        return self.tipo_u
    @rx.var
    def getEmail(self)->str:
        return self.email
    @rx.var
    def getCelular(self)->str:
        return self.celular
    

    # @rx.var
    # def getError(self)->bool:
    #     return self.error
    @rx.var
    def getLoader(self)->bool:
        return self.loader
    
    # async def handlenotify(self):
    #     async with self:
    #         await asyncio.sleep(5)
    #         self.error=''
    
    
    # def Verificar_ci_en_base_datos(self):
    #         #self.user_encontrado=False
    #         try:
    #             #print("**********                                      ************")
    #             self.personas_2=obtener_una_persona_por_ci(self.ci)
    #             print(self.personas_2)


                
    #             #print("..................................")
    #             #for uu in self.personas_2:
    #             #self.ci=self.personas_2.ci
    #             #self.nombre=self.personas_2.nombre
    #             #self.materno=self.personas_2.materno
    #             #self.paterno=self.personas_2.paterno
    #             #self.user_encontrado=True
    #             #self.set_celular(self.personas_2.ce)
    #             #self.set_email(self.personas_2.ci)
    #             #self.set_tipo_u(self.personas_2.ci)
                
    #             #print("____________________________________________                               ______________________")
    #             #print("        **   ",self.personas_2.ci,"   **")
    #             #print("____________________________________________")


    #             #print("su Ci es:  ",self.ci)
    #             #print("____________________________________________")
    #             #print("..................................")
    #             if self.ci_save==self.personas_2.ci:
    #                 self.valor_sel_ci_verificado=False
    #                 return False
    #             self.valor_sel_ci_verificado=True
    #             return True
    #         except BaseException as be:
    #             #self.user_encontrado=False
    #             self.valor_sel_ci_verificado=False
    #             return False
           
    #ci_existe_en_la_base_datos



    # def recargar_edit_user(self):
    #     self.ci=self.ci
    #     self.nombre=self.nombre
    #     self.paterno=self.paterno
    #     self.materno=self.materno

    #     self.celular=self.celular
    #     self.email=self.email
    #     self.tipo_u=self.tipo_u

    #     """
    #     if self.user_encontrado:
    #         self.set_ci(self.ci)
    #         self.set_nombre(self.nombre)
    #         self.set_paterno(self.paterno)
    #         self.set_materno(self.materno)
                    
    #         self.set_celular(self.celular)
    #         self.set_email(self.email)
    #         self.set_tipo_u(self.tipo_u)
    #     """
    
    @rx.event
    def cargar_usuario_actual_editar(self,usuario_aa:PersonaUsuarioRol):
        
        self.reset_de_atributos()
        #print(type(usuario_aa), "   tipo de dato correo ")
        if not (usuario_aa is None):
            # print("++++++++       cargar_usuario_actual_editar        **************************")
            # print(usuario_aa.id_usuario)
            correo=usuario_aa.correo_usuario
            #print(f"  correo: {correo}")
            try:

                usuario_actual=obtener_usuario_por_parametro_servicio(correo=correo)
                #usuario_actual=usuario_aa
                # print(type(usuario_actual))
                # print("mostrando al usuario actual")
                # print(correo)
                # print("+++++++++++++++++++++++++++++++++++++++++++++++")


                persona_id=usuario_actual.id_persona
                nombre=usuario_actual.nombres_persona
                paterno=usuario_actual.paterno_persona
                materno=usuario_actual.materno_persona
                ci=usuario_actual.ci_persona
                #username=usuario_actual
                email=usuario_actual.correo_usuario
                celular=usuario_actual.celular_persona
                tipo_u=usuario_actual.tipo_usuario_rol

                self.ci_original="" if ci is None else ci 
                self.nombre_original="" if nombre is None else nombre
                self.paterno_original="" if paterno is None else paterno
                self.materno_original="" if materno is None else materno
                self.celular_original="" if celular is None else celular

                self.ci="" if ci is None else ci 
                #self.ci_save=ci
                self.nombre= "" if nombre is None else nombre
                self.paterno= "" if paterno is None else paterno
                self.materno= "" if materno is None else materno
                self.celular= "" if celular is None else celular
                
                self.id_persona_editado= "" if persona_id is None else persona_id
                self.id_usuario_actual_editor=usuario_actual.id_usuario
                # print("id_usuario_actual_editor")
                # print(self.id_usuario_actual_editor)

                self.celular= "" if celular is None else celular
                self.email= "" if email is None else email
                self.tipo_u=tipo_u.capitalize()
                self.tipo_u_original=tipo_u.capitalize()
                self.error_update_user=True

                return rx.redirect("/profile",replace=True)

            except  Exception as e:
                print("error al cargar el usuario a editar ...",correo)
                print(e.args)

    @rx.event
    def cargar_usuario_editar(self,persona_id:UUID,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str,usuario_actual:PersonaUsuarioRol):
        self.ci="" if ci is None else ci 
        #self.ci_save=ci
        self.nombre= "" if nombre is None else nombre
        self.paterno= "" if paterno is None else paterno
        self.materno= "" if materno is None else materno
        
        self.id_persona_editado= "" if persona_id is None else persona_id
        self.id_usuario_actual_editor=usuario_actual.id_usuario
        # print("id_usuario_actual_editor")
        # print(self.id_usuario_actual_editor)

        self.celular= "" if celular is None else celular
        self.email= "" if email is None else email
        self.tipo_u=tipo_u.capitalize()
        self.tipo_u_original=tipo_u.capitalize()
        self.error_update_user=True

    
    @rx.event(background=True)
    async def editar_usuario_tipo_de_usuatio(self):

        async with self:
            try:
                # fecha_actual = datetime.now()
                # print ("se ha editado tipo de usuario")
                # print(fecha_actual)
                # print("----------------------------")
                # print(data)
                # print("----------------------------")
                #personas_1=(ci=data['ci'],nombre=data['nombre'],paterno=data['paterno'],materno=data['materno'],sexo='Sin definir',fecha_n=str(fecha_actual))
                #self.Usuarios=create_user_service(password=data['ci'],username=data['ci'],email=data['email'],tipo_u=data['tipo_u'],estado='activo',celular=data['celular'],persona_id=id_p)  
                
                ###  crear una funcion de copia de seguriadad del registro a modificar
                with Session(engine) as sesion:
                    # obtener Persona, usuario, rol,
                    consulta = select(Usuario,UsuarioTieneRol).where(and_(Usuario.id==UsuarioTieneRol.usuario_id
                                                                     ,UsuarioTieneRol.rol_id==Rol.id
                                                                     ,UsuarioTieneRol.esta_eliminado==False
                                                                     ,Usuario.persona_id==self.id_persona_editado))
                    consulta_usuario_tiene_rol_original = sesion.exec(consulta).all()
                                        
                    fecha_de_registro=datetime.now()
                    #print(f"fecha de registro : {fecha_de_registro}")
                    
                    usuario_original:Usuario
                    u_t_r_original:UsuarioTieneRol
                    rol_original:Rol
                    for U,UTR in consulta_usuario_tiene_rol_original:
                        
                        usuario_original=U
                        u_t_r_original=UTR
                        
                        # print("-------------------***********-------------")
                        # print(U)
                        # print(UTR)
                        # print("----------------------********************-----------")

                    u_t_r_copia=UsuarioTieneRol(
                        usuario_id=u_t_r_original.usuario_id,
                        rol_id=u_t_r_original.rol_id,

                        esta_eliminado=True,
                        fecha_registro=fecha_de_registro,
                        esta_modificado=u_t_r_original.esta_modificado,
                        registrador_id=self.id_usuario_actual_editor,
                        registro_id=u_t_r_original.id
                    )

                    sesion.add(u_t_r_copia)
                    
                    # print("modificar usuario tiene rol")
                    #modificar usuario tiene rol
                    tipo_de_usuario_actualizado=self.tipo_u
                    tipo_de_usuario_actualizado=str(tipo_de_usuario_actualizado).lower()
                    # print("",tipo_de_usuario_actualizado)
                    nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario==f'{tipo_de_usuario_actualizado}')).first()
                    # print("------                            1111111")
                    # print(nuevo_rol)
                    u_t_r_original.rol_id=nuevo_rol.id

                    u_t_r_original.esta_eliminado=False
                    u_t_r_original.fecha_registro=fecha_de_registro
                    u_t_r_original.esta_modificado=True
                    u_t_r_original.registrador_id=self.id_usuario_actual_editor

                    sesion.add(u_t_r_original)
                    sesion.commit()
                    sesion.refresh(u_t_r_original)
                self.reset_de_atributos()
                return rx.redirect("/panel")
            except BaseException as be:
                self.error_update_user=True
                print(" hubo error al editar usuario      ",be.args)
                #self.error=str(be.args)
                
            #finally:
                #UserState.get_all_user
        #await self.handlenotify()

    @rx.event(background=True)
    async def editar_user_profile(self,data:dict):
        # print("Editar Profile")
        # print(data)
        async with self:
            try:
                persona_editada=Persona(
                    id=self.id_persona_editado,
                    ci=self.ci,
                    nombres=self.nombre,
                    paterno=self.paterno,
                    materno=self.materno,
                    celular=self.celular
                )
                #print("actualizando......editar_user_profile.!!!")

                actualizar_datos_personales_profile_service(persona_editada=persona_editada,id_editor=self.id_persona_editado)

                self.ci_original=self.ci
                self.nombre_original=self.nombre
                self.paterno_original=self.paterno
                self.materno_original=self.materno
                self.celular_original=self.celular

                yield rx.toast.success("Se actualizaron los datos de usuario!",
                                       position="top-center",
                        style={
                            "background-color": "green",
                            "color": "white",
                            "border": "1px solid green",
                            "border-radius": "0.53m",
                        },
                    )
                return
                #yield rx.toast.success("Se actualizaron los datos de usuario!"),
                #return
                #return rx.redirect("/profile")
            except BaseException as be:
                self.error_update_user=True
                #self.esta_atualizado=False
                print(" hubo un error al editar el perfil de usuario usuario      ",be.args)
                
            # self.editar_user()
            # # if EstadoAutenticacion.usuario_actual and EstadoAutenticacion.usuario_actual.verificar_contrasena(EstadoAutenticacion.usuario_actual.contrasena_usuario):
            # #         self.token = crear_token_acceso(
            # #             {"sub": EstadoAutenticacion.usuario_actual.correo_usuario}
            # #         )
            # #         EstadoAutenticacion.usuario_actual  = persona_usuario
            # #         #yield rx.toast.warning("¡Código expirado! Solicite uno nuevo.")
            # #         yield rx.redirect("/panel")




    @rx.event(background=True)
    async def editar_user(self):

        async with self:
            try:
                persona_editada=Persona(
                    id=self.id_persona_editado,
                    ci=self.ci,
                    nombres=self.nombre,
                    paterno=self.paterno,
                    materno=self.materno,
                    celular=self.celular
                )
                print("actualizando.......!!!")

                actualizar_datos_personales_profile_service(persona_editada=persona_editada,id_editor=self.id_persona_editado)
                
                self.reset_de_atributos()
                return rx.redirect("/panel")
            except BaseException as be:
                self.error_update_user=True
                print(" hubo un error al editar el perfil de usuario usuario     editar_user ************    ",be.args)
                
                # # fecha_actual = datetime.now()
                # # print ("se ha editado")
                # # print(fecha_actual)
                # # print("----------------------------")
                # # print(data)
                # # print("----------------------------")
                # with Session(engine) as sesion:
                #     # obtener Persona, usuario, rol,
                #     consulta = select(Persona
                #                       ,Usuario
                #                       ,UsuarioTieneRol
                #                       ,Rol).where(and_(Persona.id==Usuario.persona_id
                #                                        ,Persona.esta_eliminado==False
                #                                                      ,Usuario.id==UsuarioTieneRol.usuario_id
                #                                                      ,UsuarioTieneRol.rol_id==Rol.id
                #                                                      ,UsuarioTieneRol.esta_eliminado==False
                #                                                      ,Persona.id==self.id_persona_editado))
                #     consulta_persona_original = sesion.exec(consulta).all()
                    
                #     fecha_de_registro=datetime.now()
                #     #print(f"fecha de registro : {fecha_de_registro}")
                #     persona_original:Persona
                #     usuario_original:Usuario
                #     u_t_r_original:UsuarioTieneRol
                #     rol_original:Rol
                #     for P,U,UTR,R in consulta_persona_original:
                #         persona_original=P
                #         usuario_original=U
                #         u_t_r_original=UTR
                #         rol_original=R
                #         # print("-------------------***********-------------")
                #         # print(P)
                #         # print(U)
                #         # print(UTR)
                #         # print(R)
                #         # print("----------------------********************-----------")
                #     #creamos la copia de la persona
                #     persona_copia=Persona(
                #         ci=persona_original.ci,
                #         nombres=persona_original.nombres,
                #         paterno=persona_original.paterno,
                #         materno=persona_original.materno,
                #         genero=persona_original.genero,
                #         celular=persona_original.celular,

                #         esta_eliminado=True,
                #         fecha_registro=fecha_de_registro,
                #         esta_modificado=persona_original.esta_modificado,
                #         registrador_id=self.id_usuario_actual_editor,
                #         registro_id=persona_original.id
                #     )
                    
                #     sesion.add(persona_copia)
                    
                #     #modificacmos las objetos originales
                #     persona_original.ci=self.ci
                #     persona_original.nombres=self.nombre
                #     persona_original.paterno=self.paterno
                #     persona_original.materno=self.materno
                #     persona_original.celular=self.celular

                #     persona_original.esta_eliminado=False
                #     persona_original.fecha_registro=fecha_de_registro
                #     persona_original.esta_modificado=True
                #     persona_original.registrador_id=self.id_usuario_actual_editor
                    
                    
                #     sesion.add(persona_original)
                #     sesion.commit()
                #     sesion.refresh(persona_original)

                # #personas_1=(ci=data['ci'],nombre=data['nombre'],paterno=data['paterno'],materno=data['materno'],sexo='Sin definir',fecha_n=str(fecha_actual))
                # #self.Usuarios=create_user_service(password=data['ci'],username=data['ci'],email=data['email'],tipo_u=data['tipo_u'],estado='activo',celular=data['celular'],persona_id=id_p)  
                
                # ###  crear una funcion de copia de seguriadad del registro a modificar

                # # person=Persona(id=self.id_persona_editado
                # #                ,ci=data['ci']
                # #                ,nombres=data['nombre']
                # #                ,paterno=data['paterno']
                # #                ,materno=data['materno']
                # #                ,sexo='Sin definir'
                # #                ,fecha_n=str(fecha_actual))
                # # user=Usuario(password=data['ci'],username=data['ci'],email=data['email'],tipo_u=data['tipo_u'],estado=True,celular=data['celular'],persona_id=self.id_persona_editado)
                
                # # id_loggg=self.id_administrador
                # # cii=data['ci']
                # # update_users(persona=person,usuario=user,id_log=id_loggg,ci_=cii)
                # # self.error_update_user=False

                # # print("-------------------               se ha editado con exito ----------------------")
                # # #TableStateUsers.load_entries(TableStateUsers.tipo_user)
                # # print("-----------------------------------------")
                # # #TableStateUsers.load_entries(TableStateUsers.tipo_user)
                # # #self.reset_de_atributos()
                # # #TableStateUsers.load_entries(TableStateUsers.tipo_user)
                # # #print(TableStateUsers.tipo_user)
            #     self.reset_de_atributos()
            #     return rx.redirect("/panel")
            # except BaseException as be:
            #     self.error_update_user=True
            #     print(" hubo error al editar usuario      ",be.args)
            #     #self.error=be.args
                
            #finally:
                #UserState.get_all_user
        #await self.handlenotify()

    @rx.var
    def email_format_invalid(self)->bool:
        if self.mail_empty:
            return False
        return not (re.match(r"[^@]+@[^@]+.[^@]+",self.email)and "example@mail.com")
    

    # @rx.var
    # def invalid_cedula_identidad(self)->bool:  ###
    #     #return not (self.cedula_identidad.isalnum())
    #     #return  not (self.ci.isdigit() and not (self.Verificar_ci_en_base_datos()))
    #     return  not (self.ci_existe_en_la_base_datos)
    
    @rx.var
    def ci_es_numero_(self)->bool: 
        if self.ci == '':
            return False
        return  (self.ci and  self.ci.isdigit())
    
    # @rx.var
    # def ci_existe_en_la_base_datos(self)->bool:  ###
    #     #return not (self.cedula_identidad.isalnum())
    #     if self.ci_es_numero:
    #         return  self.Verificar_ci_en_base_datos()
    #     return False
    """
    @rx.var
    def verificando_cedula_identidad_55_33333333333(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        if not(self.invalid_cedula_identidad):
            print("es numero           lllllllllllll   333333333333")
            print("*************************************")
            self.Verificar_ci_en_base_datos()
        return self.invalid_cedula_identidad
    """


    @rx.var
    def invalid_nombre(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.nombre and self.nombre.strip())
    @rx.var
    def invalid_paterno(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.paterno and self.paterno.strip())
    @rx.var
    def invalid_materno(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.materno and self.materno.strip())
    @rx.var
    def invalid_email(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.email and self.email.strip())
    @rx.var
    def invalid_celular(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.celular and self.celular.isdigit())
    

    @rx.var
    def nombre_empty(self)->bool:
        return not (self.nombre and self.nombre.strip())
    @rx.var
    def paterno_empty(self)->bool:
        return not (self.paterno and self.paterno.strip())
    @rx.var
    def materno_empty(self)->bool:
        return not (self.materno and self.materno.strip())
    @rx.var
    def ci_empty(self)->bool:
        return not (self.ci and self.ci.strip())
    @rx.var
    def mail_empty(self)->bool:
        return not (self.email and self.email.strip())
    @rx.var
    def celular_empty(self)->bool:
        return not (self.celular and self.celular.strip())
    
    @rx.var
    def nombre_tienen_numeros(self)->bool:
        return not (self.nombre.isalpha() and not self.nombre_empty)
    @rx.var
    def paterno_tienen_numeros(self)->bool:
        return not (self.paterno.isalpha() and not self.paterno_empty)
    @rx.var
    def materno_tienen_numeros(self)->bool:
        a=self.materno.isalpha()
        if self.materno_empty:
            #print("   verificando si es ta vacio  el campo materno  :::::::    ", self.materno_empty)
            return False
        elif a:
            return False
        else:
            return True
        
    @rx.var
    def validate_fields_editar_mi_perfil(self)->bool:
        return(
            self.validate_fields or not(
                self.ci_original!=self.ci 
                or self.nombre_original!=self.nombre
                or self.paterno_original!=self.paterno
                or self.materno_original!=self.materno 
                or self.celular_original!=self.celular
                
            ) #or self.esta_atualizado
            
        )

    @rx.var
    def validate_fields(self)->bool:
        return(
              ( not self.ci_es_numero_ or self.ci_empty)
            or self.nombre_tienen_numeros
            or (self.paterno_tienen_numeros or self.materno_tienen_numeros)
            
            #or self.mail_empty
            or (self.invalid_celular)
            
        )
    @rx.var
    def validate_fields_tipo_usuario(self)->bool:
        return(
              self.tipo_u_original==self.tipo_u
            
        )


########################
    #@rx.var
    def reset_de_atributos(self):
        self.set_ci("")

        self.set_nombre("")
        self.set_paterno("")
        self.set_materno("")
        self.set_celular("")
        self.set_email("")
        self.set_tipo_u("")

        #self.set_esta_atualizado(False)
        self.id_update=""


##############
    # def change_value_select_tipo_u(self, val:str):
    #     #self.tab_selected = f"{val} clicked!"
    #     self.value = val
    #     #self.tab_value=val


########################################  conexion a base de datos 
def select_personas_usuario_by_ci(id_:int):
     #engine=connect()
     with Session(engine) as session:
          statement=select(Persona,Usuario).join(Persona).where(Persona.id==id_)
          return session.exec(statement).all()
   
#################################
# def update_users(persona:Persona,usuario:Usuario,id_log:int,ci_:str):
#     #engine=connect()
#     with Session(engine) as session:
#             statement = select(Persona).where(Persona.id==persona.id)  
#             results = session.exec(statement)  
#             person = results.one()  
#             print("persona 1:", person)  

#             statement = select(Usuario).where(usuario.persona_id==Usuario.persona_id)  
#             results = session.exec(statement)  
#             user = results.one()  
#             print("usuario 2:", user)  

#             person.ci=persona.ci
#             person.nombre=persona.nombre
#             person.paterno=persona.paterno
#             person.materno=persona.materno

#             session.add(person)  

#             user.celular=usuario.celular
#             user.email=usuario.email
#             if usuario.tipo_u!=user.tipo_u:
#               #["Administrador", "Estudiante", "Docente","Tutor"]
#                 statement = select(Registro).where(Registro.usuario_id==user.id)  
#                 results = session.exec(statement)  
#                 registro_1 = results.one()  
#                 #print("persona 1:", person) 
#                 registro_1.estado=False
#                 session.add(registro_1) 

                

#                 if usuario.tipo_u=="Administrador":
#                     print("CAAMBIAR un nuevo administrador")
#                     #cambiar_de_estado_administrador_deshabilitar(id_usuario:int)
#                     admin=Administrador(usuario_id=usuario.id)
#                     crear_administrador(admin=admin)

                   
#                 elif user.tipo_u=="Estudiante":
#                     print("CAAMBIAR un nuevo estudiante")
#                     est=Estudiante(usuario_id=usuario.id,nro_registro=f"E-{usuario.id}-{ci_}")
#                     crear_estudiante(est=est)
                    
#                 elif user.tipo_u=="Docente":
#                     print("CAAMBIAR un nuevo Docente")
#                     instr=Instructor(usuario_id=usuario.id,enlace_cv="",nro_contrato="")
#                     crear_instructor(instr)
#                 else:
#                     print("se crea un nuevo tutor")

#                 fecha_actual = datetime.now() 
#                 reg=Registro(administrador_id=id_log,usuario_id=usuario.id,fecha_r=str(fecha_actual))
#                     #create_un_registro(reg)
#                 session.add(reg)

            
            
                  
#             user.tipo_u=usuario.tipo_u 
            
#             session.add(user)  

#             session.commit()  
#             session.refresh(person)  
#             session.refresh(user)


#             print("Updated persona 1:", person)  
#             print("Updated usuer 2:", user)  

#             if usuario.tipo_u!=user.tipo_u:
                
#                 session.refresh(registro_1) 
#                 session.refresh(reg) 
#                 print("Updated registro :", reg) 


# def obtener_una_persona_por_ci(ci:str):
#     #engine=connect()
#     with Session(engine) as session:
#           #query=select(Persona).where(Persona.username==email)
#         query=select(Persona).where(Persona.ci==ci)
#           # select * from 
#         return session.exec(query).one()
    
# ####################################

# #def eliminar_administrador_por_id_usuario(id_a:int):

# #def cambiar_estado_del_registro(id_usuario:int):



# ###################### Administrador
# def crear_administrador(admin:Administrador):
#     #engine=connect()
#     with Session(engine) as session:
#         session.add(admin)
#         session.commit()
#         session.refresh(admin)


# ###################### estudinate
# def crear_estudiante(est:Estudiante):
#     #engine=connect()
#     with Session(engine) as session:
#         session.add(est)
#         session.commit()
#         session.refresh(est)



# ###################### instructor
# def crear_instructor(ins:Instructor):
#     #engine=connect()
#     with Session(engine) as session:
#         session.add(ins)
#         session.commit()
#         session.refresh(ins)
# ############################3