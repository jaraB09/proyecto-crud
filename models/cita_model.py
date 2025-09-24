#base/models/cita_model.py

#Modelo de Cita 
#Encapsulamos la logica de las citas y favoritos en la basede datos

from base.config.mysqlconnection import connectMySQL
from flask import flash, session

class Cita:
    @classmethod
    def obtener_citas_usuarios(cls, usuario_id):
        #Obtener todas las citas creadas por un usuario.
        query = "SELECT * FROM citas  WHERE autor_id =%(usuario_id)s"
        data = {'usuario_id' :usuario_id}
        resultado = connnectToMySQL(cls.db).query_db(query, data)
        citas = []
        for row in resultado:
            citas.append(cls(row))
        return citas 
    
# Clase  que reprsenta una cita y sus operaciones en la base de datos. 

db= "proyecto_crud"

def __init__(self, data):
    #Constructor: inicializacion de los atributos de la clase.
    self.id = data['id']
    self.cita = data['cita']
    self.autor.id = data['autor_id']
    self.usuario_id = data['usuario_id']
    self.creado_en = data['creado_en']
    self.actualizado_en = data['actualizado_en']
    
    