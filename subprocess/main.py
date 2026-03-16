# Importa el módulo subprocess, que permite ejecutar programas o comandos externos
import subprocess

# Importa el módulo sys, que da acceso a variables y funciones del sistema
import sys

# subprocess.run ejecuta un comando en el sistema
resultado = subprocess.run([
    
    # sys.executable contiene la ruta del intérprete de Python que está ejecutando este script
    # Es decir, se vuelve a llamar a Python desde el propio programa
    sys.executable,
    
    # "-c" le dice a Python que ejecute el código que se pasa como texto
    "-c",
    
    # Este es el código que se ejecutará en el nuevo proceso de Python
    # En este caso simplemente imprime "hello world"
    "print('hello world')"

])

# El resultado de la ejecución se guarda en la variable "resultado"
# Este objeto contiene información como el código de salida del proceso