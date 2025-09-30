from flask import Flask
from welcome import welcome_bp
from calculator import calculator_bp

app = Flask(__name__)
app.register_blueprint(welcome_bp)
app.register_blueprint(calculator_bp)

if __name__ == '__main__':
    app.run(debug=True, port=5001)