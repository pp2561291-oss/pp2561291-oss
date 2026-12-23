import os, random, math

U = "pp2561291-oss"
EMAIL = "pp2561291@gmail.com"
GITHUB_URL = f"https://github.com/{U}"
C = ["#ff4d4d", "#ffd93d", "#4dd4ff", "#5dff7a"]
os.makedirs("assets", exist_ok=True)

LANGS_50 = [
    ("tk", "Türkmençe", "Täze ýylyňyz gutly bolsun!"),
    ("en", "English", "Happy New Year 2027!"),
    ("ru", "Русский", "С Новым 2027 годом!"),
    ("tr", "Türkçe", "Mutlu Yıllar 2027!"),
    ("az", "Azərbaycan", "Yeni iliniz mübarək!"),
    ("uz", "Oʻzbek", "Yangi yilingiz bilan!"),
    ("kk", "Қазақша", "Жаңа жылыңызбен!"),
    ("ky", "Кыргызча", "Жаңы жылыңыз менен!"),
    ("de", "Deutsch", "Frohes neues Jahr 2027!"),
    ("fr", "Français", "Bonne année 2027 !"),
    ("es", "Español", "¡Feliz Año Nuevo 2027!"),
    ("it", "Italiano", "Buon Anno 2027!"),
    ("pt", "Português", "Feliz Ano Novo 2027!"),
    ("nl", "Nederlands", "Gelukkig Nieuwjaar 2027!"),
    ("pl", "Polski", "Szczęśliwego Nowego Roku 2027!"),
    ("uk", "Українська", "З Новим 2027 роком!"),
    ("be", "Беларуская", "З Новым 2027 годам!"),
    ("cs", "Čeština", "Šťastný nový rok 2027!"),
    ("sk", "Slovenčina", "Šťastný nový rok 2027!"),
    ("ro", "Română", "La mulți ani 2027!"),
    ("bg", "Български", "Честита Нова 2027 година!"),
    ("sr", "Српски", "Срећна Нова 2027. година!"),
    ("hr", "Hrvatski", "Sretna Nova 2027.!"),
    ("sl", "Slovenščina", "Srečno novo leto 2027!"),
    ("el", "Ελληνικά", "Καλή Χρονιά 2027!"),
    ("hu", "Magyar", "Boldog új évet 2027!"),
    ("fi", "Suomi", "Hyvää uutta vuotta 2027!"),
    ("sv", "Svenska", "Gott nytt år 2027!"),
    ("no", "Norsk", "Godt nytt år 2027!"),
    ("da", "Dansk", "Godt nytår 2027!"),
    ("is", "Íslenska", "Gleðilegt nýtt ár 2027!"),
    ("et", "Eesti", "Head uut aastat 2027!"),
    ("lv", "Latviešu", "Laimīgu Jauno 2027. gadu!"),
    ("lt", "Lietuvių", "Laimingų 2027-ųjų metų!"),
    ("ga", "Gaeilge", "Athbhliain faoi mhaise 2027!"),
    ("cy", "Cymraeg", "Blwyddyn Newydd Dda 2027!"),
    ("ca", "Català", "Feliç Any Nou 2027!"),
    ("eu", "Euskara", "Urte berri on 2027!"),
    ("gl", "Galego", "Feliz Ano Novo 2027!"),
    ("ar", "العربية", "عام 2027 سعيد!"),
    ("fa", "فارسی", "سال ۲۰۲۷ مبارک!"),
    ("he", "עברית", "שנה טובה 2027!"),
    ("hi", "हिन्दी", "नव वर्ष 2027 की शुभकामनाएं!"),
    ("ur", "اردو", "نیا سال 2027 مبارک ہو!"),
    ("bn", "বাংলা", "শুভ নববর্ষ ২০২৭!"),
    ("ja", "日本語", "あけましておめでとうございます 2027!"),
    ("ko", "한국어", "새해 복 많이 받으세요 2027!"),
    ("zh", "中文", "2027新年快乐！"),
    ("vi", "Tiếng Việt", "Chúc mừng năm mới 2027!"),
    ("th", "ไทย", "สวัสดีปีใหม่ 2027!"),
]

def save(path, text):
    open(path, "w", encoding="utf-8", newline="\n").write(text)

def anim(attr, values, dur, begin=0):
    return f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'

