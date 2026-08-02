# AI Notes

This file documents how AI tooling (Amazon Q Developer) was used during this assignment.

## 1. What was AI-generated vs. written by me

**AI-generated (with my direction and review):**
- Initial scaffolding of `src/models.py`, `src/storage.py`, `src/main.py` — I prompted for a minimal FastAPI project with JSON file storage and reviewed each file before accepting it.
- The `requirements.txt` version pins — I asked for specific compatible versions and verified them.
- The `README.md` structure and example curl commands.

**Written / heavily modified by me:**
- The test cases in `tests/test_api.py` — I wrote the test logic myself, particularly the edge cases (invalid amount, case-insensitive category filter, delete non-existent). The AI provided a skeleton but I rewrote most assertions and added the `autouse` fixture for cleanup.
- The `DATA_FILE` environment variable override in `storage.py` — the AI's first version hardcoded the filename, which would have caused tests to pollute real data. I identified this and added the `os.environ.get` pattern.
- The ordering of routes in `main.py` — I moved `/expenses/totals` above `/expenses/{expense_id}` after noticing FastAPI would match `totals` as an `expense_id` path parameter otherwise.

## 2. What I validated, tested, or changed

- Ran the full test suite after each file was written and fixed failures before moving on.
- Verified the `gt=0` Pydantic validator actually rejects negative and zero amounts (test `test_add_expense_invalid_amount`).
- Confirmed the 204 No Content response on delete doesn't return a body, which required removing an accidental `return` statement the AI included.
- Checked that `model_dump()` (Pydantic v2) was used instead of the deprecated `.dict()` — the AI initially used `.dict()`.
- Manually tested the `/docs` Swagger UI to confirm all schemas rendered correctly.

## 3. AI suggestions I decided not to use

- **SQLite with SQLAlchemy**: The AI suggested this as a "more production-ready" storage layer. I rejected it — the assignment explicitly says no database is required, and adding SQLAlchemy would have tripled the complexity for no benefit here.
- **A separate `router.py` file**: The AI proposed splitting routes into a FastAPI `APIRouter`. Unnecessary for four endpoints; keeping everything in `main.py` is simpler and easier to follow.
- **`python-dateutil` dependency**: Suggested for flexible date parsing. Pydantic's built-in `date` type handles ISO 8601 strings natively, so the extra dependency wasn't needed.
