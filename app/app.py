
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>My DevOps Project</title>
        <style>
            body {
                background: #eef2f7;
                font-family: Arial;
                text-align: center;
                padding: 80px;
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 15px;
                max-width: 650px;
                margin: auto;
            }
            h1 { color: #2563eb; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>My First DevOps Project!</h1>
            <h2>Flask Application Running Successfully</h2>
            <p>Built using Python, Docker and Linux.</p>
            <p>My DevOps learning journey has started!</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "aws-devops-cicd"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

