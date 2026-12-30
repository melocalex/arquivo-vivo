"""Gera PROVAS.md: por que cada passo provado está provado.

   python3 ferramenta-local/provas.py

A nota de uma pessoa é do passo DELA PARA OS PAIS — por isso cada linha diz
"filho -> pai/mãe". Sai da própria pessoas.json, para nunca desencontrar do site."""
import json, os, datetime

BASE = os.path.join(os.path.dirname(__file__), '..')
P = json.load(open(os.path.join(BASE,'arvore','dados','pessoas.json'), encoding='utf-8'))
D = json.load(open(os.path.join(BASE,'arvore','dados','documentos.json'), encoding='utf-8'))
docs = D['documentos'] if isinstance(D, dict) and 'documentos' in D else D
DOC = {d.get('slug'): d for d in docs}
PES = {p['pos']: p for p in P['pessoas']}

ORDEM = {'provado':0, 'certo':1, 'provavel':2, 'familia':3, 'pista':4}
NOME  = {'provado':'PROVADO', 'certo':'CERTO', 'provavel':'PROVÁVEL', 'familia':'FAMÍLIA', 'pista':'PISTA'}

def ger(pos):
    g = 1
    while pos > 1:
        pos //= 2; g += 1
    return g

L = []
L.append('# Por que cada passo está provado\n')
L.append(f'Gerado automaticamente de `arvore/dados/pessoas.json` em {datetime.datetime.now():%d/%m/%Y às %H:%M}.\n')
L.append('**A nota é do passo de filho para pai, nunca da pessoa.** Um passo fraco deixa em dúvida tudo o que está acima dele, '
         'por mais documentos que esse trecho de cima tenha.\n')
L.append('| nível | o que significa |\n|---|---|\n'
         '| **provado** | documento que nomeia a filiação, lido na imagem — ou, onde dito, transcrição de fonte primária com procedência declarada |\n'
         '| **certo** | documento lido, com alguma ressalva de forma |\n'
         '| **provável** | vários indícios convergem, sem assento direto |\n'
         '| **família** | a família conta, sem papel |\n'
         '| **pista** | uma linha de índice, uma genealogia publicada, um palpite |\n')

alvo = [p for p in P['pessoas'] if p.get('nivel') in ('provado','certo')]
alvo.sort(key=lambda p: (ORDEM[p['nivel']], ger(p['pos']), p['pos']))
L.append(f'\n**{len(alvo)} passos** fechados: '
         f"{sum(1 for p in alvo if p['nivel']=='provado')} provados e "
         f"{sum(1 for p in alvo if p['nivel']=='certo')} certos.\n")

for p in alvo:
    ps = p.get('passo') or {}
    filho = PES.get(ps.get('filho_pos'))
    L.append(f"\n---\n\n## {p['nome']}  ·  {NOME[p['nivel']]}\n")
    if filho:
        L.append(f"**O passo:** {filho['nome']} → {p['nome']}  ·  posição {ps.get('filho_pos')} → {p['pos']}, {ger(p['pos'])}ª geração\n")
    if p.get('anos'): L.append(f"**Anos:** {p['anos']}\n")
    if ps.get('por_que'): L.append(f"\n**Por que:** {ps['por_que']}\n")
    if ps.get('contra'):  L.append(f"\n**O que pesa contra:** {ps['contra']}\n")
    if ps.get('falta'):   L.append(f"\n**O que ainda falta:** {ps['falta']}\n")
    ds = [DOC[s] for s in (ps.get('docs') or []) if s in DOC]
    if ds:
        L.append('\n**Documentos:**\n\n| documento | data | como foi lido |\n|---|---|---|\n')
        for d in ds:
            L.append(f"| {d.get('titulo') or d.get('slug')} | {d.get('data') or '—'} | {d.get('lido') or '—'} |\n")
    elif ps.get('docs'):
        L.append(f"\n**Documentos citados sem ficha no registro:** {', '.join(ps['docs'])}\n")
    else:
        L.append('\n**Documentos:** nenhum ligado a este passo na ficha. Corrigir.\n')

abertos = [p for p in P['pessoas'] if p.get('nivel') in ('provavel','pista')]
abertos.sort(key=lambda p: (ger(p['pos']), p['pos']))
L.append('\n---\n\n# O que continua em aberto\n\n| pos | pessoa | nível | o que falta |\n|---|---|---|---|\n')
for p in abertos:
    ps = p.get('passo') or {}
    f = (ps.get('falta') or '').replace('\n',' ')
    L.append(f"| {p['pos']} | {p['nome']} | {NOME[p['nivel']]} | {f[:150]} |\n")

open(os.path.join(BASE,'PROVAS.md'),'w',encoding='utf-8').write(''.join(L))
print('PROVAS.md:', len(alvo), 'passos fechados,', len(abertos), 'em aberto')
