from pathlib import Path

ENTRY = (
    "At 7:52 p.m., Elena browns 1 tbsp unsalted butter to hazelnut-amber milk solids, "
    "spooning that sizzling gloss over her steaming $0.49 Nissin; she forfeits her $25 ramen deposit."
)


def write_entry(text: str) -> None:
    payload = text + "\n"
    for target in (Path("/output/entry.txt"), Path("./entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
