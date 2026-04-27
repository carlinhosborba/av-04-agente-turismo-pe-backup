from flask import Flask, render_template, request, jsonify
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent / "src"))

from graph import chat_graph

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({
            "answer": "Digite uma pergunta para continuar."
        })

    result = chat_graph.invoke({
        "question": user_message,
        "intent": "",
        "retrieved_docs": [],
        "context": "",
        "decision": "",
        "answer": ""
    })

    return jsonify({
        "answer": result["answer"],
        "intent": result["intent"],
        "decision": result["decision"]
    })


if __name__ == "__main__":
    app.run(debug=True)