from flask import Flask, render_template, request
from summarizer import generate_summary
from classifier import classify_text
from fuzzy_accuracy import get_accuracy

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/summarize', methods=['POST'])
def summarize():

    text = request.form['text']

    summary = generate_summary(text)

    category = classify_text(text)

    accuracy = get_accuracy(text, summary)

    return render_template(
        "index.html",
        original=text,
        summary=summary,
        category=category,
        accuracy=accuracy
    )

if __name__ == '__main__':
    app.run(debug=True)