#!/usr/bin/env python3
"""Gera o portal e os roadmaps a partir do conteúdo autoral em JSON."""
import argparse
import hashlib
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'conteudo/disciplinas.json').read_text())
PROFESSORA = DATA['professora']
COURSES = DATA['disciplinas']
MODULES = [m for c in COURSES for m in c['modulos']]
EXERCISES = [e for m in MODULES for e in m['exercicios']]
SITE = 'https://kennedyk1.github.io/ana/'
REPO = 'https://github.com/kennedyk1/ana'
CSS_VERSION = hashlib.sha256((ROOT / 'assets/style.css').read_bytes()).hexdigest()[:12]
H = html.escape


def arrow():
    return '<span aria-hidden="true">↗</span>'


def label(m):
    return 'Preparação' if m['numero'] == 0 else f"Módulo {m['numero']:02d}"


def exercise(e, c, m, base, bank=False):
    paragraphs = ''.join(f'<p>{H(t)}</p>' for t in e['enunciado'])
    steps = ''.join(f'<li>{H(t)}</li>' for t in e['passos'])
    context = f'<a class="exercise-context" href="{base}disciplinas/{c["id"]}/#{m["id"]}">{H(c["titulo"])} · {H(label(m))}</a>' if bank else ''
    search = H(' '.join([c['titulo'], m['titulo'], e['id'], e['titulo'], *e['enunciado']]), quote=True)
    return f'''<article class="exercise-card" id="{e['id']}" data-exercise data-course="{c['id']}" data-module="{m['id']}" data-level="{H(e['nivel'])}" data-search="{search}">
      <div class="exercise-meta"><span class="mono">{e['id'].upper()}</span><span class="badge">{H(e['nivel'])}</span></div>
      {context}<h3>{H(e['titulo'])}</h3><div class="statement">{paragraphs}</div>
      <details class="solution"><summary><span>Ver resolução passo a passo</span><span class="plus" aria-hidden="true">+</span></summary>
        <div class="solution-body"><ol>{steps}</ol><div class="answer"><span class="eyebrow">RESPOSTA FINAL</span><p>{H(e['resposta'])}</p></div></div>
      </details></article>'''


