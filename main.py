from api import *
from conexion_bd import *
from login import *

# Almacena el usuario autenticado en la sesión actual
usuario_actual = None

# Menú de autenticación del sistema
while True:

    print("============================================")
    print("         Login al sistema Ecotech")
    print("============================================")

    opcion = input(
        "1. Iniciar Sesión\n"
        "2. Registrar Usuario\n"
        "3. Salir\n"
        "Seleccione una opción: "
    )

    # Crea una instancia de la clase Login
    login = Login()

    if opcion == "1":

        usuario_actual = login.iniciar_sesion()

        # Solo permite continuar si el login fue exitoso
        if usuario_actual:
            break

    elif opcion == "2":

        usuario = input("Usuario: ").strip()
        password = input("Contraseña: ").strip()

        login.registrar_usuario(usuario, password)

    elif opcion == "3":
        exit()

    else:
        print("Opción inválida")

# Menú principal del sistema
while True:

    print("============================================")
    print("               SISTEMA ECOTECH")
    print("       Indicadores economicos de Chile")
    print("\n============= MENÚ PRINCIPAL =============")

    print("1. Consultar indicador economico")
    print("2. Ver historial de consultas de indicadores")
    print("3. Buscar consulta especifica en el historial")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    print("============================================")

    # Consulta un indicador económico en la API
    if opcion == "1":
        buscar_ind(usuario_actual)

    # Muestra todas las consultas almacenadas
    elif opcion == "2":
        bd = ConexionBD()
        bd.ver_historial()

    # Busca una consulta específica mediante ID
    elif opcion == "3":
        bd = ConexionBD()
        bd.buscar_ind_guardado()

    elif opcion == "4":
        break

    else:
        print("Opción inválida.")