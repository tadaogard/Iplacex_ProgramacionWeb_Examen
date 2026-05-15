"""
Aplicación Flask para gestión de ejercicios.

Este módulo contiene las rutas y lógica de negocio para los ejercicios
de compra de pinturas y autenticación de usuarios.
"""

from flask import Flask, render_template, request

app = Flask(__name__)

# ============================================
# Rutas de la aplicación
# ============================================


@app.route('/')
def index():
    """
    Ruta principal que muestra el menú de selección de ejercicios.

    Returns:
        str: Renderizado del template index.html
    """
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    """
    Ruta para el cálculo de descuento en compra de pinturas.

    Procesa los datos del formulario y aplica descuentos según la edad:
    - 15% para edades entre 18 y 30 años
    - 25% para edades mayores a 30 años
    - Sin descuento para menores de 18 años

    Returns:
        str: Renderizado del template ejercicio1.html con resultado
    """
    resultado = None

    if request.method == 'POST':
        nombre = request.form.get('nombre')
        edad = int(request.form.get('edad'))
        cantidad = int(request.form.get('cantidad'))

        precio_unitario = 9000  # Precio por tarro de pintura
        total_sin_descuento = precio_unitario * cantidad

        descuento = 0
        if edad >= 18 and edad <= 30:
            descuento = 0.15
        elif edad > 30:
            descuento = 0.25

        total_con_descuento = total_sin_descuento - (total_sin_descuento * descuento)

        resultado = {
            'nombre': nombre,
            'total_sin_descuento': total_sin_descuento,
            'total_con_descuento': total_con_descuento,
            'descuento_porcentaje': int(descuento * 100) if descuento > 0 else 0
        }

    return render_template('ejercicio1.html', resultado=resultado)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    """
    Ruta para autenticación de usuarios.

    Valida las credenciales de acceso contra usuarios predefinidos:
    - juan / admin: acceso de administrador
    - pepe / user: acceso de usuario regular

    Returns:
        str: Renderizado del template ejercicio2.html con mensaje de resultado
    """
    mensaje = None
    tipo_mensaje = None

    if request.method == 'POST':
        usuario = request.form.get('usuario')
        contrasena = request.form.get('contrasena')

        usuarios_validos = {
            'juan': 'admin',
            'pepe': 'user'
        }

        if usuario in usuarios_validos and usuarios_validos[usuario] == contrasena:
            if usuario == 'juan':
                mensaje = f"Bienvenido administrador {usuario}"
            else:
                mensaje = f"Bienvenido usuario {usuario}"
            tipo_mensaje = 'success'
        else:
            mensaje = "Usuario o contraseña incorrectos"
            tipo_mensaje = 'error'

    return render_template('ejercicio2.html', mensaje=mensaje, tipo_mensaje=tipo_mensaje)


# ============================================
# Punto de entrada de la aplicación
# ============================================

if __name__ == '__main__':
    app.run(debug=True)