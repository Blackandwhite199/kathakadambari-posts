# -*- coding: utf-8 -*-
"""
Full-Library Modern 1280x720 Thumbnail Generator (108 remaining posts -> 140 total!)
Runs Edge --headless=new sequentially with crisp HarfBuzz Devanagari rendering.
Skips existing thumbnails > 10 KB so it is safely resumable.
"""

import subprocess
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not Path(EDGE).exists():
    EDGE = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

OUT_BASE = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\posts")
TMP_HTML = Path(r"C:\Users\arsonawane\.gemini\antigravity\scratch\kathakadambari_posts\_thumb_all_tmp.html")

THEMES = {
    "akbar_birbal": ("linear-gradient(135deg,#1e1b4b 0%,#4c1d95 48%,#92400e 100%)", "#fbbf24", "#fde68a", "अकबर–बीरबल", "hi", "पूरी कहानी पढ़ें →", False),
    "tenali_raman": ("linear-gradient(135deg,#064e3b 0%,#0f766e 48%,#134e4a 100%)", "#34d399", "#fef08a", "तेनालीराम", "hi", "पूरी कहानी पढ़ें →", False),
    "mulla_nasruddin": ("linear-gradient(135deg,#172554 0%,#1e40af 50%,#312e81 100%)", "#60a5fa", "#fde68a", "मुल्ला नसरुद्दीन", "hi", "पूरी कहानी पढ़ें →", False),
    "panchatantra": ("linear-gradient(135deg,#14532d 0%,#166534 45%,#713f12 100%)", "#facc15", "#dcfce7", "पंचतंत्र कथा", "hi", "पूरी कहानी पढ़ें →", False),
    "sinhasan_battisi": ("linear-gradient(135deg,#450a0a 0%,#991b1b 48%,#78350f 100%)", "#fbbf24", "#fef3c7", "सिंहासन बत्तीसी", "hi", "पूरी कहानी पढ़ें →", False),
    "vikram_mr": ("linear-gradient(135deg,#0f172a 0%,#3b0764 52%,#7f1d1d 100%)", "#fb7185", "#fde68a", "विक्रम-वेताळ • मराठी", "mr", "संपूर्ण कथा वाचा →", False),
    "vikram_hi": ("linear-gradient(135deg,#111827 0%,#450a0a 50%,#78350f 100%)", "#fbbf24", "#fed7aa", "विक्रम-बेताल • हिंदी", "hi", "पूरी कहानी पढ़ें →", False),
    "marathi_nibandh": ("linear-gradient(135deg,#ffffff 0%,#eff6ff 55%,#fef3c7 100%)", "#ea580c", "#0f172a", "मराठी निबंध", "mr", "संपूर्ण निबंध वाचा →", True),
}

