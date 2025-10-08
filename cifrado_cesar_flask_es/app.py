
from flask import Flask, render_template, request, make_response
import unicodedata
from datetime import datetime

app = Flask(__name__)

ABC_MAY = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
ABC_MIN = "abcdefghijklmnñopqrstuvwxyz"

REEMPLAZOS = {
    # Minúsculas
    'á':'a','é':'e','í':'i','ó':'o','ú':'u','ü':'u',
    # Mayúsculas
    'Á':'A','É':'E','Í':'I','Ó':'O','Ú':'U','Ü':'U'
}

def normalizar_acentos(texto: str) -> str:
    # Remplaza acentos explícitos segun mapa; evita eliminar la Ñ
    return ''.join(REEMPLAZOS.get(ch, ch) for ch in texto)

def rotar_caracter(ch: str, k: int) -> str:
    if ch in ABC_MAY:
        idx = ABC_MAY.index(ch)
        return ABC_MAY[(idx + k) % len(ABC_MAY)]
    if ch in ABC_MIN:
        idx = ABC_MIN.index(ch)
        return ABC_MIN[(idx + k) % len(ABC_MIN)]
    return ch

def cesar_es(texto: str, k: int, descifrar: bool=False) -> str:
    k = (-k) if descifrar else k
    texto = normalizar_acentos(texto)
    return ''.join(rotar_caracter(ch, k) for ch in texto)

@app.route('/', methods=['GET','POST'])
def index():
    modo = request.form.get('modo','cifrar')
    clave = request.form.get('clave','3')
    mensaje = request.form.get('mensaje','')
    resultado = ''
    if request.method == 'POST':
        try:
            k = int(clave)
        except:
            k = 0
        resultado = cesar_es(mensaje, k, descifrar=(modo=='descifrar'))
    return render_template('index.html',
                           modo=modo,
                           clave=clave,
                           mensaje=mensaje,
                           resultado=resultado)

@app.post('/guardar')
def guardar_txt():
    # Genera un .txt con el resultado
    texto = request.form.get('resultado','')
    nombre = f"resultado_cesar_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    resp = make_response(texto)
    resp.headers['Content-Type'] = 'text/plain; charset=utf-8'
    resp.headers['Content-Disposition'] = f'attachment; filename={nombre}'
    return resp

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=False)  # debug=False si lo compartirás

