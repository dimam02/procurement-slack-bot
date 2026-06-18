#!/usr/bin/env python3
import os
from dotenv import load_dotenv
from slack_sdk import WebClient

load_dotenv()
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_CHANNEL = os.getenv("SLACK_CHANNEL", "all-dmytro-inc")

COMPONENTS = [
    {"name": "Competitive Analysis & Research", "status": "In Progress", "progress": 60},
    {"name": "Customer & Prospects · Procurement Journey", "status": "Discovery", "progress": 30},
    {"name": "Platform · Value & Roadmap", "status": "Not Started", "progress": 0},
    {"name": "AI Agents · Existing and New Markets", "status": "Discovery", "progress": 20}
]

def post_updates():
    print("🤖 Slack Bot - Procurement Platform")
    if not SLACK_BOT_TOKEN:
        print("❌ Error: SLACK_BOT_TOKEN not found")
        return
    
    try:
        client = WebClient(token=SLACK_BOT_TOKEN)
        auth = client.auth_test()
        print(f"✅ Connected as: {auth['user']}\n")
        
        client.chat_postMessage(channel=SLACK_CHANNEL, text="📊 Procurement Platform Optimization - 9 Week Engagement")
        print("✅ Posted header\n")
        
        for i, comp in enumerate(COMPONENTS, 1):
            text = f"*{comp['name']}*\nStatus: {comp['status']} | Progress: {comp['progress']}%"
            client.chat_postMessage(channel=SLACK_CHANNEL, text=text)
            print(f"✅ [{i}/4] Posted: {comp['name']}")
        
        print("\n" + "=" * 60)
        print("✅ All updates posted to Slack!")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    post_updates()
