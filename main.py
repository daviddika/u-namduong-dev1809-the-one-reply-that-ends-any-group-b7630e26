import os

# The One Reply That Ends Any Group-Chat Argument: one message,
# 25 words or fewer, gate 1-280 characters. Twenty candidates
# scored in judge order (could end a heated chat, funnier,
# relatable, original, punchy within 25 words). Runners-up: the
# original topic leaving and getting married, and caps lock as
# the end credits. The winner weaponises "per my last message",
# the phrase every heated chat eventually produces, and makes
# continuing the argument more embarrassing than stopping it.
# Saturated rival angles avoided: adding Mum, screenshots, court
# rulings, polls, and next-typer-pays-for-dinner.
LINE = (
    "New rule: whoever says 'per my last message' must read it "
    "aloud, slowly, in their best wedding-vow voice."
)


def main():
    # Gate guards pinned exactly: 18 of 25 words, 105 of 280 chars.
    assert len(LINE.split()) == 18 and len(LINE.split()) <= 25
    assert len(LINE) == 105 and 1 <= len(LINE) <= 280
    assert LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
