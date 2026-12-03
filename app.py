
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from openai import OpenAI

from privacy import mask_pii
from human_review import get_review_status
from audit_logger import log_event

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

# The application can start without an API key.
client = OpenAI(api_key=api_key) if api_key else None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {
            "reason": "INVALID_REQUEST_FORMAT"
        })
        return jsonify({
            "error": "Invalid request format."
        }), 400

    message = data.get("message", "")
    model = data.get("model", "gpt-4.1-nano")

    if not isinstance(message, str) or not message.strip():
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {
            "reason": "INVALID_OR_EMPTY_MESSAGE"
        })
        return jsonify({
            "error": "Message cannot be empty."
        }), 400

    message = message.strip()

    allowed_models = {
        "gpt-4.1-nano",
        "gpt-4.1-mini"
    }

    if not isinstance(model, str) or model not in allowed_models:
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {
            "reason": "INVALID_MODEL"
        })
        return jsonify({
            "error": "Invalid model selected."
        }), 400

    # Record the request without storing its content.
    log_event("USER_REQUEST_RECEIVED", {
        "model": model
    })

    # Check whether the request requires human review.
    review_status = get_review_status(message)

    if review_status == "PENDING_REVIEW":
        log_event("HUMAN_REVIEW_REQUESTED", {
            "status": review_status
        })
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {
            "reason": "HUMAN_REVIEW_REQUIRED"
        })

        return jsonify({
            "response": "This request requires human review before AI processing.",
            "review_status": review_status
        })

    # Mask personal information before sending the message to AI.
    safe_message = mask_pii(message)

    if safe_message != message:
        log_event("PII_MASKING_APPLIED", {
            "data_types": ["email_or_phone"]
        })

    # Do not send requests to OpenAI when no API key is configured.
    if client is None:
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {
            "reason": "OPENAI_API_KEY_NOT_CONFIGURED"
        })
        return jsonify({
            "error": "OpenAI API key is not configured."
        }), 503

    try:
        response = client.responses.create(
            model=model,
            input=safe_message,
            max_output_tokens=100
        )

        log_event("AI_RESPONSE_GENERATED", {
            "model": model
        })

        return jsonify({
            "response": response.output_text,
            "review_status": review_status
        })

    except Exception:
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {
            "reason": "AI_REQUEST_FAILED"
        })
        return jsonify({
            "error": "The AI service is currently unavailable."
        }), 502


if __name__ == "__main__":
    app.run(debug=True)
