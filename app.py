from flask import Flask, render_template, request, jsonify
from chatbot import get_response
from document_processor import process_document
from badwords import contains_bad_word
import os

app = Flask(__name__,
            template_folder="../frontend/templates",
            static_folder="../frontend/static")

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("chatbot.html")


@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    if contains_bad_word(user_message):
        return jsonify({"reply": "Please avoid using inappropriate language."})

    response = get_response(user_message)

    return jsonify({"reply": response})


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["file"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(filepath)

    summary = process_document(filepath)

    return jsonify({"summary": summary})


if __name__ == "__main__":
    app.run(debug=True)