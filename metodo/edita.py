"""Edição em massa de pessoas.json, com rede de segurança.

   from edita import abrir, salvar
   j = abrir()            # faz cópia datada em copias/ antes de qualquer coisa
   ...                    # mexe no que quiser
   salvar(j)              # recusa se o número de pessoas mudou ou se encolheu demais

Nasceu de um erro de 30/12/2026: rodei uma expressão de busca em cima de TODAS as
notas de irmãos para tirar vida privada de gente viva, e o meu teste de "está morto"
falhava em quem não tinha ano registrado. Resultado: apaguei as notas de seis
irmãos do século XVIII — documentação achada naquele mesmo dia — e ainda carimbei
nelas uma fonte falsa, "Pelo livro Histórias de Família, 2017", que não tem nada a
ver com assentos de 1769.

As três regras que ficam:

1. ANTES de qualquer edição em massa, copiar o arquivo. É o que `abrir` faz.
2. Um teste de "está vivo" por AUSÊNCIA de dado está errado. Quem não tem ano não é
   vivo: é desconhecido. Separar os três casos e, na dúvida, NÃO tocar.
3. Nunca pôr um texto de reserva no lugar de uma nota apagada. Melhor campo vazio
   do que procedência inventada.
"""
import json, os, shutil, datetime

CAMINHO = os.path.join(os.path.dirname(__file__), '..', 'arvore', 'dados', 'pessoas.json')
COPIAS  = os.path.join(os.path.dirname(__file__), '..', 'copias')

def abrir():
    os.makedirs(COPIAS, exist_ok=True)
    carimbo = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    shutil.copy2(CAMINHO, os.path.join(COPIAS, f'pessoas-{carimbo}.json'))
    with open(CAMINHO, encoding='utf-8') as f:
        return json.load(f)

def _peso(j):
    """Quanto texto existe no arquivo. Serve para detectar apagão em massa."""
    return len(json.dumps(j, ensure_ascii=False))

def salvar(j, antes=None, encolhimento_maximo=0.05):
    with open(CAMINHO, encoding='utf-8') as f:
        velho = json.load(f)
    if len(j['pessoas']) != len(velho['pessoas']):
        raise SystemExit(f"RECUSADO: o número de pessoas mudou de {len(velho['pessoas'])} para {len(j['pessoas'])}.")
    p_velho, p_novo = _peso(velho), _peso(j)
    if p_novo < p_velho * (1 - encolhimento_maximo):
        perdido = 100 * (1 - p_novo / p_velho)
        raise SystemExit(f"RECUSADO: o arquivo encolheu {perdido:.1f}%. Se a perda é mesmo para valer, "
                         f"chame salvar(j, encolhimento_maximo=...) dizendo quanto.")
    with open(CAMINHO, 'w', encoding='utf-8') as f:
        json.dump(j, f, ensure_ascii=False, indent=1)
    return p_velho, p_novo
