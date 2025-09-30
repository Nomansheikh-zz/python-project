from flask import Blueprint, render_template_string

welcome_bp = Blueprint('welcome', __name__)

@welcome_bp.route('/')
def welcome():
    return render_template_string("""
        <html>
            <head>
                <title>Welcome Page</title>
            </head>
            <body>
                <h1>Welcome to the Python Project!</h1>
                <p>This is the welcome page.</p>
                <a href="/calculator">Go to Calculator</a>
            </body>
        </html>
    """)
