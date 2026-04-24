from transformers import pipeline

# Usamos un modelo específico para español (o el default 'distilbert-base-uncased' para inglés)
model_name = "nlptown/bert-base-multilingual-uncased-sentiment"
analyzer = pipeline("sentiment-analysis", model=model_name)

def get_sentiment(text):
    result = analyzer(text)[0]
    # El modelo devuelve etiquetas tipo '1 star', '5 stars', etc.
    return {
        "label": result['label'],
        "score": round(result['score'], 4)
    }