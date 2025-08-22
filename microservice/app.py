from flask import Flask, request, jsonify
from backend import *

app = Flask(__name__)

anthropic, conn = setup()

@app.route('/')
def home():
    return "Welcome to My App!"

@app.route('/process_question_unstructured', methods=['POST'])
def process_unstructured():
    data = request.json
    question = data.get('question')
    sparql = write_query({"question": question},anthropic)
    response = execute_sparql(sparql,conn)
    answer = summarize_info(question, response, anthropic)
    return jsonify({'response': answer['final_answer']})

@app.route('/process_question_structured', methods=['POST'])
def process_structured():
    data = request.json
    question = data.get('question')
    response = process_question_structured(question, conn, anthropic)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)