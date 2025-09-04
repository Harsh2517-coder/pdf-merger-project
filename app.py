import os
from flask import Flask, request, send_file, render_template, jsonify
from PyPDF2 import PdfMerger
import io
import uuid

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
MAX_FILES = 10
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/merge', methods=['POST'])
def merge_pdfs():
    try:

        files = request.files.getlist('pdfs')

        if not files or all(f.filename == '' for f in files):
            return jsonify({'error': 'No files selected. Please upload at least one PDF.'}), 400

        if len(files) > MAX_FILES:
            return jsonify({'error': f'You can upload a maximum of {MAX_FILES} files.'}), 400

        for f in files:
            if len(f.read()) > MAX_FILE_SIZE:
                return jsonify({'error': f'File "{f.filename}" exceeds the 10MB size limit.'}), 400
            f.seek(0)

        merger = PdfMerger()
        for pdf_file in files:
            try:
                merger.append(pdf_file)
            except Exception as e:
                return jsonify({'error': f'Could not process "{pdf_file.filename}". It might be corrupted or not a valid PDF.'}), 400

        output_buffer = io.BytesIO()
        merger.write(output_buffer)
        merger.close()
        output_buffer.seek(0)

        return send_file(
            output_buffer,
            as_attachment=True,
            download_name='merged_document.pdf',
            mimetype='application/pdf'
        )
    except Exception as e:
        print(f"An error occurred: {e}")
        return jsonify({'error': 'An unexpected error occurred on the server. Please try again.'}), 500

if __name__ == '__main__':
    app.run(debug=True)