#server.py

from base import create_app

app = create_app

#punto de entrada principal de la aplicacion flask 
#crea la instancia de la app y la ejecuta

if __name__ == '__main__':
    #Ejecuta la aplicacion en modo string en modo debug para eol desarrolllo
    app.run(port=5017, debug= True)
    
    
    #En el port coloquen 5000 + numero de listo
    
    