# (slug, theme_key, part_label, title, subtitle, chip, emoji)
SPECS = [
    # --- Akbar Birbal (10) ---
    ("akbar-birbal-sabse-bada-hathiyar", "akbar_birbal", "कहानी ३", "सबसे बड़ा हथियार क्या है?", "हाथी सामने आया और बीरबल ने दिखाई असली चतुराई", "अकबर-बीरबल • हाज़िरजवाबी", "🐘"),
    ("akbar-birbal-chatur-chitra", "akbar_birbal", "कहानी ४", "बीरबल की अद्भुत चित्रकारी", "गाय घास खाकर चली गई — खाली कैनवास वाला जवाब!", "अकबर-बीरबल • हास्य कथा", "🎨"),
    ("akbar-birbal-tota-mar-gaya", "akbar_birbal", "कहानी ५", "बादशाह का प्यारा तोता", "जब 'मर गया' बोलने पर मौत की सज़ा सुनाई गई!", "अकबर-बीरबल • चतुराई", "🦜"),
    ("akbar-birbal-chor-ki-dadhi-mein-tinka", "akbar_birbal", "कहानी ६", "चोर की दाढ़ी में तिनका", "बराबर जादुई छड़ियों ने कैसे पकड़ा असली चोर?", "अकबर-बीरबल • प्रसिद्ध मुहावरा", "🕵️"),
    ("akbar-birbal-heere-ki-chori", "akbar_birbal", "कहानी ७", "असली मुज़रिम कौन?", "हीरे की चोरी और बीरबल की शांत जाँच का कमाल", "अकबर-बीरबल • न्याय कथा", "💎"),
    ("akbar-birbal-khwab-ka-matlab", "akbar_birbal", "कहानी ८", "बादशाह के सपने का मतलब", "एक ही सच को कहने के दो बिल्कुल अलग अंदाज़!", "अकबर-बीरबल • जीवन की सीख", "🌙"),
    ("akbar-birbal-teen-sawal", "akbar_birbal", "कहानी ९", "बीरबल के तीन कठिन सवाल", "धरती का केंद्र, आसमान के तारे और अनोखा तर्क", "अकबर-बीरबल • रोचक संवाद", "❓"),
    ("akbar-birbal-duniya-ka-sabse-pyara", "akbar_birbal", "कहानी १०", "सबसे प्यारी चीज़ क्या?", "जब दरबार में आया एक दिल छू लेने वाला जवाब!", "अकबर-बीरबल • भावुक कहानी", "❤️"),
    ("akbar-birbal-uble-beej", "akbar_birbal", "कहानी ११", "उबले हुए बीजों की परीक्षा", "ईमानदारी से बड़ा कोई गुण नहीं — एक अद्भुत कहानी", "अकबर-बीरबल • नैतिक कथा", "🌱"),
    ("akbar-birbal-sone-ka-khet", "akbar_birbal", "कहानी १२", "बीरबल का सोने का खेत", "सोने की फसल कौन बो सकता है? दरबारियों की बोलती बंद!", "अकबर-बीरबल • व्यंग्य कथा", "🌾"),

    # --- Tenali Raman (11) ---
    ("tenali-raman-ghode-ki-chori", "tenali_raman", "कहानी २", "तेनालीराम और दो चोर", "जब चोरों ने ही रात भर सींच दिया तेनालीराम का पूरा खेत!", "तेनालीराम • मज़ेदार कहानी", "💧"),
    ("tenali-raman-garam-lohe-ke-daag", "tenali_raman", "कहानी ३", "माँ की आखिरी इच्छा", "गरम लोहे के दाग और लालची पंडितों को करारा सबक", "तेनालीराम • प्रसिद्ध किस्सा", "🔥"),
    ("tenali-raman-sone-ke-aam", "tenali_raman", "कहानी ४", "सोने के आम का राज़", "राजा कृष्णदेवराय के दरबार में लालच की हार!", "तेनालीराम • हास्य कथा", "🥭"),
    ("tenali-raman-sabse-bada-moorkh", "tenali_raman", "कहानी ५", "सबसे बड़ा मूर्ख कौन?", "आठ दिन का समय और राजा खुद सूची में सबसे ऊपर!", "तेनालीराम • हाज़िरजवाबी", "📜"),
    ("tenali-raman-baingan-ki-sabzi", "tenali_raman", "कहानी ६", "शाही बैंगन की सब्ज़ी", "क्यों तेनालीराम ने हर मौसम के हिसाब से बदला जवाब?", "तेनालीराम • रोचक व्यंग्य", "🍆"),
    ("tenali-raman-nakli-sadhu", "tenali_raman", "कहानी ७", "नकली साधु की दाढ़ी", "अंधविश्वास पर तेनालीराम का मज़ेदार और तीखा वार!", "तेनालीराम • सीख भरी कहानी", "🧙"),
    ("tenali-raman-kaali-maa-ka-var", "tenali_raman", "कहानी ८", "काली माँ का वरदान", "कैसे एक साधारण गाँव के बालक बने विजयनगर के रत्न!", "तेनालीराम • प्रारंभिक कथा", "🪔"),
    ("tenali-raman-gali-ka-khazana", "tenali_raman", "कहानी ९", "अरेबियन घोड़े का असली रंग", "चालाक सौदागर को तेनालीराम ने एक सवाल में हराया!", "तेनालीराम • चतुराई कथा", "🐎"),
    ("tenali-raman-kue-ki-shaadi", "tenali_raman", "कहानी १०", "कुएँ की अनोखी शादी!", "जब तेनालीराम ने पूरे गाँव के कुएँ को बरात में बुलाया", "तेनालीराम • अद्भुत हास्य", "🪣"),
    ("tenali-raman-aadhi-tasveer", "tenali_raman", "कहानी ११", "तेनालीराम की अधूरी तस्वीर", "आधी पेंटिंग और ऐसी कल्पना जिसे देख राजा दंग रह गए!", "तेनालीराम • कला और तर्क", "🖼️"),
    ("tenali-raman-swarg-ka-sandesh", "tenali_raman", "कहानी १२", "स्वर्ग से आया संदेश", "लालची मंत्रियों की चाल उन्हीं पर कैसे पड़ी भारी?", "तेनालीराम • बुद्धिमानी कथा", "✉️"),

    # --- Mulla Nasruddin (11) ---
    ("mulla-nasruddin-gadha-ginna", "mulla_nasruddin", "किस्सा २", "मुल्ला के गधे की गिनती", "नौ या दस? खुद जिस पर बैठे थे उसी को भूल गए!", "मुल्ला नसरुद्दीन • हास्य किस्सा", "🫏"),
    ("mulla-nasruddin-andhere-mein-chabi", "mulla_nasruddin", "किस्सा ३", "अँधेरे में चाबी की खोज", "चीज़ कहीं और खोई थी, ढूँढ रहे थे सड़क के दीये के नीचे!", "मुल्ला नसरुद्दीन • गहरी सीख", "🔑"),
    ("mulla-nasruddin-shorbe-ka-shorba", "mulla_nasruddin", "किस्सा ४", "शोरबे का शोरबा!", "मेहमान के रिश्तेदार के रिश्तेदार को भी मिला वही जवाब", "मुल्ला नसरुद्दीन • मज़ेदार व्यंग्य", "🍲"),
    ("mulla-nasruddin-patila-aur-bachha", "mulla_nasruddin", "किस्सा ५", "जब पतीले ने बच्चा जना!", "लालची पड़ोसी को मुल्ला ने सिखाया ज़िंदगी भर का सबक", "मुल्ला नसरुद्दीन • प्रसिद्ध कहानी", "🍲"),
    ("mulla-nasruddin-chaand-ya-suraj", "mulla_nasruddin", "किस्सा ६", "चाँद ज़्यादा ज़रूरी या सूरज?", "मुल्ला का वह तर्क सुनकर विद्वान भी चक्कर खा गए!", "मुल्ला नसरुद्दीन • अनोखा जवाब", "🌙"),
    ("mulla-nasruddin-khet-ka-khazana", "mulla_nasruddin", "किस्सा ७", "खज़ाने वाला खेत", "आलसी बेटों ने मेहनत से खोजा जीवन का असली सोना", "मुल्ला नसरुद्दीन • सीख भरी कहानी", "⛏️"),
    ("mulla-nasruddin-duniya-ka-kendra", "mulla_nasruddin", "किस्सा ८", "दुनिया का बीचोबीच कहाँ है?", "अहंकारी विद्वान का सवाल और मुल्ला का लाजवाब उत्तर!", "मुल्ला नसरुद्दीन • चतुराई", "🌍"),
    ("mulla-nasruddin-khamosh-bhashan", "mulla_nasruddin", "किस्सा ९", "तीन कमाल के भाषण", "जब मुल्ला ने बिना ज़्यादा बोले सबको चौंका दिया", "मुल्ला नसरुद्दीन • बुद्धिमानी", "🎙️"),
    ("mulla-nasruddin-galti-ka-insaf", "mulla_nasruddin", "किस्सा १०", "जब मुल्ला बने काज़ी!", "दोनों को कह दिया 'तुम ठीक हो!' — अब सुनिए असली वजह", "मुल्ला नसरुद्दीन • न्याय कथा", "⚖️"),
    ("mulla-nasruddin-sapne-ke-coins", "mulla_nasruddin", "किस्सा ११", "सपने के नौ सोने के सिक्के", "जब नींद टूटते ही मुल्ला ने माँग ली पूरी की पूरी दस अशर्फ़ियाँ!", "मुल्ला नसरुद्दीन • ठहाका किस्सा", "🪙"),
    ("mulla-nasruddin-akhrot-aur-tarbooz", "mulla_nasruddin", "किस्सा १२", "अखरोट और तरबूज़ की सीख", "एक छोटे अखरोट ने सिखाई कुदरत की सबसे बड़ी समझदारी!", "मुल्ला नसरुद्दीन • दर्शन कथा", "🍉"),

    # --- Panchatantra (18) ---
    ("panchatantra-pyasa-kauva", "panchatantra", "कथा ३", "प्यासा कौवा", "सूझबूझ और मेहनत से असंभव भी आसान हो जाता है!", "पंचतंत्र • हिंदी नैतिक कहानी", "🐦"),
    ("panchatantra-bandar-aur-topiwala", "panchatantra", "कथा ४", "टोपीवाला और नकलची बंदर", "जब नकल के नियम ने ही लौटा दीं सारी की सारी टोपियाँ!", "पंचतंत्र • मज़ेदार लोककथा", "🧢"),
    ("panchatantra-kachua-aur-khargosh", "panchatantra", "कथा ५", "कछुआ और खरगोश", "धीमी पर लगातार चाल हमेशा घमंड पर जीत हासिल करती है!", "पंचतंत्र • अमर कहानी", "🐢"),
    ("panchatantra-lomdi-aur-angoor", "panchatantra", "कथा ६", "लोमड़ी और खट्टे अंगूर", "जो चीज़ न मिले उसकी बुराई करना सबसे बड़ा धोखा है", "पंचतंत्र • प्रसिद्ध नीति कथा", "🍇"),
    ("panchatantra-sher-aur-chuha", "panchatantra", "कथा ७", "शेर और नन्हा चूहा", "दया कभी बेकार नहीं जाती — छोटा दोस्त भी जान बचाता है!", "पंचतंत्र • प्रेरणादायक कहानी", "🐭"),
    ("panchatantra-do-hans-aur-kachua", "panchatantra", "कथा ८", "दो हंस और बातूनी कछुआ", "बोलने से पहले सोचिए — वरना एक शब्द भी मुसीबत ला सकता है!", "पंचतंत्र • मित्रलाभ कथा", "🦢"),
    ("panchatantra-kauva-aur-kala-saap", "panchatantra", "कथा ९", "कौवा और काला साँप", "जब कमजोर कौवे ने रानी के हार से हरा दिया खूँखार नाग!", "पंचतंत्र • चतुराई की जीत", "🐍"),
    ("panchatantra-chaar-mitra", "panchatantra", "कथा १०", "चार पक्के दोस्त", "कौवा, चूहा, कछुआ और हिरण की सच्ची एकता की गाथा!", "पंचतंत्र • मित्रसंप्राप्ति", "🦌"),
    ("panchatantra-murkh-brahman-aur-bhed", "panchatantra", "कथा ११", "ब्राह्मण और तीन ठग", "बार-बार बोला गया झूठ भी कभी-कभी सच लगने लगता है!", "पंचतंत्र • काकोलूकीय कथा", "🐐"),
    ("panchatantra-neele-rang-ka-siyar", "panchatantra", "कथा १२", "नीला सियार (चंदारव)", "झूठे दिखावे और नकली राजा का असली अंत कैसे हुआ?", "पंचतंत्र • प्रसिद्ध हिंदी कहानी", "🐺"),
    ("panchatantra-lachi-sher-aur-kangan", "panchatantra", "कथा १३", "बूढ़ा बाघ और सोने का कंगन", "अति लालच हमेशा मीठे शब्दों के जाल में फँसता है!", "पंचतंत्र • हितोपदेश व नीति कथा", "🐯"),
    ("panchatantra-saap-aur-mendhak", "panchatantra", "कथा १४", "बूढ़ा साँप और मेंढकों का राजा", "स्वार्थी दुश्मन से दोस्ती का नतीजा हमेशा कड़वा होता है!", "पंचतंत्र • शिक्षाप्रद कहानी", "🐸"),
    ("panchatantra-murkh-bandar-aur-keel", "panchatantra", "कथा १५", "मूर्ख बंदर और खूँटी", "जिस काम से मतलब न हो उसमें हाथ डालना खतरनाक है!", "पंचतंत्र • मित्रभेद कथा", "🪵"),
    ("panchatantra-do-billiyan-aur-bandar", "panchatantra", "कथा १६", "दो बिल्लियाँ और चालाक बंदर", "आपस के झगड़े में हमेशा तीसरा ही फ़ायदा उठाता है!", "पंचतंत्र • रोचक कहानी", "🐈"),
    ("panchatantra-sone-ka-anda-dene-wali-murgi", "panchatantra", "कथा १७", "सोने का अंडा देने वाली मुर्गी", "सब्र खोकर एक साथ सब पाने की चाह में सब खो गया!", "पंचतंत्र • अनमोल सीख", "🥚"),
    ("panchatantra-bhediya-aaya-re", "panchatantra", "कथा १८", "गड़रिया और भेड़िया", "झूठ बोलने वाले की बात पर सच के दिन भी कोई भरोसा नहीं करता!", "पंचतंत्र • बच्चों की कहानी", "🐑"),
    ("panchatantra-gadha-aur-sher-ki-khaal", "panchatantra", "कथा १९", "शेर की खाल में गधा", "नकली रूप कितने भी दिन चले, आवाज़ से सच खुल जाता है!", "पंचतंत्र • व्यंग्य कहानी", "🎭"),
    ("panchatantra-chidiya-aur-samudra", "panchatantra", "कथा २०", "टिटहरी और महासागर", "नन्ही चिड़िया के हौसले के आगे विशाल समुद्र भी झुक गया!", "पंचतंत्र • समापन महाकथा", "🌊"),

    # --- Sinhasan Battisi (31: Putli 2 to 32) ---
    ("sinhasan-battisi-putli-2-chitralekha", "sinhasan_battisi", "पुतली २ / ३२", "चित्रलेखा की कथा", "सम्राट विक्रमादित्य की असीम दानशीलता और त्याग", "सिंहासन बत्तीसी • कहानी २", "👑"),
    ("sinhasan-battisi-putli-3-chandrakala", "sinhasan_battisi", "पुतली ३ / ३२", "चंद्रकला की कथा", "कठिन परीक्षा में विक्रमादित्य का अद्वितीय धर्मपालन", "सिंहासन बत्तीसी • कहानी ३", "🌙"),
    ("sinhasan-battisi-putli-4-kaamkandala", "sinhasan_battisi", "पुतली ४ / ३२", "कामकंदला की कथा", "समुद्र के रहस्यमयी रत्न और दरिद्र की सच्ची सहायता", "सिंहासन बत्तीसी • कहानी ४", "💎"),
    ("sinhasan-battisi-putli-5-leelavati", "sinhasan_battisi", "पुतली ५ / ३२", "लीलावती की कथा", "अन्याय से पीड़ित यक्ष की मुक्ति और साहस की मिसाल", "सिंहासन बत्तीसी • कहानी ५", "🔥"),
    ("sinhasan-battisi-putli-6-ravibhama", "sinhasan_battisi", "पुतली ६ / ३२", "रविभामा की कथा", "परोपकार के लिए जलती अग्नि में कूद जाने की वीरता!", "सिंहासन बत्तीसी • कहानी ६", "☀️"),
    ("sinhasan-battisi-putli-7-kaumudi", "sinhasan_battisi", "पुतली ७ / ३२", "कौमुदी की कथा", "जब सम्राट विक्रमादित्य ने अपने ही शत्रु के प्राण बचाए", "सिंहासन बत्तीसी • कहानी ७", "🛡️"),
    ("sinhasan-battisi-putli-8-pushpavati", "sinhasan_battisi", "पुतली ८ / ३२", "पुष्पवती की कथा", "साधु के तप की रक्षा और निस्वार्थ धन-त्याग की गाथा", "सिंहासन बत्तीसी • कहानी ८", "🌸"),
    ("sinhasan-battisi-putli-9-madhumalti", "sinhasan_battisi", "पुतली ९ / ३२", "मधुमालती की कथा", "भूखे परिवार के लिए राजसी खज़ाना खोलने का न्याय", "सिंहासन बत्तीसी • कहानी ९", "🏺"),
    ("sinhasan-battisi-putli-10-prabhavati", "sinhasan_battisi", "पुतली १० / ३२", "प्रभावती की कथा", "वचन-पालन और माता-पिता की सेवा का सर्वोच्च आदर्श", "सिंहासन बत्तीसी • कहानी १०", "🪔"),
    ("sinhasan-battisi-putli-11-trilochani", "sinhasan_battisi", "पुतली ११ / ३२", "त्रिलोचनी की कथा", "योगिनी के शाप से पूरे नगर की रक्षा करने वाला सम्राट", "सिंहासन बत्तीसी • कहानी ११", "⚡"),
    ("sinhasan-battisi-putli-12-padmavati", "sinhasan_battisi", "पुतली १२ / ३२", "पद्मावती की कथा", "रात्रि पहरा, वेश-परिवर्तन और निष्पक्ष न्याय की कथा", "सिंहासन बत्तीसी • कहानी १२", "⚖️"),
    ("sinhasan-battisi-putli-13-kirtimati", "sinhasan_battisi", "पुतली १३ / ३२", "कीर्तिमती की कथा", "बिना पहचान बताए अनाथ कन्या का सम्मानपूर्वक विवाह", "सिंहासन बत्तीसी • कहानी १३", "🌺"),
    ("sinhasan-battisi-putli-14-sunayana", "sinhasan_battisi", "पुतली १४ / ३२", "सुनयना की कथा", "भीषण अकाल में सम्राट की अद्भुत प्रजा-सेवा", "सिंहासन बत्तीसी • कहानी १४", "🌾"),
    ("sinhasan-battisi-putli-15-sundarvati", "sinhasan_battisi", "पुतली १५ / ३२", "सुंदरवती की कथा", "मायावी जंगल और अडिग वीरता की सबसे कठिन कसौटी", "सिंहासन बत्तीसी • कहानी १५", "🌲"),
    ("sinhasan-battisi-putli-16-satyavati", "sinhasan_battisi", "पुतली १६ / ३२", "सत्यवती की कथा", "जब हर प्रलोभन के आगे सत्य की चमक सबसे तेज़ रही", "सिंहासन बत्तीसी • कहानी १६", "✨"),
    ("sinhasan-battisi-putli-17-vidyavati", "sinhasan_battisi", "पुतली १७ / ३२", "विद्यावती की कथा", "सच्चे विद्वानों का सम्मान और अद्भुत शास्त्रार्थ", "सिंहासन बत्तीसी • कहानी १७", "📚"),
    ("sinhasan-battisi-putli-18-taravati", "sinhasan_battisi", "पुतली १८ / ३२", "तारावती की कथा", "शुभ मुहूर्त की प्रतीक्षा किए बिना तत्काल परोपकार!", "सिंहासन बत्तीसी • कहानी १८", "⭐"),
    ("sinhasan-battisi-putli-19-rooprekha", "sinhasan_battisi", "पुतली १९ / ३२", "रूपरेखा की कथा", "पाताल लोक की निर्भीक यात्रा और चमत्कारी न्याय", "सिंहासन बत्तीसी • कहानी १९", "🌀"),
    ("sinhasan-battisi-putli-20-gyanvati", "sinhasan_battisi", "पुतली २० / ३२", "ज्ञानवती की कथा", "गुरु के सम्मान और विनय का सबसे सुंदर उदाहरण", "सिंहासन बत्तीसी • कहानी २०", "🙏"),
    ("sinhasan-battisi-putli-21-chandrajyoti", "sinhasan_battisi", "पुतली २१ / ३२", "चंद्रज्योति की कथा", "प्रजा के कल्याण के लिए राजसी सुखों का भी त्याग", "सिंहासन बत्तीसी • कहानी २१", "🌕"),
    ("sinhasan-battisi-putli-22-anurodhvati", "sinhasan_battisi", "पुतली २२ / ३२", "अनुरोधवती की कथा", "शरण में आए शत्रु की रक्षा ही सच्चा राजधर्म है!", "सिंहासन बत्तीसी • कहानी २२", "🕊️"),
    ("sinhasan-battisi-putli-23-dharmavati", "sinhasan_battisi", "पुतली २३ / ३२", "धर्मवती की कथा", "धर्म के मार्ग पर सबसे कठिन और अविस्मरणीय परीक्षा", "सिंहासन बत्तीसी • कहानी २३", "☸️"),
    ("sinhasan-battisi-putli-24-karunavati", "sinhasan_battisi", "पुतली २४ / ३२", "करुणावती की कथा", "निर्बल प्राणियों और पक्षियों पर असीम करुणा की कथा", "सिंहासन बत्तीसी • कहानी २४", "🦅"),
    ("sinhasan-battisi-putli-25-trinetri", "sinhasan_battisi", "पुतली २५ / ३२", "त्रिनेत्री की कथा", "तीन रहस्यमय प्रश्न और सम्राट की पैनी सूझबूझ", "सिंहासन बत्तीसी • कहानी २५", "👁️"),
    ("sinhasan-battisi-putli-26-mriganayani", "sinhasan_battisi", "पुतली २६ / ३२", "मृगनयनी की कथा", "जंगल के ऋषि का वरदान और क्षमाशीलता की पराकाष्ठा", "सिंहासन बत्तीसी • कहानी २६", "🦌"),
    ("sinhasan-battisi-putli-27-malayavati", "sinhasan_battisi", "पुतली २७ / ३२", "मलयवती की कथा", "व्यापारी के डूबे जहाज़ का नुकसान राजकोष से चुकाना!", "सिंहासन बत्तीसी • कहानी २७", "⛵"),
    ("sinhasan-battisi-putli-28-vaidehi", "sinhasan_battisi", "पुतली २८ / ३२", "वैदेही की कथा", "संतोष, सादगी और निस्वार्थ सेवा की अमर मिसाल", "सिंहासन बत्तीसी • कहानी २८", "🪷"),
    ("sinhasan-battisi-putli-29-manohari", "sinhasan_battisi", "पुतली २९ / ३२", "मनोहारी की कथा", "मायावी नगरी में भी नहीं डगमगाया सच्चा संकल्प!", "सिंहासन बत्तीसी • कहानी २९", "🏰"),
    ("sinhasan-battisi-putli-30-jayanthi", "sinhasan_battisi", "पुतली ३० / ३२", "जयंती की कथा", "अहंकार का त्याग और विनम्रता से मिली असली विजय", "सिंहासन बत्तीसी • कहानी ३०", "🏆"),
    ("sinhasan-battisi-putli-31-kamalavati", "sinhasan_battisi", "पुतली ३१ / ३२", "कमलावती की कथा", "त्याग और करुणा से भरा सम्राट का पूरा जीवन-तप", "सिंहासन बत्तीसी • कहानी ३१", "🌷"),
    ("sinhasan-battisi-putli-32-kausalyadevi", "sinhasan_battisi", "पुतली ३२ / ३२", "कौशल्यादेवी — समापन कथा", "राजा भोज की विनम्रता और दिव्य सिंहासन का स्वर्गगमन!", "सिंहासन बत्तीसी • संपूर्ण महाग्रंथ", "🌟"),

    # --- Vikram-Vetal Marathi 5-10 (6) ---
    ("vikram-vetal-katha-5-marathi", "vikram_mr", "कथा ५", "सोमप्रभा व तीन वर", "ज्ञान, शिल्पकला की शौर्य — राजकुमारीसाठी खरा वर कोण?", "वेताळपंचविशी • मराठी दीर्घ कथा", "💍"),
    ("vikram-vetal-katha-6-marathi", "vikram_mr", "कथा ६", "अदलाबदल झालेली डोकी", "धवल आणि मदनसुंदरीच्या सर्वात गूढ प्रश्नाचे उत्तर!", "वेताळपंचविशी • मराठी दीर्घ कथा", "🎭"),
    ("vikram-vetal-katha-7-marathi", "vikram_mr", "कथा ७", "समुद्र-रत्नांचा चमत्कार", "चार भावांच्या अद्भुत कर्तृत्वात सर्वात श्रेष्ठ कोण?", "वेताळपंचविशी • मराठी दीर्घ कथा", "💠"),
    ("vikram-vetal-katha-8-marathi", "vikram_mr", "कथा ८", "तीन अत्यंत नाजूक राण्या", "कमळ, चंद्रकिरण की उखळाचा आवाज — खरी कोमल कोण?", "वेताळपंचविशी • मराठी दीर्घ कथा", "🌸"),
    ("vikram-vetal-katha-9-marathi", "vikram_mr", "कथा ९", "सर्वात गुंतागुंतीचे नाते", "बाप-मुलगा आणि आई-मुलीच्या विवाहाचे अजब कोडे!", "वेताळपंचविशी • मराठी दीर्घ कथा", "🧩"),
    ("vikram-vetal-katha-10-marathi", "vikram_mr", "कथा १० • अंतिम", "विक्रमादित्याचा महाविजय!", "तांत्रिकाचा कट, वेताळाचा इशारा आणि रोमांचक शेवट!", "वेताळपंचविशी • अंतिम महाभाग", "👑"),

    # --- Vikram-Betal Hindi 5-10 (6) ---
    ("vikram-betal-katha-5-hindi", "vikram_hi", "भाग ५", "सोमप्रभा और तीन वर", "दृष्टि, शिल्प या वीरता — असली हकदार दूल्हा कौन?", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "🏹"),
    ("vikram-betal-katha-6-hindi", "vikram_hi", "भाग ६", "अदला-बदली हुए सिर", "सिर बड़ा होता है या धड़? सबसे उलझी पहेली का हल!", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "🎭"),
    ("vikram-betal-katha-7-hindi", "vikram_hi", "भाग ७", "चार भाई और समुद्र-रत्न", "किस भाई की विद्या और साहस सबसे ऊपर था?", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "💎"),
    ("vikram-betal-katha-8-hindi", "vikram_hi", "भाग ८", "तीन सबसे कोमल रानियाँ", "कमल की पंखुड़ी, चाँदनी या आवाज़ — सबसे नाज़ुक कौन?", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "🌺"),
    ("vikram-betal-katha-9-hindi", "vikram_hi", "भाग ९", "सबसे उलझा हुआ रिश्ता", "माँ-बेटी और पिता-पुत्र के विवाह से पैदा हुई पहेली!", "विक्रम-बेताल • लंबी हिंदी धारावाहिक कथा", "🧩"),
    ("vikram-betal-katha-10-hindi", "vikram_hi", "भाग १० • अंतिम", "विक्रमादित्य की महाजीत!", "तांत्रिक की आखिरी चाल और बेताल का चौंकाने वाला राज़!", "विक्रम-बेताल • समापन महाभाग", "👑"),

    # --- Marathi Nibandh (15) ---
    ("mazhi-shala-marathi-nibandh", "marathi_nibandh", "वर्णनात्मक", "माझी शाळा", "इयत्ता १ ली ते १० वी साठी सुंदर, सोपा व संपूर्ण निबंध", "१० ओळी • मुद्देसूद • SSC उपयोगी", "🏫"),
    ("mazhe-aavadte-shikshak-marathi-nibandh", "marathi_nibandh", "व्यक्तिचित्रण", "माझे आवडते शिक्षक", "गुरूंचे महत्त्व सांगणारा प्रभावी मराठी निबंध", "१० ओळी • मुद्देसूद • SSC उपयोगी", "👨‍🏫"),
    ("maza-avadta-khel-cricket-marathi-nibandh", "marathi_nibandh", "खेळ निबंध", "माझा आवडता खेळ: क्रिकेट", "शालेय विद्यार्थ्यांसाठी सोपा आणि आकर्षक मराठी निबंध", "१० ओळी • मुद्देसूद • SSC उपयोगी", "🏏"),
    ("vidnyan-shapk-ki-vardan-marathi-nibandh", "marathi_nibandh", "वैचारिक", "विज्ञान: शाप की वरदान?", "SSC बोर्ड परीक्षेत सर्वाधिक विचारला जाणारा निबंध!", "मुद्देसूद • सुविचार व निष्कर्षासह", "🔬"),
    ("mobile-fone-che-fayde-tote-marathi-nibandh", "marathi_nibandh", "वैचारिक", "मोबाईल फोन: फायदे व तोटे", "विद्यार्थी जीवनातील मोबाईल वापरावरील सखोल निबंध", "मुद्देसूद • आधुनिक SSC विषय", "📱"),
    ("pani-bachva-jeevan-bachva-marathi-nibandh", "marathi_nibandh", "सामाजिक", "पाणी वाचवा, जीवन वाचवा", "जलसंधारण आणि पाण्याचे अनमोल महत्त्व सांगणारा निबंध", "१० ओळी • मुद्देसूद • घोषवाक्यांसह", "💧"),
    ("swachh-bharat-abhiyan-marathi-nibandh", "marathi_nibandh", "सामाजिक", "स्वच्छ भारत अभियान", "स्वच्छता हीच सेवा — सर्व शालेय वर्गांसाठी निबंध", "१० ओळी • मुद्देसूद • SSC उपयोगी", "🧹"),
    ("me-pustak-boltoy-marathi-nibandh", "marathi_nibandh", "आत्मकथन", "मी पुस्तक बोलतोय", "ज्ञानाची खाण असणाऱ्या पुस्तकाचे भावस्पर्शी आत्मकथन!", "आत्मकथनात्मक निबंध • SSC बोर्ड", "📖"),
    ("me-zad-boltoy-marathi-nibandh", "marathi_nibandh", "आत्मकथन", "मी झाड बोलतोय", "निसर्ग रक्षणाचा संदेश देणारे हिरवेगार आत्मकथन!", "आत्मकथनात्मक निबंध • SSC बोर्ड", "🌳"),
    ("me-nadi-boltey-marathi-nibandh", "marathi_nibandh", "आत्मकथन", "मी नदी बोलतेय", "प्रदूषणाबद्दल वेदना मांडणारे प्रभावी आत्मकथन!", "आत्मकथनात्मक निबंध • SSC बोर्ड", "🏞️"),
    ("chhatrapati-shivaji-maharaj-marathi-nibandh", "marathi_nibandh", "महापुरुष", "छत्रपती शिवाजी महाराज", "स्वराज्य संस्थापक शिवरायांवरील तेजस्वी मराठी निबंध", "१० ओळी • मुद्देसूद • अचूक तारखांसह", "🚩"),
    ("dr-babasaheb-ambedkar-marathi-nibandh", "marathi_nibandh", "महापुरुष", "डॉ. बाबासाहेब आंबेडकर", "भारतीय घटनेचे शिल्पकार यांच्यावरील माहितीपूर्ण निबंध", "१० ओळी • मुद्देसूद • अचूक तारखांसह", "⚖️"),
    ("savitribai-phule-marathi-nibandh", "marathi_nibandh", "महापुरुष", "सावित्रीबाई फुले", "क्रांतिज्योती व पहिल्या महिला शिक्षिकेवरील प्रेरक निबंध", "१० ओळी • मुद्देसूद • अचूक तारखांसह", "🪔"),
    ("swatantryadin-15-august-marathi-nibandh", "marathi_nibandh", "राष्ट्रीय सण", "स्वातंत्र्यदिन (१५ ऑगस्ट)", "देशभक्ती आणि स्वातंत्र्यलढ्याचा गौरव करणारा निबंध", "१० ओळी • मुद्देसूद • भाषण उपयोगी", "🇮🇳"),
    ("mazhe-desh-bharat-marathi-nibandh", "marathi_nibandh", "देशभक्ती", "माझा देश भारत", "विविधतेत एकतेचे सौंदर्य सांगणारा सुंदर मराठी निबंध", "१० ओळी • मुद्देसूद • सर्व वर्गांसाठी", "🗺️"),
]


