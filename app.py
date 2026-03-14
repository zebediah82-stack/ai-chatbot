from flask import Flask, render_template, request, jsonify
from chatbot import get_response
from database import create_table, save_chat

app = Flask(__name__)

# Initialize database on startup
create_table()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"response": "Please type a message."}), 400

    bot_response = get_response(user_message)
    save_chat(user_message, bot_response)

    return jsonify({"response": bot_response})


if __name__ == "__main__":
    app.run(debug=True)