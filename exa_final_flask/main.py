from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = None
    total_sin_descuento = None
    descuento = None
    total_pagar = None

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        edad = int(request.form.get('edad', 0))
        cantidad = int(request.form.get('cantidad', 0))

        valor_tarro = 9000
        total_sin_descuento = cantidad * valor_tarro

        if 18<= edad <= 30:
            porcentaje_desc = 0.15
        elif  edad > 30:
            porcentaje_desc = 0.25
        else:
            porcentaje_desc = 0.0

        descuento = total_sin_descuento * porcentaje_desc
        total_pagar = total_sin_descuento - descuento   

    return render_template(
        'ejercicio1.html', 
        nombre=nombre, 
        total_sin_descuento=total_sin_descuento, 
        descuento=descuento, 
        total_pagar=total_pagar)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None
    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        contrasena = request.form.get('contrasena', '').strip()
        if usuario == 'juan' and contrasena == 'admin':
            mensaje = 'Bienvenido Administrador Juan'
        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = 'Bienvenido Usuario Pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)