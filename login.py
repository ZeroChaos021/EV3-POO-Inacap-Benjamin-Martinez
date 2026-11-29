from conexion_bd import ConexionBD
from getpass import getpass
import oracledb
import bcrypt


# Clase encargada del registro y autenticación de usuarios
class Login:

    def registrar_usuario(self, username, password):

        # Valida que los campos no estén vacíos
        if not username or not password:
            print("Usuario y contraseña son obligatorios")
            return False

        # Exige una contraseña mínima de seguridad
        if len(password) < 6:
            print("La contraseña debe tener al menos 6 caracteres")
            return False

        bd = ConexionBD()

        if bd.cursor is None:
            print("No existe conexión a Oracle")
            return False

        try:
            # Genera un hash seguro para almacenar la contraseña
            password_hash = bcrypt.hashpw(
                password.encode("utf-8"),
                bcrypt.gensalt()
            ).decode("utf-8")

            # Inserta el usuario y contraseña cifrada en Oracle
            sql = """
            INSERT INTO usuarios (username, password_hash)
            VALUES (:1, :2)
            """

            bd.cursor.execute(sql, [username, password_hash])
            bd.conexion.commit()

            print(f"Usuario '{username}' registrado correctamente")
            return True

        except oracledb.IntegrityError as e:

            # Evita usuarios duplicados
            if "ORA-00001" in str(e):
                print(f"El usuario '{username}' ya existe")
            else:
                print(f"Error de integridad: {e}")

            return False

        except Exception as e:
            print(f"Error inesperado: {e}")
            return False

        finally:
            try:
                bd.cursor.close()
                bd.conexion.close()
            except Exception:
                pass

    def iniciar_sesion(self):

        username = input("Usuario: ").strip()
        password = getpass("Contraseña: ").strip()

        # Verifica que se ingresen ambos campos
        if not username or not password:
            print("Usuario y contraseña son obligatorios")
            return False

        bd = ConexionBD()

        if bd.cursor is None:
            print("No existe conexión a Oracle")
            return False

        try:
            # Busca el hash almacenado del usuario
            sql = "SELECT password_hash FROM usuarios WHERE username = :1"

            bd.cursor.execute(sql, [username])
            resultado = bd.cursor.fetchone()

            if resultado is None:
                print("Usuario o contraseña incorrectos")
                return False

            password_hash = resultado[0]

            # Compara la contraseña ingresada con el hash guardado
            if bcrypt.checkpw(
                password.encode("utf-8"),
                password_hash.encode("utf-8")
            ):
                print(f"Bienvenido, {username}")
                return username

            print("Usuario o contraseña incorrectos")
            return False

        except Exception as e:
            print(f"Error en login: {e}")
            return False

        finally:
            try:
                bd.cursor.close()
                bd.conexion.close()
            except Exception:
                pass