def snow(h):
    s = ""
    for i in range(h // 3):
        x, d = random.randint(5, 845), round(random.uniform(3, 8), 1)
        s += f'<circle cx="{x}" cy="-5" r="2" fill="#fff">{anim("cy", f"-5;{h+5}", d, -round(random.uniform(0, d), 1))}</circle>'
    return s

def lights():
    s = '<path d="M0 8H850" stroke="#2e6b3f" stroke-width="2"/>'
    for i, x in enumerate(range(15, 850, 34)):
        s += f'<circle cx="{x}" cy="14" r="5" fill="{C[i%4]}">{anim("opacity", "1;.2;1", 1.2, round(i%4*.3, 1))}</circle>'
    return s

def firework(x, y, color, delay):
    rays = ""
    for a in range(12):
        dx = round(45 * math.cos(a * math.pi / 6))
        dy = round(45 * math.sin(a * math.pi / 6))
        rays += f'<circle r="3" fill="{color}">{anim("cx", f"0;{dx}", 2, delay)}{anim("cy", f"0;{dy}", 2, delay)}{anim("opacity", "1;0", 2, delay)}</circle>'
    return f'<g transform="translate({x},{y})">{rays}</g>'

def tree(x, y):
    s = f'<g transform="translate({x},{y})"><rect x="-7" y="70" width="14" height="16" fill="#7a4a21"/>'
    s += '<path d="M0 0L28 34H14L36 56H20L44 72H-44L-20 56H-36L-14 34H-28Z" fill="#1f8a46"/>'
    for i, (a, b) in enumerate([(0,22), (-12,44), (14,46), (-24,66), (2,62), (26,66)]):
        s += f'<circle cx="{a}" cy="{b}" r="4" fill="{C[i%4]}">{anim("opacity", "1;.2;1", 1, round(i*.2, 1))}</circle>'
    return s + '<text y="6" text-anchor="middle" font-size="22" fill="#ffd93d">★</text></g>'

def banner(name, h, title, sub=""):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="850" height="{h}" viewBox="0 0 850 {h}"><rect width="850" height="{h}" rx="16" fill="#14102b"/>'
    s += snow(h) + lights()
    font = 'text-anchor="middle" font-family="Segoe UI,sans-serif" font-weight="700"'
    if sub:
        s += firework(190, 80, C[0], 0) + firework(660, 75, C[2], .7) + firework(425, 55, C[3], 1.3)
        s += tree(75, h-100) + tree(775, h-100)
        s += f'<text x="425" y="125" {font} font-size="72" fill="#ffd93d">✨ 2027 ✨{anim("fill", "#ffd93d;#ff4d4d;#4dd4ff;#ffd93d", 4)}</text>'
        s += f'<text x="425" y="175" {font} font-size="32" fill="#fff">{title}</text>'
        s += f'<text x="425" y="210" {font} font-size="17" fill="#7fe3ff">{sub}</text>'
    else:
        s += f'<text x="425" y="65" {font} font-size="28" fill="#fff">{title}{anim("opacity", "1;.6;1", 2)}</text>'
        s += f'<text x="90" y="70" font-size="34">⛄</text><text x="725" y="70" font-size="34">🎁{anim("y", "70;55;70", 1.5)}</text>'
    save(f"assets/{name}.svg", s + "</svg>")

banner("header", 260, "Alparslan Myradow", "Fullstack &amp; React Native Developer · Täze ýylyňyz gutly bolsun!")

sections = [
    ("about", "🎅 Men barada", "- 🎄 **Ady:** Alparslan Myradow\n- ⭐ **Rol:** Fullstack & React Native Developer\n- ❄️ **Ýeri:** Türkmenistan\n- 🔔 **Diller:** Türkmen, Iňlis, Rus, Türk"),
    ("stack", "🎁 Tehnologiýa steki", "![stack](https://skillicons.dev/icons?i=html,css,js,ts,react,tailwind,nodejs,supabase,sqlite,threejs,blender,git,github,vscode&perline=7)"),
    ("projects", "🦌 Görkezilen taslamalar", "- 🚗 Awtoulag satuw programmasy\n- 🧪 Wirtual himiýa laboratoriýasy\n- 🤖 Meniň AI Robom"),
    ("goals", "🎯 2027 maksatlary", "- [ ] Täze mobil programma\n- [ ] Açyk çeşmä goşant\n- [ ] Three.js ösdürmek"),
]

langs_table = "| # | Code | Language | Greeting |\n|---:|:---:|---|---|\n"
for idx, (code, lang, greeting) in enumerate(LANGS_50, 1):
    langs_table += f"| {idx} | `{code}` | {lang} | {greeting} |\n"

readme = (
    '<img src="assets/header.svg" width="100%">\n\n'
    f'<p align="center">\n'
    f'<a href="{GITHUB_URL}"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>\n'
    f'<a href="mailto:{EMAIL}"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>\n'
    f'</p>\n\n'
    '<details open>\n<summary><b>🇹🇲 Türkmençe (Esasy)</b></summary>\n\n'
    '- **Ady:** Alparslan Myradow\n- **Rol:** Fullstack & React Native Developer\n- **Ýeri:** Türkmenistan\n- **Taslamalar:** Awtoulag satuw programmasy, Wirtual himiýa laboratoriýasy, Meniň AI Robom\n\n</details>\n\n'
    '<details>\n<summary><b>🇬🇧 English (Primary)</b></summary>\n\n'
    '- **Name:** Alparslan Myradow\n- **Role:** Fullstack & React Native Developer\n- **Location:** Turkmenistan\n- **Projects:** Car Sales App, Virtual Chemistry Lab, My AI Robot\n\n</details>\n\n'
    '<details>\n<summary><b>🇷🇺 Русский (Основной)</b></summary>\n\n'
    '- **Имя:** Алпарслан Мырадов\n- **Роль:** Fullstack и React Native разработчик\n- **Локация:** Туркменистан\n- **Проекты:** Приложение автопродаж, Виртуальная химическая лаборатория, Мой AI-робот\n\n</details>\n\n'
)

for name, title, body in sections:
    banner(name, 100, title)
    readme += f'<details>\n<summary><b>{title}</b></summary>\n\n<img src="assets/{name}.svg" width="100%">\n\n{body}\n\n</details>\n\n'

readme += (
    '<details>\n<summary><b>🌍 50 Languages Greeting</b></summary>\n\n'
    f'{langs_table}\n</details>\n\n'
    f'## 🐍 Täze ýyl ýylany\n\n'
    f'<img src="https://raw.githubusercontent.com/{U}/{U}/output/snake.svg" width="100%">\n'
)
save("README.md", readme)
