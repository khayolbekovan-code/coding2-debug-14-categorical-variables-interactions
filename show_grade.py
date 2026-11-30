"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "d01f18f7cd5978d862c224c9be87f7ba"
GRADE_HASH = "c301760a30a72ac298b01c680eb706a42c06dcc8437bc72e92761262241f0360"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
