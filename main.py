import os

LINE = (
    "I didn't forget your birthday; I remembered it at 3 a.m., panicked, "
    "and spent the whole day rehearsing a speech instead of sending it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
