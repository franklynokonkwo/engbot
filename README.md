# 🤖 EngBot — Intelligent Daily Assistant for Engineering Students

> A Telegram bot delivering daily intelligence on mechanical engineering,
> Nigerian business, African energy, agri-tech, and global lifestyle — built for
> focused, distraction-free learning.

---

## 📁 Project Structure

```
engbot/
├── main.py                  # Entry point — wires everything together
├── config.py                # All settings loaded from .env
├── requirements.txt
├── Dockerfile
├── .env.example             # Template — copy to .env and fill in keys
│
├── handlers/
│   ├── commands.py          # /economy /engineering /energy etc.
│   └── messages.py          # Natural language: "hi", "good morning"
│
├── fetchers/
│   └── news.py              # All news-fetching functions + fallback data
│
├── scheduler/
│   └── daily.py             # APScheduler: 7 AM auto-briefing
│
├── utils/
│   └── formatter.py         # Telegram Markdown formatting helpers
│
└── ai/
    └── summarizer.py        # AI upgrade slot (Claude / OpenAI)
```

---

## ⚡ Quick Start (Local)

### 1. Get your Telegram Bot Token from BotFather

1. Open Telegram and search for **@BotFather**
2. Send `/newbot`
3. Choose a name (e.g. `My EngBot`) and a username (e.g. `myengbot_bot`)
4. BotFather sends you a token like: `7123456789:AAF-abc123...`
5. Copy it — you'll need it in step 3

### 2. Get your Chat ID

1. Message **@userinfobot** on Telegram
2. It replies with your numeric chat ID, e.g. `123456789`

### 3. Get a free NewsAPI key

1. Go to [newsapi.org](https://newsapi.org) → Sign up free
2. Copy your API key from the dashboard
3. Free tier: 100 requests/day — enough for personal use

### 4. Set up the project

```bash
# Clone or download the project
cd engbot

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
nano .env                      # Fill in your tokens
```

### 5. Run the bot

```bash
python main.py
```

Open Telegram, message your bot, send "hi" — your first briefing appears! 🎉

---

## 💬 Available Commands

| Command | Description |
|---|---|
| `hi` / `good morning` | Full morning briefing |
| `/start` | Welcome message + command menu |
| `/engineering` | Mechanical engineering news |
| `/economy` | Nigerian business & economy |
| `/energy` | African energy sector |
| `/agriculture` | Nigeria/Africa agri-tech |
| `/nigeria` | Combined Nigeria snapshot |
| `/lifestyle` | Global lifestyle spotlight (auto-rotates) |
| `/lifestyle korea` | Specific country spotlight |
| `/global` | Global tech breakthroughs |
| `/cleanup` | Telegram noise-reduction guide |
| `/help` | Command menu |

---

## 🚀 Deploy for Free (Always-On)

### Option A: Render.com (Recommended — free forever with sleep)

1. Push your code to a GitHub repo
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Set these fields:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python main.py`
5. Add environment variables in the Render dashboard (same as your `.env`)
6. Deploy → the bot runs 24/7

> **Note:** Free tier sleeps after 15 min of inactivity. For a Telegram polling
> bot this doesn't matter — it wakes up the moment a message arrives.

### Option B: Railway.app

1. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
2. Add your environment variables in the Variables tab
3. Railway auto-detects Python and runs `python main.py`
4. Free tier: $5 credit/month (enough for a light bot)

### Option C: Docker (any VPS)

```bash
# Build image
docker build -t engbot .

# Run with your .env file
docker run --env-file .env engbot
```

---

## 📡 News API Sources

| Category | Primary API | Alternative | Cost |
|---|---|---|---|
| All categories | [NewsAPI.org](https://newsapi.org) | [GNews.io](https://gnews.io) | Free (100 req/day) |
| Nigeria business | [Nairametrics RSS](https://nairametrics.com) | [BusinessDay](https://businessday.ng) | Free |
| Engineering | [IEEE Spectrum RSS](https://spectrum.ieee.org) | [arXiv API](https://arxiv.org/help/api) | Free |
| Agriculture | [FAO News](https://www.fao.org/news) | [DisruptAfrica RSS](https://disruptafrica.com) | Free |
| Energy | [IRENA News](https://www.irena.org/newsroom) | [PV-Tech RSS](https://www.pv-tech.org) | Free |
| Global tech | [MIT News RSS](https://news.mit.edu) | [TechCrunch RSS](https://techcrunch.com) | Free |

---

## 🧠 Upgrade Roadmap

### Phase 1 — Current (Prototype)
- [x] Morning briefing on "hi"
- [x] 6 slash commands with news
- [x] Daily auto-scheduler at 7 AM
- [x] Global lifestyle spotlight
- [x] Telegram cleanup guide
- [x] Graceful fallback content when APIs are down

### Phase 2 — AI Integration (~2 hours work)
- [ ] Activate `ai/summarizer.py` with Claude API key
- [ ] Each section gets a 2-sentence AI summary above the headlines
- [ ] User can type `summarise [paste text]` for any content
- [ ] Cost: ~$0.01 per full briefing with Claude claude-haiku-4-5-20251001

```python
# In .env, add:
ANTHROPIC_API_KEY=sk-ant-...

# In fetchers/news.py, import and call:
from ai.summarizer import summarise_articles
summary = summarise_articles(articles)
```

### Phase 3 — Personalisation
- [ ] SQLite database to track which topics you click most
- [ ] Personalised briefing order based on your interests
- [ ] Save interesting articles: `/save [url]`
- [ ] Weekly digest: top 10 articles you saved

### Phase 4 — Automation
- [ ] Webhook mode (faster response, better for high traffic)
- [ ] Multi-user support (each user gets personalised briefings)
- [ ] Integration with Google Calendar for deadline reminders
- [ ] Voice notes via TTS for hands-free commute listening

### Phase 5 — Intelligence Layer
- [ ] AI reads full articles, not just headlines
- [ ] Detects relevance to your current courses/projects
- [ ] Proactive alerts: "This energy news is relevant to your thermodynamics assignment"
- [ ] WhatsApp bridge for family updates

---

## 🔒 Security Notes

- Never commit `.env` to Git — it's in `.gitignore`
- Rotate your NewsAPI key if you share the repo publicly
- The bot only responds to messages (it doesn't scrape your Telegram history)
- ADMIN_CHAT_ID limits scheduled briefings to your account only

---

## 🛠 Troubleshooting

**"TELEGRAM_BOT_TOKEN is not set"**
→ Make sure `.env` exists and has the correct token. Run `cat .env` to verify.

**Bot responds but news sections are empty**
→ Check your `NEWS_API_KEY`. Free tier may be exhausted (100 req/day). The bot
will use curated fallback content instead.

**Scheduled briefing not arriving**
→ Confirm `ADMIN_CHAT_ID` is correct (message @userinfobot to verify).
→ Check `TIMEZONE=Africa/Lagos` matches your expected time.

**ImportError on startup**
→ Run `pip install -r requirements.txt` inside your activated virtual environment.

---

*Built for mechanical engineering students in Nigeria. Stay sharp, build the future.* 🇳🇬⚙️
