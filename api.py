import requests
from conexion_bd import ConexionBD

def buscar_ind(usuario_actual):

    # Lista de indicadores permitidos para consultar en la API
    indicadores_permitidos = ["dolar", "euro", "uf", "utm", "ipc"]

    # Solicita al usuario el indicador que desea consultar
    indicador = input(
        "Ingrese indicador (dolar, euro, uf, utm, ipc): "
    ).lower().strip()

    if indicador not in indicadores_permitidos:
        print("Error: indicador no permitido.")
        print("Solo puede consultar: dolar, euro, uf, utm e ipc.")
        return

    # Construye la URL según el indicador seleccionado
    url = f"https://findic.cl/api/{indicador}"

    try:
        # Realiza la consulta a la API Findic
        respuesta = requests.get(url, timeout=5)
        respuesta.raise_for_status()

        datos = respuesta.json()

        # Extrae los datos principales devueltos por la API
        codigo = datos["codigo"]
        nombre = datos["nombre"]
        unidad = datos["unidad_medida"]
        valor = datos["serie"][0]["valor"]
        fecha = datos["serie"][0]["fecha"]

        print("============================================")
        print("Código:", codigo)
        print("Nombre:", nombre)
        print("Unidad:", unidad)
        print("Valor:", valor)
        print("Fecha:", fecha)

        # Guarda la consulta realizada en la base de datos Oracle
        bd = ConexionBD()
        bd.guardar_indicador(
            codigo,
            nombre,
            unidad,
            valor,
            fecha,
            usuario_actual
        )

    except requests.exceptions.Timeout:
        print("Error: tiempo de espera agotado.")

    except requests.exceptions.HTTPError:
        print("Error HTTP:", respuesta.status_code)

    except requests.exceptions.RequestException:
        print("Error de conexión con la API.")

    except KeyError:
        print("La API devolvió datos incompletos.")

    except ValueError:
        print("Error al procesar los datos.")

    except Exception as e:
        print("Error:", e)