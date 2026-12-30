"""Travas de privacidade. Rodar em TODA pagina antes de publicar.

   python3 ferramenta-local/travas.py arquivo.html [outro.html ...]

Cada trava nasceu de um vazamento real. Nao remover nenhuma sem substituir."""
import re,sys,json

PADROES=[
 (r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b','numero de CPF'),
 (r'\bCPF\b','a sigla CPF'),
 (r'\bRG\b\s*n?[ºo°]?\s*\d|Registro Geral\s*\d','numero de RG'),
 (r'rg-frente|rg-verso','imagem de carteira de identidade'),
 (r'\(\s*\d{1,2}\s*[ºo°]?\s*/\s*\d{1,2}\s*/\s*\d{2,4}\s*\)','data solta entre parenteses'),
]

# So dentro do bloco de dados: no codigo da pagina 'Pessoa viva' e o rotulo que ESCONDE,
# nao um vazamento. 30/12/2026: vazou uma janela de nascimento de pessoa viva nao nomeada.
PADROES_DADOS=[
 (r'[Pp]essoa viva|n[ãa]o procurar por el[ae]','nota sobre pessoa viva'),
]

def bloco(texto):
    m=re.search(r'window\.ARVORE_DADOS\s*=\s*(\{.*?\});\s*\n',texto,re.S) or \
      re.search(r'<script[^>]*id="dados"[^>]*>(.*?)</script>',texto,re.S)
    return m.group(1) if m else ''

def vivos(texto):
    m=re.search(r'window\.ARVORE_DADOS\s*=\s*(\{.*?\});\s*\n',texto,re.S) or \
      re.search(r'<script[^>]*id="dados"[^>]*>(.*?)</script>',texto,re.S)
    if not m: return set()
    try: d=json.loads(m.group(1))
    except Exception: return set()
    v=set()
    for p in d.get('pessoas',[]):
        if p.get('vivo'): v.add(p['nome'])
        for i in (p.get('irmaos') or []):
            if i.get('vivo'): v.add(i['nome'])
    return v

def confere(f):
    t=open(f,encoding='utf-8').read()
    falhas=[]
    for pat,nome in PADROES:
        m=re.search(pat,t)
        if m: falhas.append(f'{nome}: {m.group(0)!r}')
    dados=bloco(t)
    for pat,nome in PADROES_DADOS:
        m=re.search(pat,dados)
        if m:
            i=max(0,m.start()-90)
            falhas.append(f'{nome}: ...{dados[i:m.start()+90]}...')
    for v in vivos(t):
        for m in re.finditer(re.escape(v),t):
            resto=t[m.start():m.start()+600]
            c=re.search(r'"nome"\s*:',resto[len(v):])
            jan=resto[:len(v)+c.start()] if c else resto[:300]
            d=re.search(r'\b\d{1,2} de \w+ de (?:19[2-9]\d|20[0-2]\d)\b|\b\d{1,2}/\d{1,2}/(?:19|20)\d\d\b|"anos"\s*:\s*"\d{4}',jan)
            if d and '2026' not in d.group(0):
                falhas.append(f'data no registro de pessoa viva {v}: {d.group(0)!r}'); break
    return falhas

ruim=0
for f in sys.argv[1:]:
    fs=confere(f)
    print(f, 'OK' if not fs else 'FALHOU')
    for x in fs: print('   -',x); ruim+=1
sys.exit(1 if ruim else 0)
