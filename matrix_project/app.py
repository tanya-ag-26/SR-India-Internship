from flask import Flask, render_template, request
import numpy as np

app = Flask(__name__)

def parse_matrix(text):
    rows = text.strip().split('\n')
    matrix = [list(map(float, row.split())) for row in rows]
    return np.array(matrix)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    if request.method == 'POST':
        try:
            matrix_a = parse_matrix(request.form['matrix_a'])
            operation = request.form['operation']

            if operation in ['add', 'sub', 'mul']:
                matrix_b = parse_matrix(request.form['matrix_b'])

                if operation == 'add':
                    result = matrix_a + matrix_b
                elif operation == 'sub':
                    result = matrix_a - matrix_b
                elif operation == 'mul':
                    result = np.dot(matrix_a, matrix_b)

            elif operation == 'transpose':
                result = matrix_a.T

            elif operation == 'determinant':
                if matrix_a.shape[0] != matrix_a.shape[1]:
                    error = "Determinant requires a square matrix"
                else:
                    result = np.linalg.det(matrix_a)

        except Exception as e:
            error = str(e)

    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)