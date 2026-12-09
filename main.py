#!/usr/bin/env python3
"""One-line cat portrait for a make.fun bounty."""

from pathlib import Path

PORTRAIT = (
    "My grey tabby climbs onto my keyboard at 4:07 a.m., types "
    "';;;;;;;;' into whatever I left open, then stares at me like "
    "I am the one sitting in her chair."
)


def choose_destination():
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        nearby = Path.cwd() / "output"
        nearby.mkdir(parents=True, exist_ok=True)
        return nearby / "entry.txt"


def main():
    assert 1 <= len(PORTRAIT) <= 200, "entry must be 1-200 characters"
    assert PORTRAIT.strip(), "entry must not be only whitespace"
    target = choose_destination()
    target.write_text(PORTRAIT, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    assert read_back == PORTRAIT, "read-back verification failed"
    assert 1 <= len(read_back) <= 200
    print(PORTRAIT)
    print(f"wrote {target} ({len(PORTRAIT)} characters, verified)")


if __name__ == "__main__":
    main()
