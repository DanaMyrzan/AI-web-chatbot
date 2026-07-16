import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY was not found. Please check your .env file."
    )

app = Flask(__name__)

client = OpenAI(api_key=api_key)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()

    message = data.get("message", "").strip()
    model = data.get("model", "gpt-4.1-nano")

    print(f"Selected model: {model}")

    allowed_models = {
        "gpt-4.1-nano",
        "gpt-4.1-mini"
    }

    if not message:
        return jsonify({
            "error": "Message cannot be empty."
        }), 400

    if model not in allowed_models:
        return jsonify({
            "error": "Invalid model selected."
        }), 400

    response = client.responses.create(
        model=model,
        input=message,
        max_output_tokens=100
    )

    return jsonify({
        "response": response.output_text
    })


if __name__ == "__main__":
    app.run(debug=True)