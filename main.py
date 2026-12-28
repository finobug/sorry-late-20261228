import os

LINE = "Sorry — I deleted my first reply for sounding weird, then spent two days workshopping 'haha yeah' like it was a wedding speech."


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
