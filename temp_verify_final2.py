import re

p = r"C:\projetos\apreseta-o-operacional\Setor Operacional - Treinamento - 2026-12-02\index.html"
src = open(p, encoding="utf-8", newline="").read()

print("LEN:", len(src))
print("has doctype:", src.lstrip()[:15])
print("has <html:", "<html" in src)
print("has <head:", "<head>" in src or "<head>" in src)
print("has <body:", "<body" in src)
print("has </head>:", "</head>" in src)
print("has <main:", "<main" in src, "| has </main>:", "</main>" in src)
print("has <article id=\"webslides\">:", '<article id="webslides">' in src)
print("has </article>:", "</article>" in src)
print("has </body>:", "</body>" in src, "| has </html>:", "</html>" in src)
print("has <title>:", "<title>" in src)
print("has <div class=\"deck-header\":", '<div class="deck-header"' in src)
print("has <div class=\"deck-footer\":", '<div class="deck-footer"' in src)
print("has <div class=\"deck-index\":", '<div class="deck-index"' in src)
print("has <div class=\"deck-progress\":", '<div class="deck-progress"' in src)
print("has sprite:", '<svg class="svg-sprite"' in src)
print("has deck.css:", 'assets/css/deck.css' in src)
print("has deck.js:", 'assets/js/deck.js' in src)

m = re.search(r'id="deck-total">(\d+)<', src)
print("deck-total:", m.group(1) if m else "NAO")
m = re.search(r'id="deck-current">(\d+)<', src)
print("deck-current:", m.group(1) if m else "NAO")

print("TITLE:", re.search(r"<title>(.*?)</title>", src).group(1))

# sections dentro do article
a = src.index('<article id="webslides">')
e = src.rindex('</article>')
inner = src[a:e]
print("sections no article: abri", inner.count("<section"), "fechadas", inner.count("</section>"))
print("article open count:", src.count("<article"), "close:", src.count("</article>"))

# slides
print("\nSLIDES:")
for m in re.finditer(r"SLIDE \d+[^\n]*", src):
    print("  ", m.group(0).strip())
print("\nDATA-TITLES:")
for m in re.finditer(r'<section[^>]*data-title="([^"]*)"[^>]*data-section="([^"]*)"', src):
    print("  data-title=%s | data-section=%s" % (m.group(1), m.group(2)))

print("\nMODULE-CARDS:")
for m in re.finditer(r'<div class="module-cards[^"]*">', src):
    print("  ", m.group(0))
print("module-cards--3:", src.count("module-cards--3"), "| module-cards--2:", src.count("module-cards--2"))

print("\nCONTAINS check:")
for t in ["Considerações finais", "Encerramento", "Sumário", "Calendário", "Pilar", "Módulo 2 · Diretrizes e Dúvidas</h2>", "O que você precisa dominar", "Capa"]:
    print("   %-40s -> %s" % (t[:40], t in src))

print("\nMOJIBA:", "\u00c3" in src)
print("ULTIMOS 200 CARACTERES:", repr(src[-200:]))
print("PRIMEIROS 200 CARACTERES:", repr(src[:200]))