def render_thumb(slug, theme_key, part_label, title, subtitle, chip, emoji):
    out_dir = OUT_BASE / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    out_png = out_dir / "thumbnail.png"
    if out_png.exists() and out_png.stat().st_size > 15_000:
        return False

    bg, acc, hi, badge_txt, lang, read_cta, is_light = THEMES[theme_key]
    txt_col = "#0f172a" if is_light else "#ffffff"
    sub_col = "#334155" if is_light else "#f1f5f9"
    card_bg = "rgba(255,255,255,0.92)" if is_light else "rgba(255,255,255,0.10)"
    card_bd = "rgba(15,23,42,0.12)" if is_light else "rgba(255,255,255,0.25)"
    part_bg = "rgba(15,23,42,0.08)" if is_light else "rgba(255,255,255,0.14)"
    part_col = "#9a3412" if is_light else hi
    site_bg = "#0f172a" if is_light else "rgba(0,0,0,0.36)"
    site_col = "#ffffff" if is_light else "#fef3c7"
    badge_txt_color = "#ffffff" if is_light or theme_key in ("mulla_nasruddin", "vikram_mr") else "#111827"
    dot_col = "rgba(15,23,42,0.06)" if is_light else "rgba(255,255,255,0.065)"
    title_shadow = "none" if is_light else "0 8px 28px rgba(0,0,0,0.48)"
    sub_shadow = "none" if is_light else "0 3px 12px rgba(0,0,0,0.35)"

    html = f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="UTF-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1280px;height:720px;overflow:hidden;font-family:'Nirmala UI','Segoe UI',sans-serif}}
