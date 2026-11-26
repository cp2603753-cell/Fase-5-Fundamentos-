
# PROBLEMA 1 - FASE 5
# Nombre del estudiante: Camilo Pineda Patiño
# Grupo: 213022A
# Programa: Fundamentos de Programación
# Código fuente: Autoría propia
# Clasificacion del compromiso de clientes

# 1. Matriz de sesiones
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 5],
    ["C003", 120, 2],
    ["C004", 150, 6],
    ["C005", 200, 7]
]

# 2. Funcion para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# 3. Generar informe de resulta dos
print("INFORME DE COMPROMISO DE CLIENTES")
print("----------------------------------")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Clasificacion:", clasificacion)
    print("----------------------------------")
