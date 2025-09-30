from flask import Blueprint, render_template_string, request

calculator_bp = Blueprint('calculator', __name__)

@calculator_bp.route('/calculator', methods=['GET', 'POST'])
def calculator():
    result = None
    error = None
    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            operation = request.form['operation']
            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    error = 'Cannot divide by zero.'
                else:
                    result = num1 / num2
        except Exception as e:
            error = str(e)
    return render_template_string("""
        <html>
            <head>
                <title>Simple Calculator</title>
            </head>
            <body>
                <h1>Simple Calculator</h1>
                <form method="post">
                    <input type="number" step="any" name="num1" required placeholder="First number">
                    <select name="operation">
                        <option value="add">+</option>
                        <option value="subtract">-</option>
                        <option value="multiply">*</option>
                        <option value="divide">/</option>
                    </select>
                    <input type="number" step="any" name="num2" required placeholder="Second number">
                    <button type="submit">Calculate</button>
                </form>
                {% if result is not none %}
                    <p>Result: {{ result }}</p>
                {% endif %}
                {% if error %}
                    <p style="color:red;">Error: {{ error }}</p>
                {% endif %}
                <a href="/">Back to Welcome</a>
            </body>
        </html>
    """, result=result, error=error)
