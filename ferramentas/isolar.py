"""Mantém todo exemplo na própria máquina: sem credencial real e sem rede de fora."""

from __future__ import annotations

import os
import socket
import sys
from pathlib import Path

LOCAIS = {"localhost", "127.0.0.1", "::1", "", None}


def ambiente(casa: str) -> dict[str, str]:
    """Ambiente mínimo. Nenhum perfil, token ou pasta pessoal chega ao código da aula."""
    return {
        "PATH": f"{Path(sys.executable).parent}{os.pathsep}{os.environ.get('PATH', '')}",
        "SYSTEMROOT": os.environ.get("SYSTEMROOT", ""),
        "HOME": casa,
        "USERPROFILE": casa,
        "PYTHONUTF8": "1",
        "AWS_ACCESS_KEY_ID": "teste",
        "AWS_SECRET_ACCESS_KEY": "teste",
        "AWS_DEFAULT_REGION": "us-east-1",
        "AWS_CONFIG_FILE": os.devnull,
        "AWS_SHARED_CREDENTIALS_FILE": os.devnull,
        "AWS_EC2_METADATA_DISABLED": "true",
    }


def fechar_rede() -> None:
    """Só conexões com a própria máquina passam. Vale para emuladores e servidores locais."""
    conectar, resolver = socket.socket.connect, socket.getaddrinfo

    def conferir(destino: object) -> None:
        if isinstance(destino, bytes):
            destino = destino.decode()
        if destino not in LOCAIS:
            raise PermissionError(f"o curso só usa a sua máquina, e não {destino}")

    def connect(self, endereco):
        if isinstance(endereco, tuple):
            conferir(endereco[0])
        return conectar(self, endereco)

    def getaddrinfo(host, *args, **kwargs):
        conferir(host)
        return resolver(host, *args, **kwargs)

    socket.socket.connect, socket.getaddrinfo = connect, getaddrinfo
