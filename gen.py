banner(name, 100, title)
    readme += f'<details>\n<summary><b>{title}</b></summary>\n\n<img src="assets/{name}.svg" width="100%">\n\n{body}\n\n</details>\n\n'
readme += f'## 🐍 Täze ýyl ýylany\n\n<img src="https://raw.githubusercontent.com/{U}/{U}/output/snake.svg" width="100%">\n'
save("README.md", readme)

save(".github/workflows/snake.yml", """name: snake
on:
  schedule:
    - cron: "0 */12 * * *"
  workflow_dispatch:
permissions:
  contents: write
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: dist/snake.svg?color_snake=#ffd93d&color_dots=#e8eef5,#9be7a8,#2ecc71,#e74c3c,#a61b29
      - uses: crazy-max/ghaction-github-pages@v4
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
""")
print("Taýýar! 🎄")
