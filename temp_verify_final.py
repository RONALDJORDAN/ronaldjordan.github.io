import re

p = r"C:\projetos\apreseta-o-operacional\Setor Operacional - Treinamento - 2026-12-02\index.html"
src = open(p, encoding="utf-8", newline="").read()

body = src[src.index('<article id="webslides">'):src.rindex('</article>')]
body = body[body.index('>') + 1:]

print("LEN TOTAL:", len(src))
print("SECTIONS ABRE:", len(re.findall(r"<section\b", src)), "| SECTIONS FECHA:", len(re.findall(r"</section>", src)))
print("ARTICLE abre:", src.count("<article"), "| ARTICLE fecha:", src.count("</article>"))
print("MAIN abre:", src.count("<main"), "| MAIN fecha:", src.count("</main>"))
print("BODY sections (so dentro do article):", body.count("<section"), "|", body.count("</section>"))
print("deck-total:", re.search(r'id="deck-total">(\d+)<', src).group(1))
print("deck-current:", re.search(r'id="deck-current">(\d+)<', src).group(1))
print("TITLE:", re.search(r"<title>(.*?)</title>", src).group(1))
print("H1:", re.search(r"<h1[^>]*>(.*?)</h1>", src, re.S).group(1).strip())
print("H2:", re.search(r"<h2[^>]*>(.*?)</h2>", src, re.S).group(1).strip())

print("\nSLIDES:")
for m in re.finditer(r"SLIDE \d+[^\n]*", src):
    print("  ", m.group(0).strip())

print("\nMODULE-CARDS MODIFIERS:")
for m in re.finditer(r'class="module-cards[^"]*"', src):
    print("   ", m.group(0))
print("module-cards--3 count:", src.count('module-cards--3'))
print("module-cards--2 count:", src.count('module-cards--2'))
print("plain module-cards:", src.count('class="module-cards"'))

print("\nSLIDE TITLES/SECTIONS:")
for m in re.finditer(r'<section[^>]*data-title="([^"]*)"[^>]*data-section="([^"]*)"', src):
    print("  data-title=%s | data-section=%s" % (m.group(1), m.group(2)))

print("\nMOJIBA:", "\u00c3" in src)
print("TEM 'Soluções':", "Soluções" in src)
print("TEM 'Avaliações':", "Avaliações" in src)
print("TEM 'Módulo':", "Módulo" in src)
print("TEM 'Considerações':", "Considerações" in src)
print("TEM 'Encerramento':", "Encerramento" in src)
print("TEM 'Sumário':", "Sumário" in src)
print("TEM 'Calendário':", "Calendário" in src)
print("TEM 'Pilar':", "Pilar" in src)

with open(p, "r", encoding="utf-8", newline="") as f:
    check = f.read()
print("\nBALANCEAMENTO quick check:")
stack = []
ok = True
for tag in ["section", "article", "main", "div", "span", "article"]:
    pass
# simples: contar section/article/main
for t in ["section", "article", "main"]:
    o = len(re.findall(r"<%s[\s>]" % t, check))
    c = len(re.findall(r"</%s>" % t, check))
    print("  <%s> abre=%d fecha=%d" % (t, o, c))
