"""The Cold-Email Subject Line Formula entry.

Fill-in formula, filled example, and a measurable reply-rate gate.
"""

ENTRY = "Formula: [Name], [trigger] → [peer]'s [metric] [before]→[after] in [days]; worth [minutes] [day], no pitch? Example: Maya, new CFO? Acme cut invoice-chasing 19→6 days in 30; worth 12 minutes Thursday? Keep only if ≥2 replies per 20 sends, checked Friday."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
