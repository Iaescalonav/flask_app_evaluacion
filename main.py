from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:
            nota1 = int(request.form.get('nota1', 0))
            nota2 = int(request.form.get('nota2', 0))
            nota3 = int(request.form.get('nota3', 0))
            asistencia = int(request.form.get('asistencia', 0))

            promedio = (nota1 + nota2 + nota3) / 3
            estado = "Aprobado" if promedio >= 40 and asistencia >= 75 else "Reprobado"

            return render_template('resultado.html', resultado=f"Promedio: {promedio:.2f}, Estado: {estado}")
        except ValueError:
            return render_template('resultado.html', resultado="Error: ingresa solo números válidos.")
    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        try:
            nombre1 = request.form.get('nombre1', '').strip()
            nombre2 = request.form.get('nombre2', '').strip()
            nombre3 = request.form.get('nombre3', '').strip()

            if not nombre1 or not nombre2 or not nombre3:
                return render_template('resultado.html', resultado="Por favor, completa los tres nombres.")

            nombres = [nombre1, nombre2, nombre3]
            nombre_largo = max(nombres, key=len)
            cantidad = len(nombre_largo)

            return render_template('resultado.html', resultado=f"Nombre más largo: {nombre_largo} ({cantidad} caracteres)")
        except Exception as e:
            return render_template('resultado.html', resultado=f"Ocurrió un error: {str(e)}")
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)