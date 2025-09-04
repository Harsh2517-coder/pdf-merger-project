PDF Pro Merger
PDF Pro is a simple, fast, and secure web application for merging multiple PDF files into a single document. Built with a Python Flask backend and a modern JavaScript frontend, it's designed for ease of use and high performance.

✨ Key Features
Intuitive Drag & Drop Interface: Easily add files by dragging them onto the screen or browsing your computer.

Merge Multiple Files: Combine up to 10 PDF documents in a single operation.

Client-Side Validation: Each file is checked for size (up to 10MB) and file count limits before uploading.

Secure & Private: Files are processed in memory on the server and are never stored on disk, ensuring your data remains private.

Fully Responsive: The application works beautifully on desktops, tablets, and mobile devices.

Instant Download: Your merged PDF is generated and ready to download in seconds.

🚀 Tech Stack
Backend: Python with Flask

PDF Processing: PyPDF2 library

Frontend: HTML5, Tailwind CSS, Vanilla JavaScript

WSGI Server: Gunicorn (for production environments)

🛠️ Local Development Setup
Follow these steps to run the PDF Merger on your local machine.

Clone the Repository

git clone <your-repository-url>
cd pdf-merger-project

Create and Activate a Virtual Environment

macOS / Linux:

python3 -m venv venv
source venv/bin/activate

Windows:

python -m venv venv
.\venv\Scripts\activate

Install Dependencies

pip install -r requirements.txt

Run the Flask Application

flask run

The application will then be running and available at http://127.0.0.1:5000.

This project was created to provide a simple yet powerful PDF utility for everyone.
