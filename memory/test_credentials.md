# Test Credentials

## Telegram Bot
- Bot Token: `8212445782:AAEs-qYErrHChnfmFTCxQAIFodAK5oGOCv0`
- Bot handle: `@cyberwise_awareness_bot`

## Web App
No seeded default users — register via `/api/auth/register` to create a test account.

Example:
```bash
curl -X POST "$REACT_APP_BACKEND_URL/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"TestPass123!"}'
```
