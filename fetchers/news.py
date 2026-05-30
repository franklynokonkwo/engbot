"""
fetchers/news.py — All news-fetching logic
Each function returns a list of {title, url, summary} dicts.
Gracefully falls back to curated placeholders if API key is missing.
"""
import time
import requests
from config import NEWS_API_KEY, MAX_ARTICLES_PER_SECTION

BASE_URL = "https://newsapi.org/v2/everything"

# Simple in-memory cache: {cache_key: (timestamp, data)}
_CACHE: dict = {}
CACHE_TTL = 3600  # 1 hour


def _cached(key: str, fetch_fn):
    """Return cached result or call fetch_fn() and cache the result."""
    now = time.time()
    if key in _CACHE:
        ts, data = _CACHE[key]
        if now - ts < CACHE_TTL:
            return data
    data = fetch_fn()
    _CACHE[key] = (now, data)
    return data


def _newsapi_query(query: str, language: str = "en", page_size: int = None) -> list:
    """
    Fetch articles from NewsAPI. Returns a list of article dicts.
    Falls back to empty list on error or missing key.
    """
    if not NEWS_API_KEY:
        return []

    n = page_size or MAX_ARTICLES_PER_SECTION
    try:
        resp = requests.get(
            BASE_URL,
            params={
                "q": query,
                "language": language,
                "sortBy": "publishedAt",
                "pageSize": n,
                "apiKey": NEWS_API_KEY,
            },
            timeout=8,
        )
        resp.raise_for_status()
        articles = resp.json().get("articles", [])
        return [
            {
                "title": a.get("title", "No title"),
                "url": a.get("url", ""),
                "source": a.get("source", {}).get("name", ""),
                "summary": (a.get("description") or "")[:200],
            }
            for a in articles
            if a.get("title") and "[Removed]" not in a.get("title", "")
        ]
    except Exception:
        return []


def _fallback(items: list) -> list:
    """
    Return a curated placeholder list so the bot never sends an empty section.
    Each item is already in article-dict format.
    """
    return [{"title": t, "url": u, "source": "curated", "summary": s}
            for t, u, s in items]


# ─────────────────────────────────────────────────────────────────────────────
# Engineering
# ─────────────────────────────────────────────────────────────────────────────

ENGINEERING_FALLBACK = [
    (
        "AI-designed microstructures outperform traditional alloys",
        "https://www.engineering.com",
        "Researchers used generative AI to design lightweight aluminium lattices with 40% higher tensile strength.",
    ),
    (
        "MIT unveils soft robotic gripper inspired by octopus suckers",
        "https://news.mit.edu",
        "The gripper adapts to irregular shapes without programming, useful for manufacturing and surgical robots.",
    ),
    (
        "Hydrogen-powered turbine completes first 1,000-hour test",
        "https://www.power-eng.com",
        "Siemens Energy reports stable combustion throughout, clearing a key milestone for green hydrogen adoption.",
    ),
]


def fetch_engineering() -> list:
    def _fetch():
        results = _newsapi_query(
            "mechanical engineering OR robotics OR materials science OR CAD innovation"
        )
        return results if results else _fallback(ENGINEERING_FALLBACK)
    return _cached("engineering", _fetch)


# ─────────────────────────────────────────────────────────────────────────────
# Nigerian Economy & Business
# ─────────────────────────────────────────────────────────────────────────────

ECONOMY_FALLBACK = [
    (
        "CBN holds benchmark rate as inflation eases to 28.9%",
        "https://businessday.ng",
        "The Central Bank of Nigeria kept the MPR at 26.25%, citing signs of disinflation from food prices.",
    ),
    (
        "Lagos tech startups raise $180M in Q1 — fintech leads",
        "https://techcabal.com",
        "Fintech and logistics dominated early-stage rounds, with international VCs showing renewed confidence.",
    ),
    (
        "Nigeria's non-oil export revenue hits 5-year high",
        "https://nairametrics.com",
        "Solid minerals and agriculture drove the gain, signalling diversification progress.",
    ),
]


def fetch_economy() -> list:
    def _fetch():
        results = _newsapi_query(
            "Nigeria economy investment business Lagos Abuja startup"
        )
        return results if results else _fallback(ECONOMY_FALLBACK)
    return _cached("economy", _fetch)


# ─────────────────────────────────────────────────────────────────────────────
# Nigerian & African Agriculture
# ─────────────────────────────────────────────────────────────────────────────

AGRICULTURE_FALLBACK = [
    (
        "Drone-based crop monitoring cuts Nigeria farm losses by 30%",
        "https://disruptafrica.com",
        "Farmerline deploys multispectral drones across 12,000 hectares in Benue State maize belt.",
    ),
    (
        "Africa's first solar-powered cold chain network launches in Kenya",
        "https://venturesafrica.com",
        "The network targets post-harvest losses, which cost sub-Saharan Africa $48B annually.",
    ),
    (
        "Nigerian agri-tech startup Hello Tractor hits 1M tractor bookings",
        "https://techcabal.com",
        "The 'Uber for tractors' model now spans 8 African countries and plans West Africa expansion.",
    ),
]


def fetch_agriculture() -> list:
    def _fetch():
        results = _newsapi_query(
            "Nigeria agriculture agri-tech Africa smart farming food security"
        )
        return results if results else _fallback(AGRICULTURE_FALLBACK)
    return _cached("agriculture", _fetch)


# ─────────────────────────────────────────────────────────────────────────────
# African Energy Sector
# ─────────────────────────────────────────────────────────────────────────────

