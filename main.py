import os

TIP = (
    "Tip: Move the laundry chair's clothes before it gets promoted "
    "to wardrobe and starts charging you rent."
)


def main():
    assert 1 <= len(TIP) <= 160
    assert len(TIP.split()) <= 25
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
