from flask import Flask, render_template, request, redirect
from textblob import TextBlob
import csv
import os

app = Flask(__name__)

CSV_FILE = "feedback.csv"

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

def save_feedback(data):
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Email", "Product", "Rating", "Review", "Sentiment"])
        writer.writerow(data)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        product = request.form["product"]
        rating = request.form["rating"]
        review = request.form["review"]

        sentiment = analyze_sentiment(review)
        save_feedback([name, email, product, rating, review, sentiment])
        
        return render_template("thankyou.html", sentiment=sentiment)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
