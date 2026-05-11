import gradio as gr

positive_words = [
    "good",
    "great",
    "awesome",
    "happy",
    "excellent",
    "love"
]

negative_words = [
    "bad",
    "sad",
    "terrible",
    "hate",
    "awful"
]

def analyze_sentiment(text):

    text = text.lower()

    positive_score = 0
    negative_score = 0

    for word in positive_words:
        if word in text:
            positive_score += 1

    for word in negative_words:
        if word in text:
            negative_score += 1

    if positive_score > negative_score:
        return "😊 Positive Sentiment"

    elif negative_score > positive_score:
        return "😞 Negative Sentiment"

    else:
        return "😐 Neutral Sentiment"

app = gr.Interface(
    fn=analyze_sentiment,
    inputs=gr.Textbox(
        lines=5,
        placeholder="Enter your text here..."
    ),
    outputs="text",
    title="Simple Sentiment Analyzer",
    description="My first Hugging Face app"
)

app.launch()