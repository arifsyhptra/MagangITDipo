from flask import Flask, render_template, request
from ocr import run_ocr
from signature_utils import sign_data, verify_data
import os

# ===== Gemini API =====
from google import genai
client = genai.Client(api_key="AIzaSyAJIvQWntRQUwx6V75G3bbmXsmnRlrXQoA")
# ======================

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/")
def index():
    return render_template("index.html")


# ---------------- OCR PAGE ------------------
@app.route("/ocr", methods=["GET", "POST"])
def ocr_page():
    result = None
    if request.method == "POST":
        file = request.files["file"]
        if file:
            path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(path)
            result = run_ocr(path)
    return render_template("ocr.html", text=result)


# ---------------- SIGN PAGE ------------------
@app.route("/signature", methods=["GET", "POST"])
def signature_page():
    message = None

    if request.method == "POST":
        action = request.form.get("action")
        file = request.files.get("file")

        if not file:
            return render_template("signature.html", message="Upload file dulu!")

        data = file.read()

        # ----- SIGN -----
        if action == "sign":
            signature = sign_data(data)
            sig_name = file.filename + "_signed.sig"

            return signature, {
                "Content-Disposition": f"attachment; filename={sig_name}",
                "Content-Type": "application/octet-stream"
            }

        # ----- VERIFY -----
        elif action == "verify":
            sig_file = request.files.get("sig_file")
            if not sig_file:
                return render_template("signature.html", message="Upload signature (.sig)!")

            valid = verify_data(data, sig_file.read())
            message = "✔ VALID" if valid else "❌ INVALID"

    return render_template("signature.html", message=message)



# =========================================================
#                       AUTO REPORT PAGE
# =========================================================

@app.route("/auto-report", methods=["GET"])
def auto_report_page():
    return render_template("auto_report.html")


@app.route("/generate-report", methods=["POST"])
def generate_report():
    k1 = request.form.get("k1", "")
    k2 = request.form.get("k2", "")
    k3 = request.form.get("k3", "")

    keywords = f"{k1}, {k2}, {k3}"

    prompt = f"""
    Buatkan laporan magang otomatis berdasarkan tiga kata kunci yang saya berikan.
    Format laporan HARUS 3 paragraf tanpa judul hanya 3 paragraf tanpa judul dan tanpa kalimat yg lain, masing-masing 100–200 kata.

    1. Apa saja yang saya kerjakan.
    2. Apa yang saya dapat atau pelajari.
    3. Apa kendala yang saya alami.

    Jangan sebut 'paragraf', 'AI', 'GPT', atau 'kata kunci'.
    Gunakan gaya bahasa natural seperti laporan magang asli.

    Kata kunci: {keywords}.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    # Memisahkan paragraf dari output
    text = response.text.strip()
    paragraphs = text.split("\n\n")

    paragraf1 = paragraphs[0] if len(paragraphs) > 0 else ""
    paragraf2 = paragraphs[1] if len(paragraphs) > 1 else ""
    paragraf3 = paragraphs[2] if len(paragraphs) > 2 else ""

    return render_template(
        "report_result.html",
        p1=paragraf1,
        p2=paragraf2,
        p3=paragraf3,
        k1=k1,
        k2=k2,
        k3=k3
    )


# =========================================================


if __name__ == "__main__":
    app.run(debug=True)
