from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("translate.html", english="", sindhi="")

@app.route("/translate", methods=["POST"])
def translate():
    english_text = request.form.get("english", "")
    sindhi_text = request.form.get("sindhi", "")
    try:
        if english_text.strip():
            sindhi_text = GoogleTranslator(source="en", target="sd").translate(english_text)
        elif sindhi_text.strip():
            english_text = GoogleTranslator(source="sd", target="en").translate(sindhi_text)
    except Exception as e:
        print("Translation error:", e)
    return render_template("translate.html", english=english_text, sindhi=sindhi_text)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)