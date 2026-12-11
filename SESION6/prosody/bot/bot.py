# coding: utf-8
from slixmpp import ClientXMPP
from getpass import getpass
import ssl
import logging


class MiBot(ClientXMPP):

    def __init__(self, jid, clave):
        super().__init__(jid, clave)

        self.add_event_handler("session_start", self.callback_para_session_start)
        self.add_event_handler("message", self.callback_para_message)

        self.add_event_handler("chatstate_composing", self.callback_composing)
        self.add_event_handler("chatstate_paused", self.callback_paused)
        self.add_event_handler("chatstate_active", self.callback_active)
        self.add_event_handler("chatstate_inactive", self.callback_inactive)

    async def callback_para_session_start(self, evento):
        self.send_presence()
        await self.get_roster()

    async def callback_para_message(self, evento):
        print(f"Recibido un mensaje de tipo {evento['type']} desde {evento['from']}")
        print(f"Que dice: {evento['body']}")

        if evento["type"] == "chat" and evento["body"]:
            cuerpo = evento["body"]

            if cuerpo.startswith("="):
                try:
                    resultado = eval(cuerpo[1:], {"__builtins__": {}}, {})
                    respuesta = str(resultado)
                except Exception:
                    respuesta = "Error en la expresión"
            else:
                respuesta = "¿%s?" % cuerpo

            msg = self.Message()
            msg["to"] = evento["from"]
            msg["type"] = "chat"
            msg["body"] = respuesta
            msg["chat_state"] = "active"
            msg.send()

    async def callback_composing(self, evento):
        print(f"{evento['from'].bare} está escribiendo...")

    async def callback_paused(self, evento):
        print(f"{evento['from'].bare} ha parado de escribir")

    async def callback_active(self, evento):
        print(f"{evento['from'].bare} está activo")

    async def callback_inactive(self, evento):
        print(f"{evento['from'].bare} está inactivo")


# Programa principal
jid = input("Introduce el JID del bot: ")
clave = getpass("Introduce la contraseña: ")
ip = input("Introduce la IP del servidor: ")
puerto = 5222

cliente = MiBot(jid, clave)
cliente.register_plugin("xep_0085")

# Configuración SSL para el entorno de prácticas
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE
cliente.ssl_context = ssl_context

logging.basicConfig(level=logging.INFO,
                    format='%(levelname)-8s %(message)s')

cliente.connect((ip, puerto))
cliente.process(forever=True)