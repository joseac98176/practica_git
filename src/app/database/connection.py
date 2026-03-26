from os import name
from xmlrpc.client import ProtocolError

import mysql.connector
from config import Config

def get_connection ():
    return mysql.connector.connect(
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        name=Config.DB_NAME
    )
