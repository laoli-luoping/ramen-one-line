import os

ENTRY = (
    "Simmer pork bones, ginger, garlic 3 hours; season with soy, miso, sesame oil; "
    "boil fresh noodles 90 seconds; top with soft egg, scallions, nori; "
    "finish with sizzling chili oil over the scallions."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
