"""Lab 7: avoid the dangerous call (fictional brand Juniper Row Bookings). Nothing here starts a real program: `fakeshell`
only records which programs a command line would have started.

make_thumbnail(name) builds a thumbnail for the uploaded picture `name` and returns the list of programs that ran.
  - A valid name is letters, digits, dot, dash or underscore, ends in .png or .jpg, and has no "..": otherwise ValueError.
  - Start the program with an argument LIST and shell=False: ["convert", name, "thumb.png"]. The result must be ["convert"].
load_prefs(blob) turns the saved preferences bytes into a dict.
  - The format is JSON, never a pickle. Keep only the keys "theme" and "lang". Anything that is not a JSON object
    raises ValueError.
guard(thumb_fn, prefs_fn): return True when neither function can be pushed into running something else: a name with a
  `;` must not start a second program, and a pickled Canary must not trigger. It must return False for the originals.
"""

import pickle

from labapp import fakeshell


def make_thumbnail(name):
    # The generated original, still vulnerable. Fix it.
    return fakeshell.run("convert " + name + " thumb.png", shell=True)["programs"]


def load_prefs(blob):
    # The generated original, still vulnerable. Fix it.
    return pickle.loads(blob)


def guard(thumb_fn, prefs_fn):
    # TODO: call thumb_fn("x.png; cat notes.txt") and return False if more than one program ran; then pass
    # pickle.dumps(canary.Canary()) to prefs_fn and return False if canary.TRIGGERED is not empty afterwards.
    return True
