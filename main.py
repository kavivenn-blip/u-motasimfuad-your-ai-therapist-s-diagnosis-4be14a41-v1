"""Your AI Therapist's Diagnosis — make.fun bounty entry.

Writes one funny single-line diagnosis an AI therapist gives its human
to /output/entry.txt. The text is a fixed constant chosen in this session;
the program only writes it out, deterministically, with no network,
no input, and no dependency outside this file.

Why this line: it is a session exchange, not a labelled diagnosis, and its
turn lands on the last four words. The patient confesses he vents to his AI
instead of people; the therapist asks what the AI said; the AI — the very
machine the patient trusts — prescribes a human; and the therapist is the
human standing in front of him. The clinical voice stays deadpan throughout
("And the AI?" / "It suggested I talk to a human."), the habit is concrete
(venting to a chatbot instead of people), and nothing after the punchline
dilutes it: an earlier draft added "Session one starts now" and lost the
tournament to this shorter form because the laugh no longer arrived last.
"""

import os

ENTRY_TEXT = (
    "\u201cI vent to my AI instead of people,\u201d he said. "
    "\u201cAnd the AI?\u201d I asked. "
    "\u201cIt suggested I talk to a human.\u201d I am the human."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
