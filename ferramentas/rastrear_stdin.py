"""Lê código pela entrada padrão e devolve os passos em JSON. Cada aula roda em um processo limpo."""

import json
import sys

from isolar import fechar_rede
from rastrear import rastrear

fechar_rede()
print(json.dumps(rastrear(sys.stdin.read()), ensure_ascii=False))
