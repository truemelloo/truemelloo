from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
projects=[
('tux','TUX HERO','Jogo musical web com cinco pistas, modo local de dois jogadores e efeitos sonoros próprios.','Web rhythm game with five lanes, local two-player mode and original audio effects.','Three.js · JavaScript · Web Audio','https://github.com/truemelloo/TUX-HERO','https://tux-hero.vercel.app/','Reconhecimento no Workshop ADS + IBM Bob 2026: melhores efeitos sonoros ou trilha sonora.','Recognition at Workshop ADS + IBM Bob 2026: Best sound effects or soundtrack.','tux-award.jpg','Arte comemorativa do prêmio','Award celebration artwork'),
('tarot','Tarot Atlas','Plataforma de estudos de tarot com biblioteca de 78 cartas, visualização 3D e mascote Rossi.','Tarot study platform with a 78-card library, 3D viewer and Rossi mascot.','UI/UX · Web · 3D',None,None,'Em desenvolvimento: biblioteca educativa, métodos de tiragem e aprofundamento do conteúdo das cartas.','In development: educational library, spread methods and richer card content.',None,None,None),
('picolovers','Picolovers','Marca fictícia de sorvetes: logotipo, mascote, identidade visual, catálogo e montador interativo.','Fictional ice cream brand: logo, mascot, visual identity, catalog and interactive builder.','React · Vite · Branding','https://github.com/truemelloo/Picolovers','https://picolovers.vercel.app/','Projeto autoral de branding e desenvolvimento web.','Original branding and web development project.','picolovers-brand.jpg','Estudo de identidade visual da marca','Brand identity study'),
('ponto','Ponto Gamer','Catálogo virtual gamer criado no curso técnico de Desenvolvimento de Sistemas.','Gaming catalog created during my Systems Development technical program.','HTML · CSS',None,'https://ponto-gamer.vercel.app/','Projeto acadêmico com páginas de produtos e formulário.','Academic project with product pages and a form.',None,None,None)]
techs=[('html','HTML5'),('css','CSS3'),('js','JavaScript'),('react','React'),('vite','Vite'),('three','Three.js'),('python','Python'),('java','Java'),('sql','MySQL'),('git','Git'),('github','GitHub'),('vscode','VS Code'),('figma','Figma'),('photoshop','Photoshop'),('illustrator','Illustrator'),('codex','Codex'),('chatgpt','ChatGPT')]
def build(en,static):
 lang='en' if en else 'pt'; sfx='-static' if static else ''; ext='png' if static else 'gif'
 def tr(pt,eng):return eng if en else pt
 def nav(key,href,label,w=137):return f'<a href="{href}"><img src="assets/nav/{key}.svg" width="{w}" alt="{label}" /></a>'
 def readme(language,st):return 'README'+('.en' if language else '')+('.static' if st else '')+'.md'
 out=[]
 def add(s=''):out.append(s)
 def sep():add('\n---\n')
 add(f'<p align="center"><picture><source media="(max-width: 600px)" srcset="assets/hero-{lang}-mobile{sfx}.{ext}" /><img src="assets/hero-{lang}{sfx}.{ext}" width="100%" alt="{tr("Mello Dev — desenvolvedor criativo e design visual, com referência à minha tatuagem de mariposa e samambaia.","Mello Dev — creative development and visual design, with my moth and fern tattoo reference.")}" /></picture></p>')
 add('<p align="center"><a href="'+readme(False,static)+'">Português</a> · <a href="'+readme(True,static)+'">English</a> · <a href="'+readme(en,not static)+'">'+tr('Com animações' if static else 'Sem animações','Motion on' if static else 'Reduce motion')+'</a></p>')
 add('# '+tr('Oi, eu sou Mello!','Hi, I’m Mello!'))
 add(tr('**Design visual · Desenvolvimento web criativo · Arte digital**','**Visual design · Creative web development · Digital art**'))
 add(tr('Estudo Desenvolvimento de Sistemas e Artes Visuais. Gosto de combinar arte, código e movimento para criar experiências digitais que tenham personalidade.','I study Systems Development and Visual Arts. I love combining art, code and motion to create digital experiences with personality.'))
 # nav anchors based on plain markdown headings
 ns=[('about','sobre-mim','about-me','Sobre mim','About me'),('projects','projetos-em-destaque','featured-projects','Projetos','Projects'),('toolkit','tecnologias-e-ferramentas','technologies-and-tools','Tecnologias','Technologies'),('journal','minha-jornada','my-journey','Jornada','Journey'),('activity','atividade-no-github','github-activity','Atividade','Activity'),('contact','contato','contact','Contato','Contact')]
 add('<p align="center">'+' · '.join(f'<a href="#{ea if en else pa}">{e if en else p}</a>' for k,pa,ea,p,e in ns)+'</p>')
 sep();add('## '+tr('Sobre mim','About me'))
 add(tr('Sou Mello, de Itapeva (SP), e encontrei na tecnologia um jeito de unir a minha paixão por arte, design e jogos. Desde que comecei a estudar programação, em julho de 2026, venho criando projetos para aprender, experimentar e evoluir.','I’m Mello from Itapeva, Brazil. Technology has become a way to unite my love of art, design and games. Since I started studying programming in July 2026, I’ve been building projects to learn, experiment and grow.'))
 add('\n- '+tr('Técnico em Desenvolvimento de Sistemas — ETEC Dr. Demétrio Azevedo Jr.','Systems Development technical program — ETEC Dr. Demétrio Azevedo Jr.'))
 add('- '+tr('Licenciatura em Artes Visuais — Estácio.','Visual Arts degree — Estácio.'))
 add('- '+tr('Interesses: identidade visual, interfaces interativas, animação, jogos e experiências 3D.','Interests: visual identity, interactive interfaces, animation, games and 3D experiences.'))
 add('- '+tr('Uma referência pessoal: The Last of Us. Uso a mariposa e a samambaia da minha tatuagem como símbolo de crescimento e criatividade.','A personal inspiration: The Last of Us. The moth and fern from my tattoo are a symbol of growth and creativity.'))
 sep();add('## '+tr('Projetos em destaque','Featured projects'))
 for i,(key,name,pt,eng,stack,repo,site,detail_pt,detail_en,media,cap_pt,cap_en) in enumerate(projects):
  if i==4:add('\n## '+tr('Outros projetos','Other projects')+'\n')
  add('\n')
  cover=f'<img src="assets/project/{key}{sfx}.{ext}" width="100%" alt="{name}" />'
  add(f'<a href="{site or repo}">{cover}</a>' if site or repo else cover)
  add('\n'+tr(pt,eng)+'\n')
  add('<sub>'+stack+'</sub>\n')
  links=[]
  if repo:links.append(f'[{tr("Repositório","Repository")}]({repo})')
  if site:links.append(f'[{tr("Acessar projeto","Visit project")}]({site})')
  if links:add(' · '.join(links)+'\n')
  add(f'<details>\n<summary>{tr("Detalhes do projeto","Project details")}</summary>\n\n{tr(detail_pt,detail_en)}\n')
  if media:add(f'<p align="center"><img src="assets/media/{media}" width="65%" alt="{tr(cap_pt,cap_en)}" /><br><sub>{tr(cap_pt,cap_en)}</sub></p>\n')
  add('</details>\n')
 sep();add('## '+tr('Tecnologias e ferramentas','Technologies and tools'))
 groups=[
  (tr('Desenvolvimento web','Web development'), [('html5','HTML5'),('css3','CSS3'),('javascript','JavaScript'),('react','React'),('vitejs','Vite')], 'Three.js'),
  (tr('Programação e dados','Programming and data'), [('python','Python'),('java','Java')], 'MySQL'),
  (tr('Versionamento e IDE','Version control and IDE'), [('git','Git'),('github','GitHub'),('vscode','VS Code')], ''),
  (tr('IA e design','AI and design'), [('openai','ChatGPT'),('codex','Codex')], 'Figma · Photoshop · Illustrator')]
 for title,items,extra in groups:
  add('**'+title+'**\n')
  add('<p>'+' &nbsp; '.join(f'<img src="assets/icons/{key}.svg" width="32" height="32" alt="{name}" title="{name}" />' for key,name in items)+'</p>')
  add('<sub>'+' · '.join([name for key,name in items]+([extra] if extra else []))+'</sub>\n')
 add(tr('Uso ferramentas de IA como apoio à prototipação, implementação e revisão. Meu foco é aprender e transformar ideias em projetos funcionais, aprimorando o código e a direção visual com a prática.','I use AI tools to support prototyping, implementation and review. My focus is learning and turning ideas into functional projects, improving both code and visual direction through practice.'))
 sep();add('## '+tr('Minha jornada','My journey'))
 add(tr('- **Julho de 2026** — início dos estudos em programação.\n- **2026** — projetos acadêmicos e experimentos em desenvolvimento web e jogos.\n- **Novembro de 2026** — reconhecimento do TUX HERO no Workshop ADS + IBM Bob, categoria melhores efeitos sonoros ou trilha sonora.\n- **Dezembro de 2026** — expansão do portfólio autoral com Picolovers e Tarot Atlas.','- **July 2026** — started learning programming.\n- **2026** — academic projects and experiments with web development and games.\n- **November 2026** — TUX HERO recognition at Workshop ADS + IBM Bob for best sound effects or soundtrack.\n- **December 2026** — expanded my original portfolio with Picolovers and Tarot Atlas.'))
 add('\n<details>\n<summary>'+tr('O que estou estudando agora','What I’m learning now')+'</summary>\n\n'+tr('- Desenvolvimento web e JavaScript.\n- Banco de dados e lógica de programação.\n- Animações, Three.js e experiência do usuário.','- Web development and JavaScript.\n- Databases and programming logic.\n- Animation, Three.js and user experience.')+'\n\n</details>')
 sep();add('## '+tr('Atividade no GitHub','GitHub activity'))
 add('<p align="center"><a href="https://github.com/truemelloo"><img src="https://ghchart.rshah.org/82975f/truemelloo" width="100%" alt="GitHub contribution calendar" /></a></p>')
 add('<p align="center"><img src="https://github-readme-stats.vercel.app/api/top-langs/?username=truemelloo&amp;layout=compact&amp;bg_color=192219&amp;title_color=d1d7b2&amp;text_color=e5e0cd&amp;border_color=65734d" alt="GitHub repository languages" /></p>')
 add('['+tr('Ver atividade nativa e repositórios','View native activity and repositories')+'](https://github.com/truemelloo)')
 sep();add('## '+tr('Contato','Contact'))
 add('<p align="center"><a href="https://www.linkedin.com/in/ana-clara-de-souza-mello-b1a362291">LinkedIn</a> · <a href="https://www.instagram.com/designmelloo/">Instagram / Design</a> · <a href="https://github.com/truemelloo?tab=repositories">GitHub</a></p>')
 add('<p align="center"><i>'+tr('A criatividade floresce entre as ruínas.','Creativity grows beyond the ruins.')+'</i></p>')
 add('<p align="center"><sub>'+tr('Projeto pessoal não afiliado a The Last of Us. A referência visual da tatuagem foi fornecida por Mello.','Personal, unofficial project not affiliated with The Last of Us. Tattoo visual reference supplied by Mello.')+'</sub></p>')
 return '\n'.join(out)+'\n'
for en in [False,True]:
 for static in [False,True]:
  filename='README'+('.en' if en else '')+('.static' if static else '')+'.md'
  (ROOT/filename).write_text(build(en,static))
