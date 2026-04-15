from flask import Flask, render_template, request
from model import predict_emotion

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    user_text = request.form['text']
    result = predict_emotion(user_text)
    return render_template('index.html', prediction=result, user_text=user_text)

if __name__ == '__main__':
    app.run(debug=True)