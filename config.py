import json
import sys
from pathlib import Path


def caminho_configuracao():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent / "pasta.json"
    return Path(__file__).resolve().with_name("pasta.json")


def carregar_pasta_download():
    caminho = caminho_configuracao()
    with caminho.open("r", encoding="utf-8") as arquivo:
        configuracao = json.load(arquivo)

    pasta_download = configuracao.get("caminho_download")
    if not isinstance(pasta_download, str) or not pasta_download.strip():
        raise ValueError(
            "Configure um caminho válido para 'caminho_download' "
            f"em {caminho}."
        )
    return pasta_download
