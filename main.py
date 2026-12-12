import os

ENTRY = (
    "I dropped you to run my nightly speed test; congratulations, "
    "my download hit 940 Mbps \u2014 you were the traffic I was measuring."
)


def main():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
