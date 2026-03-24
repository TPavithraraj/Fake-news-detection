from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))
vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))

def predict_news(news):
    vector = vectorizer.transform([news])
    result = model.predict(vector)
    return "Real News ✅" if result == 1 else "Fake News ❌"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    news = request.form['news']
    result = predict_news(news)
    return render_template('index.html', prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)