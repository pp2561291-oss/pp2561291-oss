from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
README_PATH = BASE_DIR / "README.md"

META = {
    "name": "Alparslan Myradow",
    "handle": "Alpy",
    "username": "pp2561291-oss",
    "email": "pp2561291@gmail.com",
    "location": "Mary, Turkmenistan",
    "portfolio_url": "https://pp2561291-oss.github.io/alpy-portfolio-py/",
    "github_url": "https://github.com/pp2561291-oss",
    # Frilans hasabyň açylanda şu setiri çalyş (meselem: "https://www.upwork.com/freelancers/~...")
    "freelance_url": "",
}

BADGES = [
    ("TypeScript", "3178C6", "typescript", "white"),
    ("JavaScript", "F7DF1E", "javascript", "111827"),
    ("React", "20232A", "react", "61DAFB"),
    ("React Native", "0B132B", "react", "38bdf8"),
    ("Expo", "000020", "expo", "white"),
    ("Python", "3776AB", "python", "white"),
    ("Supabase", "121212", "supabase", "3ECF8E"),
    ("SQLite", "003B57", "sqlite", "white"),
    ("Tailwind CSS", "0F172A", "tailwindcss", "38bdf8"),
    ("Three.js", "000000", "threedotjs", "white"),
    ("Blender", "18181B", "blender", "F5792A"),
    ("Git", "F05032", "git", "white"),
]

PILLARS = [
    ("Fullstack Web Apps", "React, TypeScript, Tailwind CSS, responsive layouts, TK/EN/RU/TR i18n", "Fast, maintainable web products ready for real users"),
    ("Mobile Engineering", "React Native + Expo (Expo Go), booking/commerce flows, clean state", "Consistent mobile UX without duplicating product logic"),
    ("Data & Auth", "Supabase (Postgres, Auth, Realtime), SQLite, structured schemas", "Safe sessions, order/queue tracking, reliable persistence"),
    ("Python Tooling", "Local servers, static site builders (portfolio.py -> index.html), CLI scripts", "Reproducible local builds with clean static output"),
    ("3D & Visual Systems", "Blender modeling, internal-architecture GDDs, Three.js, SVG UI", "Distinctive engineering identity beyond generic templates"),
]

PROJECTS = [
    ("alpy-portfolio-py", "Python · HTML/CSS/JS · i18n", "Local Python builder & HTTP server + static index.html (TK/EN/RU)", f"[Live]({META['portfolio_url']})"),
    ("Sohbet Barbers", "TypeScript · Tailwind", "Service menu, pricing clarity, queue flow, mobile booking UX", f"[GitHub]({META['github_url']})"),
    ("Ejegul Teachers", "React · TypeScript", "Course scheduling and instructor management (Beginner / Elementary)", f"[GitHub]({META['github_url']})"),
    ("Nazar Market", "React · TS · Supabase", "Admin product controls, order tracking, QR entry flow", f"[GitHub]({META['github_url']})"),
    ("Virtual Chemistry Lab", "Web Simulation", "Interactive browser lab for chemical formulas and reactions", f"[GitHub]({META['github_url']})"),
    ("3D Robot Companion", "Blender · Three.js · GDD", "Robot modeling with internal-architecture specs & web scenes", f"[GitHub]({META['github_url']})"),
]

