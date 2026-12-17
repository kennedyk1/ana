#!/usr/bin/env python3
"""Confere o catálogo, os cálculos autorais e os links internos do portal."""
import argparse
import ast
import json
import math
import operator
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
OPS = {ast.Add:operator.add, ast.Sub:operator.sub, ast.Mult:operator.mul, ast.Div:operator.truediv, ast.Pow:operator.pow}


def calculate(expression):
    def walk(node):
        if isinstance(node,ast.Constant) and type(node.value) in (int,float):
            return node.value
        if isinstance(node,ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.left),walk(node.right))
        if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):
            return -walk(node.operand)
        raise ValueError(f'Expressão não permitida: {expression}')
    return walk(ast.parse(expression,mode='eval').body)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids=set();self.links=[];self.h1=0;self.duplicates=[];self.exercises=[];self.solutions=0;self.pt=False

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html': self.pt=a.get('lang')=='pt-BR'
        if tag=='h1': self.h1+=1
        if 'id' in a:
            if a['id'] in self.ids:self.duplicates.append(a['id'])
            self.ids.add(a['id'])
        if tag=='article' and 'data-exercise' in a:self.exercises.append(a['id'])
        if tag=='details' and a.get('class')=='solution':self.solutions+=1
        for key in ('href','src'):
            if key in a:self.links.append(a[key])


def verify(dest):
    data=json.loads((ROOT/'conteudo/disciplinas.json').read_text())
    ids=set();count=0;calculations=0
    for c in data['disciplinas']:
        assert c['id'] not in ids, 'Disciplina duplicada'
        ids.add(c['id'])
        for m in c['modulos']:
            assert m['id'] not in ids,'Módulo duplicado'
            ids.add(m['id'])
            assert len(m['objetivos'])>=3 and len(m['licoes'])>=2 and m['criterio']
            assert len(m['exercicios'])>=2,'Módulo sem prática suficiente'
            for e in m['exercicios']:
                assert e['id'] not in ids,'Exercício duplicado'
                ids.add(e['id']);count+=1
                assert e['enunciado'] and len(e['passos'])>=3 and e['resposta'],f'Resolução incompleta: {e["id"]}'
                for expression,expected in e.get('verificacoes',[]):
                    result=calculate(expression)
                    assert math.isclose(result,expected,rel_tol=0,abs_tol=0.005),f'Cálculo: {e["id"]} — {expression}: {result} != {expected}'
                    calculations+=1
    pages={}
    for p in dest.rglob('*.html'):
        if any(part in ('_site','.git') for part in p.relative_to(dest).parts):continue
        page=Page();page.feed(p.read_text());pages[p.resolve()]=page
        assert page.pt and page.h1==1,f'Idioma ou título principal: {p}'
        assert not page.duplicates,f'IDs duplicados: {p} {page.duplicates}'
        assert page.solutions==len(page.exercises),f'Exercício sem resolução: {p}'
    assert len(pages)==5,f'Esperadas 5 páginas, encontradas {len(pages)}'
    internal_links=0
    for p,page in pages.items():
        for link in page.links:
            url=urlsplit(link)
            if url.scheme or url.netloc:continue
            target=(p.parent/unquote(url.path)).resolve() if url.path else p
            if target.is_dir():target=target/'index.html'
            assert target.is_relative_to(dest.resolve()),f'Link fora do site: {link}'
            assert target.is_file(),f'Link inexistente em {p}: {link}'
            if url.fragment:
                assert target in pages and unquote(url.fragment) in pages[target].ids,f'Âncora inexistente: {link} em {p}'
            internal_links+=1
    bank=pages[(dest/'exercicios/index.html').resolve()]
    assert len(bank.exercises)==count,'Banco incompleto'
    for c in data['disciplinas']:
        page=pages[(dest/f'disciplinas/{c["id"]}/index.html').resolve()]
        expected=[e['id'] for m in c['modulos'] for e in m['exercicios']]
        assert page.exercises==expected,f'Exercícios fora de ordem em {c["id"]}'
    forbidden={'.pdf','.docx','.xlsx','.xlsm','.pptx','.zip','.ods','.jpg','.jpeg','.png','.csv'}
    for p in dest.rglob('*'):
        if not p.is_file() or '.git' in p.relative_to(dest).parts:continue
        assert not p.is_symlink(),f'Link simbólico: {p}'
        assert p.suffix.lower() not in forbidden,f'Formato de acervo no projeto: {p}'
        if p.suffix in {'.html','.json','.md','.js','.css'}:
            text=p.read_text()
            assert not re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',text),f'Endereço pessoal no conteúdo: {p}'
            assert '/home/' not in text and 'file://' not in text,f'Caminho local publicado: {p}'
    print(f'OK: {len(pages)} páginas, {count} exercícios com resolução, {calculations} cálculos e {internal_links} links internos.')
    print('OK: sem anexos do acervo, endereços pessoais, caminhos locais ou links simbólicos.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest',type=Path,default=ROOT)
    args=parser.parse_args()
    verify(args.dest.resolve())
