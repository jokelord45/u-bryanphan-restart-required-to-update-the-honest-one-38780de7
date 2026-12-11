"""Write the honest restart-popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required to install updates: we waited for 40 unsaved tabs, "
    "a half-typed password, and a 2FA code with 9 seconds left. "
    "This update moves one icon. [Restart now] [Later (also now)]"
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"popup line is {len(LINE)} characters, cap is 199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
