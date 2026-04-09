from flask import Flask, request, render_template_string, send_file
import openpyxl
import os

app = Flask(__name__)
EXCEL_FILE = "miembros_mesa.xlsx"

if not os.path.exists(EXCEL_FILE):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Consultas"
    ws.append(["dni", "miembro de mesa", "ubicación", "direccion"])
    wb.save(EXCEL_FILE)

def consultar_dni(dni):
    base_datos = {
        "70631403": {
            "miembro": "SI",
            "ubicacion": "LIMA / LIMA / ATE",
            "direccion": "IE 1228 LEONCIO PRADO GUTIERREZ - CALLE LOS BOSQUES S/N (REF: PARADERO LOS ANGELES - CERES)"
        },
        "60759836": {
            "miembro": "NO",
            "ubicacion": "LIMA / LIMA / SAN JUAN DE MIRAFLORES",
            "direccion": "IE 7035 LEONCIO PRADO - JR PUNO MZ P LOTE 10 (REF: PARADERO 21 - AV. CENTRAL)"
        }
    }

    return base_datos.get(dni, None)


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Consulta ONPE</title>
</head>
<body style="font-family: Arial; text-align: center; padding: 50px; background-color: #f0f4f8;">

    <h1 style="color: #003366;">Consulta Miembro de Mesa 🇵🇪</h1>

    <form method="POST" action="/consultar" 
          style="display: inline-block; text-align: left; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">

        <label>DNI:</label><br>
        <input type="text" name="dni" required style="width: 300px; padding: 8px; margin-bottom: 20px;"><br>

        <button type="submit" style="width: 100%; padding: 10px; background-color: #003366; color: white; border: none; cursor: pointer;">
            Consultar y Guardar
        </button>
    </form>

    <br><br>

    <form method="GET" action="/descargar">
        <button type="submit" style="padding: 10px 20px; background-color: #28a745; color: white; border: none; border-radius: 5px; cursor: pointer;">
            📥 Descargar Excel
        </button>
    </form>

    <h3 style="color: #333;">{{ message }}</h3>

</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML, message="")

@app.route('/consultar', methods=['POST'])
def consultar():
    dni = request.form.get('dni')

    datos = consultar_dni(dni)

    if not datos:
        return render_template_string(HTML, message="❌ DNI no encontrado")

    wb = openpyxl.load_workbook(EXCEL_FILE)
    ws = wb.active
    ws.append([dni, datos["miembro"], datos["ubicacion"], datos["direccion"]])
    wb.save(EXCEL_FILE)

    return render_template_string(
        HTML,
        message=f"✅ DNI {dni} registrado | Miembro: {datos['miembro']}"
    )

@app.route('/descargar')
def descargar():
    if os.path.exists(EXCEL_FILE):
        return send_file(EXCEL_FILE, as_attachment=True)
    return render_template_string(HTML, message="❌ No hay archivo disponible")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)