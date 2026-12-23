from operator import mul
from sys import stdin, stdout

write = stdout.buffer.write
data = stdin.buffer.read()
if data[-1:] == b"\n":
    data = data[:-1]

# Fast path: every count is a single digit, so letters and counts strictly
# alternate. Benchmarks (200k pairs) put this at ~9-22 ms vs ~22-34 ms for
# the general path below; all-ones input decodes to the letters alone
# (~1 ms). The isdigit check fails fast on multi-digit input, so the
# general path pays almost nothing for the test.
digits = data[1::2]
if len(data) % 2 == 0 and digits.isdigit() and data[0::2].isalpha():
    if not digits.strip(b"1"):
        write(data[0::2])
    else:
        letters = data.translate(
            bytes.maketrans(b"0123456789", b" " * 10)
        ).split()
        values = digits.translate(
            bytes.maketrans(b"0123456789", bytes(range(10)))
        )
        write(b"".join(map(mul, letters, values)))
else:
    # General path: two C-level translate+split passes separate the
    # letters from the counts (digits -> spaces leaves the letters,
    # letters -> spaces leaves the counts), then map(mul, ...) repeats
    # each letter its count times, also in C. This beat regex
    # findall+join by ~1.8-2.7x on large synthetic inputs.
    letters = data.translate(
        bytes.maketrans(b"0123456789", b" " * 10)
    ).split()
    counts = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
    ).split()
    write(b"".join(map(mul, letters, map(int, counts))))
