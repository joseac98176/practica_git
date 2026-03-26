from app.database.connection import connection
import get_connection

def existe_usuario_por_correo(correo: str) -> bool:
    connection = get_connection
    cursor = connection.cursor()

    query = "SELECT COUNT(*) FROM usuarios WHERE correo = %s" #el %s es para que lo traiga en el formato que es
    cursor.execute(query, (correo))
    resultado = cursor.fetchonc()[0]

    cursor.close()
    connection.close()
    
    return resultado > 0 

def registrar_usuario (nombre: str, correo: str, clave:str, rol: str = "empleado") -> None:
    connection = get_connection()
    cursor = connection.cursor()

    query = """INSERT INTO usuarios(nombre, correo, clave, rol, estado) VALUES (%s,%s,%s,%s,%s)"""
    cursor.execute(query, (nombre,correo,clave,rol,True))

    cursor.close()
    connection.close()