# Fullstack AI Chatbot

## Overview
- Distributed design: the server receives user messages and pushes AI replies.
- The server produces to `message_channel` and consumes from `response_channel`.
- The worker consumes from `message_channel`, calls the Hugging Face API to generate text, then produces to `response_channel`.
- Redis is used as the message queue and cache.

## Tech Stack

### Backend API (server)
- Python 3.8+
- FastAPI (REST + WebSocket)
- Uvicorn (ASGI server)
- Pydantic v2 (data validation)

### Worker (async consumer)
- Python 3.8+
- asyncio
- requests (HTTP client)
- python-dotenv (env loading)

### Data & Messaging
- Redis (cache + transport)
- Redis Streams (message queue)
- RedisJSON via `rejson` client

### LLM / Inference
- HTTP chat API (OpenAI-compatible payloads)
- Hugging Face Inference Router (model gateway)

## Testing Tools
- Postman

![Postman WebSocket](docs/images/postman-websocket.png)

- Redis Insight

![Redis Insight](docs/images/redis-insight.png)




