"""Divide os testes em grupos no CI. Sem a variável GRUPO, roda tudo."""

import os
import zlib


def grupo_de(item, partes: int) -> str:
    """Testes por aula se espalham pelas partes; os que olham o curso inteiro ficam juntos."""
    chave = item.name.partition("[")[2].rstrip("]")
    if item.name.startswith("test_links_e_ids") or not chave:
        return "geral"
    return str(zlib.crc32(chave.encode()) % partes + 1)


def pytest_collection_modifyitems(config, items):
    grupo, partes = os.environ.get("GRUPO"), int(os.environ.get("PARTES", "3"))
    if grupo:
        fora = [i for i in items if grupo_de(i, partes) != grupo]
        items[:] = [i for i in items if grupo_de(i, partes) == grupo]
        config.hook.pytest_deselected(items=fora)
