import os
sentence = "I saw you waving, but the lady in the front row had just pressed the bell for the next stop, and I panicked and chose her."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
print(sentence)
