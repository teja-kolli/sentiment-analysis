from transformers import pipeline

# load pretrained sentiment model
sentiment_pipeline = pipeline("sentiment-analysis")

def predict_sentiment(text):
    result = sentiment_pipeline(text)[0]
    return result