from flask import Flask, render_template, request
from textblob import TextBlob


app = Flask(__name__)

@app.route('/', methods=["GET", "POST"])
def index():
    sentiment_type = None
    message = None
    polarity = None
    subjectivity = None

    if request.method == "POST":
        value = request.form["text"]

        if value.strip() == "":
            message = "Please enter some meaningful text to analyze sentiment."
        else:
            blob = TextBlob(value)
            sentiment = blob.sentiment
            polarity = sentiment.polarity
            subjectivity = sentiment.subjectivity
            negative_words = ["not", "no", "never", "cannot", "don't", "failed", "fail", "bad", "worst","can't","do not"]

            if polarity >= 0.1:
                sentiment_type = "Positive"
                message = "The given text expresses a positive sentiment, indicating favorable or happy emotions."
            elif polarity <= -0.1:
                sentiment_type = "Negative"
                message = "The given text expresses a negative sentiment, indicating unfavorable or unhappy emotions."
            else:
                negative_found = False
                for word in negative_words:
                    if word in value.lower():
                        negative_found = True
                        break
                if negative_found == True:
                    sentiment_type = "Negative"
                    message = "The given text expresses a negative sentiment, indicating unfavorable or unhappy emotions."
                else:
                    sentiment_type = "Neutral"
                    message = "The given text expresses a neutral sentiment. No strong positive or negative emotion was detected."

    return render_template(
        "index.html",
        sentiment_type=sentiment_type,
        polarity=polarity,
        subjectivity=subjectivity,
        message=message
    )

if __name__ == "__main__":
    app.run()