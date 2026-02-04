from flask import Blueprint, jsonify, request
from flask_login import login_required
import os

files_bp = Blueprint('files', __name__)

ALLOWED_EXTENSIONS = {'txt'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@files_bp.route('/analyze', methods=['POST'])
@login_required
def analyze_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename):
        content = file.read().decode('utf-8')
        lines = content.splitlines()
        line_count = len(lines)
        word_count = sum(len(line.split()) for line in lines)

        return jsonify({
            "filename": file.filename,
            "line_count": line_count,
            "word_count": word_count,
            "char_count": len(content)
        }), 200

    return jsonify({"error": "Invalid file type — only .txt allowed"}), 400