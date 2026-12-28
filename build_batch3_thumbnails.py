# -*- coding: utf-8 -*-
"""
Batch 3 Modern Novel-Series 1280x720 Thumbnail Generator for kathakadambari.in
Sindbad Marathi Voyages 3-7 + Vikram-Vetal (MR) 3-4 + Vikram-Betal (HI) 3-4
"""

import subprocess
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not Path(EDGE).exists():
    EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

OUT_BASE = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\posts")
TMP_HTML = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\_thumb_b3_tmp.html")

THEMES = {
    "sindbad_mr": ("linear-gradient(135deg,#082f49 0%,#0369a1 48%,#0f766e 100%)", "#38bdf8", "#fef08a", "सिंदबाद सफरी • मराठी मालिका", "mr", "संपूर्ण सफर वाचा →"),
    "vikram_mr":  ("linear-gradient(135deg,#0f172a 0%,#3b0764 52%,#7f1d1d 100%)", "#fb7185", "#fde68a", "विक्रम-वेताळ • मराठी", "mr", "संपूर्ण कथा वाचा →"),
    "vikram_hi":  ("linear-gradient(135deg,#111827 0%,#450a0a 50%,#78350f 100%)", "#fbbf24", "#fed7aa", "विक्रम-बेताल • हिंदी", "hi", "पूरी कहानी पढ़ें →"),
}

SPECS = [
    ("sindbad-safar-3-marathi", "sindbad_mr", "सफर ३ / ७", "एकडोळा राक्षस व गुहा", "काळ्या राजवाड्यात अडकलेले खलाशी आणि आगीच्या सळईचा डाव!", "सिंदबाद खलाशी • मराठी साहस मालिका", "👁️"),
    ("sindbad-safar-4-marathi", "sindbad_mr", "सफर ४ / ७", "गुहेतील भयानक प्रथा", "जिवंत दफन होण्याच्या संकटातून सिंदबादची थरारक सुटका!", "सिंदबाद खलाशी • मराठी साहस मालिका", "🕳️"),
    ("sindbad-safar-5-marathi", "sindbad_mr", "सफर ५ / ७", "समुद्राचा वृद्ध राक्षस", "रुख पक्ष्यांचा भयानक बदला आणि खांद्यावर बसलेल्या म्हाताऱ्याची युक्ती!", "सिंदबाद खलाशी • मराठी साहस मालिका", "🥥"),
    ("sindbad-safar-6-marathi", "sindbad_mr", "सफर ६ / ७", "रत्नांची गुप्त नदी", "अंधाऱ्या बोगद्यातून थेट सेरेंडिबच्या उदार राजाच्या दरबारात!", "सिंदबाद खलाशी • मराठी साहस मालिका", "💎"),
    ("sindbad-safar-7-marathi", "sindbad_mr", "सफर ७ / ७", "हत्तींचे गुप्त जंगल", "शेवटची महासाहस सफर, हस्तिदंताची दरी आणि बगदादमध्ये सुखाचा निरोप!", "सिंदबाद खलाशी • अंतिम सफर", "🐘"),
    ("vikram-vetal-katha-3-marathi", "vikram_mr", "कथा ३", "वीरवरचे महाबलिदान", "राजाच्या प्राणासाठी अख्ख्या कुटुंबाचा त्याग — सर्वात मोठा त्यागी कोण?", "वेताळपंचविशी • मराठी दीर्घ कथा", "🛡️"),
    ("vikram-vetal-katha-4-marathi", "vikram_mr", "कथा ४", "मदनसेनेचे वचन", "सत्यनिष्ठ पती, संयत प्रेमी की इमानदार डाकू — सर्वात महान कोण?", "वेताळपंचविशी • मराठी दीर्घ कथा", "🌺"),
    ("vikram-betal-katha-3-hindi", "vikram_hi", "भाग ३", "वीरवर का महात्याग", "राजा को बचाने को पूरा परिवार न्यौछावर — सबसे बड़ा दानी कौन?", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "⚔️"),
    ("vikram-betal-katha-4-hindi", "vikram_hi", "भाग ४", "मदनसेना का वचन", "पति, प्रेमी या डाकू — बेताल का सबसे गहरा न्याय सवाल!", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "🌹"),
]


def render_thumb(slug, theme_key, part_label, title, subtitle, chip, emoji):
    bg, acc, hi, badge_txt, lang, read_cta = THEMES[theme_key]
    badge_txt_color = "#111827" if theme_key in ("vikram_hi", "sindbad_mr") else "#ffffff"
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
