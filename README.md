# xAI Grok Voice Telesales Agent

Professioneller deutscher Voice-Agent mit **Grok Voice (think-fast-1.0)** für Telesales.

## Features
- Echtzeit Speech-to-Speech mit xAI
- Natürliche deutsche Sprache (Stimme: Sal)
- Function Calling (Termin buchen)
- Conversation Memory
- Bereit für Telnyx SIP

## Schnellstart
```bash
uv sync
cp .env.example .env
uv run python agent.py console     # Test
uv run python agent.py dev         # Deploy

cat > README.md << 'EOF'
# xAI Grok Voice Telesales Agent

Professioneller deutscher Voice-Agent mit **Grok Voice (think-fast-1.0)** für Telesales.

## Features
- Echtzeit Speech-to-Speech mit xAI
- Natürliche deutsche Sprache (Stimme: Sal)
- Function Calling (Termin buchen)
- Conversation Memory
- Bereit für Telnyx SIP Telefonie

## Schnellstart

```bash
uv sync
cp .env.example .env
uv run python agent.py console     # Test mit Mikrofon
uv run python agent.py dev         # Auf LiveKit deployen
