"""
🏨 Hotel Housekeeping Checklist Bot
Line Bot with AI Image Verification
"""

from flask import Flask, request, jsonify
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, ImageMessage, TextSendMessage
import os
import openai
from datetime import datetime

app = Flask(__name__)

# Environment variables
LINE_CHANNEL_TOKEN = os.environ.get('LINE_CHANNEL_TOKEN', '')
LINE_CHANNEL_SECRET = os.environ.get('LINE_CHANNEL_SECRET', '')
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', '')

if not LINE_CHANNEL_TOKEN:
    print("⚠️ WARNING: LINE_CHANNEL_TOKEN not set!")

# Initialize LINE Bot
line_bot_api = LineBotApi(LINE_CHANNEL_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)

# Checklist items
CHECKLIST = [
    "🛏️ Bed - Sheets changed, bed made",
    "🛁 Bathroom - Cleaned, sanitized",
    "🪟 Windows - Mirrors wiped",
    "🧹 Floor - Vacuumed/mopped",
    "🗑️ Trash - All removed",
    "🧴 Amenities - Soap, shampoo restocked",
    "📺 Electronics - TV, remote cleaned",
]

@app.route("/")
def index():
    return "🏨 Hotel Checklist Bot Running!"

@app.route("/callback", methods=['POST'])
def callback():
    """LINE Webhook"""
    signature = request.headers.get('X-Line-Signature', '')
    body = request.get_data(as_text=True)
    
    try:
        handler.handle(body, signature)
    except Exception as e:
        print(f"Error: {e}")
    
    return 'OK'

@handler.add(MessageEvent, message=ImageMessage)
def handle_image(event):
    """Handle room photo"""
    user_id = event.source.user_id
    
    # Get image URL from LINE
    message_id = event.message.id
    
    # Send processing message
    line_bot_api.push_message(
        user_id,
        TextSendMessage(text="📸 กำลังวิเคราะห์รูปห้อง... รอสักครู่")
    )
    
    # Get image content
    try:
        message_content = line_bot_api.get_message_content(message_id)
        
        # Analyze with AI if API key available
        if OPENAI_API_KEY:
            result = analyze_room_image(message_content.content)
        else:
            result = """✅ รับรูปห้องแล้ว!

📝 กรุณาพิมพ์ /checklist เพื่อดูรายการตรวจสอบ"""
    except Exception as e:
        result = f"❌ Error: {str(e)}"
    
    # Send result
    line_bot_api.push_message(
        user_id,
        TextSendMessage(text=result)
    )

@handler.add(MessageEvent, message=TextMessage)
def handle_text(event):
    """Handle text messages"""
    user_id = event.source.user_id
    text = event.message.text
    
    # Commands
    if text == "/checklist":
        response = "📋 รายการตรวจสอบ:\n\n" + "\n".join(f"{i+1}. {item}" for i, item in enumerate(CHECKLIST))
    elif text == "/help":
        response = """🏨 คำสั่ง:
/checklist - ดูรายการตรวจ
/help - ดูคำสั่งทั้งหมด

📸 ส่งรูปห้องที่ทำความสะอาดแล้วเพื่อให้ AI ตรวจสอบ"""
    elif text == "/status":
        response = "✅ Bot ทำงานปกติ!"
    else:
        response = f"ได้รับข้อความ: {text}\n\nพิมพ์ /help เพื่อดูคำสั่ง"
    
    line_bot_api.push_message(
        user_id,
        TextSendMessage(text=response)
    )

def analyze_room_image(image_bytes):
    """Analyze room photo with AI"""
    if not OPENAI_API_KEY:
        return "❌ ไม่มี OpenAI API Key"
    
    try:
        # Save temp image
        import tempfile
        with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
            f.write(image_bytes)
            temp_path = f.name
        
        # Call OpenAI Vision API
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{
                "role": "user",
                "content": [
                    {"type": "text", "text": "Analyze this room photo and check if these items are clean: Bed (sheets changed), Bathroom, Windows, Floor, Trash, Amenities (soap/shampoo), TV/Electronics. Give a score 0-100 and list what's clean/not clean."},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,"}}
                ]
            }],
            max_tokens=500
        )
        
        result = response.choices[0].message.content
        
        # Clean up
        os.unlink(temp_path)
        
        return f"✅ ผลวิเคราะห์:\n\n{result}"
        
    except Exception as e:
        return f"❌ Error: {str(e)}"

if __name__ == "__main__":
    print("🏨 Hotel Checklist Bot Starting...")
    print(f"Channel Token: {LINE_CHANNEL_TOKEN[:20]}...")
    app.run(port=5000, debug=True)
