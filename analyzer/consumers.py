import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .ml_engine import analyze_text

class SentimentConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['message']

        # Llamamos a Hugging Face
        prediction = analyze_text(message)

        # Enviamos la respuesta en tiempo real
        await self.send(text_data=json.dumps({
            'message': message,
            'stars': prediction['stars'],
            'sentiment': prediction['sentiment'],
            'confidence': f"{prediction['score']:.2%}"
        }))