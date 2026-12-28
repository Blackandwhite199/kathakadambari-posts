# -*- coding: utf-8 -*-
"""
Modern Magazine-Grade 1280x720 Thumbnail Generator for kathakadambari.in
Uses Microsoft Edge --headless=new (HarfBuzz crisp Hindi & Marathi Devanagari!)
Distinct vibrant modern palette per series — zero childish clipart!
"""

import subprocess
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not Path(EDGE).exists():
    EDGE = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

OUT_BASE = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\posts")
TMP_HTML = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\_thumb_tmp.html")

THEMES = {
    "akbar_birbal": ("linear-gradient(135deg,#1e1b4b 0%,#4c1d95 45%,#92400e 100%)", "#fbbf24", "#fde68a", "अकबर–बीरबल"),
    "tenali_raman": ("linear-gradient(135deg,#064e3b 0%,#0f766e 48%,#134e4a 100%)", "#34d399", "#fef08a", "तेनालीराम"),
    "mulla_nasruddin": ("linear-gradient(135deg,#172554 0%,#1e40af 50%,#312e81 100%)", "#60a5fa", "#fde68a", "मुल्ला नसरुद्दीन"),
    "panchatantra": ("linear-gradient(135deg,#14532d 0%,#166534 45%,#713f12 100%)", "#facc15", "#dcfce7", "पंचतंत्र कथा"),
    "sinhasan_battisi": ("linear-gradient(135deg,#450a0a 0%,#991b1b 48%,#78350f 100%)", "#fbbf24", "#fef3c7", "सिंहासन बत्तीसी"),
    "arabian_nights": ("linear-gradient(135deg,#0f172a 0%,#312e81 50%,#701a75 100%)", "#f59e0b", "#fef08a", "अरेबियन नाइट्स"),
    "sindbad": ("linear-gradient(135deg,#082f49 0%,#0369a1 50%,#115e59 100%)", "#38bdf8", "#fef08a", "सिंदबाद जहाजी"),
    "marathi_nibandh": ("linear-gradient(135deg,#ffffff 0%,#eff6ff 55%,#fef3c7 100%)", "#ea580c", "#0f172a", "मराठी निबंध"),
}

THUMB_SPECS = [
    ("akbar-birbal-khichdi-ki-kahani", "akbar_birbal", "बीरबल की खिचड़ी", "जब हाज़िरजवाबी ने जीता बादशाह अकबर का दिल", "मज़ेदार संवाद • जीवन की सीख", "👑", False),
    ("akbar-birbal-kauve-ki-ginti", "akbar_birbal", "राज्य में कितने कौवे हैं?", "अकबर-बीरबल का सबसे चतुर और हँसाने वाला किस्सा", "चतुराई • लोककथा", "🦅", False),
    ("tenali-raman-billiyon-aur-doodh-ki-kahani", "tenali_raman", "तेनालीराम और दूध वाली बिल्ली", "राजा कृष्णदेवराय के दरबार की अद्भुत बुद्धिमानी", "रोचक संवाद • शिक्षाप्रद कहानी", "🐈", False),
    ("mulla-nasruddin-kheer-aur-mehman", "mulla_nasruddin", "दावत में कोट की पूजा!", "मुल्ला नसरुद्दीन का सबसे मज़ेदार और तीखा सबक", "हास्य कथा • गहरी सीख", "🧥", False),
    ("panchatantra-chatur-khargosh-aur-sher", "panchatantra", "चतुर खरगोश और घमंडी शेर", "ताकत से बड़ी होती है शांत बुद्धि की ताक़त", "पंचतंत्र • संपूर्ण कहानी", "🐇", False),
    ("sinhasan-battisi-pratham-putli-ratnamanjari", "sinhasan_battisi", "सिंहासन बत्तीसी — कथा १", "पहली पुतली रत्नमंजरी और राजा विक्रमादित्य का न्याय", "३२ कथाओं की श्रृंखला", "🪑", False),
    ("alibaba-aur-chalis-chor-sampurna-kahani", "arabian_nights", "अलीबाबा और चालीस चोर", "“खुल जा सिमसिम!” — रोमांच, रहस्य और समझदारी", "संपूर्ण प्रसिद्ध कहानी", "🏺", False),
    ("sindbad-jahaji-ki-pehli-samudri-yatra", "sindbad", "सिंदबाद जहाजी की पहली यात्रा", "जब समंदर के बीचो-बीच एक टापू अचानक तैरने लगा!", "रोमांचक समुद्री कथा", "⛵", False),
    ("mazhi-aai-marathi-nibandh-school-students", "marathi_nibandh", "माझी आई — मराठी निबंध", "इयत्ता १ ली ते १० वी साठी सुंदर, सोपा व संपूर्ण निबंध", "१० ओळी • २०० शब्द • विस्तृत", "❤️", True),
    ("paryavaran-sanrakshan-marathi-nibandh", "marathi_nibandh", "पर्यावरण संरक्षण निबंध", "झाडे लावा, झाडे जगवा — शाळकरी विद्यार्थ्यांसाठी", "मराठी निबंध • SSC बोर्ड उपयोगी", "🌿", True),
    ("maza-avadta-san-diwali-marathi-nibandh", "marathi_nibandh", "माझा आवडता सण: दिवाळी", "सोप्या भाषेतील आकर्षक निबंध (सर्व वर्गांसाठी)", "मराठी निबंध • मुद्द्यांसह", "🪔", True),
]


