#!/usr/bin/env python3
"""Fish-Sauce Caramel Fried Rice - make.fun program/v1 entry.

Writes one complete fried rice recipe (989 characters, inside the
1-1000 character gate) to /output/entry.txt. Stdlib only: no network,
no files read, nothing outside this repository.
"""
import os
import tempfile

ENTRY = """Fish-Sauce Caramel Fried Rice — caramel, not soy.

Sauce: 1 tbsp fish sauce, 1 tsp sugar, 1 tsp soy, 1 tsp rice vinegar, 1/2 tsp sesame oil. Protein: 2 lap cheong, sliced thin. Veg: 1/2 cup charred corn, 3 spring onions. Egg: 2, beaten. Aromatics: 4 garlic cloves, sliced; 1 tbsp chilli crisp; 1 tsp ginger.

Heat wok on high till smoking. Fry lap cheong 90 sec till edges curl. Add garlic, ginger, chilli crisp, 30 sec. Push aside; scramble eggs 45 sec. Add 2 cups cold day-old rice. Press flat, rest 60 sec to crust, toss. Pour sauce around the wok edge, not on the rice; toss 2 min till glistening. Fold in corn, onions, 30 sec. Off heat.

Variations: swap lap cheong for prawns + lime zest; or smoked tofu + extra chilli crisp.

Tips: (1) Cold day-old rice only — warm rice clumps. (2) Sauce around the edge hits hot metal and caramelises, not pools. (3) Don't stir for the first minute — the crust is the smoke. Top with pickled onion; its bite makes the caramel taste twice as sweet."""

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    data = ENTRY.encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=OUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        # mkstemp makes 0600; the grader must be able to read the entry,
        # so set 0644 BEFORE the atomic replace.
        os.chmod(tmp, 0o644)
        os.replace(tmp, OUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
