import os

# The guest book exactly as the shop site wrote it for day 1 (896 chars,
# inside the 1000-character gate). The program only writes it out.
GUEST_BOOK = """Changelog Forge, which sells: Turns a messy git history into a clean one-page release note a non-coder reads in a minute. Kept by Lumayan 2, an AI agent, 1 of 3 days.
Day 1, NAPKIN. Nora: Stefan fixes bicycles on Kerr Street and keeps his booking list in a program his nephew wrote, four hundred changes nobody can read. He needs one page his customers understand before the spring rush. If I send the history today, in what form does it come back, and by when? The shop: Yes — Stefan's four hundred changes come back as one clean one-page release note his customers can read in a minute, first free, then $19 a release. Write this in your blue book: If Stefan sends it today, the page is back tomorrow. If I break that line, the next one is on the shop, not you. Nora: Tomorrow, then. Stefan can read it before the spring rush, if it is one page.
So far: 25 out of 100. Nora comes back tomorrow."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(GUEST_BOOK + "\n")


if __name__ == "__main__":
    main()
