import os

LINE = "I have been rehearsing my funeral since Tuesday in this IKEA pot while you water a plastic fern from Target."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
