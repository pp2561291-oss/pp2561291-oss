from pathlib import Path

Path("assets").mkdir(exist_ok=True)

svg = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="220" viewBox="0 0 900 220">
  <rect width="900" height="220" rx="16" fill="#0b1320"/>
  <text x="450" y="100" text-anchor="middle" fill="#ffffff" font-size="40" font-family="Arial, sans-serif">Alparslan Myradow</text>
  <text x="450" y="148" text-anchor="middle" fill="#5dff7a" font-size="20" font-family="Arial, sans-serif">Happy New Year 2027 • Fullstack &amp; React Native</text>
</svg>
"""

readme = """# Alparslan Myradow

<img src="./assets/header.svg" width="100%" alt="2027 Banner" />

<details><summary><strong>About Me</strong></summary><br/>Fullstack & React Native developer from Turkmenistan.</details>
<details><summary><strong>Tech Stack</strong></summary><br/>JavaScript, TypeScript, React, React Native, Supabase, Blender, Three.js.</details>
<details><summary><strong>2027 Goals</strong></summary><br/>Ship more apps, 3D & AI robot experiments, open source.</details>
"""

Path("assets/header.svg").write_text(svg, encoding="utf-8")
Path("README.md").write_text(readme, encoding="utf-8")