GREETINGS = [
    (1, "en", "English", "Happy New Year 2027!"),
    (2, "tk", "Turkmen", "Täze ýylyňyz gutly bolsun!"),
    (3, "ru", "Russian", "С Новым 2027 годом!"),
    (4, "tr", "Turkish", "Mutlu Yıllar 2027!"),
    (5, "az", "Azerbaijani", "Yeni iliniz mübarək!"),
    (6, "uz", "Uzbek", "Yangi yilingiz bilan!"),
    (7, "kk", "Kazakh", "Жаңа жылыңызбен!"),
    (8, "ky", "Kyrgyz", "Жаңы жылыңыз менен!"),
    (9, "de", "German", "Frohes neues Jahr 2027!"),
    (10, "fr", "French", "Bonne année 2027 !"),
    (11, "es", "Spanish", "¡Feliz Año Nuevo 2027!"),
    (12, "it", "Italian", "Buon Anno 2027!"),
    (13, "pt", "Portuguese", "Feliz Ano Novo 2027!"),
    (14, "nl", "Dutch", "Gelukkig Nieuwjaar 2027!"),
    (15, "pl", "Polish", "Szczęśliwego Nowego Roku 2027!"),
    (16, "uk", "Ukrainian", "З Новим 2027 роком!"),
    (17, "be", "Belarusian", "З Новым 2027 годам!"),
    (18, "cs", "Czech", "Šťastný nový rok 2027!"),
    (19, "sk", "Slovak", "Šťastný nový rok 2027!"),
    (20, "ro", "Romanian", "La mulți ani 2027!"),
]


def render_badges() -> str:
    return "\n".join(
        f'![{label}](https://img.shields.io/badge/{label.replace(" ", "%20")}-{bg}?style=flat-square&logo={logo}&logoColor={fg})'
        for label, bg, logo, fg in BADGES
    )


def render_pillars() -> str:
    rows = "\n".join(
        f"| **{pillar}** | {deliver} | {impact} |"
        for pillar, deliver, impact in PILLARS
    )
    return f"| Pillar | What I Deliver | Client & Team Impact |\n| :--- | :--- | :--- |\n{rows}"


def render_projects() -> str:
    rows = "\n".join(
        f"| **{name}** | `{stack}` | {desc} | {link} |"
        for name, stack, desc, link in PROJECTS
    )
    return f"| Project | Stack | Highlights | Link |\n| :--- | :--- | :--- | :--- |\n{rows}"


def render_greetings() -> str:
    rows = "\n".join(
        f"| {idx} | `{code}` | {lang} | Fullstack & React Native Engineer | {greet} |"
        for idx, code, lang, greet in GREETINGS
    )
    return f"| # | Code | Language | Role | Greeting |\n|---:|:---:|:---|:---|:---|\n{rows}"


def build_readme() -> str:
    m = META
    freelance_line = (
        f"- **Freelance Profile:** [{m['freelance_url']}]({m['freelance_url']})"
        if m["freelance_url"]
        else "- **Freelance Profile:** *Add your verified Upwork / Fiverr / Freelancer URL in `gen.py` once live*"
    )

    return f"""<div align="center">

# {m['name']} (`{m['handle']}`)
### Fullstack & Mobile Engineer · React Native · Python · 3D Web Systems

*Shipping production-minded web apps, cross-platform mobile builds, database workflows, Python tooling, and interactive 3D web.*

<br>

[![Live Portfolio](https://img.shields.io/badge/Live%20Portfolio-GitHub%20Pages-0ea5e9?style=for-the-badge&logo=googlechrome&logoColor=white)]({m['portfolio_url']})
[![GitHub](https://img.shields.io/badge/GitHub-{m['username'].replace('-', '--')}-0f172a?style=for-the-badge&logo=github&logoColor=white)]({m['github_url']})
[![Email](https://img.shields.io/badge/Email-{m['email'].replace('@', '%40')}-1e293b?style=for-the-badge&logo=gmail&logoColor=38bdf8)](mailto:{m['email']})

{render_badges()}

</div>

---

## Engineering Value

{render_pillars()}

---

## Delivery Pipeline

```text
Local Dev (E:\\dev)
 ├── portfolio.py  ──(builds & serves)──▶  index.html (TK / EN / RU)
 ├── Blender / 3D  ──(specs & assets)────▶  Interactive Web & GDD
 └── Git / CLI     ──(push main)────────▶  GitHub Actions / Pages / Vercel / Netlify
