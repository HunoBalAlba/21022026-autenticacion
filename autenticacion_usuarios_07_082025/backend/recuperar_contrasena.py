import reflex as rx
import math
#import os
#from dotenv import load_dotenv
import re
#load_dotenv()



from sqlmodel import Relationship,Field, create_engine, Session,select,and_
from datetime import datetime, timedelta
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from uuid import UUID, uuid4

import asyncio
#########################################################################
import uuid
from datetime import datetime
import sqlmodel
import reflex as rx
from typing import Optional, List

from ..models.modelos_db import Persona,Usuario,UsuarioTieneRol,Rol,TokenRecuperacion,RecuperarCrearCuenta

from ..backend.conexion import engine

from rxconfig import config
TIMER_SECONDS = config.TOKEN_EXPIRATION_SECONDS_SEND_EMAIL
nombre_apk=config.app_name

SMTP_SERVER=config.SMTP_SERVER
SMTP_PORT=config.SMTP_PORT
EMAIL_SENDER=config.EMAIL_SENDER
EMAIL_PASSWORD=config.EMAIL_PASSWORD
#engine = create_engine(f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}")
#TIMER_SECONDS = int(os.getenv('TOKEN_EXPIRATION_SECONDS', '59'))

# EstadoRecuperacion principal
class EstadoRecuperacion(rx.State):
    """Estado de la aplicación de recuperación de contraseña."""
    # Variables de estado
    correo: str = ""
    token: str = ""
    nueva_contrasena: str = ""
    confirmar_contrasena: str = ""
    mensaje_error: str = ""
    mensaje_exito: str = ""
    token_enviado: bool = False
    token_verificado: bool = False
    tiempo_restante: int = 0

    mensaje_exito_cuenta_creada: bool =False
    mensaje_exito_contrasena_actualizada: bool = False

    mensaje_token_enviado=""

    enviando_correo:bool=False
    mensaje_proceso: str = ""



    """El estado del cronómetro."""
    time_remaining: timedelta = timedelta(seconds=TIMER_SECONDS)
    is_running: bool = False
    _task_running: bool = False
    total_time: int = TIMER_SECONDS

    recuperar_contrasena: bool=False

    """ variables para controlar los formularios"""
    form_login:bool=True
    form_registrar:bool=False
    form_recuperar_contrasena:bool=False

    def habilitar_form_login(self):
        self.form_login=True
        self.form_registrar=False
        self.form_recuperar_contrasena=False
        self.reset_state()
    def habilitar_form_registrar(self):
        self.form_login=False
        self.form_registrar=True
        self.form_recuperar_contrasena=False
        self.reset_state()
    def habilitar_form_recuperar_contrasena(self):
        self.form_login=False
        self.form_registrar=False
        self.form_recuperar_contrasena=True
        self.reset_state()



    def enviar_correo(self, correo: str, token: str)->bool:
        """Envía el correo con el token de recuperación."""
        try:
            # Configuración SMTP desde variables de entorno
            servidor_smtp = SMTP_SERVER
            puerto_smtp = SMTP_PORT
            correo_emisor = EMAIL_SENDER
            contrasena = EMAIL_PASSWORD

            # Crear mensaje
            mensaje = MIMEMultipart('alternative')
            mensaje["From"] = correo_emisor
            mensaje["To"] = correo
            mensaje["Subject"] = "Código de recuperación de contraseña"

            # HTML con estilos modernos
            html = f"""
                <html>
                <head>
                    <style>
                        body {{
                            font-family: Arial, sans-serif;
                            line-height: 1.6;
                            color: #333333;
                            max-width: 600px;
                            margin: 0 auto;
                            padding: 20px;
                        }}
                        .container {{
                            background-color: #ffffff;
                            border-radius: 10px;
                            padding: 30px;
                            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
                        }}
                        .header {{
                            text-align: center;
                            margin-bottom: 30px;
                        }}
                        .institution-name {{
                            font-size: 48px;
                            font-weight: bold;
                            color: #1a365d;
                            margin-bottom: 10px;
                        }}
                        .institution-description {{
                            font-size: 16px;
                            color: #4a5568;
                            margin-bottom: 20px;
                            line-height: 1.4;
                        }}
                        .token {{
                            font-size: 36px;
                            font-weight: bold;
                            text-align: center;
                            color: #2b6cb0;
                            padding: 20px;
                            background-color: #ebf8ff;
                            border-radius: 8px;
                            margin: 20px 0;
                            letter-spacing: 5px;
                        }}
                        .footer {{
                            text-align: center;
                            color: #666666;
                            font-size: 12px;
                            margin-top: 30px;
                        }}
                    </style>
                </head>
                <body>
                    <div class="container">
                        <div class="header">
                            <div class="institution-name">LASIN</div>
                            <div class="institution-description">
                                Plataforma de Seguimiento Académico del Laboratorio Superior de Informática (LASIN)
                            </div>
                        </div>
                        
                        <p>Hola,</p>
                        
                        <p>Has solicitado un código para {self.mensaje_token_enviado}. Aquí está tu código de verificación:</p>
                        
                        <div class="token">
                            {token}
                        </div>
                        
                        <p>Este código expirará en {TIMER_SECONDS} segundos por razones de seguridad.</p>
                        
                        <p>Si no has solicitado este código, puedes ignorar este correo.</p>
                        
                        <div class="footer">
                            <p>Este es un correo automático, por favor no respondas a este mensaje.</p>
                            <p>© 2025 LASIN. Todos los derechos reservados.</p>
                        </div>
                    </div>
                </body>
                </html>
                """
            # Versión texto plano como alternativa
            texto = f"""
            Recuperación de Contraseña

            Tu código de verificación es: {token}

            Este código expirará en 10 minutos.

            Si no has solicitado este código, puedes ignorar este correo.
            """

            # Adjuntar ambas versiones
            #parte_texto = MIMEText(texto, 'plain')
            parte_html = MIMEText(html, 'html')

            #mensaje.attach(parte_texto)
            mensaje.attach(parte_html)

            # Enviar correo
            with smtplib.SMTP(servidor_smtp, puerto_smtp) as servidor:
                servidor.starttls()
                servidor.login(correo_emisor, contrasena)
                servidor.send_message(mensaje)
                print(f"***********   envio de correo *******  Se ha enviado un token al correo: {correo}")
                return True

        except Exception as e:
            print(f"Error al enviar el correo: {str(e)}")
            return False

    @rx.event(background=True)
    async def enviar_token_recuperacion(self):
        #self.correo=self.correo.strip()
        """Genera y envía el token de recuperación."""
        async with self:
            self.correo=self.correo.strip()
            self.enviando_correo = True
            self.mensaje_proceso = "Enviando código de verificación..."

            # Iniciar el temporizador cuando se envía el token
            self.time_remaining = timedelta(seconds=TIMER_SECONDS)
            self.is_running = True

        try:
            #Verificar formato del correo
            if not self._validar_formato_correo(self.correo):
                async with self:
                    self.mensaje_error = "Formato de correo inválido"
                    self.enviando_correo = False
                    self.is_running = False
                    self.reset_state()
                yield rx.toast.error(f"{self.mensaje_error}")

            with Session(engine) as sesion:
                # Verificar Usuario
                print("veificando si existen")

                results = sesion.query(Usuario).filter(
                    Usuario.correo == self.correo
                ).first()

                
                if not results:
                    async with self:
                        self.enviando_correo = False
                        self.mensaje_error = "Correo no encontrado en la base de datos"
                        yield rx.toast.error(f"{self.mensaje_error}")
                        
                        return
                    
                # uu_tt=Usuario()
                # uuuu=Usuario()
                # for usuario_temp, uu in results:
                #     uu_tt=usuario_temp
                #     uuuu=uu
                #     print("usuario_temp :", usuario_temp, "usuario :", uu)
                #usuario = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
                #usuario.contrasena = self.nueva_contrasena  # Aquí deberías hashear la contraseña




                usuarioo = results
                #usuarioo=uu_tt
                
                async with self:
                    self.mensaje_token_enviado="recuperar tu contraseña"

                token = ''.join(random.choices('0123456789', k=6))
                segundos_expiracion = int(TIMER_SECONDS)
                expiracion = datetime.now() + timedelta(seconds=segundos_expiracion)

                #expiracion = datetime.now() + timedelta(minutes=5)
                

                token_recuperacion = TokenRecuperacion(
                    #usuario_id=usuarioo.id,
                    token=token,
                    fecha_creacion=datetime.now(),
                    fecha_expiracion=expiracion,
                    usado=False
                )
                sesion.add(token_recuperacion)
                sesion.commit()
                print(f"tokennnnnnnnnnnnnn :   {token}")
