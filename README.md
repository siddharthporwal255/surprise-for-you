# 💌 Proposal Site with Email Notification

## Setup Instructions

### 1. Install Dependencies
```bash
npm install
```

### 2. Gmail App Password Setup (Important!)

Gmail ne 2FA ke liye **App Password** require karta hai:

**Steps:**
1. Apna Gmail account open karo: https://myaccount.google.com
2. Left sidebar mein **"Security"** pe click karo
3. **"App passwords"** search karo (agar nahi dikhe to pehle 2FA enable karo)
4. **"Mail"** aur **"Windows Computer"** select karo
5. Google ye 16-character password generate karega
6. Ye password copy karo

### 3. Password Setup

**Option A: .env file use karo (Recommended)**
- `.env` file mein GMAIL_PASSWORD update karo:
```
GMAIL_PASSWORD=your_16_character_app_password
```

**Option B: Direct server.js mein (Testing ke liye)**
- `server.js` line 16 mein password update karo

### 4. Run Server
```bash
npm start
```
Server `http://localhost:3000` pe chalega

### 5. Test
- Browser mein `http://localhost:3000` open karo
- Proposal page load hoga
- "Yes" button click karo
- Email automatically bhej jayega `siddharthsiddharthporwal@gmail.com` ko
- Website pe **koi visible change nahi hoga** ✅

## Features
✅ Email automatically bhej deta hai "Yes" click pe
✅ Site pe koi external change nahi (silent execution)
✅ Beautiful celebration animation rahe
✅ CORS enabled for cross-origin requests

## Troubleshooting

**Email nahi aa raha?**
- Gmail App Password correct hai check karo
- 2FA enabled hai Gmail account mein
- Server console mein errors dekho (`npm start` output)
- Firewall allow kar diya check karo

**Port 3000 already in use?**
```bash
PORT=8000 npm start
```
HTML mein bhi `8000` update karo.

---
Made with 💖
