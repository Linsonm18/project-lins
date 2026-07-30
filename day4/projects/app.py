from dotenv import load_dotenv
import google.generativeai as genai
import os
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return render_template("index.html")


@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message')

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(message)

        return jsonify({
            "response": response.text
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True)