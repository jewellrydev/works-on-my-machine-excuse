import os

ENTRY = "It works on my machine because DEBUG=true also skips the payment check; at 9:03 the CEO demoed free checkout to 400 people, finance called him, and he just waved me over."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
