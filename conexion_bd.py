from pathlib import Path
from dotenv import load_dotenv
import os
import oracledb

# Carga las credenciales desde el archivo db.env
ruta_env = Path(__file__).parent / "db.env"
load_dotenv(ruta_env)

class ConexionBD:

    def __init__(self):
        self.conexion = None
        self.cursor = None

        try:
            # Establece la conexión con Oracle usando variables de entorno
            self.conexion = oracledb.connect(
                user=os.environ.get("DB_USER"),
                password=os.environ.get("DB_PASSWORD"),
                dsn=os.environ.get("DB_DSN")
            )

            self.cursor = self.conexion.cursor()

        except Exception as e:
            print(f"FALLO CRÍTICO - No se pudo conectar a Oracle. {e}")

    def guardar_indicador(self, codigo, nombre, unidad, valor, fecha, usuario):

        # Inserta en la base de datos cada consulta realizada
        sql = """
        INSERT INTO historial_indicadores
        (
            codigo_indicador,
            nombre_indicador,
            unidad_medida,
            valor,
            fecha_indicador,
            usuario_consulta
        )
        VALUES
        (
            :1, :2, :3, :4, :5, :6
        )
        """

        try:
            self.cursor.execute(
                sql,
                [codigo, nombre, unidad, valor, fecha, usuario]
            )

            self.conexion.commit()

        except oracledb.DatabaseError as e:
            self.conexion.rollback()
            print("Error Oracle:", e)

        print("Indicador guardado correctamente.")

    def ver_historial(self):

        if self.cursor is None:
            print("No existe conexión a Oracle")
            return

        # Obtiene todas las consultas almacenadas en el historial
        sql = """
        SELECT id_consulta,
            codigo_indicador,
            nombre_indicador,
            unidad_medida,
            valor,
            fecha_indicador,
            fecha_registro,
            usuario_consulta
        FROM historial_indicadores
        ORDER BY id_consulta
        """

        self.cursor.execute(sql)
        registros = self.cursor.fetchall()

        if len(registros) == 0:
            print("No existen indicadores guardados.")
            return

        print("\n===== HISTORIAL DE INDICADORES =====")

        for fila in registros:
            print(f"\nID: {fila[0]}")
            print(f"Código: {fila[1]}")
            print(f"Nombre: {fila[2]}")
            print(f"Unidad: {fila[3]}")
            print(f"Valor: {fila[4]}")
            print(f"Fecha Indicador: {fila[5]}")
            print(f"Fecha Registro: {fila[6]}")
            print(f"Usuario: {fila[7]}")
            print("-" * 40)

    def buscar_ind_guardado(self):

        if self.cursor is None:
            print("No existe conexión a Oracle")
            return

        # Muestra todas las consultas disponibles para seleccionar una
        sql_lista = """
        SELECT id_consulta, codigo_indicador
        FROM historial_indicadores
        ORDER BY id_consulta
        """

        self.cursor.execute(sql_lista)
        registros = self.cursor.fetchall()

        if len(registros) == 0:
            print("No existen consultas registradas.")
            return

        print("\n===== CONSULTAS DISPONIBLES =====")

        for fila in registros:
            print(f"ID {fila[0]} -> {fila[1]}")

        try:
            id_consulta = int(
                input("\nIngrese el ID de la consulta que desea ver: ")
            )

        except ValueError:
            print("Debe ingresar un número.")
            return

        # Busca una consulta específica mediante su ID
        sql = """
        SELECT
            id_consulta,
            codigo_indicador,
            nombre_indicador,
            unidad_medida,
            valor,
            fecha_indicador,
            fecha_registro,
            usuario_consulta
        FROM historial_indicadores
        WHERE id_consulta = :1
        """

        self.cursor.execute(sql, [id_consulta])

        resultado = self.cursor.fetchone()

        if resultado is None:
            print("No existe una consulta con ese ID.")
            return

        print("\n========== CONSULTA ENCONTRADA ==========")
        print(f"ID: {resultado[0]}")
        print(f"Código: {resultado[1]}")
        print(f"Nombre: {resultado[2]}")
        print(f"Unidad: {resultado[3]}")
        print(f"Valor: {resultado[4]}")
        print(f"Fecha Indicador: {resultado[5]}")
        print(f"Fecha Registro: {resultado[6]}")
        print(f"Usuario: {resultado[7]}")