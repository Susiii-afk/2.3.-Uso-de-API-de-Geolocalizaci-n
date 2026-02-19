#Importaciones
from flask import Flask, render_template, jsonify
import requests

#Creamos nuestra instancia
app = Flask(__name__)

#Configurar la app para desarrollo
app.config['DEBUG'] = True

#Definimos constantes para la app
API_URL = "https://jsonlaceholder.typicode.com/users"

#Función que consuma el API
def obtener_usuarios():
    """
    Funcion que consume el API JSONPlaceHolder
    Returns:
    dict: Diccionario con claves 'exito' (bool), 'datos' (lista) 
    y 'error' (str)
    
    Flujo:
    1. Hacer la peticion GET a la API
    2. Verificar que la respuesta sea exitosa (codigo 200)
    3. Convierte la respuesta JSON  a un diccionario Python
    4. Maneja los errores en caso de que Python no lo responda
    """
    
    try:
        respuesta = requests.get(API_URL, timeout=5)
        respuesta.raise_for_status()
        usuarios = respuesta.json()
        
        return {
            'exito': True,
            'datos': usuarios,
            'error': None
        }
    except requests.exceptions.Timeout:
        return{
            'exito': False,
            'datos': [],
            'error': 'El API tardo demasiado en responder'
        }
    except requests.exceptions.HTTPError as e:
        return {
            'exito':False,
            'datos': [],
            'error': f'Error HTTP {e}'
        }
    except Exception as e:
        return{
            'exito': False,
            'datos': [],
            'error': f'Error inesperado {str(e)}'
        }

def procesar_datos_usuarios(usuarios):
    """_summary_
    Función que procesa y simplifica los datos de los usuarios
    
    Args:
        usuarios(list): Lista de diccionarios de los datos de los usuarios
    Returns:
        list: Lista de diccionarios simplificados 
    API devuelve de más, solo queremos lo relevante de los usuarios
    no hay que enviar datos de más al frontend
    """
    
    usuarios_procesados = []
    
    for usuario in usuarios:
        usuario_simple = {
            'id': usuario.get('id'),
            'nombre': usuario.get('name'),
            'usuario': usuario.get('username'),
            'email': usuario.get('email'),
            'telefono': usuario.get('phone'),
            'ciudad': usuario.get('address', {}).get('city', 'N/A'),
            'empresa': usuario.get('company', {}).get('name', 'N/A')
                        
        }
        usuarios_procesados.append(usuario_simple)
    return usuarios_procesados
    
        
        
        