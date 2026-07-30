from flask import Flask, render_template, jsonify, request
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message')
    return jsonify({'response': f'You said: {message}'})

app.run(debug=True)