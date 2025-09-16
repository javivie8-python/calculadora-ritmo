from flask import Flask, request, render_template_string

app = Flask(__name__)


# 🔹 Tu programa convertido en función
def calcular_ritmo(distancia_km, distancia_metros, tiempo_horas, tiempo_min, tiempo_seg):
    # Calcular tiempo total en segundos y minutos
    horas_seg = tiempo_horas * 60 * 60
    minutos_seg = tiempo_min * 60
    tiempo_total_seg = horas_seg + minutos_seg + tiempo_seg
    tiempo_total_min = tiempo_total_seg / 60

    # Calcular distancia total en km
    m_en_km = distancia_metros / 1000
    distancia_total_m = m_en_km + distancia_km

    # Ritmo (min/km)
    ritmo = tiempo_total_min / distancia_total_m
    minutos = int(ritmo)
    segundos = int((ritmo - minutos) * 60)

    return f"Tu ritmo es {minutos}:{segundos:02d} min/km"


# 🔹 HTML con formulario (con todos los campos)
html = """
<!DOCTYPE html>
<html>
<head>
    <title>Calculadora de Ritmo</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        label { display: inline-block; width: 180px; }
        input { margin: 5px; padding: 5px; }
        button { padding: 8px 12px; margin-top: 10px; }
        .resultado { margin-top: 20px; font-size: 1.2em; font-weight: bold; }
    </style>
</head>
<body>
    <h1>Calculadora de Ritmo</h1>
    <form method="post">
        <label>Distancia (km):</label>
        <input type="number" name="distancia_km" required><br>

        <label>Distancia (metros):</label>
        <input type="number" name="distancia_metros" required><br>

        <label>Tiempo (horas):</label>
        <input type="number" name="tiempo_horas" required><br>

        <label>Tiempo (minutos):</label>
        <input type="number" name="tiempo_min" required><br>

        <label>Tiempo (segundos):</label>
        <input type="number" name="tiempo_seg" required><br>

        <button type="submit">Calcular</button>
    </form>

    {% if resultado %}
    <div class="resultado">{{ resultado }}</div>
    {% endif %}
</body>
</html>
"""


# 🔹 Ruta principal
@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    if request.method == "POST":
        try:
            distancia_km = int(request.form["distancia_km"])
            distancia_metros = int(request.form["distancia_metros"])
            tiempo_horas = int(request.form["tiempo_horas"])
            tiempo_min = int(request.form["tiempo_min"])
            tiempo_seg = int(request.form["tiempo_seg"])

            resultado = calcular_ritmo(distancia_km, distancia_metros, tiempo_horas, tiempo_min, tiempo_seg)
        except:
            resultado = "Error en los datos ingresados."
    return render_template_string(html, resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)

