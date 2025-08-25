from flask import Flask, send_file, request, render_template
import qrcode
from PIL import Image
import io

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/qr", methods=['GET', 'POST'])
def generate_qr():
    if request.method == 'POST':
        url = request.form.get("url", "https://tu-dominio.com")
        logo_file = request.files.get('logo')
    else: # GET request
        url = request.args.get("url", "https://tu-dominio.com")
        logo_file = None

    # Crear QR
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img_qr = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    # Agregar logo si se proporcionó
    if logo_file:
        logo = Image.open(logo_file.stream)
        logo_size = 100
        logo = logo.resize((logo_size, logo_size))
        pos = ((img_qr.size[0] - logo_size) // 2, (img_qr.size[1] - logo_size) // 2)
        img_qr.paste(logo, pos, mask=logo if logo.mode == 'RGBA' else None)

    # Convertir a bytes para enviarlo al navegador
    img_bytes = io.BytesIO()
    img_qr.save(img_bytes, format="PNG")
    img_bytes.seek(0)

    return send_file(img_bytes, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)

