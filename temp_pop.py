p_pop = r"C:\projetos\apreseta-o-operacional\Setor Operacional - POP - Apresentação - 2026-11-09\index.html"
pop = open(p_pop, encoding="utf-8", newline="").read()

i_main = pop.find("<main")
i_art = pop.find('<article id="webslides">')
i_close = pop.find("</article>")
i_mainc = pop.find("</main>")
print("POP LEN:", len(pop))
print("POP idx <main:", i_main, "| <article:", i_art, "| </article>:", i_close, "| </main>:", i_mainc)
print("---- head (ate <main) tail:", repr(pop[max(0,i_main-200):i_main+40]))
print("---- tail (de </main>):", repr(pop[i_mainc:i_mainc+120]))
print("---- title:", pop[pop.find("<title>"):pop.find("</title>")+8])
print("---- article open ctx:", repr(pop[i_art-60:i_art+40]))
print("---- close ctx:", repr(pop[i_close-30:i_close+60]))
print("---- sections count:", pop.count("<section"), pop.count("</section>"))
import re
print("POP slides:", re.findall(r"SLIDE \d+[^<]*", pop)[:30])