.wrap{{position:relative;width:1280px;height:720px;background:{bg};color:{txt_col};padding:50px 66px;display:flex;flex-direction:column;justify-content:space-between}}
.orb1{{position:absolute;right:-80px;top:-90px;width:520px;height:520px;border-radius:50%;background:{acc};opacity:0.24;filter:blur(75px)}}
.orb2{{position:absolute;left:280px;bottom:-150px;width:460px;height:460px;border-radius:50%;background:{hi};opacity:0.15;filter:blur(85px)}}
.grid-bg{{position:absolute;inset:0;background-image:radial-gradient({dot_col} 1.5px,transparent 1.5px);background-size:32px 32px}}
.stripe{{position:absolute;left:0;top:0;bottom:0;width:10px;background:{acc}}}
.top{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center}}
.badges{{display:flex;align-items:center;gap:14px}}
.badge{{display:inline-flex;align-items:center;padding:10px 24px;border-radius:999px;background:{acc};color:{badge_txt_color};font-size:22px;font-weight:900;box-shadow:0 8px 22px rgba(0,0,0,0.18)}}
.part{{display:inline-flex;align-items:center;padding:9px 22px;border-radius:999px;background:{part_bg};border:1.5px solid {card_bd};color:{part_col};font-size:22px;font-weight:900}}
.site{{padding:9px 22px;border-radius:999px;background:{site_bg};color:{site_col};font-size:19px;font-weight:700;border:1px solid {card_bd}}}
.mid{{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:42px}}
.copy{{max-width:790px}}
h1{{font-size:70px;font-weight:900;line-height:1.18;letter-spacing:-1px;margin-bottom:22px;text-shadow:{title_shadow}}}
.sub{{font-size:29px;font-weight:700;color:{sub_col};line-height:1.42;padding-left:20px;border-left:6px solid {acc};text-shadow:{sub_shadow}}}
.art-card{{position:relative;width:288px;height:288px;border-radius:42px;background:{card_bg};border:2px solid {card_bd};display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:132px;box-shadow:0 26px 65px rgba(0,0,0,{'0.10' if is_light else '0.42'});flex-shrink:0}}
.art-tag{{position:absolute;bottom:-16px;padding:6px 18px;border-radius:999px;background:{acc};color:{badge_txt_color};font-size:18px;font-weight:900;box-shadow:0 6px 16px rgba(0,0,0,0.28)}}
.bot{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center}}
.chip{{padding:10px 24px;border-radius:14px;background:{card_bg};border:1.5px solid {card_bd};font-size:21px;font-weight:800;color:{txt_col}}}
.read{{font-size:22px;font-weight:900;color:{acc if is_light else hi}}}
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
    cmd = [
        EDGE, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--window-size=1280,720", "--hide-scrollbars",
        f"--user-data-dir={Path.home() / 'AppData/Local/Temp/edge_kk_thumbs'}",
        f"--screenshot={out_png}",
        TMP_HTML.resolve().as_uri(),
    ]
    import time
    for attempt in range(1, 4):
        try:
            subprocess.run(cmd, timeout=45, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as exc:
            if out_png.exists() and out_png.stat().st_size > 15_000:
                return True
            if attempt == 3:
                raise
            time.sleep(attempt)
    return False


if __name__ == "__main__":
    print(f"TOTAL_SPECS: {len(SPECS)}")
    done = 0
    for i, spec in enumerate(SPECS, 1):
        created = render_thumb(*spec)
        if created:
            done += 1
        if i % 15 == 0 or i == len(SPECS):
            print(f"PROGRESS {i}/{len(SPECS)} (rendered={done})", flush=True)
    TMP_HTML.unlink(missing_ok=True)
    print("ALL_108_THUMBS_DONE", flush=True)
