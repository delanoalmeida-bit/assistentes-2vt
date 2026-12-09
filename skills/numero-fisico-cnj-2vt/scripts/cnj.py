#!/usr/bin/env python3
"""Número CNJ (Res. CNJ 65/2008) a partir do número de processo físico da 2ª VT de São Luís.

Uso:
  python3 cnj.py 736/1999            -> 0073600-19.1999.5.16.0002
  python3 cnj.py 1209/2007 1166/07   -> vários de uma vez (ano com 2 dígitos aceito)
  python3 cnj.py 736/1999-2          -> sufixo "-n" após o ano é ignorado
  python3 cnj.py --orgao 0004 512/2005   -> outra unidade (OOOO)
  python3 cnj.py --seq 0073600 1999  -> sequencial já com 7 dígitos
  python3 cnj.py --conferir 0073600-19.1999.5.16.0002  -> confere o DV
"""
import re, sys

J, TR = 5, 16

def dv(seq: int, ano: int, orgao: int) -> int:
    # Mesma conta da planilha DVnew.xlsx: 98 - ((N*10^4 + AAAA) mod 97 * 10^9 + J TR OOOO * 100) mod 97
    jtroooo = int(f"{J}{TR:02d}{orgao:04d}")
    return 98 - ((((seq * 10000 + ano) % 97) * 10**9 + jtroooo * 100) % 97)

def fmt(seq: int, ano: int, orgao: int) -> str:
    return f"{seq:07d}-{dv(seq, ano, orgao):02d}.{ano}.{J}.{TR}.{orgao:04d}"

def ano4(a: str) -> int:
    a = int(a)
    if a < 100:
        a += 1900 if a >= 50 else 2000
    return a

def de_fisico(txt: str, orgao: int) -> str:
    m = re.fullmatch(r"\s*0*(\d{1,5})\s*[/-]\s*(\d{2}|\d{4})(?:-\d+)?\s*", txt)
    if not m:
        raise ValueError(f"formato não reconhecido: {txt!r} (use NNNNN/AAAA)")
    return fmt(int(m.group(1)) * 100, ano4(m.group(2)), orgao)

def conferir(cnj: str) -> bool:
    m = re.fullmatch(r"(\d{7})-(\d{2})\.(\d{4})\.(\d)\.(\d{2})\.(\d{4})", cnj.strip())
    if not m:
        raise ValueError("formato CNJ inválido")
    seq, d, ano, _, _, org = m.groups()
    return dv(int(seq), int(ano), int(org)) == int(d)

if __name__ == "__main__":
    args = sys.argv[1:]
    orgao = 2
    if "--orgao" in args:
        i = args.index("--orgao"); orgao = int(args[i + 1]); del args[i:i + 2]
    if args and args[0] == "--conferir":
        for c in args[1:]:
            print(c, "OK" if conferir(c) else "DV INCORRETO")
    elif args and args[0] == "--seq":
        print(fmt(int(args[1]), ano4(args[2]), orgao))
    else:
        for a in args:
            print(a, "->", de_fisico(a, orgao))
