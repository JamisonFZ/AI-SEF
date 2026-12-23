"""Consolidar evidências declaradas sem executar comandos do projeto."""
import json
import sys
from pathlib import Path

def verificar(itens):
    if not isinstance(itens,list) or not itens:
        raise ValueError
    vistos=set()
    estados=set()
    for item in itens:
        if not isinstance(item,dict) or set(item)!={'criterio','estado','evidencia'}:
            raise ValueError
        if not all(isinstance(v,str) and v.strip() for v in item.values()):
            raise ValueError
        nome=item['criterio'].strip().casefold()
        estado=item['estado']
        if nome in vistos or estado not in {'aprovado','falhou','bloqueado','não aplicável'}:
            raise ValueError
        vistos.add(nome)
        estados.add(estado)
    return 0 if 'aprovado' in estados and not estados.intersection({'falhou','bloqueado'}) else 1

if __name__=='__main__':
    try:
        if len(sys.argv)!=2:
            raise ValueError
        codigo=verificar(json.loads(Path(sys.argv[1]).read_text(encoding='utf8')))
    except (OSError,ValueError,RecursionError):
        codigo=2
    print(['Critérios declarados atendidos','Entrega pendente','Relatório inválido ou ilegível'][codigo])
    sys.exit(codigo)
