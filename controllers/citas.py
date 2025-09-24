from base.models.citas_model import Cita
from base.models.usuario_model import Usuario
from flask import render_template, redirect, request, session, blueprints, flash

bp = blueprints('citas', __name__, url_prefix = '/citas')

bp.route('/agregar', methods = ['POST'])
#Ruta para agregar una nuvea cita. Solos usuarios autemtificados pueden agregar.
#Valida la cita y muetra si es necesario.
def agregar_cita():
    if 'usuario_id' not in session:
        return redirect('/')
    if not Cita.validar_cita (request.form):
        return redirect('/citas')
    data ={
        'cita' : request.form['cita']
        'autor_id': session['usuario_id']      
    }  
   
    Cita.guardar_cita(data)
    return redirect('/citas')

@bp.route('/editar/<int:id>')
def pagina_editar(id):
    #Ruta para mostrar el formulario de edicion de una cita.
    #Solo el autor de la cita puede editar.
    if 'usuario_id' not in session:
        return redirect('/')
    cita = Cita.obtener_por_id(id)
    if not Cita or cita.autor_id != session['usuario_id']:
             