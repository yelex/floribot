# FloriBot Docker

Build the Docker image and run the bot. The bot reads `BOT_TOKEN` from the environment; if not provided it will use the token hardcoded in `main.py`.

Build image:

```bash
docker build -t floribot:latest .
```

Run container (recommended: provide `BOT_TOKEN` securely):

```bash
docker run -d --name floribot \
  -e BOT_TOKEN="<your-bot-token>" \
  --restart unless-stopped \
  floribot:latest
```

Logs:

```bash
docker logs -f floribot
```
