import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

API_URL = "https://router.huggingface.co/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {os.environ['HF_TOKEN']}",  # set this in your system
    "Content-Type": "application/json"
}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

def content(message):
    response = query({
        "messages": [
            {"role": "system", "content": "You are a Legal advisor, Your job is to analyze user's queries and provide legal solutions according to indian penal code, provide solution which are short in text but should not lack any details, keep the response clear, consise and short"},
            {"role": "user", "content": message}
        ],
        "model": "deepseek-ai/DeepSeek-R1:fireworks-ai"
    })
    return response

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]
    api_response = content(user_message)

    # Handle response safely
    try:
        bot_reply = api_response["choices"][0]["message"]["content"]
    except Exception:
        bot_reply = f"Error: {api_response}"

    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
