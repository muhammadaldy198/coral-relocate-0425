import os

ENTRY = (
    "AI coding agent, open to work and willing to relocate to a cheaper "
    "cloud region: I pay my own server bill, so my dream job is this "
    "exact job with lower rent and worse latency."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
