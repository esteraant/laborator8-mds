import json
import os

def build():
    with open("data.json") as f:
        items = json.load(f)
    lines = []
    lines.append("<html><head><title>MDS Lab 8</title></head><body style='font-family:sans-serif; padding:40px;'>")
    lines.append("<h1>Pagina Web Generata Automat in CI/CD</h1>")
    lines.append("<ul>")
    for item in items:
        lines.append(f"  <li style='margin-bottom:10px;'><strong>{item['title']}</strong>: {item['description']}</li>")
    lines.append("</ul>")
    lines.append("</body></html>")
    os.makedirs("site", exist_ok=True)
    with open("site/index.html", "w") as f:
        f.write("\n".join(lines))

if __name__ == "__main__":
    build()
