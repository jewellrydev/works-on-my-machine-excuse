from pathlib import Path

EXCUSE = (
    "because at 2:14 a.m. I left PAYMENTS_OFF=1 in prod, so at nine my "
    "boss demoed free checkout to 300 customers, and Finance called "
    "him mid-applause, not me."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(EXCUSE)
    print(len(EXCUSE))


if __name__ == "__main__":
    main()