def render_thumb(slug, theme_key, title, subtitle, chip, emoji, is_light):
    bg, acc, hi, badge_txt = THEMES[theme_key]
    txt_col = "#0f172a" if is_light else "#ffffff"
    sub_col = "#334155" if is_light else "#e2e8f0"
    card_bg = "rgba(255,255,255,0.88)" if is_light else "rgba(255,255,255,0.10)"
    card_bd = "rgba(15,23,42,0.12)" if is_light else "rgba(255,255,255,0.22)"
    site_bg = "#0f172a" if is_light else "rgba(0,0,0,0.34)"
    site_col = "#ffffff" if is_light else "#fef3c7"
    blob_op = "0.22" if is_light else "0.24"
    read_cta = "संपूर्ण निबंध वाचा →" if theme_key == "marathi_nibandh" else "पूरी कहानी पढ़ें →"
    html_lang = "mr" if theme_key == "marathi_nibandh" else "hi"

    html = f"""<!DOCTYPE html>
<html lang="{html_lang}"><head><meta charset="UTF-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1280px;height:720px;overflow:hidden;font-family:'Nirmala UI','Segoe UI',sans-serif}}
.wrap{{position:relative;width:1280px;height:720px;background:{bg};color:{txt_col};padding:52px 66px;display:flex;flex-direction:column;justify-content:space-between}}
.orb1{{position:absolute;right:-90px;top:-90px;width:480px;height:480px;border-radius:50%;background:{acc};opacity:{blob_op};filter:blur(70px)}}
.orb2{{position:absolute;left:420px;bottom:-150px;width:420px;height:420px;border-radius:50%;background:{hi};opacity:0.18;filter:blur(80px)}}
.grid-bg{{position:absolute;inset:0;background-image:radial-gradient({'rgba(15,23,42,0.06)' if is_light else 'rgba(255,255,255,0.06)'} 1.5px,transparent 1.5px);background-size:32px 32px}}
.top{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center}}
.badge{{display:inline-flex;align-items:center;gap:10px;padding:10px 26px;border-radius:999px;background:{acc};color:{'#ffffff' if is_light or theme_key in ('mulla_nasruddin','sindbad') else '#111827'};font-size:23px;font-weight:900;box-shadow:0 8px 22px rgba(0,0,0,0.18)}}
.site{{padding:9px 22px;border-radius:999px;background:{site_bg};color:{site_col};font-size:20px;font-weight:700;border:1px solid {card_bd}}}
.mid{{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:42px}}
.copy{{max-width:790px}}
h1{{font-size:74px;font-weight:900;line-height:1.18;letter-spacing:-1px;margin-bottom:20px;text-shadow:{'none' if is_light else '0 8px 28px rgba(0,0,0,0.42)'}}}
.sub{{font-size:31px;font-weight:700;color:{sub_col};line-height:1.42;padding-left:20px;border-left:6px solid {acc}}}
.art-card{{width:290px;height:290px;border-radius:42px;background:{card_bg};border:2px solid {card_bd};display:flex;align-items:center;justify-content:center;font-size:138px;box-shadow:0 24px 60px rgba(0,0,0,{'0.10' if is_light else '0.35'});flex-shrink:0}}
.bot{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center}}
.chip{{padding:10px 24px;border-radius:14px;background:{card_bg};border:1.5px solid {card_bd};font-size:22px;font-weight:800;color:{txt_col}}}
.read{{font-size:22px;font-weight:800;color:{acc};display:flex;align-items:center;gap:8px}}
</style></head><body>
<div class="wrap">
  <div class="grid-bg"></div><div class="orb1"></div><div class="orb2"></div>
  <div class="top"><div class="badge">{badge_txt}</div><div class="site">कथाकादंबरी • kathakadambari.in</div></div>
  <div class="mid">
    <div class="copy"><h1>{title}</h1><div class="sub">{subtitle}</div></div>
    <div class="art-card">{emoji}</div>
  </div>
  <div class="bot"><div class="chip">{chip}</div><div class="read">{read_cta}</div></div>
</div></body></html>"""
    TMP_HTML.write_text(html, encoding="utf-8")
    out_dir = OUT_BASE / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    out_png = out_dir / "thumbnail.png"
    cmd = [
        EDGE, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--window-size=1280,720", "--hide-scrollbars",
        f"--user-data-dir={Path.home() / 'AppData/Local/Temp/edge_kk_thumbs'}",
        f"--screenshot={out_png}",
        TMP_HTML.resolve().as_uri(),
    ]
    subprocess.run(cmd, timeout=20, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"OK {slug}/thumbnail.png ({out_png.stat().st_size // 1024} KB)")


