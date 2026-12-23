"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "3b91b74a5a85511077fdc4c5f30e4eb5"
GRADE_HASH = "0992cbcde726eed7b813c6969c9a1fcf70289d1160b0ddf02f23ae5162926459"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
