from transformers import pipeline

# Cargamos el modelo (esto descargará unos 500MB la primera vez)
# Usamos uno multilingüe que funciona perfecto en español
classifier = pipeline(
    "sentiment-analysis", 
    model="nlptown/bert-base-multilingual-uncased-sentiment"
)

def analyze_text(text):
    result = classifier(text)[0]
    # El modelo devuelve etiquetas '1 star', '2 stars', etc.
    # Convertimos esto a algo más legible
    stars = int(result['label'].split()[0])
    return {
        "stars": stars,
        "score": result['score'],
        "sentiment": "Positivo" if stars > 3 else "Negativo" if stars < 3 else "Neutral"
    }