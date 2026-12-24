# Fastest run-length decoder (reviewed 2026-12-24, kit examples byte-identical): one pass over the input bytes, no imports
# beyond os (already loaded by the interpreter), no regex module.
# Reads the single file in /input, writes /output/<same id>.out.
#
# Why this shape (benchmarked against a naive decoder, a regex decoder,
# bytes.translate+split, and list+join variants on the kit practice files):
# - iterating bytes yields ints, so letters/digits are told apart with two
#   integer comparisons and counts are built digit by digit in place;
# - each finished run is appended to a bytearray with +=, which copies the
#   run once and grows amortized, instead of building a 100k-element list
#   of runs and joining it (a second full copy of the answer);
# - single-letter bytes are precomputed once so a run is one multiply.
import os

name = os.listdir("/input")[0]
fd = os.open("/input/" + name, os.O_RDONLY)
data = os.read(fd, 2097152)
os.close(fd)

single = tuple(bytes([i]) for i in range(123))
out = bytearray()
letter = 0
count = 0
for byte in data:
    if byte > 57:  # a lowercase letter starts a new pair
        if count:
            out += single[letter] * count
            count = 0
        letter = byte
    elif byte >= 48:  # a digit of the count
        count = count * 10 + byte - 48
    elif count:  # the final LF ends the last pair
        out += single[letter] * count
        count = 0
out += b"\n"

os.makedirs("/output", exist_ok=True)
fd = os.open("/output/" + name[:-3] + ".out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
view = memoryview(out)
while view:
    view = view[os.write(fd, view):]
os.close(fd)
