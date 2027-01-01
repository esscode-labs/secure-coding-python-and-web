"""A harmless canary for the deserialization lab: loading a blob built from Canary only appends to TRIGGERED."""

TRIGGERED = []


def mark(label):
    TRIGGERED.append(label)


class Canary:
    def __reduce__(self):
        return (mark, ("canary",))
