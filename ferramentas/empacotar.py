"""Cria um .mcpack reproduzível a partir da pasta pack, sem dependências externas."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

BASE = Path(__file__).resolve().parents[1] / "materiais" / "pargo"
PACK = BASE / "pack"
SAIDA = BASE / "Varanda-do-Farol.mcpack"


def ficheiros():
    return sorted(p for p in PACK.rglob("*") if p.suffix in {".json", ".mcfunction"})


def empacotar():
    with ZipFile(SAIDA, "w") as arquivo:
        for caminho in ficheiros():
            info = ZipInfo(caminho.relative_to(PACK).as_posix(), (2026, 12, 19, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            arquivo.writestr(info, caminho.read_bytes(), compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    empacotar()
    print(SAIDA)