###############------------------------------------------------------------------------------------------------------------------------------------------------------------
                token_rec = sesion.query(TokenRecuperacion).where(and_(TokenRecuperacion.token == token , TokenRecuperacion.usado==False)
                ).first()
                recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuarioo.id,token_recuperacion_id=token_rec.id)
                sesion.add(recuperar_cuenta)
                sesion.commit()
                # Simular delay para mejor UX
                await asyncio.sleep(1)

                if self.enviar_correo(self.correo, token):
                    print("correo enviado")
                else:
                    print(f"error al enviar el token al correo : {self.correo}")
                async with self:
                    self.token_enviado = True
                    self.mensaje_exito = "Token enviado al correo"
                    yield rx.toast.success(f"{self.mensaje_exito}")
                    yield EstadoRecuperacion.update_timer  # Iniciar el temporizador

        except Exception as e:
            async with self:
                self.is_running = False
                self.reset_state()
                self.mensaje_error = "Error al enviar correo"
                yield rx.toast.error(f"{self.mensaje_error}")
                
        finally:
            async with self:
                self.enviando_correo = False
                self.mensaje_proceso = ""


################################################################

    @rx.event(background=True)
    async def update_timer(self):
        """Actualiza el cronómetro cada segundo."""
        # Verificar el EstadoRecuperacion inicial fuera del contexto
        async with self:
            if not self.is_running:
                self._task_running = False
                return
            self._task_running = True

        while True:
            # Realizar la verificación del tiempo fuera del contexto
            should_stop = False
            async with self:
                if not self.is_running or self.time_remaining.total_seconds() <= 0:
                    should_stop = True
                    self._task_running = False
                    if self.time_remaining.total_seconds() <= 0:
                        self.token_enviado = False
                        if not self.token_verificado:
                            self.reset_state()
                            yield rx.toast.warning("¡Código expirado! Solicite uno nuevo.")
                    break

                # Actualizar el tiempo
                self.time_remaining -= timedelta(seconds=1)

            # Esperar fuera del contexto
            await asyncio.sleep(1)

    @rx.event(background=True)
    async def start_timer(self):
        """Inicia el temporizador."""
        async with self:
            if not self.is_running:
                self.is_running = True
                self.time_remaining = timedelta(seconds=TIMER_SECONDS)
                return EstadoRecuperacion.update_timer

