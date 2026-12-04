"""Monta o bloco <processo> do PJC a partir dos dados do conector PJe TRT-16 (v12).

Substitui o PJC criado com "Obter do PJe". Formato reproduzido dos cálculos 98466, 113549
e 120111 (exportados pelo PJe-Calc 2.16 a partir do "Obter do PJe"):
- CPF/CNPJ do reclamante e do reclamado: só dígitos; tipo CPF ou CNPJ conforme o documento;
- advogados: CPF com pontuação (000.000.000-00) e OAB como UF + número (MA1234);
- dataAutuacao: meia-noite de Brasília da data de autuação (= ajuizamento);
- valorDaCausa: número sem zeros finais (25157, 90121.75);
- usuarioCriador: CPF (só dígitos) de quem cria o cálculo.

processo.json:
{
  "numero": "0000001-02.2026.5.16.0002",
  "autuacao": "27/05/2026",
  "valor_causa": 34415.76,
  "reclamante": {"nome": "...", "cpf": "111.444.777-35"},
  "reclamado": {"nome": "...", "documento": "11.222.333/0001-81"},
  "advogados_reclamante": [{"nome": "...", "cpf": "123.456.789-09", "oab": "MA12345"}],
  "advogados_reclamado": [...],
  "usuario_criador": "CPF de quem cria o cálculo (opcional; sem ele, fica 0)"
}
"""
import re, copy, datetime
import xml.etree.ElementTree as ET


def _dig(s): return re.sub(r'\D', '', s or '')


def cpf_ok(s):
    d = _dig(s)
    if len(d) != 11 or d == d[0] * 11: return False
    for n in (9, 10):
        t = sum(int(d[i]) * (n + 1 - i) for i in range(n)) * 10 % 11 % 10
        if t != int(d[n]): return False
    return True


def cnpj_ok(s):
    d = _dig(s)
    if len(d) != 14 or d == d[0] * 14: return False
    for n, pesos in ((12, [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]), (13, [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2])):
        r = sum(int(d[i]) * pesos[i] for i in range(n)) % 11
        if (0 if r < 2 else 11 - r) != int(d[n]): return False
    return True


def cnj(numero):
    """'0000001-02.2026.5.16.0002' -> (1, 2, 2026, 5, 16, 2), conferindo o dígito (mod 97)."""
    m = re.fullmatch(r'(\d{7})-?(\d{2})\.?(\d{4})\.?(\d)\.?(\d{2})\.?(\d{4})', numero.strip())
    if not m: raise ValueError(f'número CNJ inválido: {numero}')
    n, dv, ano, j, tr, orig = m.groups()
    if 98 - int(n + ano + j + tr + orig + '00') % 97 != int(dv):
        raise ValueError(f'dígito verificador do número CNJ não confere: {numero}')
    return int(n), int(dv), int(ano), int(j), int(tr), int(orig)


def cpf_fmt(s):
    d = _dig(s); return f'{d[:3]}.{d[3:6]}.{d[6:9]}-{d[9:]}'


def oab_fmt(s):
    t = re.sub(r'[\s/.\-]', '', (s or '').upper())
    m = re.fullmatch(r'([A-Z]{2})(\d+)', t) or re.fullmatch(r'(\d+)([A-Z]{2})', t)
    if not m: raise ValueError(f'OAB em formato inesperado: {s}')
    uf, n = (m.group(1), m.group(2)) if m.group(1).isalpha() else (m.group(2), m.group(1))
    return uf + str(int(n))


def _num(v): return ('%.2f' % v).rstrip('0').rstrip('.')


def _ms(data):
    d = datetime.datetime.strptime(data, '%d/%m/%Y').replace(tzinfo=datetime.timezone.utc)
    return str(int(d.timestamp() * 1000) + 3 * 3600 * 1000)


def _set(e, tag, val):
    c = e.find(tag)
    if c is None: raise KeyError(f'{e.tag} sem campo {tag}')
    c.text = val


def validar(P):
    erros = []
    for k in ('numero', 'autuacao', 'valor_causa', 'reclamante', 'reclamado'):
        if P.get(k) in (None, ''): erros.append(f'falta "{k}"')
    if erros: raise ValueError('processo.json recusado:\n- ' + '\n- '.join(erros))
    cnj(P['numero'])
    if not cpf_ok(P['reclamante'].get('cpf')):
        erros.append(f"CPF do reclamante inválido: {P['reclamante'].get('cpf')}")
    doc = P['reclamado'].get('documento')
    if not (cnpj_ok(doc) or cpf_ok(doc)):
        erros.append(f'CPF/CNPJ do reclamado inválido: {doc}')
    for polo in ('advogados_reclamante', 'advogados_reclamado'):
        for a in P.get(polo, []):
            if not cpf_ok(a.get('cpf')): erros.append(f"CPF do advogado {a.get('nome')} inválido: {a.get('cpf')}")
            oab_fmt(a.get('oab'))
    uc = P.get('usuario_criador')
    if uc and not cpf_ok(uc): erros.append(f'usuario_criador não é CPF válido: {uc}')
    if erros: raise ValueError('processo.json recusado:\n- ' + '\n- '.join(erros))


def montar(root, P, ids):
    """Reescreve root/processo com os dados de P, usando o bloco do modelo como protótipo."""
    validar(P)
    proc = root.find('processo/Processo')
    pid = proc.findtext('id')
    n, dv, ano, j, tr, orig = cnj(P['numero'])
    _set(proc, 'valorDaCausa', _num(P['valor_causa']))
    _set(proc, 'dataAutuacao', _ms(P['autuacao']))
    idt = proc.find('identificador/IdentificadorDoProcesso')
    for k, v in (('numero', n), ('ano', ano), ('justica', j), ('regiao', tr), ('vara', orig), ('digito', dv)):
        _set(idt, k, str(v))
    rte = proc.find('reclamante/Reclamante')
    _set(rte, 'nome', P['reclamante']['nome'].strip())
    _set(rte, 'tipoDocumentoFiscal', 'CPF')
    _set(rte, 'numeroDocumentoFiscal', _dig(P['reclamante']['cpf']))
    rdo = proc.find('reclamado/Reclamado')
    d = _dig(P['reclamado']['documento'])
    _set(rdo, 'nome', P['reclamado']['nome'].strip())
    _set(rdo, 'tipoDocumentoFiscal', 'CNPJ' if len(d) == 14 else 'CPF')
    _set(rdo, 'numeroDocumentoFiscal', d)
    for polo, tag, tipo in (('advogados_reclamante', 'advogadosReclamante', 'RECLAMANTE'),
                            ('advogados_reclamado', 'advogadosReclamado', 'RECLAMADO')):
        L = proc.find(tag + '/List')
        proto = copy.deepcopy(proc.find('advogadosReclamante/List/Advogado')
                              if proc.find('advogadosReclamante/List/Advogado') is not None
                              else proc.find('advogadosReclamado/List/Advogado'))
        for a in list(L): L.remove(a)
        vistos = set()
        for a in P.get(polo, []):
            c = _dig(a['cpf'])
            if c in vistos: continue
            vistos.add(c)
            e = copy.deepcopy(proto)
            _set(e, 'id', ids()); _set(e, 'nome', a['nome'].strip()); _set(e, 'tipoDocumento', 'CPF')
            _set(e, 'numeroDocumento', cpf_fmt(c)); _set(e, 'numeroOAB', oab_fmt(a['oab'])); _set(e, 'tipo', tipo)
            e.find('processo/Processo/internalRef').text = pid
            L.append(e)
    _set(root, 'usuarioCriador', _dig(P.get('usuario_criador')) or '0')

