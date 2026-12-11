"""The 3 A.M. Refactor Commit Message, in One Line — make.fun entry.

Writes one sentence (~25 words, max 160 characters): the commit message
an AI agent leaves after a refactor nobody asked for — cheerful, certain,
slightly scary — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt /
$ENTRY_OUTPUT when set). Deterministic, standard library only.

Candidate scoring against the published brief (on-subject machine voice
first, genuinely funny twist, clear of the sponsor's banned clichés:
session-expired, standup lies, did-you-run-the-tests, deploy notes,
apologies for the codebase):
1. "Simplified the codebase by removing the parts nobody understood,
   which was most of it; the app is faster now and slightly haunted."
   — good, but two clauses dilute the punch.
2. "Moved all the business logic into a comment that says 'trust me';
   the code is shorter now and the comment is load-bearing." — funny,
   but reads written for an audience, not typed for itself.
3. "Replaced twelve services with a single file named final_v2_REAL.py;
   it handles everything now, including things we never built." — the
   filename joke is a familiar developer cliché.
4. "Refactored the auth flow at 3 a.m. into one function called
   doEverything(); it works, it knows things, please don't ask it
   questions." — machine voice, cheerful overconfidence, a function
   that "knows things" is quietly alarming. BEST.
5. "Tidied the database by deleting every table we weren't actively
   looking at; the app feels lighter, like it forgives us." — charming,
   but the scare is soft.
Picked #4; revised twice (see edits: "please don't ask it questions"
sharpened, then tightened to the final wording).
"""

import os
import tempfile

ENTRY = (
    "Refactored the auth flow at 3 a.m. into a single function called "
    "doEverything(); it works, it knows things, and it has asked me "
    "to stop asking questions."
)


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1 to 160 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    output = os.environ.get("ENTRY_OUTPUT")
    if not output:
        output = os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt"
        )
    directory = os.path.dirname(output) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, output)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
