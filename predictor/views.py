from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .sentiment_model import predict_sentiment

def index(request):
    result = None
    emoji = ""

    if request.method == "POST":
        text = request.POST["text"]
        prediction = predict_sentiment(text)

        result = prediction["label"]

        if result == "POSITIVE":
            emoji = "😊"
        elif result == "NEGATIVE":
            emoji = "😞"

    return render(request, "index.html", {"result": result, "emoji": emoji})