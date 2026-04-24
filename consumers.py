import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .sentiment_analyzer import get_sentiment

class SentimentConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()

    async def receive(self, text_data):
        data = json.loads(text_data)
        text = data['message']

        # Procesar sentimiento
        analysis = get_sentiment(text)

        # Enviar de vuelta al Dashboard
        await self.send(text_data=json.dumps({
            'message': text,
            'label': analysis['label'],
            'score': analysis['score']
        }))