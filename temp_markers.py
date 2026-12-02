import re

p = r"C:\projetos\apreseta-o-operacional\Setor Operacional - Treinamento - 2026-12-02\index.html"
src = open(p, encoding="utf-8", newline="").read()

print("LEN:", len(src))
print("idx '<main':", src.find("<main"))
print("idx '<article id=\"webslides\">' (primeira):", src.find('<article id="webslides">'))
print("idx '<article id=\"webslides\">' (ultima):", src.rfind('<article id="webslides">'))
print("idx '    </article>':", src.find("    </article>"))
print("idx '</article>':", src.find("</article>"))
print("idx '<body':", src.find("<body"))
print("idx '</main>':", src.find("</main>"))
print("idx '<section':", src.find("<section"))
print("idx '</section>':", src.find("</section>"))

# imprime trechos ao redor de cada ocorrencia de article
for m in re.finditer(r"<article[^>]*>", src):
    print("ARTICLE MATCH:", m.group(0), "@", m.start())
for m in re.finditer(r"</article>", src):
    print("CLOSE ARTICLE @", m.start())

for m in re.finditer(r"<main[^>]*>", src):
    print("MAIN OPEN @", m.start(), m.group(0))
for m in re.finditer(r"</main>", src):
    print("MAIN CLOSE @", m.start())

for m in re.finditer(r"<section\b[^>]*>", src):
    print("SECTION OPEN @", m.start(), m.group(0)[:90])
for m in re.finditer(r"</section>", src):
    print("SECTION CLOSE @", m.start())
