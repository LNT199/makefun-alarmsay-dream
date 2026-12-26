"""Print a half-asleep plea to the alarm clock for nine more minutes."""


entry = "Nine more minutes. I already showered in the dream, and dream-me looked great."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
