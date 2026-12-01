
import sys
import funciones as f
import excepciones as e


argumentos = sys.argv
# MAIN.PY 
# MAIN.PY LUCAS
# MAIN.PY LUCAS FÍSICA

if len(argumentos) == 1:
    
    print("LLamaría a la función/es encargadas del funcionamiento1")
elif len(argumentos) == 3:
    print("Llamaría a las funciones del comportamiento 2")
    nombre = argumentos[1]
    apellido = argumentos[2]
    nombre_completo = nombre + " " + apellido
    print(f"El nombre de este alumno es: {nombre_completo}")
elif len(argumentos) > 3:
    nombre = argumentos[1]
    apellido = argumentos[2]
    nombre_completo = nombre + " " + apellido
    
    info_carrera = argumentos[3:]
    
    
    print(f"La info de la carrera es: {info_carrera} y el alumno es: {nombre_completo}")
    
    