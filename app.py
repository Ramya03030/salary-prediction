from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    name = request.form['name']
    experience = float(request.form['experience'])

    # SIMPLE FORMULA (fake ML model)
    salary = 30000 + (experience * 8000)

    return render_template('index.html', prediction=f"{name}, Predicted Salary: ₹{salary}")

if __name__ == '__main__':
    app.run(debug=True)