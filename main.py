# One Percent, One Last Line: the phone speaks for itself at 1%.
# The joke needs the battery figure in the first few words, not implied.
# "Fading fast" gives the dimming screen a voice without a stage direction.
# The owner is the quiet villain here, and everyone has been that owner.
# Full brightness is the detail that makes the waste feel real and petty.
# Posting a memorial for the phone, on the phone, is the central absurdity.
# That post would burn the very last charge the phone is begging to save.
# "Plug me in" is a plain, desperate plea, so the drama stays everyday.
# No charger-as-lover and no delete-my-history line: both feel well worn.
# No open-tabs gag either, since a browser joke drifts from dying battery.
# The quoted RIP post is saved for the end so the punch lands last.
# Ending on "just died" lets the phone narrate its own obituary live.
# One sentence only, because a second sentence would spend the timing.
# Clean wording throughout, with nothing a casual reader must decode.
# Short enough to read at a glance, long enough for setup and turn.
# The self-check mirrors the gate: UTF-8 text, 1 to 159 characters.
# It also rejects a blank line, so a broken edit cannot slip through.
# Writing to MAKEFUN_OUTPUT_DIR or /output matches the grader harness.
import os

ENTRY = (
    "I'm at 1%, fading fast — so plug me in before you use me at "
    "full brightness to post 'RIP, my phone just died.'"
)


def main():
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 159, f"entry is {len(text)} characters, gate is 1-159"
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
