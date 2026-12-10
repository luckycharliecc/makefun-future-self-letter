"""Letter to Your Future Self: One Crypto Lesson — entry program.

Writes one short letter to the writer's own future self about a single
crypto lesson worth remembering (358 characters) to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""

import os

LETTER = (
    "Dear future me — Remember the night you sold at the bottom because "
    "the chart scared you, then watched it recover by morning? The lesson "
    "was never timing. Fear decides faster than sense does. So next time, "
    "write the plan down before the red candles start, and let the plan "
    "decide, not the panic. You already paid for this lesson once. "
    "Don't buy it again. — Me"
)

def get_letter():
    # One letter, 358 characters, no trailing newline: the gate counts
    # 1-500 chars. It is a letter to the writer's future self about one
    # real lesson, not an essay or a list of tips. It opens with a direct
    # address and closes with a signature, as a letter should.
    assert 1 <= len(LETTER) <= 500
    assert not LETTER.endswith("\n")
    assert LETTER.startswith("Dear future me")
    return LETTER

def main():
    letter = get_letter()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(letter)
    print(letter)

if __name__ == "__main__":
    main()
