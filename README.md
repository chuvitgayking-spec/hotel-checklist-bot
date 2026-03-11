# 🏨 Hotel Housekeeping Checklist Bot

## Quick Start

### 1. Get LINE Bot Credentials
1. Go to https://developers.line.biz/
2. Create Messaging API channel
3. Get Channel Access Token & Channel Secret

### 2. Environment Variables
```bash
export LINE_CHANNEL_TOKEN="your_token"
export LINE_CHANNEL_SECRET="your_secret"
export OPENAI_API_KEY="your_key"  # For image analysis
```

### 3. Run
```bash
pip install -r requirements.txt
python app.py
```

---

## Features

✅ Receive room photos from LINE  
✅ AI analyze image for cleanliness  
✅ Verify checklist completion  
✅ Push task reminders  
✅ Track completion stats  

---

## Checklist Items

| # | Item | Description |
|---|------|-------------|
| 1 | 🛏️ Bed | Sheets changed, bed made |
| 2 | 🛁 Bathroom | Cleaned, sanitized |
| 3 | 🪟 Windows | Mirrors wiped |
| 4 | 🧹 Floor | Vacuumed/mopped |
| 5 | 🗑️ Trash | All removed |
| 6 | 🧴 Amenities | Soap, shampoo restocked |
| 7 | 📺 Electronics | TV, remote cleaned |
