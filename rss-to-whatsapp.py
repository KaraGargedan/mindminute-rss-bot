import os
import requests
import feedparser
from datetime import datetime

WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN", "")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID", "")
RECIPIENT_PHONE = os.getenv("RECIPIENT_PHONE", "")

RSS_FEEDS = [
    "https://openai.com/news/rss.xml",
    "https://blog.google/technology/ai/rss/",
    "https://www.marktechpost.com/feed/",
    "https://huggingface.co/blog/feed.xml",
    "https://www.bbc.com/arabic/technology/rss.xml"
]

def get_news():
    items = []
    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries[:2]:
                title = entry.get("title", "No title")
                link = entry.get("link", "")
                published = entry.get("published", "")
                items.append({
                    "title": title,
                    "link": link,
                    "published": published
                })
        except Exception as e:
            print(f"Error reading feed {feed_url}: {e}")
    return items[:3]

def send_whatsapp(message):
    if not WHATSAPP_TOKEN or not PHONE_NUMBER_ID or not RECIPIENT_PHONE:
        print("Missing environment variables.")
        return

    url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": RECIPIENT_PHONE,
        "type": "text",
        "text": {
            "body": message
        }
    }

    r = requests.post(url, headers=headers, json=payload)
    print(r.status_code)
    print(r.text)

def build_message():
    news = get_news()
    if not news:
        return "mindminute: No new AI news found."

    message = "🧠 mindminute | AI Flash News\n\n"
    for i, item in enumerate(news, 1):
        message += f"{i}) {item['title']}\n{item['link']}\n\n"
    message += "#AI #ذكاء_اصطناعي #mindminute"
    return message

if __name__ == "__main__":
    msg = build_message()
    send_whatsapp(msg)
