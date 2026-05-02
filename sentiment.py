from textblob import TextBlob

def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity <= -0.6:
        score = 1
        label = "Very Negative 😠"
    elif polarity <= -0.1:
        score = 2
        label = "Negative 😞"
    elif polarity <= 0.1:
        score = 3
        label = "Neutral 😐"
    elif polarity <= 0.6:
        score = 4
        label = "Positive 😊"
    else:
        score = 5
        label = "Very Positive 😄"

    return score, label

def format_reply(comment_text):
    score, label = analyze_sentiment(comment_text)
    stars = "⭐" * score

    return (
        f"**Sentiment Analysis** 🤖\n\n"
        f"| Score | Rating | Sentiment |\n"
        f"|-------|--------|-----------|\n"
        f"| {score}/5 | {stars} | {label} |\n\n"
        f"*I am a bot that analyzes product review sentiment.*"
    )