def layout(title, description, body, base='./', active='inicio'):
    links = [('inicio', base, 'Início'), ('disciplinas', base+'#disciplinas', 'Disciplinas'), ('exercicios', base+'exercicios/', 'Exercícios'), ('glossario', base+'glossario/', 'Glossário')]
    nav = ''.join(f'<a href="{url}"'+(' aria-current="page"' if key==active else '')+f'>{text}</a>' for key,url,text in links)
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H(title)} · ANA</title><meta name="description" content="{H(description, quote=True)}"><meta name="theme-color" content="#174c3e"><meta name="color-scheme" content="light">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{base}assets/style.css?v={CSS_VERSION}"><script src="{base}assets/app.js" defer></script></head>
<body><a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header"><div class="header-inner"><a class="brand" href="{base}" aria-label="ANA, início"><span class="brand-symbol" aria-hidden="true">a</span><span>ana<span class="brand-caption">ciências contábeis</span></span></a><nav aria-label="Navegação principal">{nav}</nav><a class="repo-link" href="{REPO}" target="_blank" rel="noopener noreferrer">GitHub {arrow()}</a></div></header>
<main id="conteudo">{body}</main>
<footer class="site-footer"><div class="footer-inner"><div><a class="footer-brand" href="{base}">ana<span class="footer-dot">.</span></a><p>Aprenda os fundamentos. Pratique com clareza.</p></div><div class="footer-links"><a href="{base}exercicios/">Exercícios resolvidos</a><a href="{base}glossario/">Glossário e referências</a><a href="{REPO}" target="_blank" rel="noopener noreferrer">Repositório {arrow()}</a></div><p class="footer-note"><strong>Professora {H(PROFESSORA)}</strong><br>Seu progresso fica salvo neste navegador.<br>Conteúdo de estudo · edição 2026</p></div></footer>
<div class="toast" role="status" aria-live="polite"></div></body></html>'''


def home():
    cards = []
    for i,c in enumerate(COURSES,1):
        total = len(c['modulos']); ne = sum(len(m['exercicios']) for m in c['modulos'])
        cards.append(f'''<article class="course-card course-{i}"><div class="card-top"><span class="eyebrow">TRILHA {i:02d}</span><span class="course-icon" aria-hidden="true">{'≡' if i==1 else '↗'}</span></div>
          <h3><a href="./disciplinas/{c['id']}/">{H(c['titulo'])}</a></h3><p>{H(c['descricao'])}</p><div class="course-tags"><span>{total} módulos</span><span>{ne} exercícios</span><span>{'Fundamentos' if i==1 else 'Prática aplicada'}</span></div>
          <div class="course-progress" data-course-progress="{c['id']}" data-modules="{','.join(m['id'] for m in c['modulos'])}"><div class="progress-caption"><span>Seu progresso</span><span data-progress-label>0 de {total} módulos</span></div><progress max="{total}" value="0" aria-label="Progresso em {H(c['titulo'])}"></progress></div><a class="text-link" href="./disciplinas/{c['id']}/">Explorar a trilha <span aria-hidden="true">→</span></a></article>''')
    body = f'''<section class="hero wrap"><div class="hero-copy"><span class="overline"><span class="status-dot"></span> UM CAMINHO PARA APRENDER</span><h1>Contabilidade,<br><em>um passo de<br>cada vez.</em></h1><p>Do primeiro lançamento ao fechamento contábil. Organize seus estudos com roadmaps por disciplina e pratique com resoluções que explicam o raciocínio.</p><p class="teacher-credit">Professora <strong>{H(PROFESSORA)}</strong></p><div class="hero-actions"><a class="button primary" href="#disciplinas">Explorar disciplinas <span aria-hidden="true">→</span></a><a class="button quiet" href="./exercicios/">Ir aos exercícios {arrow()}</a></div></div>
      <div class="hero-visual"><div class="visual-dots" aria-hidden="true"></div><div class="balance-card"><div class="balance-top"><span class="eyebrow">A LÓGICA COMEÇA AQUI</span><span class="small-seal" aria-hidden="true">✓</span></div><p class="balance-title">Tudo se conecta.</p><div class="equation">Ativo <span>=</span> Passivo <span>+</span> PL</div><div class="balance-row"><span><i class="account-dot green"></i>Ativo</span><strong>R$ 70.000</strong></div><div class="balance-bar"><span></span></div><div class="balance-columns"><div><span><i class="account-dot peach"></i>Passivo</span><strong>R$ 40.000</strong></div><div><span><i class="account-dot sage"></i>Patrimônio líquido</span><strong>R$ 30.000</strong></div></div><div class="balance-caption">Cada registro conta uma parte da história.</div></div><a class="floating-note" href="./exercicios/#ic-03-e01"><span class="note-icon" aria-hidden="true">✎</span><span>Entenda na prática<strong>Ver exercício resolvido →</strong></span></a></div></section>
      <div class="stats-strip wrap"><div><strong>{len(COURSES):02d}</strong><span>disciplinas</span></div><div><strong>{len(MODULES)}</strong><span>módulos de estudo</span></div><div><strong>{len(EXERCISES)}</strong><span>exercícios resolvidos</span></div><div><strong>{len(DATA['glossario'])}</strong><span>termos no glossário</span></div></div>
      <section class="section wrap" id="disciplinas"><div class="section-heading"><div><span class="eyebrow">ESCOLHA SEU PONTO DE PARTIDA</span><h2>Duas trilhas. Uma base que cresce.</h2></div><p>Comece pelos conceitos e avance para a aplicação em uma empresa fictícia.</p></div><div class="course-grid">{''.join(cards)}</div></section>
      <section class="study-section"><div class="wrap study-inner"><div><span class="eyebrow">UM RITMO QUE FUNCIONA</span><h2>Entenda.<br>Resolva.<br><em>Confira.</em></h2><p>O aprendizado acontece quando você consegue explicar como chegou à resposta.</p></div><ol class="study-steps"><li><span>01</span><div><h3>Saiba o que vai aprender</h3><p>Cada módulo apresenta objetivos, conceitos e um critério para conferir seu avanço.</p></div></li><li><span>02</span><div><h3>Faça sua própria tentativa</h3><p>Leia as premissas, organize os dados e resolva antes de abrir o comentário.</p></div></li><li><span>03</span><div><h3>Compare o raciocínio</h3><p>Abra a resolução, confira cada etapa e marque o módulo quando estiver seguro.</p></div></li></ol></div></section>
      <section class="section wrap"><div class="section-heading"><div><span class="eyebrow">UM PRIMEIRO EXERCÍCIO</span><h2>Comece pela equação patrimonial.</h2></div><a class="text-link" href="./exercicios/">Ver todos os exercícios <span aria-hidden="true">→</span></a></div>{exercise(COURSES[0]['modulos'][2]['exercicios'][0],COURSES[0],COURSES[0]['modulos'][2],'./')}</section>'''
    return layout('Contabilidade, um passo de cada vez',DATA['descricao'],body)


def course_page(c):
    base = '../../'; ids = ','.join(m['id'] for m in c['modulos']); total = len(c['modulos'])
    outline=[]; panels=[]; previous_part=None
    for m in c['modulos']:
        if m['parte'] != previous_part:
            outline.append(f'<li class="outline-part">{H(m["parte"])}</li>'); previous_part=m['parte']
        outline.append(f'<li><a href="#{m["id"]}"><span class="outline-number">{m["numero"]:02d}</span>{H(m["titulo"])}</a></li>')
        goals=''.join(f'<li>{H(g)}</li>' for g in m['objetivos'])
        lessons=''.join(f'<div class="lesson"><h3>{H(l["titulo"])}</h3><p>{H(l["texto"])}</p></div>' for l in m['licoes'])
        exercises=''.join(exercise(e,c,m,base) for e in m['exercicios'])
        panels.append(f'''<section class="module-panel" id="{m['id']}" data-module-panel="{m['id']}"><div class="module-top"><div class="module-number">{m['numero']:02d}</div><div><span class="eyebrow">{H(m['parte'])}</span><h2>{H(m['titulo'])}</h2></div></div><p class="module-intro">{H(m['resumo'])}</p>
          <div class="objectives"><h3>O que você vai aprender</h3><ul>{goals}</ul></div><div class="lesson-grid">{lessons}</div><div class="checkpoint"><span aria-hidden="true">◎</span><div><strong>Antes de avançar</strong><p>{H(m['criterio'])}</p></div></div>
          <div class="module-exercises-heading"><h3>Exercícios com resolução</h3><span>{len(m['exercicios'])} questões autorais</span></div>{exercises}
          <div class="module-completion"><label><input type="checkbox" data-complete="{m['id']}"><span>Concluí este módulo</span></label><span>Marque depois de estudar e praticar.</span></div></section>''')
    ne=sum(len(m['exercicios']) for m in c['modulos'])
    body=f'''<section class="page-hero wrap"><a class="breadcrumb" href="{base}#disciplinas">← Todas as disciplinas</a><span class="overline">ROADMAP DE ESTUDO · {c['sigla']}</span><h1>{H(c['titulo'])}</h1><p class="page-lead">{H(c['subtitulo'])}</p><div class="page-tags"><span>{total} módulos</span><span>{ne} exercícios resolvidos</span><span>Estudo no seu ritmo</span></div><div class="course-brief"><div><strong>Antes de começar</strong><p>{H(c['requisito'])}</p></div><div><strong>Ao concluir a trilha</strong><p>{H(c['resultado'])}</p></div></div></section>
      <div class="wrap roadmap-layout"><aside class="roadmap-sidebar"><div class="sidebar-inner"><span class="eyebrow">NESTA TRILHA</span><nav aria-label="Módulos de {H(c['titulo'])}"><ol class="module-outline">{''.join(outline)}</ol></nav><div class="sidebar-progress" data-course-progress="{c['id']}" data-modules="{ids}"><div class="progress-caption"><span>Seu progresso</span><span data-progress-label>0 de {total}</span></div><progress max="{total}" value="0" aria-label="Módulos concluídos"></progress></div></div></aside><div class="modules"><div class="study-note">Cada exercício é independente. Os valores e percentuais apresentados definem as hipóteses de cada enunciado. Arredonde aos centavos ao final, salvo indicação específica.</div>{''.join(panels)}<div class="trail-end"><span class="eyebrow">CONTINUE PRATICANDO</span><h2>Uma boa base se constrói com prática.</h2><p>Revise os pontos que exigiram mais atenção e resolva novamente sem consultar o comentário.</p><a class="button primary" href="{base}exercicios/?disciplina={c['id']}">Exercícios desta disciplina →</a></div></div></div>'''
    return layout(c['titulo'],c['descricao'],body,base,'disciplinas')


def exercise_bank():
    base='../'; options=''.join(f'<option value="{c["id"]}">{H(c["titulo"])}</option>' for c in COURSES)
    module_options=''.join(f'<option value="{m["id"]}" data-course="{c["id"]}">{c["sigla"]} · {H(label(m))} — {H(m["titulo"])}</option>' for c in COURSES for m in c['modulos'])
    cards=''.join(exercise(e,c,m,base,True) for c in COURSES for m in c['modulos'] for e in m['exercicios'])
    body=f'''<section class="page-hero bank-hero wrap"><span class="overline">PRÁTICA COMENTADA</span><h1>Exercícios que<br><em>explicam o caminho.</em></h1><p class="page-lead">42 questões autorais para transformar conceitos em raciocínio contábil. Faça sua tentativa e abra a resolução quando quiser conferir.</p></section>
      <section class="wrap bank-section" aria-label="Banco de exercícios"><div class="filter-panel" data-exercise-filters><div class="search-field"><label for="busca">Buscar por assunto ou código</label><div class="search-input"><span aria-hidden="true">⌕</span><input id="busca" type="search" placeholder="Ex.: estoques, folha, IC-03…" autocomplete="off"></div></div><div class="filter-grid"><div><label for="disciplina">Disciplina</label><select id="disciplina"><option value="">Todas as disciplinas</option>{options}</select></div><div><label for="modulo">Módulo</label><select id="modulo"><option value="">Todos os módulos</option>{module_options}</select></div><div><label for="nivel">Tipo de questão</label><select id="nivel"><option value="">Todos os tipos</option><option>Fundamentos</option><option>Aplicação</option><option>Integração</option></select></div></div><div class="filter-bottom"><span id="resultados" role="status" aria-live="polite">42 exercícios encontrados</span><button class="text-button" type="button" id="limpar-filtros">Limpar filtros</button></div></div><p class="bank-note">Cada questão é independente. As bases e taxas dos casos tributários e trabalhistas são premissas didáticas do enunciado.</p><div class="exercise-grid" id="lista-exercicios">{cards}</div><div class="empty-state" id="sem-resultados" hidden><span aria-hidden="true">⌕</span><h2>Nenhum exercício por aqui.</h2><p>Tente outro assunto ou limpe os filtros para ver todas as questões.</p></div></section>'''
    return layout('Exercícios com resolução', '42 exercícios autorais de contabilidade com enunciado, resolução passo a passo e resposta final.',body,base,'exercicios')


def glossary():
    terms=''.join(f'<div class="glossary-card" data-glossary-item data-search="{H(g["termo"]+" "+g["definicao"],quote=True)}"><dt>{H(g["termo"])}</dt><dd>{H(g["definicao"])}</dd></div>' for g in sorted(DATA['glossario'],key=lambda x:x['termo']))
    refs=''.join(f'<li><a href="{H(r["url"],quote=True)}" target="_blank" rel="noopener noreferrer">{H(r["titulo"])} {arrow()}</a></li>' for r in DATA['referencias'])
    body=f'''<section class="page-hero wrap"><span class="overline">CONSULTA RÁPIDA</span><h1>Uma linguagem<br><em>que faz sentido.</em></h1><p class="page-lead">26 termos para acompanhar os estudos e retomar os conceitos quando precisar.</p></section><section class="wrap glossary-section"><div class="glossary-search"><label for="busca-glossario">Buscar um termo ou conceito</label><input id="busca-glossario" type="search" placeholder="Ex.: ativo, competência, rateio…"><p id="glossario-status" class="muted" role="status" aria-live="polite">26 termos encontrados</p></div><dl class="glossary-grid">{terms}</dl><p id="glossario-vazio" class="empty-state" hidden>Nenhum termo encontrado. Tente uma busca diferente.</p><div class="references" id="referencias"><span class="eyebrow">PARA APROFUNDAR</span><h2>Referências e critérios de estudo</h2><p>Os textos são sínteses didáticas e os exercícios foram elaborados para este portal. Consulte os documentos oficiais para aprofundar os critérios contábeis e observe a versão aplicável ao período estudado.</p><ul>{refs}</ul><p>Nos problemas simplificados, utilize as bases, taxas, prazos e demais hipóteses expressas no enunciado. A resolução explica o cálculo dentro dessas condições.</p></div></section>'''
    return layout('Glossário contábil','Conceitos contábeis para consulta rápida e referências para aprofundar o estudo.',body,'../','glossario')


def markdown(c):
    out=[f'# {c["titulo"]}', '', c['subtitulo'], '', f'Professora: **{PROFESSORA}**.', '', f'[Estudar no site]({SITE}disciplinas/{c["id"]}/) · [Banco de exercícios]({SITE}exercicios/?disciplina={c["id"]})', '', '## Antes de começar', '', c['requisito'], '', '## Ao concluir', '', c['resultado'], '', '## Roadmap', '', '| Módulo | Parte | Conteúdo |', '| --- | --- | --- |']
    for m in c['modulos']: out.append(f'| {label(m)} | {m["parte"]} | [{m["titulo"]}](#{m["id"]}) |')
    out += ['', 'Cada exercício é independente. Bases, taxas e prazos são hipóteses explícitas de cada problema.', '']
    for m in c['modulos']:
        out += [f'<a id="{m["id"]}"></a>', '', f'## {label(m)} — {m["titulo"]}', '', m['resumo'], '', '### O que aprender', '']
        out += [f'- {g}' for g in m['objetivos']]
        for l in m['licoes']: out += ['', f'### {l["titulo"]}', '', l['texto']]
        out += ['', '**Antes de avançar:** '+m['criterio'], '', '### Exercícios com resolução', '']
        for e in m['exercicios']:
            out += [f'#### {e["id"].upper()} — {e["titulo"]}', '', f'Tipo: {e["nivel"]}.', '', *e['enunciado'], '', '<details>', '<summary>Ver resolução passo a passo</summary>', '']
            out += [f'{i}. {s}' for i,s in enumerate(e['passos'],1)]
            out += ['', '**Resposta final:** '+e['resposta'], '', '</details>', '']
    return '\n'.join(out).rstrip()+'\n'


def readme():
    out=['# ANA · Ciências Contábeis', '', 'Roadmaps por disciplina e exercícios autorais com resolução passo a passo.', '', f'Professora: **{PROFESSORA}**.', '', f'**[Abrir o portal]({SITE})** · [Exercícios resolvidos]('+SITE+'exercicios/) · [Glossário]('+SITE+'glossario/)', '', '## Conteúdo', '', '| Disciplina | Módulos | Exercícios | Roadmap |', '| --- | ---: | ---: | --- |']
    for c in COURSES:
        out.append(f'| {c["titulo"]} | {len(c["modulos"])} | {sum(len(m["exercicios"]) for m in c["modulos"])} | [Abrir](disciplinas/{c["id"]}/README.md) |')
    out += ['', 'O portal reúne 21 módulos, 42 exercícios e 26 termos de consulta. Práticas Profissionais tem um módulo preparatório e onze etapas. A sequência é uma proposta de estudo; não representa a matriz completa de uma graduação.', '', '## Como estudar', '', '1. Leia os objetivos e conceitos do módulo.', '2. Resolva as questões antes de abrir a resolução.', '3. Compare as etapas e confira a resposta final.', '4. Marque o módulo como concluído quando conseguir explicar o raciocínio.', '', 'O progresso é salvo apenas no navegador utilizado. Não há cadastro, envio de respostas ou armazenamento de notas. As questões são independentes; cada enunciado declara seus dados e hipóteses.', '', '## Roadmaps', '']
    for c in COURSES:
        out += [f'### {c["titulo"]}', '', '| Módulo | Parte | Objetivo |', '| --- | --- | --- |']
        for m in c['modulos']: out.append(f'| {label(m)} — {m["titulo"]} | {m["parte"]} | {m["resumo"]} |')
        out += ['']
    out += ['## Conteúdo publicado', '', 'Somente textos, roadmaps e exercícios elaborados para o projeto. Não são publicados documentos originais do acervo, nomes de alunos, dados de alunos, notas, chamadas ou entregas de atividades.', '', '## Editar e publicar', '', 'A fonte do conteúdo é [conteudo/disciplinas.json](conteudo/disciplinas.json). As páginas e os roadmaps em Markdown são gerados da mesma base.', '', 'Requer Python 3.11 ou superior, sem pacotes adicionais:', '', '```bash', 'python scripts/gerar_site.py', 'python scripts/verificar.py', 'python -m http.server 8000', '```', '', 'Abra `http://localhost:8000`. Após editar o conteúdo, execute novamente o gerador e inclua as páginas atualizadas no commit. O workflow também gera e verifica o portal antes da publicação no GitHub Pages.', '', 'O artefato do site inclui somente as páginas HTML geradas e os arquivos CSS, JavaScript e SVG de `assets/`.', '', '## Critérios dos exercícios', '', 'Valores, taxas e prazos dos exercícios são premissas didáticas. Os casos de folha e tributos fornecem modelos simplificados para praticar a apuração. Cada resolução deve ser interpretada dentro dessas premissas.', '', '## Referências', '']
    out += [f'- [{r["titulo"]}]({r["url"]})' for r in DATA['referencias']]
    out += ['', '## Próximas melhorias possíveis', '', '- Adicionar questões de revisão e novos casos integrados.', '- Ampliar as explicações com razonetes e tabelas de lançamentos.', '- Criar um simulador de lançamentos com conferência de débitos e créditos.', '- Acrescentar um modo de impressão organizado por módulo.', '']
    return '\n'.join(out)


def build(dest):
    pages={'index.html':home(), 'exercicios/index.html':exercise_bank(), 'glossario/index.html':glossary()}
    pages.update({f'disciplinas/{c["id"]}/index.html':course_page(c) for c in COURSES})
    for relative,text in pages.items():
        p=dest/relative; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(text)
    (dest/'.nojekyll').write_text('')
    if dest != ROOT:
        (dest/'assets').mkdir(parents=True,exist_ok=True)
        for name in ('style.css','app.js','favicon.svg'):
            shutil.copyfile(ROOT/'assets'/name,dest/'assets'/name)
    else:
        (ROOT/'README.md').write_text(readme())
        for c in COURSES:
            (ROOT/'disciplinas'/c['id']/'README.md').write_text(markdown(c))
    print(f'Geradas {len(pages)} páginas; {len(MODULES)} módulos; {len(EXERCISES)} exercícios.')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest',type=Path,default=ROOT)
    args=parser.parse_args()
    build(args.dest.resolve())
