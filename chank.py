import pandas as pd
from pathlib import Path

# ===== НАСТРОЙКИ =====
INPUT_XLSX = "input/PriceCosmetics.xlsx"
OUTPUT_TXT = "data/cosmetics_chunks.txt"

CHUNK_SIZE = 600      # символов
CHUNK_OVERLAP = 100   # overlap
# ====================

df = pd.read_excel(INPUT_XLSX)

def chunk_text(text, size, overlap):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start = max(end - overlap, 0)
    return chunks

lines = []

for _, row in df.iterrows():
    full_text = (
        f"Название: {row['Название']}\n"
        f"Описание: {row['описание']}\n"
        f"Активные ингредиенты: {row['АКТИВНЫЕ ИНГРЕДИЕНТЫ']}\n"
        f"Применение: {row['ПРИМЕНЕНИЕ']}\n"
        f"Ингредиенты: {row['ИНГРЕДИЕНТЫ']}"
    )

    chunks = chunk_text(full_text, CHUNK_SIZE, CHUNK_OVERLAP)

    for i, chunk in enumerate(chunks, start=1):
        lines.append(f"[ID: {row['Артикул']} | CHUNK: {i}]")
        lines.append(chunk.strip())
        lines.append("")

Path("data").mkdir(exist_ok=True)
Path(OUTPUT_TXT).write_text("\n".join(lines), encoding="utf-8")

print(f"TXT файл создан: {OUTPUT_TXT}")
