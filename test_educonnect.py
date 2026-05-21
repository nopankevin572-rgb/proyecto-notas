import os
import pandas as pd

# Importar funciones desde app.py
from app import hash_pw, export_pdf, init_db

# PRUEBA 1
# Verificar que el hash funcione correctamente 


def test_hash_pw():

    password = "123456"

    resultado = hash_pw(password)

    # Debe generar siempre el mismo hash
    assert resultado == hash_pw(password)

# PRUEBA 2
# Verificar hashes diferentes

def test_hash_diferente():

    pw1 = hash_pw("123")
    pw2 = hash_pw("456")

    # Dos contraseñas distintas
    # NO deben producir el mismo hash
    assert pw1 != pw2

# PRUEBA 3
# Verificar generación PDF

def test_export_pdf():

    df = pd.DataFrame({
        "materia": ["Matemáticas"],
        "nota": [4.5],
        "periodo": ["Corte 1"]
    })

    pdf = export_pdf("Kevin", df)

    # Verificar que el PDF exista
    assert pdf is not None



# PRUEBA 4
# Verificar creación de base de datos


def test_db_creation():

    init_db()

    # Verificar que el archivo exista
    assert os.path.exists("educonnect_final.db")