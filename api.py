import nlpcloud

def perform_sentiment_analysis(text):
    client = nlpcloud.Client(
        "distilbert-base-uncased-finetuned-sst-2-english", "c1599af5d9a7b2e83094ebb21f23ad839cc3bf14"   # your API key
    )
    # Returns a JSON object
    response = client.sentiment(text)
    return response