###########################################################################    registro con envio de token a email          ###########################
    @rx.event(background=True)
    async def registrar_enviar_token_verificacion(self):
        
        """Genera y envía el token de verificacion para el registro."""
        # Leer EstadoRecuperacions necesarios dentro del contexto
        async with self:
            self.correo=self.correo.strip()
            self.enviando_correo = True
            self.mensaje_proceso = "Verificando correo..."
            correo_actual = self.correo  # Capturar el correo actual
        
        try:
            with Session(engine) as sesion:
                # Verificaciones fuera del contexto
                usuario_existente = sesion.query(Usuario).filter(
                    Usuario.correo == correo_actual
                ).first()

                if usuario_existente:
                    async with self:
                        self.mensaje_error = "El correo ya está registrado"
                        self.enviando_correo = False
                    return rx.toast.error("El correo ya está registrado")
                
                #Verificar formato del correo
                if not self._validar_formato_correo(self.correo):
                    async with self:
                        self.mensaje_error = "Formato de correo inválido"
                        self.enviando_correo = False
                    return rx.toast.error(f"{self.mensaje_error}")

                # Generar token y procesar
                token = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', k=6))
                async with self:
                    self.mensaje_token_enviado="crear una cuenta"
                segundos_expiracion = int(TIMER_SECONDS)
                expiracion = datetime.now() + timedelta(seconds=segundos_expiracion)
                print(token)
                # Enviar correo fuera del contexto
                envio_exitoso = await self._enviar_correo_verificacion(correo_actual, token, expiracion)
                
                if not envio_exitoso:
                    async with self:
                        self.enviando_correo = False
                        self.mensaje_error = "Error al enviar el correo"
                        print(self.mensaje_error)
                    return rx.toast.error("Error al enviar el correo")

        except Exception as e:
            print(f"Error: {str(e)}")
            async with self:
                self.token_enviado = False
                self.mensaje_error = "Error al procesar la solicitud"
                print(self.mensaje_error)
                self.enviando_correo = False
            return rx.toast.error("Error al procesar la solicitud")

        # Actualizar EstadoRecuperacion final
        async with self:
            self.enviando_correo = False
            self.mensaje_proceso = ""
            return EstadoRecuperacion.start_timer
