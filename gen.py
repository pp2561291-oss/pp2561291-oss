import os, random, math

U = "pp2561291-oss"
C = ["#ff4d4d", "#ffd93d", "#4dd4ff", "#5dff7a"]
os.makedirs("assets", exist_ok=True)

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
    ("about", "🎅 Men barada", "- 🎄 **Ady:** Alparslan Myradow\n- ⭐ **Rol:** Fullstack & React Native Developer\n- ❄️ **Ýeri:** Türkmenistan\n- 🔔 **Diller:** Türkmen, Iňlis, Türk"),
    ("stack", "🎁 Tehnologiýa steki", "![stack](https://skillicons.dev/icons?i=html,css,js,ts,react,tailwind,nodejs,supabase,sqlite,threejs,blender,git,github,vscode&perline=7)"),
    ("projects", "🦌 Görkezilen taslamalar", "- 🚗 Awtoulag satuw programmasy\n- 🧪 Wirtual himiýa laboratoriýasy\n- 🤖 Meniň AI Robom"),
    ("goals", "🎯 2027 maksatlary", "- [ ] Täze mobil programma\n- [ ] Açyk çeşmä goşant\n- [ ] Three.js ösdürmek"),
]

readme = '<img src="assets/header.svg" width="100%">\n\n📧 pp2561291@gmail.com\n\n'
for name, title, body in sections:
    banner(name, 100, title)
    readme += f'<details>\n<summary><b>{title}</b></summary>\n\n<img src="assets/{name}.svg" width="100%">\n\n{body}\n\n</details>\n\n'
readme += f'## 🐍 Täze ýyl ýylany\n\n<img src="https://raw.githubusercontent.com/{U}/{U}/output/snake.svg" width="100%">\n'
save("README.md", readme)
