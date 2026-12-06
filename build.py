#!/usr/bin/env python3
"""Build the portfolio: content/*.md -> work/<slug>/index.html, plus project cards in index.html.

Each content file starts with YAML front matter:
  title, slug, cls (class number), kind (Assignment|Homework), skill, tools (list),
  brief (one-sentence summary of the brief, in my own words), made (what I made)
Run: python3 build.py
"""
import html, pathlib, re, subprocess, yaml

ROOT = pathlib.Path(__file__).parent
CONTENT = ROOT / "content"
WORK = ROOT / "work"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | Zihad Chowdhury, VA Portfolio</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://portfolio.zihadchowdhury.com/work/{slug}/">
  <link rel="icon" type="image/png" href="../../assets/images/favicon-192.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@500;600&display=swap">
  <link rel="stylesheet" href="../../assets/css/tokens.css">
  <link rel="stylesheet" href="../../assets/css/styles.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="https://zihadchowdhury.com/" aria-label="Zihad Chowdhury, main site">
        <img src="../../assets/images/logo-96.png" alt="" width="40" height="40">
        <span>Zihad Chowdhury</span>
      </a>
      <nav class="site-nav" aria-label="Main">
        <a class="nav-link" href="../../">← All work</a>
        <a class="btn btn-primary btn-sm" href="https://calendly.com/zihadchowdhury/discovery-call" target="_blank" rel="noopener">Book a free call</a>
      </nav>
    </div>
  </header>
"""

FOOT = """
  <section class="contact" aria-labelledby="contact-title">
    <div class="container contact-inner">
      <div>
        <h2 id="contact-title">Want this kind of work done for you?</h2>
        <p>Tell me what’s on your plate. The first call is free and there’s no obligation.</p>
      </div>
      <div class="contact-actions">
        <a class="btn btn-light" href="https://calendly.com/zihadchowdhury/discovery-call" target="_blank" rel="noopener">Book a free 20-min call</a>
        <p class="contact-alt">Or email <a class="contact-link" href="mailto:hello@zihadchowdhury.com">hello@zihadchowdhury.com</a></p>
      </div>
    </div>
  </section>
  <footer class="site-footer">
    <div class="container footer-inner">
      <p>© 2026 Zihad Chowdhury · Virtual Assistant · <a href="https://zihadchowdhury.com/">zihadchowdhury.com</a></p>
      <ul class="social">
        <li><a href="mailto:hello@zihadchowdhury.com">Email</a></li>
        <li><a href="https://www.linkedin.com/in/zihad-chowdhury/" target="_blank" rel="noopener">LinkedIn</a></li>
      </ul>
    </div>
  </footer>
</body>
</html>
"""

e = lambda s: html.escape(str(s), quote=True)


def load(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta = yaml.safe_load(m.group(1))
    meta["body"] = m.group(2)
    return meta


def md_to_html(md):
    return subprocess.run(["pandoc", "-f", "gfm+attributes", "-t", "html5"], input=md,
                          capture_output=True, text=True, check=True).stdout


def meta_line(p):
    return f'Class {p["cls"]} · {e(p["kind"])} · Course project, Adil Digital Academy'


def page(p):
    tools = ", ".join(p["tools"])
    return HEAD.format(title=e(p["title"]), desc=e(p["brief"]), slug=p["slug"]) + f"""
  <main id="main">
    <section class="hero hero-work">
      <div class="container">
        <p class="project-meta"><span class="tag">{e(p["skill"])}</span> {meta_line(p)}</p>
        <h1 class="h1-work">{e(p["title"])}</h1>
        <dl class="work-summary">
          <div><dt>Brief</dt><dd>{e(p["brief"])}</dd></div>
          <div><dt>What I made</dt><dd>{e(p["made"])}</dd></div>
          <div><dt>Tools</dt><dd>{e(tools)}</dd></div>
        </dl>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <article class="prose">
{md_to_html(p["body"])}
        </article>
      </div>
    </section>
  </main>
""" + FOOT


def card(p):
    return f"""          <article class="card project">
            <p class="project-meta"><span class="tag">{e(p["skill"])}</span> Class {p["cls"]} · {e(p["kind"])}</p>
            <h3>{e(p["title"])}</h3>
            <dl>
              <div><dt>Brief</dt><dd>{e(p["brief"])}</dd></div>
              <div><dt>What I made</dt><dd>{e(p["made"])}</dd></div>
              <div><dt>Tools</dt><dd>{e(", ".join(p["tools"]))}</dd></div>
            </dl>
            <a class="text-link" href="work/{p["slug"]}/">View the work →</a>
          </article>"""


def main():
    items = [load(f) for f in sorted(CONTENT.glob("*.md"))]
    items.sort(key=lambda p: (p["cls"], 0 if p["kind"] == "Assignment" else 1))
    for p in items:
        out = WORK / p["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(p), encoding="utf-8")
    index = ROOT / "index.html"
    src = index.read_text(encoding="utf-8")
    cards = "\n".join(card(p) for p in items)
    src = re.sub(r"(<!-- cards:start -->).*?(<!-- cards:end -->)",
                 lambda m: m.group(1) + "\n" + cards + "\n          " + m.group(2), src, flags=re.S)
    index.write_text(src, encoding="utf-8")
    print(f"built {len(items)} pages")


if __name__ == "__main__":
    main()
