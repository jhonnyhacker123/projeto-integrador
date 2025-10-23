from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Calculadora de Faixa de Peso</title>
    <style>
        body { font-family: Arial; text-align: center; background-color: #f7f7f7; padding: 40px; }
        form { background: white; padding: 30px; border-radius: 12px; display: inline-block; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
        input, select { padding: 8px; margin: 8px; border-radius: 8px; border: 1px solid #ccc; width: 220px; }
        button { background-color: #2b6cb0; color: white; border: none; padding: 10px 20px; border-radius: 8px; cursor: pointer; }
        button:hover { background-color: #2c5282; }
        .resultado { 
            margin-top: 20px; 
            font-size: 1.1em; 
            font-weight: bold; 
            color: #333; 
            line-height: 1.8;  /* aumenta o espaçamento entre linhas */
        }
        .erro { margin-top: 20px; color: #a00; font-weight: bold; }
    </style>
    <script>
        // Remove automaticamente o resultado após 7 segundos
        function autoRemove() {
            const resultDiv = document.querySelector('.resultado');
            if(resultDiv) {
                setTimeout(() => {
                    resultDiv.remove();
                }, 7000);
            }
        }
        window.onload = autoRemove;
    </script>
</head>
<body>
    <h1>Calculadora de Faixa de Peso para Competição</h1>
    <form method="POST">
        <label>Digite sua altura em centímetros ou em metros:</label><br>
        <input type="text" name="altura" placeholder="" required><br>

        <label>Escolha sua categoria:</label><br>
        <select name="categoria" required>
            <option value="mens_physique">Men's Physique</option>
            <option value="classic_physique">Classic Physique</option>
            <option value="bodybuilding">Bodybuilding</option>
        </select><br>

        <button type="submit">Calcular</button>
    </form>

    {% if resultado %}
        <div class="resultado">{{ resultado|safe }}</div>
    {% endif %}
    {% if erro %}
        <div class="erro">{{ erro }}</div>
    {% endif %}
</body>
</html>
"""

def parse_height_to_cm(raw: str):
    s = raw.strip().replace(",", ".")
    val = float(s)
    if val > 0 and val <= 3.0:
        return val * 100.0
    if val >= 50 and val <= 300:
        return val
    raise ValueError("Altura fora do intervalo esperado (50‑300 cm ou 0.5‑3 m).")

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    erro = None
    if request.method == "POST":
        try:
            altura_cm = parse_height_to_cm(request.form["altura"])
            categoria = request.form["categoria"]

            if categoria == "mens_physique":
                offset = 2
                cat_nome = "Men’s Physique"
            elif categoria == "classic_physique":
                offset = 5
                cat_nome = "Classic Physique"
            elif categoria == "bodybuilding":
                offset = 10
                cat_nome = "Bodybuilding"
            else:
                raise ValueError("Categoria inválida.")

            peso_max = (altura_cm - 100) + offset
            peso_min = peso_max * 0.8

            resultado = (
                f"Na categoria <b>{cat_nome}</b>, sua faixa estimada para competição é:<br><br>"
                f"Peso mínimo sugerido: <b>{peso_min:.1f} kg</b><br><br>"
                f"Peso máximo permitido: <b>{peso_max:.1f} kg</b><br><br>"
                f"<small>(altura considerada: {altura_cm:.1f} cm)</small>"
            )
        except Exception as e:
            erro = str(e)

    return render_template_string(HTML, resultado=resultado, erro=erro)

if __name__ == "__main__":
    app.run(debug=True)
