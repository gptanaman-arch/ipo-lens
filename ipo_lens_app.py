import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, date, timedelta
import warnings, re, time
warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="IPO Lens India",
    page_icon="🔭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════
# CSS — Black Panther: Deep black + Neon Violet
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background: #050508 !important;
    color: #D4C5F9;
    -webkit-font-smoothing: antialiased;
}
.main { background: #050508 !important; }
.block-container {
    padding: 0.6rem 0.8rem 3rem !important;
    max-width: 1300px !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: #050508; }
::-webkit-scrollbar-thumb { background: #7C3AED; border-radius: 4px; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #08080F !important;
    border-right: 1px solid #1A1030 !important;
}
section[data-testid="stSidebar"] * { color: #D4C5F9 !important; }
section[data-testid="stSidebar"] .stSelectbox > div > div,
section[data-testid="stSidebar"] input {
    background: #0F0A1E !important;
    border: 1px solid #2D1B69 !important;
    border-radius: 8px !important;
    color: #E9E0FF !important;
    font-size: 13px !important;
}
section[data-testid="stSidebar"] .stButton > button {
    width: 100% !important;
    background: linear-gradient(135deg, #5B21B6, #7C3AED) !important;
    color: #fff !important; border: none !important;
    border-radius: 8px !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important; font-size: 15px !important;
    padding: 13px !important; letter-spacing: 1px;
    transition: all 0.25s !important;
    text-transform: uppercase;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: linear-gradient(135deg, #7C3AED, #A855F7) !important;
    box-shadow: 0 0 20px rgba(124,58,237,0.6) !important;
    transform: translateY(-1px) !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: #0F0A1E;
    border: 1px solid #1A1030;
    border-radius: 10px; padding: 4px; gap: 2px;
    overflow-x: auto; flex-wrap: nowrap; scrollbar-width: none;
}
.stTabs [data-baseweb="tab-list"]::-webkit-scrollbar { display: none; }
.stTabs [data-baseweb="tab"] {
    border-radius: 7px; font-weight: 600; font-size: 12.5px;
    color: #6B46C1 !important; padding: 8px 16px;
    white-space: nowrap; flex-shrink: 0;
    font-family: 'Rajdhani', sans-serif !important;
    letter-spacing: 0.5px;
}
.stTabs [aria-selected="true"] {
    background: #1A0F3A !important;
    color: #C084FC !important;
    box-shadow: 0 0 12px rgba(124,58,237,0.3) !important;
}

/* ── Cards ── */
.vcard {
    background: #0A0714;
    border: 1px solid #1A1030;
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 14px;
    position: relative;
    overflow: hidden;
}
.vcard::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, #7C3AED, #A855F7, #7C3AED);
    border-radius: 14px 14px 0 0;
}

/* ── Hero banner ── */
.hero-wrap {
    background: #08080F;
    border: 1px solid #1A1030;
    border-radius: 18px;
    padding: clamp(20px,4vw,36px) clamp(20px,4vw,40px);
    margin-bottom: 18px;
    position: relative; overflow: hidden;
}
.hero-wrap::before {
    content: '';
    position: absolute; top: -120px; right: -80px;
    width: 400px; height: 400px;
    background: radial-gradient(circle, rgba(124,58,237,0.14) 0%, transparent 65%);
    pointer-events: none;
}
.hero-wrap::after {
    content: '';
    position: absolute; bottom: -60px; left: 40%;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(168,85,247,0.08) 0%, transparent 65%);
    pointer-events: none;
}
.hero-name {
    font-family: 'Rajdhani', sans-serif;
    font-size: clamp(22px,5vw,38px);
    font-weight: 700; color: #F0EAFF;
    letter-spacing: 0.5px; line-height: 1.1;
}
.hero-sub {
    font-size: 13px; color: #6B46C1; margin-top: 6px;
    font-family: 'Inter', sans-serif;
}
.violet-tag {
    display: inline-block;
    background: rgba(124,58,237,0.18);
    border: 1px solid rgba(124,58,237,0.45);
    border-radius: 6px; padding: 2px 10px;
    font-size: 11px; color: #A855F7; font-weight: 700;
    font-family: 'Rajdhani', sans-serif;
    letter-spacing: 1px; text-transform: uppercase;
    margin-right: 6px;
}
.badge-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
.hbadge {
    background: #0F0A1E; border: 1px solid #2D1B69;
    border-radius: 20px; padding: 3px 12px;
    font-size: 11px; color: #9333EA;
}

/* ── KPI strip ── */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px; margin-bottom: 16px;
}
@media(min-width:700px){ .kpi-grid { grid-template-columns: repeat(6,1fr); } }
.kpi-cell {
    background: #0A0714;
    border: 1px solid #1A1030;
    border-top: 3px solid var(--vc, #7C3AED);
    border-radius: 12px;
    padding: 14px 12px;
    transition: all 0.2s;
}
.kpi-cell:hover { transform: translateY(-2px); box-shadow: 0 6px 24px rgba(124,58,237,0.2); }
.kpi-lbl { font-size: 9.5px; font-weight: 600; color: #6B46C1; text-transform: uppercase; letter-spacing: 0.9px; margin-bottom: 6px; }
.kpi-val { font-family: 'Rajdhani', sans-serif; font-size: clamp(16px,3vw,24px); font-weight: 700; color: #F0EAFF; line-height: 1; }
.kpi-hint { font-size: 9.5px; color: #4C1D95; margin-top: 4px; }

/* ── Section titles ── */
.sec-hd {
    font-family: 'Rajdhani', sans-serif;
    font-size: 15px; font-weight: 700; color: #E9E0FF;
    margin-bottom: 14px; padding-bottom: 10px;
    border-bottom: 1px solid #1A1030;
    letter-spacing: 0.5px;
}
.vdot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 8px; flex-shrink:0; }

/* ── Verdict cards ── */
.verdict-buy {
    background: linear-gradient(135deg, #0A1A0A, #071407);
    border: 2px solid #16A34A;
    border-radius: 14px; padding: 22px 24px;
    box-shadow: 0 0 30px rgba(22,163,74,0.2);
}
.verdict-caution {
    background: linear-gradient(135deg, #1A1200, #120E00);
    border: 2px solid #D97706;
    border-radius: 14px; padding: 22px 24px;
    box-shadow: 0 0 30px rgba(217,119,6,0.2);
}
.verdict-avoid {
    background: linear-gradient(135deg, #1A0808, #120505);
    border: 2px solid #DC2626;
    border-radius: 14px; padding: 22px 24px;
    box-shadow: 0 0 30px rgba(220,38,38,0.2);
}
.verdict-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: clamp(28px,5vw,42px);
    font-weight: 700; letter-spacing: 2px;
    text-transform: uppercase;
}
.verdict-sub { font-size: 13px; color: #9CA3AF; margin-top: 8px; line-height: 1.7; }

/* ── Score ring ── */
.score-ring-outer {
    display: flex; flex-direction: column;
    align-items: center; padding: 18px 10px;
}
.score-ring {
    width: clamp(110px,22vw,140px);
    height: clamp(110px,22vw,140px);
    border-radius: 50%;
    border: 7px solid var(--rc, #7C3AED);
    background: #050508;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    box-shadow: 0 0 28px var(--rg, rgba(124,58,237,0.4));
}
.score-num {
    font-family: 'Rajdhani', sans-serif;
    font-size: clamp(32px,6vw,44px);
    font-weight: 700; color: var(--rc, #A855F7);
    line-height: 1;
}
.score-denom { font-size: 12px; color: #6B46C1; }
.score-label { font-family: 'Rajdhani', sans-serif; font-size: 13px; font-weight: 600; margin-top: 10px; letter-spacing: 1px; }

/* ── Risk meter ── */
.risk-low    { color: #4ADE80; font-weight: 700; }
.risk-medium { color: #FBBF24; font-weight: 700; }
.risk-high   { color: #F87171; font-weight: 700; }

/* ── About section ── */
.about-box {
    background: #08080F;
    border: 1px solid #1A1030;
    border-radius: 12px;
    padding: 20px 22px;
    margin-bottom: 14px;
}
.about-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 20px; font-weight: 700; color: #C084FC;
    margin-bottom: 6px; letter-spacing: 0.5px;
}
.about-body {
    font-size: 13px; color: #9CA3AF; line-height: 1.85;
}
.about-body b { color: #D4C5F9; }

/* ── Use of proceeds bar ── */
.proc-bar-wrap { margin: 6px 0 10px; }
.proc-bar-row { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; }
.proc-bar-label { font-size: 11px; color: #9333EA; min-width: 140px; font-weight: 600; }
.proc-bar-bg { flex: 1; background: #1A1030; border-radius: 4px; height: 10px; }
.proc-bar-fill { height: 10px; border-radius: 4px; background: linear-gradient(90deg, #7C3AED, #A855F7); }
.proc-bar-pct { font-size: 11px; color: #C084FC; font-family: 'JetBrains Mono', monospace; min-width: 38px; text-align: right; }

/* ── Subscription bar ── */
.sub-bar-wrap { margin-top: 12px; }
.sub-bar-row { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.sub-lbl { font-size: 11px; color: #9CA3AF; min-width: 80px; font-weight: 600; }
.sub-bg { flex: 1; background: #1A1030; border-radius: 4px; height: 18px; position: relative; overflow: hidden; }
.sub-fill { height: 18px; border-radius: 4px; display: flex; align-items: center; padding-left: 8px; }
.sub-x { font-size: 10px; font-family: 'JetBrains Mono', monospace; font-weight: 600; color: #fff; }

/* ── Ratio table ── */
.rtw { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.rt { width: 100%; border-collapse: collapse; font-size: clamp(11px,2vw,13px); min-width: 300px; }
.rt th { background: #0F0A1E; color: #6B46C1; font-weight: 700; font-size: 10px;
         padding: 10px 14px; text-align: center; text-transform: uppercase; letter-spacing: 0.8px; }
.rt th:first-child { text-align: left; }
.rt td { padding: 9px 14px; border-bottom: 1px solid #0F0A1E; text-align: center; color: #C9D1D9; }
.rt td:first-child { text-align: left; color: #E9E0FF; font-weight: 500; }
.rt tr:hover td { background: #0A0714; }
.rt .pos { color: #4ADE80; font-weight: 600; }
.rt .neg { color: #F87171; font-weight: 600; }
.rt .cat td { background: #0F0A1E !important; color: #7C3AED !important; font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; }

/* ── Red flag chips ── */
.flag-wrap { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.flag-chip {
    padding: 5px 12px; border-radius: 20px; font-size: 11px; font-weight: 600;
    font-family: 'Rajdhani', sans-serif; letter-spacing: 0.5px;
}
.flag-red   { background: rgba(220,38,38,0.1);  border: 1px solid rgba(220,38,38,0.4);  color: #F87171; }
.flag-amber { background: rgba(217,119,6,0.1);  border: 1px solid rgba(217,119,6,0.4);  color: #FBBF24; }
.flag-green { background: rgba(74,222,128,0.08); border: 1px solid rgba(74,222,128,0.3); color: #4ADE80; }

/* ── GMP indicator ── */
.gmp-pos { color: #4ADE80; font-family: 'Rajdhani',sans-serif; font-size: 22px; font-weight: 700; }
.gmp-neg { color: #F87171; font-family: 'Rajdhani',sans-serif; font-size: 22px; font-weight: 700; }
.gmp-sub { font-size: 11px; color: #6B46C1; margin-top: 2px; }

/* ── Download btn ── */
.stDownloadButton > button {
    background: #0F0A1E !important; color: #C084FC !important;
    border: 1px solid #2D1B69 !important; border-radius: 8px !important;
    font-weight: 600 !important; font-size: 13px !important;
    width: 100% !important; padding: 10px !important; transition: all 0.2s !important;
    font-family: 'Rajdhani', sans-serif !important; letter-spacing: 0.5px;
    text-transform: uppercase;
}
.stDownloadButton > button:hover { background: #1A1030 !important; border-color: #7C3AED !important; }

/* ── Metrics ── */
[data-testid="stMetric"] { background: #0A0714 !important; border: 1px solid #1A1030 !important; border-radius: 10px !important; padding: 12px 14px !important; }
[data-testid="stMetricLabel"] { color: #6B46C1 !important; font-size: 11px !important; }
[data-testid="stMetricValue"] { color: #E9E0FF !important; font-family: 'Rajdhani',sans-serif !important; font-size: 22px !important; }

/* ── Empty state ── */
.empty-state { text-align: center; padding: 70px 20px; }
.empty-icon { font-size: 64px; margin-bottom: 18px; }
.empty-title { font-family: 'Rajdhani', sans-serif; font-size: clamp(22px,4vw,30px); font-weight: 700; color: #E9E0FF; margin-bottom: 10px; letter-spacing: 1px; }
.empty-sub { color: #4C1D95; font-size: 13.5px; line-height: 1.9; }

/* ── Footer ── */
.footer { text-align: center; color: #2D1B69; font-size: 11px; padding: 20px; border-top: 1px solid #1A1030; margin-top: 20px; }

/* ── Sidebar logo ── */
.sb-logo { padding: 20px 16px 14px; border-bottom: 1px solid #1A1030; margin-bottom: 8px; }
.sb-title { font-family: 'Rajdhani', sans-serif; font-size: 22px; font-weight: 700; color: #E9E0FF !important; letter-spacing: 1px; }
.sb-label { font-size: 10px !important; color: #4C1D95 !important; text-transform: uppercase; letter-spacing: 1.2px; font-weight: 700; margin-top: 14px; display: block; }
.v-dot { display: inline-block; width: 8px; height: 8px; background: #7C3AED; border-radius: 50%;
         box-shadow: 0 0 8px #7C3AED; margin-right: 6px; vertical-align: middle;
         animation: vpulse 2s infinite; }
@keyframes vpulse { 0%,100%{box-shadow:0 0 8px #7C3AED;} 50%{box-shadow:0 0 18px #A855F7;} }

hr { border-color: #1A1030 !important; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# IPOALERTS.IN API ENGINE  — reliable, structured JSON
# ══════════════════════════════════════════════════════════════
import re as _re
from datetime import datetime as _dt

IPOALERTS_KEY = "94d80a8601f5cf3684c56685b40a6809d9bdab9e447a5edbbf3cac0228acf780"
IPOALERTS_BASE = "https://api.ipoalerts.in"
API_HEADERS = {"x-api-key": IPOALERTS_KEY, "Accept": "application/json"}


def _api_get(endpoint, params=None):
    """Make a GET request to ipoalerts.in. Returns parsed JSON or None on failure."""
    try:
        resp = requests.get(
            f"{IPOALERTS_BASE}{endpoint}",
            headers=API_HEADERS,
            params=params or {},
            timeout=15,
        )
        if resp.status_code == 200:
            return resp.json()
    except Exception:
        pass
    return None


def _parse_price_band(price_range):
    """Parse '304-321' or '321' into (304, 321)."""
    if not price_range:
        return (0, 0)
    nums = _re.findall(r"\d+", str(price_range).replace(",", ""))
    if len(nums) >= 2:
        return (int(nums[0]), int(nums[1]))
    elif len(nums) == 1:
        return (int(nums[0]), int(nums[0]))
    return (0, 0)


def _parse_issue_size(issue_size_str):
    """Parse '2981cr' or '2,981 Cr' into integer crores."""
    if not issue_size_str:
        return 0
    nums = _re.findall(r"[\d,]+", str(issue_size_str).replace(",", ""))
    return int(nums[0]) if nums else 0


def _norm_status(api_status):
    """Normalise ipoalerts status string to our display format."""
    s = (api_status or "").lower()
    if s == "open":       return "OPEN"
    if s == "upcoming":   return "UPCOMING"
    if s == "announced":  return "UPCOMING"
    if s == "listed":     return "RECENTLY LISTED"
    if s == "closed":     return "RECENTLY LISTED"
    return "LISTED"


def _api_ipo_to_entry(item):
    """Convert a single ipoalerts IPO object into our internal ipo dict format."""
    pb       = _parse_price_band(item.get("priceRange"))
    lot_sz   = item.get("minQty") or 0
    issue_sz = _parse_issue_size(item.get("issueSize"))
    status   = _norm_status(item.get("status"))

    # Listing gain — API returns string like "15.5" or "-2"
    lg_str = item.get("listingGain")
    try:
        listing_gain = float(lg_str) if lg_str else None
    except (ValueError, TypeError):
        listing_gain = None

    # Build about text from API fields
    about_parts = []
    if item.get("about"):
        about_parts.append(item["about"])
    strengths = item.get("strengths") or []
    risks     = item.get("risks") or []

    about_text = item.get("about") or f"{item.get('name','')} — details from NSE/BSE filing."

    entry = {
        "_live":           True,
        "_api_id":         item.get("id"),
        "_slug":           item.get("slug"),
        "exchange":        (item.get("source") or "NSE").upper() + "/BSE",
        "status":          status,
        "sector":          "—",          # API doesn't provide sector; enriched from curated if matched
        "price_band":      pb,
        "lot_size":        lot_sz,
        "issue_size":      issue_sz,
        "open_date":       item.get("startDate") or "TBA",
        "close_date":      item.get("endDate")   or "TBA",
        "listing_date":    item.get("listingDate"),
        "listing_gain":    listing_gain,
        "promoter_holding": 0,
        "promoter_selling": False,
        "about":           about_text,
        "business_model":  "Refer to the DRHP/prospectus for full business model details.",
        "proceeds":        {},
        "financials":      {},
        "years":           [],
        "peers":           [],
        "subscription":    {"QIB": 0, "NII": 0, "Retail": 0, "Total": 0},
        "gmp":             0,
        "gmp_trend":       "stable",
        "strengths":       strengths,
        "risks":           risks,
        "prospectus_url":  item.get("prospectusUrl"),
        "nse_url":         item.get("nseInfoUrl"),
    }

    # If listing gain exists and status is listed, add listing_price approximation
    if listing_gain is not None and pb[1] > 0:
        entry["listing_price"] = round(pb[1] * (1 + listing_gain / 100))

    return entry


def fetch_live_ipos():
    """
    Fetch ALL active IPOs from ipoalerts.in API.
    Tries with and without type filter. Stores debug info in session state.
    Returns list of (name, entry) tuples.
    """
    results = []
    debug_log = []

    for status in ["open", "upcoming", "announced", "listed", "closed"]:
        # Try without type filter first (broader), then with EQ
        for params in [
            {"status": status, "limit": 50},
            {"status": status, "type": "EQ", "limit": 50},
            {"status": status, "type": "EQ,SME", "limit": 50},
        ]:
            try:
                resp = requests.get(
                    f"{IPOALERTS_BASE}/ipos",
                    headers=API_HEADERS,
                    params=params,
                    timeout=15,
                )
                debug_log.append(f"{status} ({params.get('type','no-type')}): HTTP {resp.status_code}")
                if resp.status_code == 200:
                    data = resp.json()
                    count = len(data.get("ipos", []))
                    debug_log[-1] += f" → {count} IPOs"
                    if count > 0:
                        for item in data["ipos"]:
                            name = item.get("name", "")
                            # skip duplicates
                            if any(n == name for n,_ in results):
                                continue
                            entry = _api_ipo_to_entry(item)
                            entry["_api_status"] = status
                            results.append((name, entry))
                        break   # got results for this status, no need to try other param combos
                else:
                    debug_log[-1] += f" → {resp.text[:100]}"
            except Exception as ex:
                debug_log.append(f"{status}: ERROR {str(ex)[:80]}")
            break   # only retry if first call returns 0 results

    # Store debug info so sidebar can display it
    try:
        st.session_state["_api_debug"] = debug_log
    except Exception:
        pass

    return results


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_yf_financials(ticker):
    """Fetch 3-year financials from Yahoo Finance."""
    out = {"financials": {}, "years": [], "pe": None, "pb": None, "roe": None, "debt_equity": None}
    try:
        tk   = yf.Ticker(ticker)
        info = tk.info
        out["pe"]          = round(info.get("trailingPE") or 0, 1) or None
        out["pb"]          = round(info.get("priceToBook") or 0, 2) or None
        out["roe"]         = round((info.get("returnOnEquity") or 0)*100, 1)
        out["debt_equity"] = round((info.get("debtToEquity") or 0)/100, 2)

        inc = tk.income_stmt
        bal = tk.balance_sheet

        if inc is not None and not inc.empty:
            cols = inc.columns[:3]
            out["years"] = list(reversed([str(c.year) for c in cols]))

            def pick(df, *keys):
                for k in keys:
                    m = [c for c in df.index if k.lower() in c.lower()]
                    if m:
                        vals = df.loc[m[0], cols].tolist()
                        return [round(v/1e7, 0) if (v and not pd.isna(v)) else None for v in reversed(vals)]
                return [None]*3

            rev = pick(inc, "Total Revenue", "Revenue")
            ni  = pick(inc, "Net Income")
            gp  = pick(inc, "Gross Profit")
            gm  = [round(gp[i]/rev[i]*100,1) if rev[i] and gp[i] is not None else None for i in range(3)]
            nm  = [round(ni[i]/rev[i]*100,1)  if rev[i] and ni[i] is not None else None for i in range(3)]

            out["financials"] = {"Revenue (Cr)": rev, "Net Income (Cr)": ni,
                                 "Gross Margin %": gm, "Net Margin %": nm}

            if bal is not None and not bal.empty:
                eq_m  = [c for c in bal.index if "equity" in c.lower() and "total" in c.lower()]
                de_m  = [c for c in bal.index if "debt"   in c.lower() and "total" in c.lower()]
                ni_row = [c for c in inc.index if "net income" in c.lower()]
                if eq_m:
                    eq_v  = bal.loc[eq_m[0], cols[:3]].tolist()
                    ni_v  = inc.loc[ni_row[0], cols].tolist() if ni_row else [0,0,0]
                    de_v  = bal.loc[de_m[0], cols[:3]].tolist() if de_m else [0,0,0]
                    roe_l, dter_l = [], []
                    for eq, n, d in zip(eq_v, ni_v, de_v):
                        safe = eq and not pd.isna(eq) and eq != 0
                        roe_l.append(round(n/eq*100, 1) if safe else None)
                        dter_l.append(round(d/eq,    2) if safe else None)
                    out["financials"]["ROE %"]       = list(reversed(roe_l))
                    out["financials"]["Debt/Equity"] = list(reversed(dter_l))
                    if dter_l[0]: out["debt_equity"] = round(dter_l[0] or 0, 2)
    except Exception:
        pass
    return out


# ══════════════════════════════════════════════════════════════
# IPO DATABASE — Updated March 2026 (API fallback + curated)
# ══════════════════════════════════════════════════════════════
IPO_DATA = {
    # ── CURRENTLY OPEN (March 16–18, 2026) ──────────────────────
    "── OPEN NOW ──": None,
    "GSP Crop Science": {
        "status": "OPEN", "exchange": "NSE/BSE",
        "price_band": (304, 320), "lot_size": 46, "issue_size": 400,
        "open_date": "Mar 16, 2026", "close_date": "Mar 18, 2026",
        "listing_date": "Mar 24, 2026",
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 0.0, "NII": 0.0, "Retail": 0.0, "Total": 0.0},
        "sector": "Agrochemicals", "promoter_holding": 65.0, "promoter_selling": True,
        "about": "GSP Crop Science is a research-driven agrochemical company founded in 1985, manufacturing insecticides, herbicides, fungicides, and plant growth regulators. With 40+ years of experience, the company holds 102 patents and has 108 more in process. It operates five manufacturing plants in Gujarat and J&K with a total capacity of ~59,000 MTPA. It serves 20 states in India and exports internationally.",
        "business_model": "Manufactures and sells crop protection formulations and technical-grade chemicals to farmers, distributors, and exporters. Revenue split: ~80% domestic, ~20% exports. Fresh issue proceeds go to debt repayment and working capital.",
        "proceeds": {"Debt Repayment": 50, "Working Capital": 30, "Offer for Sale (Promoter)": 20},
        "financials": {
            "Revenue (Cr)": [520, 634, 780],
            "Net Income (Cr)": [38, 52, 71],
            "Gross Margin %": [38.2, 39.1, 40.3],
            "Net Margin %": [7.3, 8.2, 9.1],
            "ROE %": [14.2, 16.8, 18.3],
            "Debt/Equity": [0.9, 0.7, 0.6],
        },
        "years": ["FY23", "FY24", "FY25"],
        "pe": 18.3, "pb": 3.2, "roe": 18.3, "debt_equity": 0.6,
        "peers": ["PIIND.NS", "RALLIS.NS", "BAYERCROP.NS"],
    },
    "Innovision": {
        "status": "OPEN", "exchange": "NSE/BSE",
        "price_band": (521, 548), "lot_size": 27, "issue_size": 323,
        "open_date": "Mar 10, 2026", "close_date": "Mar 17, 2026",
        "listing_date": "Mar 20, 2026",
        "gmp": 19, "gmp_trend": "stable",
        "subscription": {"QIB": 12.27, "NII": 0.68, "Retail": 0.26, "Total": 0.52},
        "sector": "Manpower / Facility Management", "promoter_holding": 72.0, "promoter_selling": True,
        "about": "Innovision Ltd (founded 2007) is a Delhi-based manpower and facility management company providing private security, integrated facility management, workforce solutions, toll plaza operations, and skill development training. It serves 200+ organisations across 1,300+ locations in India in healthcare, logistics, retail, BFSI, and government sectors.",
        "business_model": "Long-term service contracts with corporates and government bodies. Revenue from manpower outsourcing, security services, and IFM. Net revenue grew 75% YoY to Rs 893 Cr in FY25. Fresh issue proceeds go to debt repayment and working capital.",
        "proceeds": {"Debt Repayment": 55, "Working Capital": 30, "Offer for Sale": 15},
        "financials": {
            "Revenue (Cr)": [312, 510, 893],
            "Net Income (Cr)": [5.1, 10.4, 30.0],
            "Gross Margin %": [8.2, 9.1, 11.4],
            "Net Margin %": [1.6, 2.0, 3.4],
            "ROE %": [12.1, 18.4, 28.7],
            "Debt/Equity": [1.2, 1.0, 0.8],
        },
        "years": ["FY23", "FY24", "FY25"],
        "pe": 28.5, "pb": 6.2, "roe": 28.7, "debt_equity": 0.8,
        "peers": ["QUESS.NS", "TEAMLEASE.NS"],
    },
    # ── UPCOMING ────────────────────────────────────────────────
    "── UPCOMING ──": None,
    "CMPDI (Coal India)": {
        "status": "UPCOMING", "exchange": "NSE/BSE",
        "price_band": (163, 172), "lot_size": 80, "issue_size": 1842,
        "open_date": "Mar 20, 2026", "close_date": "Mar 24, 2026",
        "listing_date": "Mar 30, 2026",
        "gmp": 24, "gmp_trend": "rising",
        "subscription": {"QIB": 0.0, "NII": 0.0, "Retail": 0.0, "Total": 0.0},
        "sector": "Mining Consultancy / PSU", "promoter_holding": 100.0, "promoter_selling": True,
        "about": "Central Mine Planning & Design Institute (CMPDI) is a wholly-owned subsidiary of Coal India Limited, established in 1974. It provides end-to-end consultancy services across the coal and mineral sectors — mine planning, exploration, environmental advisory, and remote sensing. CMPDI holds an estimated 61% share of the domestic coal and mineral consultancy market. This IPO is entirely an Offer for Sale by Coal India.",
        "business_model": "Provides consultancy and engineering services to Coal India subsidiaries and external clients. Revenue is largely captive from the Coal India group, providing stability. OFS-only IPO — no fresh capital raised by CMPDI.",
        "proceeds": {"Offer for Sale (Coal India Divestment)": 100},
        "financials": {
            "Revenue (Cr)": [1105, 1234, 1389],
            "Net Income (Cr)": [198, 241, 278],
            "Gross Margin %": [None, None, None],
            "Net Margin %": [17.9, 19.5, 20.0],
            "ROE %": [22.1, 24.5, 26.2],
            "Debt/Equity": [0.0, 0.0, 0.0],
        },
        "years": ["FY23", "FY24", "FY25"],
        "pe": 14.8, "pb": 3.4, "roe": 26.2, "debt_equity": 0.0,
        "peers": ["COALINDIA.NS", "MOIL.NS"],
    },
    "Hero Fincorp": {
        "status": "UPCOMING", "exchange": "NSE/BSE",
        "price_band": (0, 0), "lot_size": 0, "issue_size": 3668,
        "open_date": "TBA", "close_date": "TBA",
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 0.0, "NII": 0.0, "Retail": 0.0, "Total": 0.0},
        "sector": "NBFC / Financial Services", "promoter_holding": 63.5, "promoter_selling": True,
        "about": "Hero Fincorp is one of India's largest two-wheeler focused NBFCs, promoted by the Hero Group. It provides retail financing for two-wheelers, personal loans, SME loans, and used vehicle finance. With a loan book of over Rs 18,000 crore, it is among the top financiers for Hero MotoCorp dealers across India.",
        "business_model": "Two-wheeler loans form ~70% of the book. Growing into personal loans and SME lending. Revenue from interest income on the loan portfolio. DRHP filed; date not announced yet.",
        "proceeds": {"Fresh Issue": 60, "Offer for Sale": 40},
        "financials": {
            "Revenue (Cr)": [2340, 3012, 3890],
            "Net Income (Cr)": [312, 408, 521],
            "Gross Margin %": [None, None, None],
            "Net Margin %": [13.3, 13.5, 13.4],
            "ROE %": [14.2, 16.1, 17.8],
            "Debt/Equity": [4.2, 4.5, 4.8],
        },
        "years": ["FY23", "FY24", "FY25"],
        "pe": None, "pb": None, "roe": 17.8, "debt_equity": 4.8,
        "peers": ["BAJFINANCE.NS", "BAJAJFINSV.NS", "SHRIRAMFIN.NS"],
    },
    "InCred Holdings": {
        "status": "UPCOMING", "exchange": "NSE/BSE",
        "price_band": (0, 0), "lot_size": 0, "issue_size": 2000,
        "open_date": "TBA", "close_date": "TBA",
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 0.0, "NII": 0.0, "Retail": 0.0, "Total": 0.0},
        "sector": "NBFC / Fintech", "promoter_holding": 55.0, "promoter_selling": False,
        "about": "InCred Holdings is a diversified financial services company offering personal loans, education loans, SME loans, and wealth management. Founded by former Deutsche Bank executives, InCred uses technology and data analytics to underwrite loans faster than traditional NBFCs. It has disbursed over Rs 25,000 crore in loans since inception.",
        "business_model": "Technology-driven NBFC with strong focus on education and personal lending. Revenue from interest income, fee income, and wealth advisory. DRHP filed with SEBI; listing date TBA.",
        "proceeds": {"Fresh Issue (Growth Capital)": 70, "Offer for Sale": 30},
        "financials": {
            "Revenue (Cr)": [890, 1230, 1680],
            "Net Income (Cr)": [82, 148, 224],
            "Gross Margin %": [None, None, None],
            "Net Margin %": [9.2, 12.0, 13.3],
            "ROE %": [11.2, 15.4, 18.6],
            "Debt/Equity": [3.8, 4.1, 4.3],
        },
        "years": ["FY23", "FY24", "FY25"],
        "pe": None, "pb": None, "roe": 18.6, "debt_equity": 4.3,
        "peers": ["BAJFINANCE.NS", "CHOLAFIN.NS"],
    },
    # ── RECENTLY CLOSED / LISTED (March 2026) ───────────────────
    "── RECENTLY CLOSED ──": None,
    "SEDEMAC Mechatronics": {
        "status": "RECENTLY LISTED", "exchange": "NSE/BSE",
        "price_band": (1287, 1352), "lot_size": 11, "issue_size": 1087,
        "open_date": "Mar 04, 2026", "close_date": "Mar 06, 2026",
        "listing_price": 1535, "listing_gain": 13.54,
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 8.2, "NII": 1.4, "Retail": 0.8, "Total": 2.68},
        "sector": "Auto Components / Engineering", "promoter_holding": 68.4, "promoter_selling": True,
        "about": "SEDEMAC Mechatronics is a precision engineering company that designs and manufactures engine management systems and mechatronic solutions for two-wheelers and small engines. Its products include auto-choke systems, electronic fuel injection, and governor systems. Key clients include Hero MotoCorp, Honda, TVS, and Bajaj Auto.",
        "business_model": "B2B supply of precision mechatronic components to two-wheeler OEMs. Long-term supply agreements with top OEMs. Revenue is highly dependent on two-wheeler industry volume. Entirely OFS — promoters were exiting.",
        "proceeds": {"Offer for Sale (Promoter Exit)": 100},
        "financials": {
            "Revenue (Cr)": [178, 224, 289],
            "Net Income (Cr)": [42, 58, 74],
            "Gross Margin %": [42.1, 43.8, 44.2],
            "Net Margin %": [23.6, 25.9, 25.6],
            "ROE %": [28.4, 31.2, 33.1],
            "Debt/Equity": [0.05, 0.04, 0.02],
        },
        "years": ["FY23", "FY24", "FY25"],
        "pe": 52.4, "pb": 16.8, "roe": 33.1, "debt_equity": 0.02,
        "peers": ["BOSCHLTD.NS", "MOTHERSON.NS", "ENDURANCE.NS"],
    },
    "Rajputana Stainless": {
        "status": "RECENTLY LISTED", "exchange": "NSE/BSE",
        "price_band": (116, 122), "lot_size": 110, "issue_size": 255,
        "open_date": "Mar 09, 2026", "close_date": "Mar 11, 2026",
        "listing_date": "Mar 16, 2026",
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 0.4, "NII": 0.5, "Retail": 1.1, "Total": 0.77},
        "sector": "Steel / Manufacturing", "promoter_holding": 70.2, "promoter_selling": True,
        "about": "Rajputana Stainless is a stainless steel manufacturer based in Rajasthan, producing stainless steel products including sheets, coils, and strips. The company serves industrial clients in chemicals, pharmaceuticals, food processing, and construction sectors.",
        "business_model": "Manufactures and sells stainless steel flat products. Revenue from domestic industrial clients and exports. Mixed fresh issue and OFS.",
        "proceeds": {"Capacity Expansion": 60, "Working Capital": 25, "Offer for Sale": 15},
        "financials": {
            "Revenue (Cr)": [312, 398, 489],
            "Net Income (Cr)": [18, 24, 31],
            "Gross Margin %": [14.2, 15.1, 15.8],
            "Net Margin %": [5.8, 6.0, 6.3],
            "ROE %": [12.1, 14.2, 15.8],
            "Debt/Equity": [0.8, 0.7, 0.6],
        },
        "years": ["FY23", "FY24", "FY25"],
        "pe": 22.1, "pb": 3.1, "roe": 15.8, "debt_equity": 0.6,
        "peers": ["JSWSTEEL.NS", "TATASTEEL.NS"],
    },
    # ── CLASSIC ARCHIVE ─────────────────────────────────────────
    "── CLASSIC ARCHIVE ──": None,
    "Ather Energy (2025)": {
        "status": "LISTED", "exchange": "NSE/BSE",
        "price_band": (304, 321), "lot_size": 46, "issue_size": 2981,
        "open_date": "Apr 28, 2025", "close_date": "Apr 30, 2025",
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 8.2, "NII": 3.1, "Retail": 1.8, "Total": 1.8},
        "sector": "EV / Clean Energy", "promoter_holding": 37.2, "promoter_selling": False,
        "about": "Ather Energy is India's leading electric two-wheeler manufacturer, known for its smart scooters — the Ather 450 series. Founded in 2013 by IIT Madras alumni Tarun Mehta and Swapnil Jain, the company designs, manufactures, and sells EVs along with building its own fast-charging network called AtherGrid across 100+ cities.",
        "business_model": "Sells premium electric scooters (Rs 1.3L–1.7L), subscription-based connected services, and owns charging infrastructure.",
        "proceeds": {"Product R&D": 40, "Manufacturing Expansion": 30, "Charging Network": 15, "Working Capital": 10, "General Corporate": 5},
        "financials": {"Revenue (Cr)": [1023, 1753, 2219], "Net Income (Cr)": [-864, -1060, -1059],
            "Gross Margin %": [12.1, 18.4, 21.3], "Net Margin %": [-84.5, -60.5, -47.7],
            "ROE %": [None, None, None], "Debt/Equity": [1.8, 2.1, 1.6]},
        "years": ["FY22", "FY23", "FY24"], "pe": None, "pb": 18.4, "roe": None, "debt_equity": 1.6,
        "peers": ["BAJAJ-AUTO.NS", "TATAMOTORS.NS"],
    },
    "Hexaware Technologies (2025)": {
        "status": "LISTED", "exchange": "NSE/BSE",
        "price_band": (674, 708), "lot_size": 21, "issue_size": 8750,
        "open_date": "Feb 12, 2025", "close_date": "Feb 14, 2025",
        "listing_price": 745, "listing_gain": 5.2,
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 18.3, "NII": 6.2, "Retail": 3.1, "Total": 6.97},
        "sector": "IT Services", "promoter_holding": 94.6, "promoter_selling": True,
        "about": "Hexaware Technologies is a global IT and business process services company founded in 1990, serving clients across banking, healthcare, travel, and manufacturing sectors in 50+ countries.",
        "business_model": "Revenue from long-term IT outsourcing contracts, software development, and managed services. North America (65%), Europe (20%), Rest of World (15%).",
        "proceeds": {"Offer for Sale (Promoter Exit)": 100},
        "financials": {"Revenue (Cr)": [7832, 9756, 11996], "Net Income (Cr)": [892, 1019, 1235],
            "Gross Margin %": [31.2, 32.8, 33.4], "Net Margin %": [11.4, 10.4, 10.3],
            "ROE %": [22.1, 24.3, 26.8], "Debt/Equity": [0.12, 0.08, 0.05]},
        "years": ["FY22", "FY23", "FY24"], "pe": 38.2, "pb": 9.8, "roe": 26.8, "debt_equity": 0.05,
        "peers": ["WIPRO.NS", "TECHM.NS", "MPHASIS.NS"],
    },
    "Swiggy (2024)": {
        "status": "LISTED", "exchange": "NSE/BSE",
        "price_band": (371, 390), "lot_size": 38, "issue_size": 11327,
        "open_date": "Nov 06, 2024", "close_date": "Nov 08, 2024",
        "listing_price": 412, "listing_gain": 5.6,
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 11.4, "NII": 2.7, "Retail": 1.1, "Total": 3.59},
        "sector": "Quick Commerce / Food Delivery", "promoter_holding": 0.0, "promoter_selling": False,
        "about": "Swiggy is India's second-largest food delivery and quick commerce platform, serving 500+ cities. It operates Swiggy Food Delivery and Instamart (10-minute grocery delivery), competing directly with Zomato and Blinkit.",
        "business_model": "Commission from restaurant partners (18–25%), delivery fees, Swiggy One subscriptions, and Instamart dark store network.",
        "proceeds": {"New Share Issue (Growth)": 75, "Offer for Sale": 25},
        "financials": {"Revenue (Cr)": [5705, 8265, 11247], "Net Income (Cr)": [-3629, -4179, -2350],
            "Gross Margin %": [44.2, 48.7, 52.1], "Net Margin %": [-63.6, -50.6, -20.9],
            "ROE %": [None, None, None], "Debt/Equity": [0.4, 0.3, 0.2]},
        "years": ["FY22", "FY23", "FY24"], "pe": None, "pb": 12.1, "roe": None, "debt_equity": 0.2,
        "peers": ["ZOMATO.NS"],
    },
    "Hyundai India (2024)": {
        "status": "LISTED", "exchange": "NSE/BSE",
        "price_band": (1865, 1960), "lot_size": 7, "issue_size": 27870,
        "open_date": "Oct 15, 2024", "close_date": "Oct 17, 2024",
        "listing_price": 1934, "listing_gain": -1.3,
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 6.97, "NII": 0.6, "Retail": 0.5, "Total": 2.37},
        "sector": "Automobile", "promoter_holding": 82.5, "promoter_selling": True,
        "about": "Hyundai Motor India is the second-largest car manufacturer in India operating since 1996, selling Creta, i20, Venue, and Verna. ~15% market share in Indian passenger vehicles, exports to 150+ countries.",
        "business_model": "Manufactures and sells passenger vehicles through 1,300+ dealerships. Domestic (80%) and exports (20%). Entire IPO was an OFS — parent Hyundai Korea was selling stake.",
        "proceeds": {"Offer for Sale (Parent Exit)": 100},
        "financials": {"Revenue (Cr)": [47378, 61437, 71302], "Net Income (Cr)": [2909, 4709, 6060],
            "Gross Margin %": [28.4, 29.7, 30.2], "Net Margin %": [6.1, 7.7, 8.5],
            "ROE %": [48.2, 51.3, 55.7], "Debt/Equity": [0.0, 0.0, 0.0]},
        "years": ["FY22", "FY23", "FY24"], "pe": 26.1, "pb": 13.4, "roe": 55.7, "debt_equity": 0.0,
        "peers": ["MARUTI.NS", "TATAMOTORS.NS"],
    },
    "Zomato (2021)": {
        "status": "LISTED", "exchange": "NSE/BSE",
        "price_band": (72, 76), "lot_size": 195, "issue_size": 9375,
        "open_date": "Jul 14, 2021", "close_date": "Jul 16, 2021",
        "listing_price": 115, "listing_gain": 51.3,
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 51.8, "NII": 32.2, "Retail": 7.5, "Total": 38.25},
        "sector": "Food Delivery / Tech", "promoter_holding": 0.0, "promoter_selling": False,
        "about": "Zomato is India's largest food delivery platform. Founded in 2008, it turned profitable in FY24 for the first time. Acquisition of Blinkit made it a quick commerce leader alongside Swiggy.",
        "business_model": "Commission from restaurants, delivery charges, Zomato Gold subscription, and Blinkit quick commerce.",
        "proceeds": {"Fresh Issue (Growth)": 90, "Offer for Sale": 10},
        "financials": {"Revenue (Cr)": [1994, 5055, 12114], "Net Income (Cr)": [-1222, -971, 351],
            "Gross Margin %": [58.2, 61.4, 64.3], "Net Margin %": [-61.3, -19.2, 2.9],
            "ROE %": [None, None, 2.1], "Debt/Equity": [0.1, 0.05, 0.02]},
        "years": ["FY22", "FY23", "FY24"], "pe": 312, "pb": 22.4, "roe": 2.1, "debt_equity": 0.02,
        "peers": ["ZOMATO.NS"],
    },
    "LIC (2022)": {
        "status": "LISTED", "exchange": "NSE/BSE",
        "price_band": (902, 949), "lot_size": 15, "issue_size": 20557,
        "open_date": "May 04, 2022", "close_date": "May 09, 2022",
        "listing_price": 872, "listing_gain": -8.1,
        "gmp": 0, "gmp_trend": "stable",
        "subscription": {"QIB": 2.83, "NII": 2.91, "Retail": 1.99, "Total": 2.95},
        "sector": "Insurance", "promoter_holding": 96.5, "promoter_selling": True,
        "about": "Life Insurance Corporation is India's largest insurer with ~60% market share, managing Rs 40+ lakh crore in assets. Government-owned, founded 1956.",
        "business_model": "Collects premium, invests in equity/debt/government securities. Revenue from investment returns and insurance margins.",
        "proceeds": {"Offer for Sale (Govt Divestment)": 100},
        "financials": {"Revenue (Cr)": [795614, 813777, 862048], "Net Income (Cr)": [4043, 36397, 40676],
            "Gross Margin %": [None, None, None], "Net Margin %": [0.5, 4.5, 4.7],
            "ROE %": [55.1, 67.4, 71.3], "Debt/Equity": [None, None, None]},
        "years": ["FY22", "FY23", "FY24"], "pe": 14.2, "pb": 9.3, "roe": 71.3, "debt_equity": None,
        "peers": ["SBILIFE.NS", "HDFCLIFE.NS"],
    },
}
# ══════════════════════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════════════════════
def f(v, d=2):
    if v is None or (isinstance(v, float) and np.isnan(v)): return "—"
    return f"{v:,.{d}f}"

def cc(title="", h=300, bg="rgba(0,0,0,0)"):
    return dict(
        title=dict(text=title, font=dict(size=12, color="#D4C5F9", family="Rajdhani"), x=0.01),
        height=h, margin=dict(l=8,r=8,t=38,b=28),
        paper_bgcolor=bg, plot_bgcolor="#050508",
        font=dict(family="Inter", size=10, color="#6B46C1"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
                    font=dict(size=10), bgcolor="rgba(0,0,0,0)"),
        xaxis=dict(gridcolor="#1A1030", linecolor="#1A1030", tickfont=dict(color="#6B46C1")),
        yaxis=dict(gridcolor="#1A1030", linecolor="#1A1030", tickfont=dict(color="#6B46C1")),
    )

VCOL = ["#7C3AED","#A855F7","#C084FC","#9333EA","#6D28D9","#8B5CF6"]

# ══════════════════════════════════════════════════════════════
# SCORING ENGINE
# ══════════════════════════════════════════════════════════════
def compute_score(ipo):
    score = 0
    flags = []
    positives = []
    reasons = []

    fin = ipo.get("financials", {})
    yrs = ipo.get("years", [])

    # 1. Revenue growth (15 pts)
    rev = fin.get("Revenue (Cr)", [])
    if len(rev) >= 2 and rev[-1] and rev[-2]:
        growth = (rev[-1] - rev[-2]) / abs(rev[-2]) * 100
        if growth > 30:   score += 15; positives.append(f"Strong revenue growth ({growth:.0f}% YoY)")
        elif growth > 15: score += 10; positives.append(f"Healthy revenue growth ({growth:.0f}% YoY)")
        elif growth > 0:  score += 5;  reasons.append(f"Moderate revenue growth ({growth:.0f}% YoY)")
        else:             flags.append(("red", f"Revenue declining ({growth:.0f}% YoY)"))

    # 2. Profitability (20 pts)
    ni = fin.get("Net Income (Cr)", [])
    if ni and ni[-1] is not None:
        if ni[-1] > 0:
            score += 20
            positives.append("Company is profitable")
            nm = fin.get("Net Margin %", [])
            if nm and nm[-1] and nm[-1] > 15: positives.append(f"Strong net margin ({nm[-1]:.1f}%)")
        else:
            flags.append(("red", "Company is loss-making"))
            # Improving losses gets partial credit
            if len(ni) >= 2 and ni[-2] and ni[-1] > ni[-2]:
                score += 5; reasons.append("Losses are narrowing — improving trajectory")

    # 3. Subscription (25 pts)
    sub = ipo.get("subscription", {})
    total_sub = sub.get("Total", 0)
    if total_sub > 50:   score += 25; positives.append(f"Massively oversubscribed ({total_sub:.0f}x)")
    elif total_sub > 20: score += 20; positives.append(f"Heavily oversubscribed ({total_sub:.0f}x)")
    elif total_sub > 10: score += 15; positives.append(f"Well subscribed ({total_sub:.0f}x)")
    elif total_sub > 2:  score += 8;  reasons.append(f"Moderately subscribed ({total_sub:.1f}x)")
    elif total_sub == 0: reasons.append("Subscription data not yet available (upcoming IPO)")
    else:                flags.append(("amber", f"Low subscription ({total_sub:.1f}x) — low interest"))

    # 4. GMP (15 pts)
    gmp = ipo.get("gmp", 0)
    pb   = ipo.get("price_band", (100,100))
    upper = pb[1]
    if gmp > 0:
        gmp_pct = (gmp / upper) * 100
        if gmp_pct > 20:   score += 15; positives.append(f"Strong GMP of Rs {gmp} ({gmp_pct:.0f}% premium)")
        elif gmp_pct > 10: score += 10; positives.append(f"Positive GMP of Rs {gmp} ({gmp_pct:.0f}% premium)")
        else:              score += 5;  reasons.append(f"Modest GMP of Rs {gmp}")
    elif gmp < 0:          flags.append(("red", f"Negative GMP of Rs {gmp} — grey market bearish"))
    else:                  reasons.append("GMP is neutral / not available")

    # 5. Promoter selling check (10 pts)
    if not ipo.get("promoter_selling", False):
        score += 10; positives.append("Promoters NOT selling — confident in company future")
    else:
        proceeds = ipo.get("proceeds", {})
        ofs_pct = proceeds.get("Offer for Sale (Promoter Exit)", 0) + proceeds.get("Offer for Sale (Parent Exit)", 0) + proceeds.get("Offer for Sale", 0)
        if ofs_pct > 80: flags.append(("red", "100% OFS — company gets NO money from this IPO"))
        else:            flags.append(("amber", "Partial promoter exit — monitor reason"))

    # 6. Debt check (10 pts)
    de = ipo.get("debt_equity")
    if de is not None:
        if de < 0.5:   score += 10; positives.append(f"Low debt (D/E: {de})")
        elif de < 1.5: score += 5;  reasons.append(f"Moderate debt (D/E: {de})")
        else:          flags.append(("amber", f"High debt (D/E: {de}) — monitor interest burden"))

    # 7. QIB interest — smart money signal (5 pts)
    qib = sub.get("QIB", 0)
    if qib > 10:  score += 5; positives.append(f"Strong QIB (institutional) interest: {qib:.1f}x")
    elif qib > 3: score += 3; reasons.append(f"Moderate QIB interest: {qib:.1f}x")

    # Cap at 100
    score = min(score, 100)

    # Verdict
    if score >= 70:   verdict, vclass = "APPLY", "buy"
    elif score >= 45: verdict, vclass = "APPLY WITH CAUTION", "caution"
    else:             verdict, vclass = "AVOID", "avoid"

    # Risk
    loss = ni[-1] if ni else 0
    if (loss and loss < 0) or (de and de > 2): risk = "HIGH"
    elif total_sub > 10 and (not loss or loss > 0): risk = "LOW"
    else: risk = "MEDIUM"

    return score, verdict, vclass, risk, flags, positives, reasons

# ══════════════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════════════
# BUILD COMBINED IPO LIST  (API live + curated archive)
# ══════════════════════════════════════════════════════════════
if "live_ipos"    not in st.session_state: st.session_state.live_ipos    = None
if "last_fetched" not in st.session_state: st.session_state.last_fetched = None
if "ipo_result"   not in st.session_state: st.session_state.ipo_result   = None

def load_live():
    with st.spinner("Fetching live IPO data from ipoalerts.in..."):
        st.session_state.live_ipos    = fetch_live_ipos()   # list of (name, entry) tuples
        st.session_state.last_fetched = _dt.now().strftime("%d %b %Y, %H:%M")

if st.session_state.live_ipos is None:
    load_live()

def build_combined_list():
    combined = {}
    curated  = {k:v for k,v in IPO_DATA.items() if v is not None}
    live_pairs = st.session_state.live_ipos or []   # [(name, entry), ...]

    # Enrich live entries with curated data where name matches
    def enrich(entry, name):
        c = curated.get(name, {})
        if c:
            # Curated wins for: sector, about, financials, peers, proceeds, promoter data
            entry.setdefault("sector",           c.get("sector", "—"))
            entry.setdefault("promoter_holding", c.get("promoter_holding", 0))
            entry.setdefault("promoter_selling", c.get("promoter_selling", False))
            entry.setdefault("peers",            c.get("peers", []))
            entry.setdefault("proceeds",         c.get("proceeds", {}))
            if c.get("financials"):
                entry.setdefault("financials",   c["financials"])
                entry.setdefault("years",        c.get("years", []))
            if c.get("about") and len(c["about"]) > 50:
                entry["about"] = c["about"]
            if c.get("business_model"):
                entry["business_model"] = c["business_model"]
            # API wins for price_band, lot_size, dates, status
        return entry

    open_pairs   = [(n,e) for n,e in live_pairs if e["status"] in ("OPEN","UPCOMING")]
    listed_pairs = [(n,e) for n,e in live_pairs if e["status"] == "RECENTLY LISTED"]

    if open_pairs:
        combined["── LIVE: OPEN / UPCOMING ──"] = None
        for name, entry in open_pairs:
            combined[name] = enrich(entry, name)

    if listed_pairs:
        combined["── LIVE: RECENTLY LISTED ──"] = None
        for name, entry in listed_pairs:
            if name not in combined:
                combined[name] = enrich(entry, name)

    # Curated archive — only show if NOT already in live
    archive_items = {k:v for k,v in curated.items() if k not in combined}
    if archive_items:
        combined["── CURATED ARCHIVE ──"] = None
        for k, v in archive_items.items():
            combined[k] = v

    return combined

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
      <div class="sb-title"><span class="v-dot"></span>IPO LENS</div>
      <div style="color:#4C1D95;font-size:11px;margin-top:3px;letter-spacing:0.5px">Indian IPO Intelligence · Live</div>
    </div>""", unsafe_allow_html=True)

    fetched_at = st.session_state.last_fetched or "—"
    fetched_at = st.session_state.last_fetched or '—'
    live_count = len(st.session_state.live_ipos or [])
    st.markdown(f"""
    <div style="background:#0A0714;border:1px solid #2D1B69;border-radius:8px;
                padding:10px 12px;margin:8px 0 10px">
      <div style="display:flex;justify-content:space-between;align-items:center">
        <div>
          <div style="font-size:9px;color:#4C1D95;text-transform:uppercase;letter-spacing:1px">Live Feed</div>
          <div style="font-family:'Rajdhani',sans-serif;font-size:15px;font-weight:700;color:#A855F7">
            {live_count} IPOs fetched
          </div>
          <div style="font-size:9px;color:#2D1B69;margin-top:2px">Updated: {fetched_at}</div>
        </div>
        <div style="width:10px;height:10px;border-radius:50%;background:#A855F7;
                    box-shadow:0 0 8px #A855F7;flex-shrink:0"></div>
      </div>
    </div>""", unsafe_allow_html=True)

    if st.button("Refresh Live Data", use_container_width=True):
        load_live()
        st.rerun()

    # ── Debug panel — shows raw API response codes
    debug_log = st.session_state.get("_api_debug", [])
    if debug_log:
        with st.expander("🔍 API Debug Log", expanded=(len(st.session_state.live_ipos or []) == 0)):
            for line in debug_log:
                color = "#4ADE80" if "200" in line and "IPO" in line else ("#FBBF24" if "200" in line else "#F87171")
                st.markdown(f'<div style="font-size:9px;font-family:monospace;color:{color};padding:1px 0">{line}</div>', unsafe_allow_html=True)


    st.markdown("<hr style='border-color:#1A1030;margin:10px 0'>", unsafe_allow_html=True)
    st.markdown('<span class="sb-label">Select IPO</span>', unsafe_allow_html=True)

    combined_list = build_combined_list()
    valid  = {k:v for k,v in combined_list.items() if v is not None}
    labels = [k for k,v in combined_list.items() if v is not None]
    sel_lbl = st.selectbox("ipo_sel", labels, label_visibility="collapsed")
    sel_ipo = valid.get(sel_lbl)

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
    analyse_btn = st.button("Analyse IPO", use_container_width=True)

    st.markdown("<hr style='border-color:#1A1030;margin:10px 0'>", unsafe_allow_html=True)
    st.markdown('<span class="sb-label">Lot Size Calculator</span>', unsafe_allow_html=True)
    if sel_ipo and sel_ipo.get("price_band",(0,0))[1] > 0:
        lots   = st.slider("Number of lots", 1, 10, 1)
        upper  = sel_ipo["price_band"][1]
        lot_sz = sel_ipo.get("lot_size", 0)
        if lot_sz > 0:
            total_invest = lots * lot_sz * upper
            st.markdown(f"""
            <div style="background:#0A0714;border:1px solid #2D1B69;border-radius:8px;padding:12px 14px;margin-top:6px">
              <div style="font-size:10px;color:#4C1D95;text-transform:uppercase;letter-spacing:1px">Investment Required</div>
              <div style="font-family:'Rajdhani',sans-serif;font-size:24px;font-weight:700;color:#C084FC">Rs {total_invest:,.0f}</div>
              <div style="font-size:10px;color:#4C1D95;margin-top:2px">{lots} lot{'s' if lots>1 else ''} × {lot_sz} shares × Rs {upper}</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.caption("Lot size not available for this live IPO yet.")
    else:
        st.caption("Select an IPO with a price band to use calculator.")

    st.markdown("<hr style='border-color:#1A1030;margin:10px 0'>", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:#1A1030;margin:10px 0">', unsafe_allow_html=True)
    st.markdown("""<div style="font-size:10px;color:#2D1B69;line-height:2.2">
    Live: ipoalerts.in API<br>
    Financials: Yahoo Finance (NSE)<br>
    Cache: 30 min auto-refresh<br>
    <span style="color:#4C1D95">Not financial advice</span>
    </div>""", unsafe_allow_html=True)
# ══════════════════════════════════════════════════════════════
# SESSION STATE + ANALYSE TRIGGER
# ══════════════════════════════════════════════════════════════
if "ipo_result" not in st.session_state: st.session_state.ipo_result = None

if analyse_btn and sel_ipo:
    with st.spinner("Analysing IPO..."):
        ipo_to_analyse = dict(sel_ipo)
        # Enrich financials via yfinance if we have a peer ticker
        if not ipo_to_analyse.get("financials") and ipo_to_analyse.get("peers"):
            ticker  = ipo_to_analyse["peers"][0]
            yf_data = fetch_yf_financials(ticker)
            if yf_data.get("financials"):
                ipo_to_analyse["financials"] = yf_data["financials"]
                ipo_to_analyse["years"]      = yf_data["years"]
                ipo_to_analyse.setdefault("pe",          yf_data.get("pe"))
                ipo_to_analyse.setdefault("pb",          yf_data.get("pb"))
                ipo_to_analyse.setdefault("roe",         yf_data.get("roe"))
                ipo_to_analyse.setdefault("debt_equity", yf_data.get("debt_equity"))
        score, verdict, vclass, risk, flags, positives, reasons = compute_score(ipo_to_analyse)
        st.session_state.ipo_result = (sel_lbl, ipo_to_analyse, score, verdict, vclass, risk, flags, positives, reasons)


# ══════════════════════════════════════════════════════════════
# MAIN DISPLAY
# ══════════════════════════════════════════════════════════════
if st.session_state.ipo_result:
    lbl, ipo, score, verdict, vclass, risk, flags, positives, reasons = st.session_state.ipo_result

    pb_lo, pb_hi = ipo["price_band"]
    sub  = ipo.get("subscription", {})
    fin  = ipo.get("financials", {})
    yrs  = ipo.get("years", [])
    gmp  = ipo.get("gmp", 0)
    status = ipo.get("status", "")

    # Score colours
    ring_col  = "#4ADE80" if score>=70 else ("#FBBF24" if score>=45 else "#F87171")
    ring_glow = "rgba(74,222,128,0.4)" if score>=70 else ("rgba(251,191,36,0.4)" if score>=45 else "rgba(248,113,113,0.4)")

    # ── Hero — pre-compute all values as Python vars (no expressions inside f-string)
    status_color = {"UPCOMING":"#A855F7","OPEN":"#4ADE80","ALLOTMENT":"#FBBF24",
                    "RECENTLY LISTED":"#60A5FA","LISTED":"#6B7280"}.get(status,"#7C3AED")

    listing_info = ""
    if ipo.get("listing_price"):
        lg     = ipo.get("listing_gain", 0)
        lg_col = "#4ADE80" if lg >= 0 else "#F87171"
        listing_info = f'<span class="hbadge" style="color:{lg_col};border-color:{lg_col}40">Listed @ Rs {ipo["listing_price"]:,} ({lg:+.1f}%)</span>'

    est_gain = ipo.get("live_est_gain", 0)
    if est_gain and not ipo.get("listing_price"):
        eg_col = "#4ADE80" if est_gain >= 0 else "#F87171"
        listing_info = f'<span class="hbadge" style="color:{eg_col};border-color:{eg_col}40">Est. Listing: {est_gain:+.1f}%</span>'

    if ipo.get("_live"):
        updated_at = (st.session_state.last_fetched or "just now")
        live_badge = (
            '<div style="display:inline-flex;align-items:center;gap:6px;' +
            'background:rgba(168,85,247,0.12);border:1px solid rgba(168,85,247,0.35);' +
            'border-radius:6px;padding:3px 10px;margin-top:6px;font-size:10px;color:#A855F7">' +
            '<span style="width:6px;height:6px;border-radius:50%;background:#A855F7;display:inline-block"></span>' +
            f' LIVE · {updated_at}</div>'
        )
    else:
        live_badge = ""

    lot_sz    = ipo.get("lot_size") or 0
    issue_sz  = ipo.get("issue_size") or 0
    issue_str = f"Rs {issue_sz:,} Cr" if issue_sz else "TBA"
    lot_str   = str(lot_sz) if lot_sz else "TBA"
    min_inv   = pb_hi * lot_sz if lot_sz else 0
    min_str   = f"Rs {min_inv:,}" if min_inv else "—"
    open_dt   = str(ipo.get("open_date") or "—")
    close_dt  = str(ipo.get("close_date") or "—")
    promo_h   = ipo.get("promoter_holding", 0)
    sector    = ipo.get("sector","—")
    exchange  = ipo.get("exchange","NSE/BSE")

    # Build hero HTML cleanly
    _parts = [
        '<div class="hero-wrap">',
        '<div style="display:flex;flex-wrap:wrap;align-items:flex-start;justify-content:space-between;gap:12px">',
        '<div>',
        '<div style="margin-bottom:8px">',
        '<span class="violet-tag" style="background:rgba(124,58,237,0.18);border-color:{}40;color:{}">{}</span>'.format(status_color, status_color, status),
        '<span class="violet-tag">{}</span>'.format(sector),
        '<span class="violet-tag">{}</span>'.format(exchange),
        '</div>',
        '<div class="hero-name">{}</div>'.format(lbl),
        '<div class="hero-sub">Price Band: Rs {:,} – Rs {:,} &nbsp;|&nbsp; Lot: {} shares &nbsp;|&nbsp; Issue Size: {}</div>'.format(pb_lo, pb_hi, lot_str, issue_str),
        live_badge,
        '<div class="badge-row">',
        '<span class="hbadge">Open: {}</span>'.format(open_dt),
        '<span class="hbadge">Close: {}</span>'.format(close_dt),
        '<span class="hbadge">Promoter: {}%</span>'.format(promo_h),
        listing_info,
        '</div></div>',
        '<div style="text-align:right;flex-shrink:0">',
        '<div style="font-size:10px;color:#4C1D95;text-transform:uppercase;letter-spacing:1px">Min Investment</div>',
        '<div style="font-family:Rajdhani,sans-serif;font-size:28px;font-weight:700;color:#C084FC">{}</div>'.format(min_str),
        '<div style="font-size:10px;color:#4C1D95">{} shares × Rs {}</div>'.format(lot_str, pb_hi),
        '</div></div></div>',
    ]
    st.markdown("".join(_parts), unsafe_allow_html=True)



    # ── KPI Strip
    gmp_col = "#4ADE80" if gmp > 0 else ("#F87171" if gmp < 0 else "#6B7280")
    gmp_pct = f"{(gmp/pb_hi*100):+.1f}%" if pb_hi else "—"
    total_sub_val = sub.get("Total", 0)
    sub_col = "#4ADE80" if total_sub_val > 10 else ("#FBBF24" if total_sub_val > 1 else "#F87171")
    risk_col = {"LOW":"#4ADE80","MEDIUM":"#FBBF24","HIGH":"#F87171"}.get(risk,"#6B7280")

    st.markdown(f"""
    <div class="kpi-grid">
      <div class="kpi-cell" style="--vc:#7C3AED">
        <div class="kpi-lbl">IPO Score</div>
        <div class="kpi-val" style="color:{ring_col}">{score}/100</div>
        <div class="kpi-hint">Proprietary model</div>
      </div>
      <div class="kpi-cell" style="--vc:{gmp_col}">
        <div class="kpi-lbl">GMP</div>
        <div class="kpi-val" style="color:{gmp_col}">{'Rs '+str(gmp) if gmp else '—'}</div>
        <div class="kpi-hint">{gmp_pct} est. premium</div>
      </div>
      <div class="kpi-cell" style="--vc:{sub_col}">
        <div class="kpi-lbl">Subscription</div>
        <div class="kpi-val" style="color:{sub_col}">{f'{total_sub_val:.2f}x' if total_sub_val else 'TBA'}</div>
        <div class="kpi-hint">Total demand</div>
      </div>
      <div class="kpi-cell" style="--vc:#A855F7">
        <div class="kpi-lbl">Issue Size</div>
        <div class="kpi-val">Rs {ipo['issue_size']:,} Cr</div>
        <div class="kpi-hint">Total fundraise</div>
      </div>
      <div class="kpi-cell" style="--vc:{risk_col}">
        <div class="kpi-lbl">Risk Level</div>
        <div class="kpi-val" style="color:{risk_col}">{risk}</div>
        <div class="kpi-hint">Based on financials</div>
      </div>
      <div class="kpi-cell" style="--vc:#C084FC">
        <div class="kpi-lbl">QIB Sub</div>
        <div class="kpi-val">{f"{sub.get('QIB',0):.1f}x" if sub.get('QIB') else 'TBA'}</div>
        <div class="kpi-hint">Institutional demand</div>
      </div>
    </div>""", unsafe_allow_html=True)

    # ── Tabs
    tab1,tab2,tab3,tab4,tab5,tab6 = st.tabs([
        "Verdict","About","Financials","Subscription","Peer Compare","Checklist"
    ])

    # ─────────────── TAB 1 — VERDICT ───────────────
    with tab1:
        vc1, vc2 = st.columns([1,1])

        with vc1:
            # Score ring
            st.markdown(f"""
            <div class="vcard">
              <div class="score-ring-outer">
                <div class="score-ring" style="--rc:{ring_col};--rg:{ring_glow}">
                  <div class="score-num">{score}</div>
                  <div class="score-denom">/100</div>
                </div>
                <div class="score-label" style="color:{ring_col}">IPO SCORE</div>
              </div>
              <div style="text-align:center;margin-top:4px">
                <span style="font-size:11px;color:#6B46C1">Risk Level: </span>
                <span class="risk-{risk.lower()}">{risk}</span>
              </div>
            </div>""", unsafe_allow_html=True)

        with vc2:
            # Verdict box
            v_colors = {"buy":"#16A34A","caution":"#D97706","avoid":"#DC2626"}
            vc = v_colors.get(vclass, "#7C3AED")
            v_emoji = {"buy":"✅","caution":"⚠️","avoid":"🚫"}.get(vclass,"")
            v_desc = {
                "buy": f"Based on our scoring model, <b>{lbl}</b> shows strong fundamentals, healthy subscription, and positive market sentiment. This IPO looks attractive for listing gains and potentially for long-term holding.",
                "caution": f"<b>{lbl}</b> has some positive signals but also carries meaningful risks. Apply only if you understand and are comfortable with the specific risks flagged below. Consider applying with minimum lots only.",
                "avoid": f"Our analysis flags significant concerns with <b>{lbl}</b>. The risk-reward ratio does not favour applying. Consider waiting to buy after listing if the company's fundamentals improve.",
            }.get(vclass, "")
            st.markdown(f"""
            <div class="verdict-{vclass}">
              <div class="verdict-title" style="color:{vc}">{v_emoji} {verdict}</div>
              <div class="verdict-sub">{v_desc}</div>
            </div>""", unsafe_allow_html=True)

        # Positives, cautions, red flags
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

        if positives:
            st.markdown('<div class="sec-hd"><span class="vdot" style="background:#4ADE80"></span>Positive Signals</div>', unsafe_allow_html=True)
            chips = "".join(f'<span class="flag-chip flag-green">✓ {p}</span>' for p in positives)
            st.markdown(f'<div class="flag-wrap">{chips}</div>', unsafe_allow_html=True)

        if reasons:
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            st.markdown('<div class="sec-hd"><span class="vdot" style="background:#FBBF24"></span>Watch Points</div>', unsafe_allow_html=True)
            chips = "".join(f'<span class="flag-chip flag-amber">~ {r}</span>' for r in reasons)
            st.markdown(f'<div class="flag-wrap">{chips}</div>', unsafe_allow_html=True)

        if flags:
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            st.markdown('<div class="sec-hd"><span class="vdot" style="background:#F87171"></span>Red Flags</div>', unsafe_allow_html=True)
            chips = "".join(f'<span class="flag-chip flag-{fc}">⚠ {ft}</span>' for fc,ft in flags)
            st.markdown(f'<div class="flag-wrap">{chips}</div>', unsafe_allow_html=True)

        # Score breakdown visual
        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
        st.markdown('<div class="sec-hd"><span class="vdot" style="background:#7C3AED"></span>Score Breakdown</div>', unsafe_allow_html=True)
        categories = ["Revenue Growth","Profitability","Subscription","GMP Signal","Promoter Confidence","Debt Health","Institutional Interest"]
        values = [15, 20, 25, 15, 10, 10, 5]
        fig_score = go.Figure(go.Bar(
            x=categories, y=values,
            marker=dict(color=[VCOL[i%len(VCOL)] for i in range(len(categories))],
                        opacity=0.85, line=dict(width=0)),
            text=[f"Max {v}" for v in values],
            textposition="outside",
            textfont=dict(color="#6B46C1", size=9),
        ))
        fig_score.update_layout(**cc("Maximum Points per Category",240))
        st.plotly_chart(fig_score, use_container_width=True, key="score_breakdown")
        st.markdown('<div style="font-size:11px;color:#4C1D95;text-align:center;margin-top:-10px">Chart shows maximum possible points. Actual score depends on company performance.</div>', unsafe_allow_html=True)

    # ─────────────── TAB 2 — ABOUT ───────────────
    with tab2:
        # About company
        st.markdown(f"""
        <div class="about-box">
          <div class="about-title">About {lbl.split('(')[0].strip()}</div>
          <div class="about-body">{ipo.get('about','—')}</div>
        </div>""", unsafe_allow_html=True)

        # Business model
        st.markdown(f"""
        <div class="about-box">
          <div class="about-title">How They Make Money</div>
          <div class="about-body">{ipo.get('business_model','—')}</div>
        </div>""", unsafe_allow_html=True)

        # Use of proceeds
        proceeds = ipo.get("proceeds", {})
        if proceeds:
            st.markdown('<div class="vcard">', unsafe_allow_html=True)
            st.markdown('<div class="sec-hd"><span class="vdot" style="background:#A855F7"></span>Where Your Money Goes — Use of IPO Proceeds</div>', unsafe_allow_html=True)
            total_pct = sum(proceeds.values())
            proc_html = ""
            for item, pct in proceeds.items():
                w = (pct / total_pct) * 100
                proc_html += f"""
                <div class="proc-bar-row">
                  <div class="proc-bar-label">{item}</div>
                  <div class="proc-bar-bg">
                    <div class="proc-bar-fill" style="width:{w:.0f}%"></div>
                  </div>
                  <div class="proc-bar-pct">{pct:.0f}%</div>
                </div>"""
            st.markdown(f'<div class="proc-bar-wrap">{proc_html}</div>', unsafe_allow_html=True)

            # Key insight
            ofs = proceeds.get("Offer for Sale (Promoter Exit)",0) + proceeds.get("Offer for Sale (Parent Exit)",0) + proceeds.get("Offer for Sale",0)
            if ofs >= 80:
                st.markdown(f'<div style="background:rgba(220,38,38,0.08);border:1px solid rgba(220,38,38,0.3);border-radius:8px;padding:12px 14px;font-size:12px;color:#F87171;margin-top:8px"><b>⚠ Important:</b> {ofs:.0f}% of this IPO is an Offer for Sale — meaning the company itself receives <b>no money</b> from this IPO. Existing shareholders are cashing out.</div>', unsafe_allow_html=True)
            elif ofs > 0:
                fresh = 100 - ofs
                st.markdown(f'<div style="background:rgba(251,191,36,0.06);border:1px solid rgba(251,191,36,0.25);border-radius:8px;padding:12px 14px;font-size:12px;color:#FBBF24;margin-top:8px"><b>Note:</b> {fresh:.0f}% is fresh issue (company gets the money for growth). {ofs:.0f}% is OFS (existing shareholders selling).</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div style="background:rgba(74,222,128,0.06);border:1px solid rgba(74,222,128,0.25);border-radius:8px;padding:12px 14px;font-size:12px;color:#4ADE80;margin-top:8px"><b>✓ Good sign:</b> 100% fresh issue — all money raised goes directly into the company for growth.</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # Key facts grid
        st.markdown('<div class="vcard">', unsafe_allow_html=True)
        st.markdown('<div class="sec-hd"><span class="vdot" style="background:#C084FC"></span>Key IPO Facts</div>', unsafe_allow_html=True)
        fa1,fa2 = st.columns(2)
        with fa1:
            st.metric("Sector", ipo.get("sector","—"))
            st.metric("Exchange", ipo.get("exchange","—"))
            st.metric("Issue Size", f"Rs {ipo['issue_size']:,} Cr")
        with fa2:
            st.metric("Promoter Holding", f"{ipo.get('promoter_holding',0)}%")
            st.metric("Promoters Selling?", "Yes ⚠" if ipo.get("promoter_selling") else "No ✓")
            st.metric("Lot Size", f"{ipo['lot_size']} shares")
        st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────── TAB 3 — FINANCIALS ───────────────
    with tab3:
        if fin and yrs:
            f1, f2 = st.columns(2)
            with f1:
                rev = fin.get("Revenue (Cr)",[])
                ni_data = fin.get("Net Income (Cr)",[])
                fig_fin = go.Figure()
                fig_fin.add_trace(go.Bar(x=yrs, y=rev, name="Revenue",
                    marker=dict(color="#7C3AED", opacity=0.85, line=dict(width=0))))
                fig_fin.add_trace(go.Bar(x=yrs, y=ni_data, name="Net Income",
                    marker=dict(color=[("#4ADE80" if (v and v>0) else "#F87171") for v in ni_data],
                                opacity=0.85, line=dict(width=0))))
                fig_fin.update_layout(**cc("Revenue & Net Income (Rs Crore)",280), barmode="group")
                st.plotly_chart(fig_fin, use_container_width=True, key="fin_rev")

            with f2:
                gm = fin.get("Gross Margin %",[])
                nm = fin.get("Net Margin %",[])
                fig_margin = go.Figure()
                if any(v is not None for v in gm):
                    fig_margin.add_trace(go.Scatter(x=yrs, y=gm, name="Gross Margin %",
                        mode="lines+markers", line=dict(color="#7C3AED",width=2.5),
                        marker=dict(size=8,color="#7C3AED",line=dict(color="#050508",width=2))))
                fig_margin.add_trace(go.Scatter(x=yrs, y=nm, name="Net Margin %",
                    mode="lines+markers", line=dict(color="#A855F7",width=2.5),
                    marker=dict(size=8,color="#A855F7",line=dict(color="#050508",width=2))))
                fig_margin.add_hline(y=0, line_color="#2D1B69", line_width=1)
                fig_margin.update_layout(**cc("Profit Margins (%)",280))
                st.plotly_chart(fig_margin, use_container_width=True, key="fin_margin")

            # Ratio table
            st.markdown('<div class="vcard">', unsafe_allow_html=True)
            st.markdown('<div class="sec-hd"><span class="vdot" style="background:#7C3AED"></span>Financial Summary Table</div>', unsafe_allow_html=True)
            hdr = "<tr><th>Metric</th>" + "".join(f"<th>{y}</th>" for y in yrs) + "</tr>"
            rows_html = ""
            for k in ["Revenue (Cr)","Net Income (Cr)","Gross Margin %","Net Margin %","ROE %","Debt/Equity"]:
                if k not in fin: continue
                vals = fin[k]
                def cell(v):
                    if v is None or (isinstance(v,float) and np.isnan(v)): return "<td>—</td>"
                    cls = ""
                    if k in ["Revenue (Cr)","Gross Margin %","Net Margin %","ROE %"] and v > 0: cls = "pos"
                    elif k in ["Net Income (Cr)"] and v < 0: cls = "neg"
                    elif k in ["Net Income (Cr)"] and v > 0: cls = "pos"
                    elif k == "Debt/Equity" and v > 2: cls = "neg"
                    elif k == "Debt/Equity" and v < 0.5: cls = "pos"
                    return f'<td class="{cls}">{f(v)}</td>'
                rows_html += f"<tr><td>{k}</td>" + "".join(cell(v) for v in vals) + "</tr>"
            st.markdown(f'<div class="rtw"><table class="rt"><thead>{hdr}</thead><tbody>{rows_html}</tbody></table></div>', unsafe_allow_html=True)

            # Plain English interpretation
            ni_last = fin.get("Net Income (Cr)",[-1])[-1]
            rev_list = fin.get("Revenue (Cr)",[])
            rev_growth_txt = ""
            if len(rev_list) >= 2 and rev_list[-2]:
                rg = (rev_list[-1]-rev_list[-2])/abs(rev_list[-2])*100
                rev_growth_txt = f"Revenue grew <b>{rg:.0f}%</b> in the last year."

            profit_txt = f"The company is currently <b style='color:#4ADE80'>profitable</b> (Net Income: Rs {ni_last:,.0f} Cr)." if (ni_last and ni_last > 0) else f"The company is currently <b style='color:#F87171'>loss-making</b> (Net Loss: Rs {abs(ni_last):,.0f} Cr)." if ni_last else ""
            st.markdown(f'<div style="background:#08080F;border:1px solid #1A1030;border-radius:8px;padding:14px 16px;font-size:12.5px;color:#9CA3AF;line-height:1.8;margin-top:10px">{rev_growth_txt} {profit_txt}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.info("Financial data not available for this IPO.")

    # ─────────────── TAB 4 — SUBSCRIPTION ───────────────
    with tab4:
        total_sub_v = sub.get("Total", 0)
        st.markdown('<div class="vcard">', unsafe_allow_html=True)
        st.markdown('<div class="sec-hd"><span class="vdot" style="background:#A855F7"></span>Subscription Breakdown</div>', unsafe_allow_html=True)

        if total_sub_v > 0:
            cats = {"QIB (Institutional)": sub.get("QIB",0),
                    "NII (HNI)":           sub.get("NII",0),
                    "Retail":              sub.get("Retail",0)}
            sub_colors = {"QIB (Institutional)":"#7C3AED","NII (HNI)":"#A855F7","Retail":"#C084FC"}
            max_sub = max(cats.values()) if cats.values() else 1
            sub_html = ""
            for lbl2, val in cats.items():
                bar_w = min((val / max(max_sub, 1)) * 100, 100) if max_sub > 0 else 0
                bar_col = sub_colors.get(lbl2, "#7C3AED")
                sub_html += f"""
                <div class="sub-bar-row">
                  <div class="sub-lbl">{lbl2}</div>
                  <div class="sub-bg">
                    <div class="sub-fill" style="width:{bar_w:.0f}%;background:linear-gradient(90deg,{bar_col}CC,{bar_col})">
                      <span class="sub-x">{val:.1f}x</span>
                    </div>
                  </div>
                </div>"""
            total_col2 = "#4ADE80" if total_sub_v>10 else ("#FBBF24" if total_sub_v>1 else "#F87171")
            sub_html += f"""
            <div style="display:flex;justify-content:flex-end;margin-top:8px">
              <div style="background:#0A0714;border:1px solid #2D1B69;border-radius:8px;padding:10px 18px;text-align:center">
                <div style="font-size:10px;color:#4C1D95;text-transform:uppercase;letter-spacing:1px">Overall</div>
                <div style="font-family:'Rajdhani',sans-serif;font-size:28px;font-weight:700;color:{total_col2}">{total_sub_v:.2f}x</div>
              </div>
            </div>"""
            st.markdown(f'<div class="sub-bar-wrap">{sub_html}</div>', unsafe_allow_html=True)

            # What it means
            if total_sub_v > 50:
                msg = "🔥 <b>Massively oversubscribed.</b> Demand is 50x+ the available shares. Allotment will be through lottery — most retail applicants will NOT get shares. Consider buying post-listing."
                msg_col = "#4ADE80"
            elif total_sub_v > 10:
                msg = "✅ <b>Heavily oversubscribed.</b> Strong demand across all categories. Good sign for listing gains, but allotment chances are limited."
                msg_col = "#4ADE80"
            elif total_sub_v > 2:
                msg = "🟡 <b>Moderately subscribed.</b> Decent demand but not exceptional. Allotment is more likely. Listing gains may be modest."
                msg_col = "#FBBF24"
            elif total_sub_v > 0:
                msg = "🔴 <b>Undersubscribed.</b> Demand is weak. This is a warning sign — the market is not excited about this IPO."
                msg_col = "#F87171"
            else:
                msg = "⏳ Subscription data not yet available — IPO has not opened yet."
                msg_col = "#6B7280"

            st.markdown(f'<div style="background:#08080F;border:1px solid #1A1030;border-radius:8px;padding:12px 16px;font-size:12.5px;color:{msg_col};line-height:1.7;margin-top:12px">{msg}</div>', unsafe_allow_html=True)

        else:
            st.markdown('<div style="color:#4C1D95;font-size:13px;padding:20px 0">Subscription data not yet available — this IPO has not opened yet. Check back once the IPO opens.</div>', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        # GMP section
        st.markdown('<div class="vcard">', unsafe_allow_html=True)
        st.markdown('<div class="sec-hd"><span class="vdot" style="background:#C084FC"></span>Grey Market Premium (GMP)</div>', unsafe_allow_html=True)
        gmp_pct2 = (gmp / pb_hi * 100) if pb_hi else 0
        gmp_col2 = "#4ADE80" if gmp>0 else ("#F87171" if gmp<0 else "#6B7280")
        trend_arrow = {"rising":"↑ Rising","falling":"↓ Falling","stable":"→ Stable"}.get(ipo.get("gmp_trend","stable"),"→ Stable")
        st.markdown(f"""
        <div style="display:flex;gap:24px;flex-wrap:wrap;align-items:center;margin-bottom:12px">
          <div>
            <div style="font-size:10px;color:#4C1D95;text-transform:uppercase;letter-spacing:1px">Current GMP</div>
            <div class="{'gmp-pos' if gmp>0 else 'gmp-neg'}">{'Rs '+str(gmp) if gmp else 'Neutral'}</div>
            <div class="gmp-sub">Estimated listing premium: {gmp_pct2:+.1f}%</div>
          </div>
          <div>
            <div style="font-size:10px;color:#4C1D95;text-transform:uppercase;letter-spacing:1px">Trend</div>
            <div style="font-family:'Rajdhani',sans-serif;font-size:18px;font-weight:600;color:{gmp_col2}">{trend_arrow}</div>
          </div>
        </div>""", unsafe_allow_html=True)
        st.markdown("""
        <div style="background:#08080F;border:1px solid #1A1030;border-radius:8px;padding:12px 16px;font-size:12px;color:#6B46C1;line-height:1.8">
        <b style="color:#9333EA">What is GMP?</b> Grey Market Premium is the unofficial price at which IPO shares are traded
        before the official listing. A positive GMP suggests the market expects the stock to list above the issue price.
        A negative GMP is a warning sign. <b style="color:#F87171">GMP is unofficial and not guaranteed.</b>
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ─────────────── TAB 5 — PEER COMPARE ───────────────
    with tab5:
        peers = ipo.get("peers", [])
        if peers:
            with st.spinner("Loading peer data..."):
                peer_data = {}
                for pt in peers:
                    try:
                        tk = yf.Ticker(pt)
                        info = tk.info
                        peer_data[pt.replace(".NS","")] = {
                            "P/E": info.get("trailingPE"),
                            "P/B": info.get("priceToBook"),
                            "ROE %": (info.get("returnOnEquity",0) or 0)*100,
                            "Net Margin %": (info.get("profitMargins",0) or 0)*100,
                            "Debt/Equity": info.get("debtToEquity",0),
                            "Market Cap (Cr)": (info.get("marketCap",0) or 0)/1e7,
                        }
                    except: pass

            if peer_data:
                # Add IPO company
                ipo_row = {
                    "P/E": ipo.get("pe"),
                    "P/B": ipo.get("pb"),
                    "ROE %": ipo.get("roe"),
                    "Net Margin %": fin.get("Net Margin %",[-99])[-1],
                    "Debt/Equity": ipo.get("debt_equity"),
                    "Market Cap (Cr)": None,
                }
                ipo_short = lbl.split("(")[0].strip()[:12]
                all_peers = {ipo_short+" (IPO)": ipo_row, **peer_data}
                pdf3 = pd.DataFrame(all_peers).T.apply(pd.to_numeric, errors="coerce")

                st.markdown('<div class="vcard">', unsafe_allow_html=True)
                st.markdown('<div class="sec-hd"><span class="vdot" style="background:#7C3AED"></span>Peer Comparison — How Does This IPO Stack Up?</div>', unsafe_allow_html=True)
                st.dataframe(pdf3.style.background_gradient(cmap="Purples", axis=0)
                             .format("{:.2f}", na_rep="—"), use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)

                # Radar
                radar_keys = ["P/E","ROE %","Net Margin %"]
                avail_r = [k for k in radar_keys if k in pdf3.columns]
                if avail_r and len(pdf3) > 0:
                    fig_r = go.Figure()
                    for i, (comp, row) in enumerate(pdf3[avail_r].iterrows()):
                        vals = [min(float(v) if not pd.isna(v) else 0, 60) for v in row]
                        is_ipo = "(IPO)" in comp
                        fig_r.add_trace(go.Scatterpolar(
                            r=vals+[vals[0]], theta=avail_r+[avail_r[0]],
                            fill="toself", opacity=0.6 if not is_ipo else 0.8,
                            name=comp,
                            line=dict(color=VCOL[i%len(VCOL)], width=3 if is_ipo else 1.5)
                        ))
                    fig_r.update_layout(
                        polar=dict(bgcolor="#050508",
                            radialaxis=dict(visible=True,range=[0,60],gridcolor="#1A1030",tickfont=dict(color="#4C1D95",size=8)),
                            angularaxis=dict(gridcolor="#1A1030",tickfont=dict(color="#9CA3AF",size=10))),
                        height=340, showlegend=True, paper_bgcolor="rgba(0,0,0,0)",
                        legend=dict(bgcolor="rgba(0,0,0,0)",font=dict(color="#D4C5F9",size=11)),
                        margin=dict(l=40,r=40,t=20,b=20))
                    st.plotly_chart(fig_r, use_container_width=True, key="peer_radar")
            else:
                st.info("Could not load peer data. Check your internet connection.")
        else:
            st.info("No peer data configured for this IPO.")

    # ─────────────── TAB 6 — CHECKLIST ───────────────
    with tab6:
        st.markdown('<div class="vcard">', unsafe_allow_html=True)
        st.markdown('<div class="sec-hd"><span class="vdot" style="background:#A855F7"></span>Investor Checklist — Before You Apply</div>', unsafe_allow_html=True)

        ni_last2  = fin.get("Net Income (Cr)",[-1])[-1] if fin else None
        rev_list2 = fin.get("Revenue (Cr)",[])
        de2       = ipo.get("debt_equity")
        qib2      = sub.get("QIB",0)
        promo_sell= ipo.get("promoter_selling",False)
        proceeds2 = ipo.get("proceeds",{})
        ofs2 = proceeds2.get("Offer for Sale (Promoter Exit)",0) + proceeds2.get("Offer for Sale (Parent Exit)",0) + proceeds2.get("Offer for Sale",0)

        rev_growing = len(rev_list2)>=2 and rev_list2[-1] and rev_list2[-2] and rev_list2[-1]>rev_list2[-2]

        checks = [
            ("Is the company profitable?",
             ni_last2 is not None and ni_last2 > 0,
             "Positive Net Income in latest year" if (ni_last2 and ni_last2>0) else "Company is currently loss-making"),
            ("Is revenue growing?",
             rev_growing,
             f"Revenue grew YoY" if rev_growing else "Revenue not growing or data unavailable"),
            ("Is debt under control?",
             de2 is not None and de2 < 1.5,
             f"Debt/Equity = {de2}" if de2 is not None else "Debt data unavailable"),
            ("Are institutional investors (QIB) interested?",
             qib2 >= 3,
             f"QIB subscription: {qib2:.1f}x" if qib2 else "QIB data not yet available"),
            ("Is the overall subscription strong?",
             total_sub_v >= 3,
             f"Total subscription: {total_sub_v:.1f}x" if total_sub_v else "Subscription not yet available"),
            ("Is GMP positive?",
             gmp > 0,
             f"GMP: Rs {gmp} ({gmp_pct2:+.1f}%)" if gmp else "GMP is neutral or unavailable"),
            ("Are promoters NOT selling their stake?",
             not promo_sell,
             "Promoters are retaining their stake" if not promo_sell else "Promoters are partially exiting"),
            ("Is the IPO raising money for business growth (not just exit)?",
             ofs2 < 80,
             f"{100-ofs2:.0f}% is fresh issue" if ofs2 < 80 else "100% OFS — company gets no money"),
        ]

        table_rows = ""
        pass_count = 0
        for question, passed, detail in checks:
            icon  = "✓" if passed else "✗"
            color = "#4ADE80" if passed else "#F87171"
            bg    = "rgba(74,222,128,0.04)" if passed else "rgba(248,113,113,0.04)"
            table_rows += f"""
            <tr style="background:{bg}">
              <td style="color:{color};font-weight:700;font-size:14px;width:30px;text-align:center">{icon}</td>
              <td style="color:#D4C5F9;font-weight:500">{question}</td>
              <td style="color:#6B46C1;font-size:11px">{detail}</td>
            </tr>"""
            if passed: pass_count += 1

        st.markdown(f"""
        <div class="rtw">
          <table class="rt" style="min-width:280px">
            <thead><tr><th></th><th>Check</th><th>Detail</th></tr></thead>
            <tbody>{table_rows}</tbody>
          </table>
        </div>""", unsafe_allow_html=True)

        pct_pass = int(pass_count / len(checks) * 100)
        bar_col3 = "#4ADE80" if pct_pass>=70 else ("#FBBF24" if pct_pass>=45 else "#F87171")
        st.markdown(f"""
        <div style="margin-top:16px;background:#08080F;border:1px solid #1A1030;border-radius:10px;padding:16px 18px">
          <div style="display:flex;justify-content:space-between;margin-bottom:8px">
            <span style="font-family:'Rajdhani',sans-serif;font-size:13px;color:#9CA3AF;font-weight:600">CHECKLIST SCORE</span>
            <span style="font-family:'Rajdhani',sans-serif;font-size:13px;color:{bar_col3};font-weight:700">{pass_count}/{len(checks)} checks passed</span>
          </div>
          <div style="background:#1A1030;border-radius:6px;height:12px">
            <div style="width:{pct_pass}%;height:12px;border-radius:6px;background:linear-gradient(90deg,{bar_col3}99,{bar_col3})"></div>
          </div>
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div style="background:#08080F;border:1px solid #2D1B69;border-radius:8px;padding:14px 16px;font-size:12px;color:#4C1D95;line-height:1.9;margin-top:12px">
        <b style="color:#7C3AED">Disclaimer:</b> This checklist is for educational purposes only and is based on publicly available information.
        IPO investing involves significant risk. Past subscription or GMP data does not guarantee listing gains.
        Always read the DRHP (Draft Red Herring Prospectus) before investing. Consult a SEBI-registered financial advisor for personalised advice.
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# EMPTY STATE
# ══════════════════════════════════════════════════════════════
else:
    st.markdown("""
    <div class="empty-state">
      <div class="empty-icon">🔭</div>
      <div class="empty-title">IPO LENS</div>
      <div class="empty-sub">
        Select an IPO from the sidebar and click <b style='color:#7C3AED'>Analyse IPO</b><br><br>
        Get instant analysis on subscription rates · GMP · financial health<br>
        company overview · peer comparison · buy/avoid recommendation<br><br>
        <span style='color:#2D1B69'>Covering Ather Energy · Hexaware · Swiggy · Hyundai India · NTPC Green · Zomato · LIC and more</span>
      </div>
    </div>""", unsafe_allow_html=True)

st.markdown('<div class="footer">IPO Lens &nbsp;·&nbsp; Indian IPO Intelligence &nbsp;·&nbsp; AI & Fintech Class 2026 &nbsp;·&nbsp; ⚠ Not Financial Advice</div>', unsafe_allow_html=True)
