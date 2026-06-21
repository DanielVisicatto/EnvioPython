import os
from datetime import datetime

def _numero(chave):
    """Obtém o número da variável de ambiente ou exibe erro se não existir."""
    valor = os.environ.get(chave)
    if not valor:
        print(f"ERRO: Variável de ambiente '{chave}' não definida. Adicione-a e reinicie o terminal.")
    return valor or ""

MENSAGENS = [
    # Ana Paula
    {
        "numero": _numero("WA_NUM_ANA_PAULA"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 35)   
    },
    # Mãe
    {
        "numero": _numero("WA_NUM_MAE"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 37)
    },
    # Pai
    {
        "numero": _numero("WA_NUM_PAI"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 39)
    },
    # Marcio
    {
        "numero": _numero("WA_NUM_MARCIO"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 41)
    },
    # Taciana
    {
        "numero": _numero("WA_NUM_TACIANA"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 43)
    },
    # Fabiana
    {
        "numero": _numero("WA_NUM_FABIANA"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 45)
    },
    # Luciana
    {
        "numero": _numero("WA_NUM_LUCIANA"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 47)
    },
    # Josiane
    {
        "numero": _numero("WA_NUM_JOSIANE"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 49)
    },
    # Guilherme
    {
        "numero": _numero("WA_NUM_GUILHERME"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 51)
    },
    # Wallace
    {
        "numero": _numero("WA_NUM_WALLACE"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 53)
    },
    # Vitor Hugo
    {
        "numero": _numero("WA_NUM_VITOR_HUGO"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 55)
    },
    # Biel
    {
        "numero": _numero("WA_NUM_BIEL"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 57)
    },
    # Gabryella
    {
        "numero": _numero("WA_NUM_GABRYELLA"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 0, 59)
    },
    # Geovana
    {
        "numero": _numero("WA_NUM_GEOVANA"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 1, 1)
    },
    # Vitor Henrique
    {
        "numero": _numero("WA_NUM_VITOR_HENRIQUE"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 1, 3)
    },
    # Orlando
    {
        "numero": _numero("WA_NUM_ORLANDO"),
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 1, 5)
    },
    # Grupo 5by5
    {
        "grupo": "Galera Microlins5",
        "msg": "",
        "arquivo": r"<ArchivePath>",
        "quando": datetime(2026, 6, 21, 1, 7)
    },
]