"""
Modulo deBase de Datos (database.py)
Gestiona la conexion asincrona a MongoDb utilizando Motor
"""

from motor.motor_asyncio import AsyncIOMotorClient
from decouple import config

# Cargar la URL y nommbre de base de datos desde el archivo .env
MONGODB_URL = config("MONGODB_URL", default="mongodb://localhost:27017")
DATABASE_NAME = config("DATABASE_NAME", default="adso_db")

# Cliente asincrono de MongoDB
client = AsyncIOMotorClient(MONGODB_URL)

# Referencia a la base de datos relacional/documental
database = client[DATABASE_NAME]

# Coleccion de tareas en MongoDB
coleccion_tareas = database["tareas"]

async def verificar_conexion():
    """Funcion de comprobacion de estado de la conexion al iniciar la api"""
    try:
        await client.admin.command('ping')
        print(f"Conexion exitosa a MongoDB - Base de Datos: '{DATABASE_NAME}'")
    except Exception as e:
        print(f"Error de conexion a MongoDB: {e}")
        