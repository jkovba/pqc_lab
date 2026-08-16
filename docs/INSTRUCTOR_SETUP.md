# Instructor setup

1. Test the Docker build before class.
2. Run the baseline and confirm `pytest -q` reports the baseline tests passing and the migration tests failing with `NotImplementedError`.
3. Copy `instructor_solution/crypto_solution.py` to a private instructor branch if desired.
4. For a student GitHub repository, remove `instructor_solution/` before publishing.
5. Keep the vulnerable service bound to `127.0.0.1` in Docker Compose.
6. Consider distributing the repository through a private course repository or LMS rather than a public repository containing the vulnerable baseline.

## Suggested student repository variants

- `pqc-lab-student`: no solution directory.
- `pqc-lab-instructor`: includes solution.
- `pqc-lab-advanced`: adds certificate challenge and an additional report requirement.
