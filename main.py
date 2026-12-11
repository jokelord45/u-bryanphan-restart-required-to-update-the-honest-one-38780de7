import os

LINE = (
    "Restart required to install updates: we waited for your 40 unsaved tabs, "
    "half-typed password, and 2FA code expiring in 9 seconds. "
    "This update moves one icon. [Restart now] [Later (also now)]"
)

assert 1 <= len(LINE) <= 199, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
