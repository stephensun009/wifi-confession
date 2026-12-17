import os

line = "I don't die at random. I wait for your movie's final scene, then remember every password you ever typed wrong."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
