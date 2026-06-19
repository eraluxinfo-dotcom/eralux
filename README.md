# ERALUX Premium Dark Site

Separate static Premium Dark version of the ERALUX website.

Preview locally:

```powershell
python -m http.server 4188
```

Open:
- http://127.0.0.1:4188/
- http://127.0.0.1:4188/uk/
- http://127.0.0.1:4188/ru/
- http://127.0.0.1:4188/en/

Cloudflare Pages:
- Output directory: project root
- Functions directory: functions/
- Required secrets: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

SEO note:
- sitemap/canonical currently use placeholder https://eralux-premium-dark.pages.dev
- replace with the real deployed domain after creating the new Pages project.