######################################################################################################################


            
    def _validar_formato_correo(self, correo: str) -> bool:
        """Valida el formato del correo electrónico."""
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(patron, correo))

    async def _enviar_correo_verificacion(self, correo: str, token: str, expiracion:datetime):
        """Envía el correo de verificación."""
        if self.enviar_correo(self.correo, token):
            #async with self:
                # Iniciar el temporizador cuando se envía el token
                #self.time_remaining = timedelta(seconds=TIMER_SECONDS)
                #self.is_running = True
                #self.update_timer  # Iniciar el temporizador

            try:
                with Session(engine) as sesion:

                    # perona_nueva=Persona(ci=self.correo,nombres="Nombres",paterno="Paterno",materno="Materno",genero="Sin definir")
                    # sesion.add(perona_nueva)
                    # persona_reciente = sesion.query(Persona).filter(Persona.ci == self.correo).first()
                    
                    
                    # usuario_Nuevo=Usuario(tipo_usuario="Estudiante", persona_id=persona_reciente.id,correo=self.correo,contrasena="contrasena",esta_activo=True)
                    # sesion.add(usuario_Nuevo)
                    # sesion.commit()

                    # # asignando id de quien modifico el tipo de usuario

                    # usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
                    # usuario_reciente.administrador_id=usuario_reciente.id
                    # ### guardando token de verificacion
                    token_verificacion = TokenRecuperacion(
                        #usuario_id=usuario_reciente.id,
                        token=token,
                        fecha_creacion=datetime.now(),
                        fecha_expiracion=expiracion,
                        usado=False
                    )
                    #sesion.add(usuario_reciente)
                    sesion.add(token_verificacion)
                    sesion.commit()
                    #sesion.refresh(usuario_reciente)
                    
                    
                    # Crear token de verificación
                    

                    async with self:
                        self.token_enviado = True
                        self.mensaje_exito = "Se ha enviado un código de verificación a tu correo"
                        
                    return rx.toast.success(f"{self.mensaje_exito}")

            except Exception as e:
                print(f"error: {str(e)}")
                async with self:
                    self.token_enviado = False 
                    self.mensaje_error = "Error al procesar la solicitud"
                return rx.toast.error(f"{self.mensaje_error}")
        else:
            async with self:
                self.is_running = False
        
        await asyncio.sleep(1)  # Simulación de envío

    @rx.event
    async def verificar_token(self):
        """Verifica si el token ingresado es válido."""
        with Session(engine) as sesion:
            registro_token = (
                sesion.query(TokenRecuperacion)
                .join(RecuperarCrearCuenta)
                .filter(RecuperarCrearCuenta.token_recuperacion_id == TokenRecuperacion.id)
                .filter(TokenRecuperacion.token == self.token)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            # recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuarioo.id,token_recuperacion_id=token_rec.id)

            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            


            if not registro_token:
                print("token invalido")
                self.mensaje_error = "Token inválido"
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            if datetime.now() > registro_token.fecha_expiracion:

                self.mensaje_error = "Token expirado"
                
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            self.token_verificado = True
            #self._task_running = False
            #async with self:
            
            self.is_running = False
            self._task_running = False
            #self.reset_state()
            print("Token verificado correctamente")
            self.mensaje_exito = "Token verificado correctamente"
            yield rx.toast.success(f"{self.mensaje_exito}")
    
    @rx.event
    async def verificar_token_registro_cuenta(self):
        """Verifica si el token ingresado es válido."""
        with Session(engine) as sesion:
            registro_token = (
                sesion.query(TokenRecuperacion)
                #.join(RecuperarCrearCuenta)
                #.filter(RecuperarCrearCuenta.token_recuperacion_id == TokenRecuperacion.id)
                .filter(TokenRecuperacion.token == self.token)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            # recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuarioo.id,token_recuperacion_id=token_rec.id)

            # token_rec = sesion.query(TokenRecuperacion).filter(and_(TokenRecuperacion.token == token , TokenRecuperacion.fecha_expiracion==expiracion)
            #     ).first()
            


            if not registro_token:
                print("token invalido")
                self.mensaje_error = "Token inválido"
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            if datetime.now() > registro_token.fecha_expiracion:

                self.mensaje_error = "Token expirado"
                
                yield rx.toast.error(f"{self.mensaje_error}")
                return

            self.token_verificado = True
            #self._task_running = False
            #async with self:
            
            self.is_running = False
            self._task_running = False
            #self.reset_state()
            print("Token verificado correctamente")
            self.mensaje_exito = "Token verificado correctamente"
            yield rx.toast.success(f"{self.mensaje_exito}")

    @rx.event
    async def cambiar_contrasena(self):
        """Cambia la contraseña del Usuario."""
        if self.nueva_contrasena != self.confirmar_contrasena:
            self.mensaje_error = "Las contraseñas no coinciden"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        if len(self.nueva_contrasena) < 8:
            self.mensaje_error = "La contraseña debe tener al menos 8 caracteres"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        with Session(engine) as sesion:
            usuario = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
            usuario.contrasena =Usuario.hashear_contrasena(
                                            self.nueva_contrasena
                                        )  # Aquí deberías hashear la contraseña

            # Marcar token como usado
            registro_token = (
                sesion.query(TokenRecuperacion)
                .join(RecuperarCrearCuenta)
                .filter(RecuperarCrearCuenta.usuario_id == usuario.id)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            registro_token.usado = True
            sesion.add(usuario)
            sesion.add(registro_token)  
            sesion.commit()
            sesion.refresh(registro_token)

            print(f"  usuario: {self.correo}     token actualizado: {self.token}")
            print("Contraseña actualizada exitosamente")
            self.mensaje_exito_contrasena_actualizada = True
            #await asyncio.sleep(1)
            self.habilitar_form_login()
            yield rx.toast.success("Contraseña actualizada exitosamente")
            
            #yield rx.redirect("/login")

    @rx.event
    async def crear_contrasena(self):
        """Cambia la contraseña del Usuario."""
        if self.nueva_contrasena != self.confirmar_contrasena:
            self.mensaje_error = "Las contraseñas no coinciden"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        if len(self.nueva_contrasena) < 8:
            self.mensaje_error = "La contraseña debe tener al menos 8 caracteres"
            yield rx.toast.error(f"{self.mensaje_error}")
            return

        with Session(engine) as sesion:

            ####################################


            perona_nueva=Persona(ci=self.correo
                                 ,nombres="Nombres"
                                 ,paterno="Paterno"
                                 ,materno="Materno"
                                 ,genero="Sin definir"
                                 # detalles de registro
                                 ,esta_eliminado=False
                                 ,fecha_registro=datetime.now()
                                 ,esta_modificado=False
                                 ,registrador_id=None
                                 ,registro_id=None
                                 )
            sesion.add(perona_nueva)
            persona_reciente = sesion.query(Persona).filter(Persona.ci == self.correo).first()
            persona_reciente.ci=""
                    
            usuario_Nuevo=Usuario(foto_perfil=None
                                  , persona_id=persona_reciente.id
                                  ,correo=self.correo
                                  ,contrasena=Usuario.hashear_contrasena(
                                            self.nueva_contrasena
                                        )
                                  ,esta_activo=True
                                  #######  detalles de registrto
                                  ,esta_eliminado=False
                                  ,fecha_registro=datetime.now()
                                  ,esta_modificado=False
                                  ,registrador_id=None
                                  ,registro_id=None)
            sesion.add(usuario_Nuevo)
            sesion.commit()

                    # asignando id de quien modifico el tipo de usuario

            usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
            usuario_reciente.registrador_id=usuario_reciente.id
            persona_reciente.ci=""
            persona_reciente.registrador_id=usuario_reciente.id

            #asignando rol a usuario
            nuevo_rol=sesion.exec(select(Rol).where(Rol.tipo_usuario=='estudiante')).first()
            print("mostrando nuevo rol ")
            print(nuevo_rol)
            nueva_asignacion=UsuarioTieneRol(usuario_id=usuario_reciente.id,rol_id=nuevo_rol.id)
            sesion.add(nueva_asignacion)
            # Marcar token como usado
            registro_token = (
                sesion.query(TokenRecuperacion)
                #.join(RecuperarCrearCuenta)
                .filter(TokenRecuperacion.token == self.token)
                .filter(TokenRecuperacion.usado == False)
                .first()
            )
            recuperar_cuenta=RecuperarCrearCuenta(usuario_id=usuario_reciente.id,token_recuperacion_id=registro_token.id)

            registro_token.usado = True
            sesion.add(recuperar_cuenta)
            sesion.add(persona_reciente)            
            sesion.add(usuario_reciente)
            sesion.add(registro_token)
            sesion.commit()
            sesion.refresh(usuario_reciente)
            sesion.refresh(persona_reciente)
            
            print(f"  usuario: {self.correo}     token : {self.token}")
            
            #self.mensaje_exito = "Felicidades!. Se a creado la cuenta exitosamente"
            self.mensaje_exito_cuenta_creada=True
            print(self.mensaje_exito)
            #await asyncio.sleep(1)
            self.habilitar_form_login()
            yield rx.toast.success("Felicidades!. Se a creado la cuenta exitosamente")
            
            #yield rx.redirect("/login")

    def reset_state(self):
        #"""Reinicia el EstadoRecuperacion."""
        self.correo = ""
        self.token = ""
        self.nueva_contrasena = ""
        self.confirmar_contrasena = ""
        self.mensaje_error = ""
        self.mensaje_exito = ""
        self.token_enviado = False
        self.token_verificado = False

        self.enviando_correo=False

        self.is_running = False
        self._task_running = False


        self.mensaje_exito_cuenta_creada=False
        self.mensaje_exito_contrasena_actualizada= False

    @rx.var
    def progress_value(self) -> int:
        return math.ceil((self.time_remaining.total_seconds() / self.total_time) * 100)

    @rx.var
    def format_time(self) -> str:
        seconds = int(self.time_remaining.total_seconds())
        return f"{seconds:02d}"

    @rx.var
    def progress_color(self) -> str:
        percentage = self.progress_value
        if percentage > 60:
            return "green"
        elif percentage > 30:
            return "yellow"
        return "red"



    @rx.event
    def pause_timer(self):
        self.is_running = False

    @rx.event
    def reset_timer(self):
        self.is_running = False
        self.time_remaining = timedelta(seconds=TIMER_SECONDS)