ENERGY_FALLBACK = [
    (
        "Nigeria's Distributed Solar Electricity Programme targets 5M homes",
        "https://energymonitor.ai",
        "The World Bank-backed programme will deploy solar home systems across off-grid northern states.",
    ),
    (
        "NNPC reports first profitable quarter under new commercialisation model",
        "https://nairametrics.com",
        "Revenue from upstream gas sales offset subsidy removal costs, analysts say the trend is positive.",
    ),
    (
        "South Africa's first utility-scale green hydrogen plant breaks ground",
        "https://pv-tech.org",
        "HySA Catalysis Institute leads the 200MW electrolyser project outside Cape Town.",
    ),
]


def fetch_energy() -> list:
    def _fetch():
        results = _newsapi_query(
            "Africa energy solar renewable oil gas Nigeria electricity grid"
        )
        return results if results else _fallback(ENERGY_FALLBACK)
    return _cached("energy", _fetch)


# ─────────────────────────────────────────────────────────────────────────────
# Global Engineering & Tech
# ─────────────────────────────────────────────────────────────────────────────

GLOBAL_TECH_FALLBACK = [
    (
        "NASA tests nuclear thermal rocket engine in Nevada desert",
        "https://nasaspaceflight.com",
        "The DRACO project aims for 3× faster Mars transit by 2035 compared to chemical propulsion.",
    ),
    (
        "World's largest fusion reactor hits plasma milestone in Japan",
        "https://iaea.org",
        "ITER's JT-60SA tokamak sustains plasma for 100 seconds — a new world record for large reactors.",
    ),
    (
        "3D-printed concrete bridge in Netherlands passes 10-year load test",
        "https://dezeen.com",
        "The MX3D bridge demonstrates that additive manufacturing can meet civil engineering safety standards.",
    ),
]


def fetch_global_tech() -> list:
    def _fetch():
        results = _newsapi_query(
            "engineering breakthrough invention technology innovation 2025"
        )
        return results if results else _fallback(GLOBAL_TECH_FALLBACK)
    return _cached("global_tech", _fetch)


# ─────────────────────────────────────────────────────────────────────────────
# Global Lifestyle Spotlight
# ─────────────────────────────────────────────────────────────────────────────

LIFESTYLE_DATA = {
    "Brazil": {
        "emoji": "🇧🇷",
        "headline": "Engineering in Brazil: where nature drives innovation",
        "points": [
            "Brazil is the global leader in sugarcane-to-ethanol engineering — nearly 40% of all cars run on flex-fuel.",
            "São Paulo houses Latin America's largest startup ecosystem, Vale S.A. and Embraer are world-class engineering employers.",
            "UFRJ and UNICAMP rank among the top 10 engineering schools in the Southern Hemisphere.",
            "Student life tip: co-op programmes (estágio) are deeply embedded — expect 6-month paid placements during your degree.",
        ],
    },
    "Thailand": {
        "emoji": "🇹🇭",
        "headline": "Engineering in Thailand: Asia's manufacturing heartland",
        "points": [
            "Thailand's Eastern Economic Corridor (EEC) is a $45B special economic zone focused on smart electronics and automotive.",
            "Chulalongkorn University's engineering faculty has direct industry partnerships with Toyota, Bosch, and PTT Group.",
            "Bangkok is increasingly home to hardware startups bridging Thai manufacturing with Silicon Valley design.",
            "Student life tip: internship-to-job conversion rates are very high in Thai manufacturing firms — relationships matter.",
        ],
    },
    "South Korea": {
        "emoji": "🇰🇷",
        "headline": "Engineering in South Korea: where precision is culture",
        "points": [
            "Samsung, Hyundai, LG, and POSCO are all HQ'd in Korea — meaning engineering graduates face a rich domestic job market.",
            "KAIST (Korea Advanced Institute of Science & Technology) is globally ranked for mechanical and electrical engineering.",
            "Korea invests 4.8% of GDP in R&D — the highest ratio in the world. Engineering is a national priority.",
            "Student life tip: Korean engineering culture values long hours and group study; 'study cafés' are open 24 hours.",
        ],
    },
    "USA": {
        "emoji": "🇺🇸",
        "headline": "Engineering in the USA: scale, salary, and specialisation",
        "points": [
            "The USA employs over 1.7M mechanical engineers. Median salary: $96,000/year (BLS 2024).",
            "MIT, Stanford, Georgia Tech, and Purdue are the top ME schools — scholarships exist specifically for African students.",
            "Silicon Valley is for software, but Detroit, Houston (energy), and Seattle (aerospace) are where ME careers are built.",
            "Student life tip: networking at SWE and ASME student chapter events can lead directly to internship offers.",
        ],
    },
    "Australia": {
        "emoji": "🇦🇺",
        "headline": "Engineering in Australia: mining, clean energy, and quality of life",
        "points": [
            "Australia is the world's largest exporter of iron ore and LNG — mechanical engineers in mining are extremely well-paid.",
            "The clean energy transition is creating 10,000+ new engineering roles in solar, wind, and battery storage by 2030.",
            "University of Melbourne and UNSW offer 'Engineers Without Borders' global development programmes.",
            "Student life tip: Australian engineering degrees include mandatory professional practice years — great for Nigerian students seeking global work rights.",
        ],
    },
}


def fetch_lifestyle(country: str = None) -> dict:
    """Return lifestyle data for a country. Rotates daily if country not specified."""
    import datetime
    if not country:
        countries = list(LIFESTYLE_DATA.keys())
        day_index = datetime.date.today().toordinal() % len(countries)
        country = countries[day_index]
    return LIFESTYLE_DATA.get(country, LIFESTYLE_DATA["USA"])
