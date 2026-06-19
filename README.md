# PHANTOMKIT v2.0 — THE UNKNOWN HACKER

**Developer:** VYOMRATHOD  
**Alias:** THE UNKNOWN HACKER  
**Version:** 2.0  
**License:** Educational & Research Only

---

## 📌 DISCLAIMER

> **WARNING:** This tool is for **educational and authorized penetration testing purposes only**.  
> Unauthorized use against systems or individuals without explicit consent is **illegal**.  
> The developer assumes **no liability** for misuse. Use at your own risk.

---

## 🧠 WHAT IS PHANTOMKIT?

PhantomKit is a **modular phishing framework** designed for security research. It combines:
- **10+ realistic lure templates** (Netflix, Spotify, Instagram, Discord, etc.)
- **Stealth media capture** (camera, microphone, screen)
- **Auto-save** of images, videos, audio, and credentials
- **Tunnel support** (Cloudflare, Ngrok, Serveo)
- **CLI + Web Dashboard** for control
- **Termux-optimized** for mobile deployment

---

## 📁 PROJECT STRUCTURE

```
PhantomKit/
├── app.py                 # Flask backend
├── cli.py                 # Terminal control panel
├── requirements.txt       # Python dependencies
├── templates/             # All lure pages
│   ├── instagram.html
│   ├── spotify.html
│   ├── netflix.html
│   ├── discord.html
│   ├── tiktok.html
│   ├── twitter.html
│   ├── snapchat.html
│   ├── amazon.html
│   ├── google.html
│   └── facebook.html
├── static/                # Dashboard assets
│   └── dashboard.html
├── data/                  # Captured data (auto-created)
│   ├── victim_pics/
│   ├── victim_videos/
│   ├── victim_sounds/
│   └── stealed_data.txt
└── README.md              # This file
```

---

## 🔧 INSTALLATION

### 1. Clone / Create Project
```bash
mkdir -p ~/PhantomKit && cd ~/PhantomKit
```

### 2. Install Python Dependencies
```bash
pkg update && pkg upgrade -y
pkg install python python-pip -y
pip install -r requirements.txt
```

### 3. Install Tunnel Tools (Optional)
```bash
# Cloudflare (recommended)
pkg install cloudflared -y

# Ngrok (manual)
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-arm64.tgz
tar -xvzf ngrok-v3-stable-linux-arm64.tgz
chmod +x ngrok
mv ngrok $PREFIX/bin/

# Serveo (SSH)
pkg install openssh -y
```

---

## 🚀 DEPLOYMENT

### Start the Server
```bash
cd ~/PhantomKit
python app.py
```

### Start the CLI (Optional)
```bash
python cli.py
```

### Start a Tunnel (New Termux Session)
```bash
cloudflared tunnel --url http://localhost:8080
```
**Copy the `https://xxxx.trycloudflare.com` URL** — this is your shareable link.

### Switch Templates (CLI)
```bash
python cli.py
# Option 1 → Select Template
# Choose from 10+ lures
```

### Switch Templates (Web Dashboard)
```
http://localhost:8080/admin
```

---

## 🧪 TEST YOUR SETUP

1. Open `http://localhost:8080/` in your browser
2. You’ll see the **current template** (default: Instagram)
3. Enter dummy credentials
4. Click the **"Tap to verify human"** badge
5. Allow camera/mic permissions
6. Check `~/PhantomKit/data/` for saved media

---

## 📊 CAPTURED DATA

| Type | Location |
|------|----------|
| Credentials | `data/stealed_data.txt` |
| Images | `data/victim_pics/` |
| Videos | `data/victim_videos/` |
| Audio | `data/victim_sounds/` |

---

## 🎯 TEMPLATE LIST

| # | Template | Lure |
|---|----------|------|
| 1 | Instagram | Free Followers |
| 2 | Spotify | Free Premium |
| 3 | Netflix | Free Premium |
| 4 | Discord | Free Nitro |
| 5 | TikTok | Free Coins |
| 6 | Twitter | Free Blue |
| 7 | Snapchat | Free Snapchat+ |
| 8 | Amazon | Free Gift Card |
| 9 | Google | Free Play Credit |
| 10 | Facebook | Free Boost |

---

## 🛠️ REQUIREMENTS

### `requirements.txt`

```
Flask==2.3.3
requests==2.31.0
pyngrok==7.0.0
```

---

## 🧠 ENGINE FEATURES

- **HD Image Capture** (1280x720, JPEG 85%)
- **10-Second Video** (640x480, WebM)
- **10-Second Audio** (WAV)
- **Retry Logic** (auto-retry on failure)
- **Background Persistence** (silent audio keeps tab alive)
- **Auto-Save** (all media + credentials)
- **IP Logging** (server-side)
- **Wake Lock** (keeps screen on)

---

## ❗ TROUBLESHOOTING

| Issue | Fix |
|-------|-----|
| **502 Bad Gateway** | Start Flask first, then tunnel |
| **No data saved** | Check `app.py` is running; test with `/test` endpoint |
| **Camera not firing** | Use HTTPS tunnel, allow permissions |
| **CLI not found** | Run `python cli.py` from PhantomKit folder |
| **Tunnel fails** | Install cloudflared: `pkg install cloudflared -y` |

---

## 📜 LICENSE

This project is for **educational and research purposes only**.  
Unauthorized use is **strictly prohibited**.

---

## 👤 DEVELOPER

**VYOMRATHOD** — *THE UNKNOWN HACKER*  
[GitHub](https://github.com/VYOMRATHOD)  
[Twitter](https://twitter.com/VYOMRATHOD)

---

## ⚡ QUICK DEPLOY COMMANDS

```bash
# 1. Start Flask
cd ~/PhantomKit && python app.py

# 2. Start Tunnel (new session)
cloudflared tunnel --url http://localhost:8080

# 3. Share URL
# Copy the trycloudflare.com link

# 4. View Data
cat data/stealed_data.txt
ls -la data/victim_pics/
```

---

**Happy Hacking — Stay Legal, Stay Ethical.**

```
▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
█  PHANTOMKIT v2.0 — THE UNKNOWN HACKER  █
█  DEV: VYOMRATHOD                         █
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
```