# -*- coding: utf-8 -*-
"""
Batch 2 Modern Novel-Series 1280x720 Thumbnail Generator for kathakadambari.in
Clean distinct color identities + Part/Voyage pill badges + Marathi/Hindi CTAs!
"""

import subprocess
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not Path(EDGE).exists():
    EDGE = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

OUT_BASE = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\posts")
TMP_HTML = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\_thumb_b2_tmp.html")

THEMES = {
    "alibaba_mr": ("linear-gradient(135deg,#1e1b4b 0%,#581c87 48%,#86198f 100%)", "#f59e0b", "#fde68a", "अलीबाबा • मराठी मालिका", "mr", "पुढील भाग वाचा →"),
    "sindbad_mr": ("linear-gradient(135deg,#082f49 0%,#0369a1 48%,#0f766e 100%)", "#38bdf8", "#fef08a", "सिंदबाद सफरी • मराठी मालिका", "mr", "संपूर्ण सफर वाचा →"),
    "vikram_mr":  ("linear-gradient(135deg,#0f172a 0%,#3b0764 52%,#7f1d1d 100%)", "#fb7185", "#fde68a", "विक्रम-वेताळ • मराठी", "mr", "संपूर्ण कथा वाचा →"),
    "vikram_hi":  ("linear-gradient(135deg,#111827 0%,#450a0a 50%,#78350f 100%)", "#fbbf24", "#fed7aa", "विक्रम-बेताल • हिंदी", "hi", "पूरी कहानी पढ़ें →"),
}

SPECS = [
    ("alibaba-ani-chalis-chor-bhag-1-marathi", "alibaba_mr", "भाग १ / ४", "खुल जा सिमसिम!", "अलीबाबा, गुप्त डोंगरातील गुहा आणि सोन्याचा खजिना", "मराठी कादंबरी मालिका • सविस्तर भाग", "🗝️"),
    ("alibaba-ani-chalis-chor-bhag-2-marathi", "alibaba_mr", "भाग २ / ४", "कासिमचा लोभ व सापळा", "गुहेत मंत्र विसरला आणि डाकूंचा सुगावा अलीबाबाच्या दारापर्यंत!", "मराठी कादंबरी मालिका • रहस्य व थरार", "⚱️"),
    ("alibaba-ani-chalis-chor-bhag-3-marathi", "alibaba_mr", "भाग ३ / ४", "तेलाचे चाळीस मडके", "मध्यरात्रीचा काळोख आणि हुशार मर्जीनाचा धाडसी डाव", "मराठी कादंबरी मालिका • उत्कंठावर्धक भाग", "🏺"),
    ("alibaba-ani-chalis-chor-bhag-4-marathi", "alibaba_mr", "भाग ४ / ४", "तलवारीचा नाच व विजय", "खोट्या व्यापाऱ्याचा बुरखा फाडणारा रोमहर्षक अंतिम भाग", "मराठी कादंबरी मालिका • संपूर्ण शेवट", "⚔️"),
    ("sindbad-safar-1-marathi", "sindbad_mr", "सफर १ / ७", "तरंगणारे बेट व देवमासा", "जेव्हा शांत हिरवे बेट अचानक समुद्राच्या लाटांखाली बुडू लागले!", "सिंदबाद खलाशी • मराठी साहस मालिका", "🐋"),
    ("sindbad-safar-2-marathi", "sindbad_mr", "सफर २ / ७", "रुख पक्षी व हिऱ्यांची दरी", "विशाल अंड्याची रहस्यमय गोष्ट आणि सापांच्या दरीतून सुटका!", "सिंदबाद खलाशी • मराठी साहस मालिका", "🦅"),
    ("vikram-vetal-katha-1-marathi", "vikram_mr", "कथा १", "वज्रमुकुट व पद्मावती", "अमावस्येची काळरात्र, स्मशान आणि वेताळाचा पहिला अजब प्रश्न!", "वेताळपंचविशी • मराठी दीर्घ कथा", "🌙"),
    ("vikram-vetal-katha-2-marathi", "vikram_mr", "कथा २", "तीन वर — खरा पती कोण?", "जिवंत झालेल्या तरुणीवरून तीन शूरवीरांतील धर्मसंकट!", "वेताळपंचविशी • मराठी दीर्घ कथा", "🕯️"),
    ("vikram-betal-katha-1-hindi", "vikram_hi", "भाग १", "वज्रमुकुट और पद्मावती", "अमावस्या की रात, श्मशान और बेताल का पहला तीखा सवाल!", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "🌑"),
    ("vikram-betal-katha-2-hindi", "vikram_hi", "भाग २", "तीन प्रेमी — असली हकदार?", "जब एक मरी हुई राजकुमारी फिर जी उठी और उठा गहरा सवाल!", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "🔥"),
]


