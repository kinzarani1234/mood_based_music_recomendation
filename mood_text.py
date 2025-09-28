import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download VADER lexicon (run only once)
nltk.download("vader_lexicon", quiet=True)

sid = SentimentIntensityAnalyzer()

def detect_text_mood(text):
    scores = sid.polarity_scores(text)
    compound = scores["compound"]

    if compound >= 0.05:
        return "Happy"
    elif compound <= -0.05:
        return "Sad"
    else:
        return "Neutral"
