import reflex as rx
from typing import List
from sqlmodel import select,Session,and_,or_
from ..models.modelos_db import Usuario,Persona,UsuarioTieneRol,Rol
from ..models.modelos_join import PersonaUsuarioRol
from ..service.usuarios_servicios import cargar_usuario_servicio

from datetime import datetime


from ..backend.estado_auth import EstadoAutenticacion
from ..backend.conexion import engine


class EstadoGestionUsuarios(rx.State):
    """Estado para la gestión de usuarios."""
    usuarios: List[PersonaUsuarioRol] = []
    pagina_actual: int = 1
    items_por_pagina: int = 10
    total_usuarios: int = 0
    consulta_busqueda: str = ""
    mensaje_error: str = ""
    mensaje_exito: str = ""
    
    @rx.var
    def total_paginas(self) -> int:
        return -(-self.total_usuarios // self.items_por_pagina)
    
    @rx.event(background=True)
    async def cargar_usuarios(self):
        """Carga la lista de usuarios con paginación y búsqueda."""
        async with self:

            #consulta_busqueda:str,pagina_actual:int,items_por_pagina:int
            self.usuarios.clear()
            self.usuarios=cargar_usuario_servicio(self.consulta_busqueda,self.pagina_actual,self.items_por_pagina)
            
            self.total_usuarios = len(self.usuarios)
            # print(" mostrando todos los usuarios vivos")
            # print (self.usuarios)

    

    ## funcion que sera eliminada
    @rx.event(background=True)
    async def crear_usuario(self, datos_formulario: dict,usuario_aactual:Usuario):
        """Crea un nuevo usuario."""
        try:
            ##################
            with Session(engine) as sesion:
                #print("se ha conectado correctamente ")
                # Verificar si el usuario ya existe
                usuario_existente = sesion.exec(
                    select(Usuario).where(
                        (Usuario.correo == datos_formulario["email"]) #|
                        #(Usuario.nombre_usuario == datos_formulario["nombre_usuario"])
                    )
                ).first()
                #print("verificando si el usuario existe : ...")
                if usuario_existente:
                    yield rx.toast.error("Usuario o email ya registrado")
                    #self.error_registro = "Usuario o email ya registrado"
                    return
                #print("ingresando a crear usuario")
                # Crear nuevo usuario
                ########################################################################################
                # nuevo_usuario = Usuario(
                #     nombre_completo=datos_formulario["nombre_completo"],
                #     nombre_usuario=datos_formulario["nombre_usuario"],
                #     email=datos_formulario["email"],
                #     contrasena_hash=Usuario.hashear_contrasena(
                #         datos_formulario["contrasena"]
                #     )
                # )

                perona_nueva=Persona(ci=datos_formulario["email"],
                                     nombres=datos_formulario["nombre_usuario"],
                                     paterno="Paterno",
                                     materno="Materno",
                                     genero="Sin definir")
                sesion.add(perona_nueva)
                sesion.commit()
                persona_reciente = sesion.query(Persona).filter(Persona.ci == datos_formulario["email"]).first()
                    
                    
                usuario_Nuevo=Usuario(tipo_usuario="Estudiante", 
                                      persona_id=persona_reciente.id,
                                      correo=datos_formulario["email"],
                                      contrasena=Usuario.hashear_contrasena(
                                            datos_formulario["contrasena"]
                                        ),
                                      esta_activo=False,
                                      administrador_id=usuario_aactual.id
                                      )
                sesion.add(usuario_Nuevo)
                sesion.commit()

                    # asignando id de quien modifico el tipo de usuario

                # usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == datos_formulario["email"]).first()
                # #usuario_reciente.administrador_id=usuario_reciente.id
                # # try:
                # #     user_actual=Usuario
                # #     user_actual.id=EstadoAutenticacion.usuario_actual.id
                # #     usuario_reciente.administrador_id=user_actual.id
                # # except Exception as e:
                # #     usuario_reciente.administrador_id=usuario_reciente.id
                # #     print (f" errrorrr al conseguir usuarioaactual : {str(e)}")
                # print("                         -------------         usuario  actual   ")
                # print(str(usuario_aactual),"       ",usuario_aactual.id)
                # print("                                  -----------------------------   ")

                # ###########################################################################################
                # sesion.add(usuario_reciente)
                # sesion.commit()
                # sesion.refresh(usuario_reciente)
                #print("se ha adicionado un usuario")
            ############################
            # usuario = Usuario(
            #     nombre_usuario=datos_formulario["nombre_usuario"],
            #     email=datos_formulario["email"],
            #     contrasena_hash=Usuario.hashear_contrasena(
            #         datos_formulario["contrasena"]
            #     ),
            #     es_admin=datos_formulario.get("es_admin", False)
            # )
            # with Session(engine) as sesion:
            #     sesion.add(usuario)
            #     sesion.commit()
            async with self:
                await self.cargar_usuarios()
            #self.mensaje_exito = "Usuario creado exitosamente"
            yield rx.toast.success("Usuario creado exitosamente")
            #return rx.window_alert("Usuario creado exitosamente")
        except Exception as e:
            print(f"++++++++++++++++++++             Error al crear usuario: {str(e)}")
            #self.mensaje_error = f"Error al crear usuario: {str(e)}"
            yield rx.toast.warning( f"Error al crear usuario: {str(e)}")
            #return rx.window_alert(f"Error al crear usuario: {str(e)}")

    #revisar         
    @rx.event(background=True)
    async def eliminar_usuario_en_pruebas(self, correo: str,usuario_actual:PersonaUsuarioRol):
        """Elimina un usuario."""
        id_usuario_actual_que_elimina=usuario_actual.id_usuario
        #print(f"se va a eliminar al usuario  con correo : {correo} el id queelimina es : {id_usuario_actual_que_elimina}")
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
                    consulta = select(Persona,Usuario,UsuarioTieneRol).where(and_(
                                                                    Usuario.id==UsuarioTieneRol.usuario_id
                                                                    ,Persona.id==Usuario.persona_id
                                                                    ,Persona.esta_eliminado==False
                                                                     ,UsuarioTieneRol.rol_id==Rol.id
                                                                     ,UsuarioTieneRol.esta_eliminado==False
                                                                     ,Usuario.esta_eliminado==False
                                                                     ,Usuario.correo==correo))
                    consulta_usuario_tiene_rol_original = sesion.exec(consulta).all()
                                        
                    fecha_de_registro=datetime.now()
                    # print(f"fecha de registro  elininacion : {fecha_de_registro}")
                    # print(" id_usuario_actual_que_elimina :",id_usuario_actual_que_elimina)
                    persona_original:Persona
                    usuario_original:Usuario
                    u_t_r_original:UsuarioTieneRol
                    rol_original:Rol
                    for P,U,UTR in consulta_usuario_tiene_rol_original:
                        persona_original=P
                        usuario_original=U
                        u_t_r_original=UTR
                        
                        # print("-------------------***********-------------")
                        # print(P)
                        # print(U)
                        # print(UTR)
                        # print("----------------------********************-----------")
                        
                    persona_copia=Persona(
                        ci=persona_original.ci,
                        nombres=persona_original.nombres,
                        paterno=persona_original.paterno,
                        materno=persona_original.materno,
                        genero=persona_original.genero,
                        celular=persona_original.celular,

                        esta_eliminado=True,
                        fecha_registro=fecha_de_registro,
                        esta_modificado=persona_original.esta_modificado,
                        registrador_id=id_usuario_actual_que_elimina,
                        registro_id=persona_original.id
                    )
                    
                    sesion.add(persona_copia)
                    
                    #modificacmos las objetos originales
                    # persona_original.ci=data['ci']
                    # persona_original.nombres=data['nombre']
                    # persona_original.paterno=data['paterno']
                    # persona_original.materno=data['materno']
                    # persona_original.celular=data['celular']

                    persona_original.esta_eliminado=True
                    persona_original.fecha_registro=fecha_de_registro
                    persona_original.esta_modificado=True
                    persona_original.registrador_id=id_usuario_actual_que_elimina
                    
                    
                    sesion.add(persona_original)
                    sesion.commit()
                    sesion.refresh(persona_original)
                    
                    usuario_original.esta_eliminado=True
                    sesion.add(usuario_original)
                    sesion.commit()
                    sesion.refresh(usuario_original)

                    u_t_r_copia=UsuarioTieneRol(
                        usuario_id=u_t_r_original.usuario_id,
                        rol_id=u_t_r_original.rol_id,

                        esta_eliminado=True,
                        fecha_registro=fecha_de_registro,
                        esta_modificado=u_t_r_original.esta_modificado,
                        registrador_id=id_usuario_actual_que_elimina,
                        registro_id=u_t_r_original.id
                    )

                    sesion.add(u_t_r_copia)
                    
                    #print("modificar usuario tiene rol")
                    #modificar usuario tiene rol
                    # tipo_de_usuario_actualizado=data['tipo_u']
                    # tipo_de_usuario_actualizado=str(tipo_de_usuario_actualizado).lower()
                    # print("",tipo_de_usuario_actualizado)
                    # nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario==f'{tipo_de_usuario_actualizado}')).first()
                    # print("------                            1111111")
                    # print(nuevo_rol)
                    # u_t_r_original.rol_id=nuevo_rol.id

                    u_t_r_original.esta_eliminado=True
                    u_t_r_original.fecha_registro=fecha_de_registro
                    u_t_r_original.esta_modificado=True
                    u_t_r_original.registrador_id=id_usuario_actual_que_elimina

                    sesion.add(u_t_r_original)
                    sesion.commit()
                    sesion.refresh(u_t_r_original)

                return rx.redirect("/panel")
            except BaseException as be:
                self.error_update_user=True
                print(" hubo error al editar usuario      ",be.args)
                #self.error=str(be.args)
                
            #finally:
                #UserState.get_all_user
        #await self.handlenotify()

    ###########################  desbloquear usaurio
            
    @rx.event(background=True)
    async def desbloquear_usuario_en_pruebas(self, correo: str,usuario_actual:PersonaUsuarioRol):
        """Elimina un usuario."""
        id_usuario_actual_que_desbloquea=usuario_actual.id_usuario
        #print(f"se va a eliminar al usuario  con correo : {correo} el id queelimina es : {id_usuario_actual_que_desbloquea}")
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
                    consulta = select(Persona,Usuario,UsuarioTieneRol).where(and_(
                                                                    Usuario.id==UsuarioTieneRol.usuario_id
                                                                    ,Persona.id==Usuario.persona_id
                                                                    ,or_(Persona.esta_eliminado==False ,Persona.registro_id==None)
                                                                     ,UsuarioTieneRol.rol_id==Rol.id
                                                                     ,or_(UsuarioTieneRol.esta_eliminado==False, UsuarioTieneRol.registro_id==None)
                                                                     #,(Usuario.esta_eliminado==False)
                                                                     ,Usuario.correo==correo))
                    consulta_usuario_tiene_rol_original = sesion.exec(consulta).all()
                                        
                    fecha_de_registro=datetime.now()
                    # print(f"fecha de registro  de desbloqueo : {fecha_de_registro}")
                    # print(" id_usuario_actual_que_desbloquea :",id_usuario_actual_que_desbloquea)
                    persona_original:Persona
                    usuario_original:Usuario
                    u_t_r_original:UsuarioTieneRol
                    rol_original:Rol
                    for P,U,UTR in consulta_usuario_tiene_rol_original:
                        persona_original=P
                        usuario_original=U
                        u_t_r_original=UTR
                        
                        # print("-------------------***********-------------")
                        # print(P)
                        # print(U)
                        # print(UTR)
                        # print("----------------------********************-----------")
                        
                    persona_copia=Persona(
                        ci=persona_original.ci,
                        nombres=persona_original.nombres,
                        paterno=persona_original.paterno,
                        materno=persona_original.materno,
                        genero=persona_original.genero,
                        celular=persona_original.celular,

                        esta_eliminado=True,
                        fecha_registro=fecha_de_registro,
                        esta_modificado=persona_original.esta_modificado,
                        registrador_id=id_usuario_actual_que_desbloquea,
                        registro_id=persona_original.id
                    )
                    
                    sesion.add(persona_copia)
                    
                    #modificacmos las objetos originales
                    # persona_original.ci=data['ci']
                    # persona_original.nombres=data['nombre']
                    # persona_original.paterno=data['paterno']
                    # persona_original.materno=data['materno']
                    # persona_original.celular=data['celular']

                    persona_original.esta_eliminado=False##### se desbloque a la persona
                    persona_original.fecha_registro=fecha_de_registro
                    persona_original.esta_modificado=True
                    persona_original.registrador_id=id_usuario_actual_que_desbloquea
                    
                    
                    sesion.add(persona_original)
                    sesion.commit()
                    sesion.refresh(persona_original)
                    
                    usuario_original.esta_eliminado=False##### se desbloque al usario
                    sesion.add(usuario_original)
                    sesion.commit()
                    sesion.refresh(usuario_original)

                    u_t_r_copia=UsuarioTieneRol(
                        usuario_id=u_t_r_original.usuario_id,
                        rol_id=u_t_r_original.rol_id,

                        esta_eliminado=True,
                        fecha_registro=fecha_de_registro,
                        esta_modificado=u_t_r_original.esta_modificado,
                        registrador_id=id_usuario_actual_que_desbloquea,
                        registro_id=u_t_r_original.id
                    )

                    sesion.add(u_t_r_copia)
                    
                    #print("modificar usuario tiene rol")
                    #modificar usuario tiene rol
                    # tipo_de_usuario_actualizado=data['tipo_u']
                    # tipo_de_usuario_actualizado=str(tipo_de_usuario_actualizado).lower()
                    # print("",tipo_de_usuario_actualizado)
                    # nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario==f'{tipo_de_usuario_actualizado}')).first()
                    # print("------                            1111111")
                    # print(nuevo_rol)
                    # u_t_r_original.rol_id=nuevo_rol.id

                    u_t_r_original.esta_eliminado=False ##### se desbloque al usarioTieneRol
                    u_t_r_original.fecha_registro=fecha_de_registro
                    u_t_r_original.esta_modificado=True
                    u_t_r_original.registrador_id=id_usuario_actual_que_desbloquea

                    sesion.add(u_t_r_original)
                    sesion.commit()
                    sesion.refresh(u_t_r_original)

                return rx.redirect("/panel")
            except BaseException as be:
                self.error_update_user=True
                print(" hubo error al editar usuario      ",be.args)
                #self.error=str(be.args)
                
            #finally:
                #UserState.get_all_user
        #await self.handlenotify()

    

    @rx.event
    async def pagina_siguiente(self):
        """Avanza a la siguiente página."""
        if self.pagina_actual < self.total_paginas:
            self.pagina_actual += 1
            await self.cargar_usuarios()
    
    @rx.event
    async def pagina_anterior(self):
        """Retrocede a la página anterior."""
        if self.pagina_actual > 1:
            self.pagina_actual -= 1
            await self.cargar_usuarios()


##############################################

