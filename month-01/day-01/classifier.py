positive_words = [
    "good",
    "great",
    "excellent",
    "happy",
    "love",
    "amazing"
]

negative_words = [
    "bad",
    "terrible",
    "hate",
    "sad",
    "poor",
    "worst"
]

def preprocess_text(text: str) -> list[str]:
    text = text.lower()
    words = text.split()

    return words

def analyze_sentiment(text: str) -> dict:
    words = preprocess_text(text)

    positive_score = 0
    negative_score = 0

    for word in words:
        if word in positive_words:
            positive_score += 1

        if word in negative_words:
            negative_score += 1

    if positive_score > negative_score:
        sentiment = "Positive"

    elif negative_score > positive_score:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "text": text,
        "sentiment": sentiment,
        "positive_score": positive_score,
        "negative_score": negative_score
    }

if __name__ == "__main__":
    while True:
        text = input("\n Enter your message: ")

        result = analyze_sentiment(text)

        print("Sentiment:", result["sentiment"])
        print("Positive:", result["positive_score"])
        print("Negative:", result["negative_score"])