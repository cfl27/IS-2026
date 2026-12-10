import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from comun import HOST, USUARIO, importar_telnetlib, obtener_clave

telnetlib = importar_telnetlib()

clave = obtener_clave()

tn = telnetlib.Telnet(HOST, 23, 10)

# Login
tn.read_until(b"login: ", 10)
tn.write(USUARIO.encode("ascii") + b"\n")

tn.read_until(b"Password: ", 10)
tn.write(clave.encode("ascii") + b"\n")

bienvenida = tn.read_until(b"$", 10)

# Detectar el prompt
prompt = bienvenida.splitlines()[-1].strip()

# Consultar todos los contenedores 
tn.write(b'docker ps -a --format "{{.Names}}|{{.Status}}"\n')

salida = tn.read_until(prompt, 10).decode(
    "ascii",
    errors="replace"
)

print("Contenedores detenidos:")

for linea in salida.splitlines():
    if "|" in linea and not linea.strip().startswith("docker ps"):
        nombre, estado = linea.split("|", 1)

        if not estado.startswith("Up"):
            print(nombre, "-", estado)

tn.write(b"exit\n")
tn.close()