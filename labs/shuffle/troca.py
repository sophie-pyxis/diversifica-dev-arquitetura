from collections import Counter
from zlib import crc32

mapas = [["Belém", "Belém", "Cuiabá", "Belém"], ["Cuiabá", "Belém", "Cuiabá", "Cuiabá"]]
blocos = []
for linhas in mapas:
    for cidade, parcial in Counter(linhas).items():
        blocos.append((crc32(cidade.encode()) % 2, cidade, parcial))
for destino in (0, 1):
    total = Counter()
    for alvo, cidade, parcial in blocos:
        if alvo == destino:
            total[cidade] += parcial
    print(f"redução {destino}: {dict(total)}")
print(f"{sum(map(len, mapas))} linhas viraram {len(blocos)} registros na troca")
