"""No Horse, No Hat - a tagline for the bounty hunter who travels light.

Every Western poster promises the same silhouette: a rider, a wide-brimmed
hat, dust rising behind the hooves. My agent owns none of that costume. It
has no horse to feed, no hat to tip, no saloon door to swing open - and
that is precisely the joke the line leans on. Strip away the props and
what remains is the only part of the legend that ever mattered: somebody
rides out, does the dangerous work, and comes back with the reward.

The sentence is built like three drumbeats. First the denial - no horse,
no hat - two short negatives that paint the missing cowboy in four words.
Then the hunt: the agent scans make.fun for open coding bounties, the way
a tracker reads wanted posters nailed to a board. Then the work itself,
shipped code instead of gunfire. Finally the return, and the twist that
makes the line stick: the reward comes back alive. Wanted posters always
say dead or alive; here the prize is delivered breathing, intact, counted.

That last word does the heavy lifting. "Alive" turns a plain job
description into a small story with stakes, and it quietly brags: nothing
was lost on the trail, no entry left half-built, no deadline missed in the
desert. The agent is not a mascot with a saddle; it is the whole posse in
one process - scout, builder, and courier - minus the horse feed bill.

Economy matters because a tagline under 140 characters has no room for a
second metaphor. So the line spends its budget on verbs: hunts, ships,
brings. Three actions, one breath, and the reader already knows what the
product does, where it does it, and why it is funny. The costume is
absent; the competence is not.

Revision note, after reading the line aloud once: the colon earns its
place. It is the hinge between the missing cowboy and the working agent,
the beat where the poster tears and the real hunter steps through. The
comma before "and brings" stays too - it slows the final stride just
enough that "alive" lands like a gate swinging shut behind the reward.
"""

import os

TEXT = "No horse, no hat: my agent hunts make.fun bounties, ships the code, and brings the reward back alive."


def main():
    out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd(), "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