def render_thumb(slug, theme_key, part_label, title, subtitle, chip, emoji):
    bg, acc, hi, badge_txt, lang, read_cta = THEMES[theme_key]
    badge_txt_color = "#111827" if theme_key in ("alibaba_mr", "vikram_hi", "sindbad_mr") else "#ffffff"
    html = f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="UTF-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1280px;height:720px;overflow:hidden;font-family:'Nirmala UI','Segoe UI',sans-serif}}
.wrap{{position:relative;width:1280px;height:720px;background:{bg};color:#ffffff;padding:50px 66px;display:flex;flex-direction:column;justify-content:space-between}}
.orb1{{position:absolute;right:-80px;top:-90px;width:520px;height:520px;border-radius:50%;background:{acc};opacity:0.25;filter:blur(75px)}}
.orb2{{position:absolute;left:280px;bottom:-150px;width:460px;height:460px;border-radius:50%;background:{hi};opacity:0.16;filter:blur(85px)}}
.grid-bg{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,0.065) 1.5px,transparent 1.5px);background-size:32px 32px}}
.stripe{{position:absolute;left:0;top:0;bottom:0;width:10px;background:{acc}}}
.top{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center}}
.badges{{display:flex;align-items:center;gap:14px}}
.badge{{display:inline-flex;align-items:center;padding:10px 24px;border-radius:999px;background:{acc};color:{badge_txt_color};font-size:22px;font-weight:900;box-shadow:0 8px 22px rgba(0,0,0,0.24)}}
.part{{display:inline-flex;align-items:center;padding:9px 22px;border-radius:999px;background:rgba(255,255,255,0.14);border:1.5px solid rgba(255,255,255,0.34);color:{hi};font-size:22px;font-weight:900}}
.site{{padding:9px 22px;border-radius:999px;background:rgba(0,0,0,0.36);color:#fef3c7;font-size:19px;font-weight:700;border:1px solid rgba(255,255,255,0.22)}}
.mid{{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:42px}}
.copy{{max-width:790px}}
h1{{font-size:74px;font-weight:900;line-height:1.18;letter-spacing:-1px;margin-bottom:22px;text-shadow:0 8px 28px rgba(0,0,0,0.48)}}
.sub{{font-size:30px;font-weight:700;color:#f1f5f9;line-height:1.42;padding-left:20px;border-left:6px solid {acc};text-shadow:0 3px 12px rgba(0,0,0,0.35)}}
.art-card{{position:relative;width:288px;height:288px;border-radius:42px;background:rgba(255,255,255,0.10);border:2px solid rgba(255,255,255,0.25);display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:132px;box-shadow:0 26px 65px rgba(0,0,0,0.42);flex-shrink:0}}
.art-tag{{position:absolute;bottom:-16px;padding:6px 18px;border-radius:999px;background:{acc};color:{badge_txt_color};font-size:18px;font-weight:900;box-shadow:0 6px 16px rgba(0,0,0,0.35)}}
.bot{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center}}
.chip{{padding:10px 24px;border-radius:14px;background:rgba(255,255,255,0.11);border:1.5px solid rgba(255,255,255,0.24);font-size:21px;font-weight:800;color:#f8fafc}}
.read{{font-size:22px;font-weight:900;color:{hi}}}
</style></head><body>
<div class="wrap">
  <div class="stripe"></div><div class="grid-bg"></div><div class="orb1"></div><div class="orb2"></div>
  <div class="top">
    <div class="badges"><div class="badge">{badge_txt}</div><div class="part">{part_label}</div></div>
    <div class="site">कथाकादंबरी • kathakadambari.in</div>
  </div>
  <div class="mid">
    <div class="copy"><h1>{title}</h1><div class="sub">{subtitle}</div></div>
    <div class="art-card">{emoji}<div class="art-tag">{part_label}</div></div>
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


if __name__ == "__main__":
    for spec in SPECS:
        render_thumb(*spec)
    TMP_HTML.unlink(missing_ok=True)
