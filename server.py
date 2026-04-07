from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import database
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

database.init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        if not all([name, email, message]):
            return "Error: All fields required", 400
        database.add_message(name, email, message)
        return "Message sent successfully! <a href='/'>Back to portfolio</a>"
    return send_from_directory('.', 'index.html')

@app.route('/admin')
def admin():
    return send_from_directory('.', 'admin.html')

@app.route('/api/contact', methods=['POST'])
def contact():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    if not all([name, email, message]):
        return jsonify({'error': 'All fields required'}), 400
    database.add_message(name, email, message)
    return jsonify({'success': True})

@app.route('/api/visitors', methods=['GET'])
def visitors():
    ip = request.remote_addr
    database.add_visitor(ip)
    count = database.get_visitor_count()
    return jsonify({'count': count})

@app.route('/api/messages', methods=['GET'])
def messages():
    msgs = database.get_messages()
    return jsonify([dict(msg) for msg in msgs])

if __name__ == '__main__':
    app.run(debug=True)
    app.run(debug=True)