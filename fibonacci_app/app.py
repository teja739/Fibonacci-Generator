from flask import Flask, render_template, request

# Initialize Flask application
app = Flask(__name__)

# Function to generate Fibonacci sequence
def fibonacci(n):
    fib_sequence = []
    a, b = 0, 1
    for _ in range(n):
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence

# Route for displaying the form and Fibonacci numbers
@app.route('/', methods=['GET', 'POST'])
def home():
    fib_numbers = []
    error = None
    if request.method == 'POST':
        try:
            # Get the number of Fibonacci numbers from the form input
            n = int(request.form['num'])
            if n <= 0:
                error = "Please enter a positive integer."
            else:
                fib_numbers = fibonacci(n)
        except ValueError:
            error = "Please enter a valid integer."

    return render_template('index.html', fib_numbers=fib_numbers, error=error)

# Run the Flask application
if __name__ == '__main__':
    app.run(debug=True)