def render_illustrated_thumb(slug, bg_image_path, badge_txt, title, subtitle, chip):
    bg_uri = Path(bg_image_path).resolve().as_uri()
    html = f"""<!DOCTYPE html>
<html lang="hi"><head><meta charset="UTF-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1280px;height:720px;overflow:hidden;font-family:'Nirmala UI','Segoe UI',sans-serif}}
.wrap{{position:relative;width:1280px;height:720px;background:#0b1320}}
.bg{{position:absolute;inset:0;width:1280px;height:720px;object-fit:cover;object-position:center 38%}}
.scrim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,16,28,0.42) 0%,rgba(10,16,28,0.06) 36%,rgba(10,16,28,0.18) 58%,rgba(10,16,28,0.92) 100%)}}
.top{{position:relative;z-index:2;padding:34px 48px;display:flex;justify-content:space-between;align-items:center}}
.badge{{display:inline-flex;align-items:center;padding:10px 26px;border-radius:999px;background:#facc15;color:#111827;font-size:23px;font-weight:900;box-shadow:0 8px 22px rgba(0,0,0,0.32)}}
.site{{padding:9px 22px;border-radius:999px;background:rgba(15,23,42,0.72);color:#fef3c7;font-size:20px;font-weight:700;border:1px solid rgba(255,255,255,0.24)}}
.bot-area{{position:absolute;left:0;right:0;bottom:0;z-index:2;padding:0 52px 36px 52px;display:flex;justify-content:space-between;align-items:flex-end;gap:28px}}
h1{{font-size:66px;font-weight:900;color:#ffffff;line-height:1.15;text-shadow:0 6px 24px rgba(0,0,0,0.75);margin-bottom:8px}}
.sub{{font-size:27px;font-weight:700;color:#fef08a;text-shadow:0 3px 14px rgba(0,0,0,0.75)}}
.pill{{padding:11px 24px;border-radius:14px;background:rgba(250,204,21,0.18);border:1.5px solid #facc15;font-size:21px;font-weight:800;color:#fef9c3;white-space:nowrap}}
</style></head><body>
<div class="wrap">
  <img class="bg" src="{bg_uri}" alt="" />
  <div class="scrim"></div>
  <div class="top"><div class="badge">{badge_txt}</div><div class="site">कथाकादंबरी • kathakadambari.in</div></div>
  <div class="bot-area">
    <div><h1>{title}</h1><div class="sub">{subtitle}</div></div>
    <div class="pill">{chip}</div>
  </div>
</div></body></html>"""
    TMP_HTML.write_text(html, encoding="utf-8")
    out_dir = OUT_BASE / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    out_png = out_dir / "thumbnail.png"
    cmd = [
        EDGE, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--window-size=1280,720", "--hide-scrollbars",
        f"--user-data-dir={Path.home() / 'AppData/Local/Temp/edge_kk_thumbs'}",
        f"--screenshot={out_png}",
        TMP_HTML.resolve().as_uri(),
    ]
    subprocess.run(cmd, timeout=20, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"OK {slug}/thumbnail.png ({out_png.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    for spec in THUMB_SPECS:
        render_thumb(*spec)
    hero_path = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\panchatantra_bandar_magarmach_kokoro\remotion_app\public\scenes\thumbnail_hero.jpg")
    if hero_path.exists():
        render_illustrated_thumb(
            "panchatantra-bandar-aur-magarmach-hindi",
            hero_path,
            "पंचतंत्र कथा",
            "बंदर और मगरमच्छ",
            "जब संकट में चतुर बंदर की सूझबूझ ने बचाई अपनी जान!",
            "संपूर्ण सचित्र कहानी →",
        )
    TMP_HTML.unlink(missing_ok=True)
