import os

ENTRY = (
    "Brown-butter miso-caramel donuts (12). "
    "Dough 600g=100%: bread flour 318g (53%), whole milk 144g (24%), "
    "egg 50g (8.3%), soft butter 48g (8%), sugar 30g (5%), instant yeast 6g (1%), "
    "fine salt 4g (0.7%). Whisk yeast into milk at 35C, rest 5 min. Mix all but "
    "butter 4 min, add butter in 3 pieces, knead 8 min to windowpane. "
    "Rise 60-75 min at 26C until doubled. Roll 12mm thick, cut 8cm rings, proof "
    "35-45 min until a fingertip dent springs back halfway. Fry in oil at "
    "175C, 60-75 seconds per side, at most 4 at once so the oil stays above 168C; "
    "drain on a rack 2 min. Glaze: brown 60g butter until it smells nutty, whisk in "
    "180g icing sugar, 45g warm milk, 12g white miso and 2g salt; dip warm donuts "
    "once, set 10 min. Fixes: greasy crumb means oil under 168C, reheat "
    "before the next batch; dense rings were under-proofed, give them 10 min more; "
    "dark outside but raw centre means oil over 182C, drop to 172C. Eat within "
    "4 hours: crisp shell, custardy crumb, salted-caramel depth."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
