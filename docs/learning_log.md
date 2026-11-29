# Learning Log

## 2026-11-29
- Created the GitHub repo. `git clone` failed because I typed "Clinic" instead of "Clinical". Fixed by copying the URL from the Code button.
- Set up venv, Flask, pytest, selenium, flasgger.
- Wrote the first TDD test for patient registration (Red), then the code (Green).
- Problem: ModuleNotFoundError because folders were created outside `app/`. Fixed by moving files and checking the path in each editor tab.
- Problem: IndentationError because a method body had only comments.
- Problem: I pasted service code into the test file, so pytest silently collected fewer tests. Found it with `git diff`, fixed with `git restore`.
- Problem: `git push` failed with "no upstream branch". Fixed with `--set-upstream`.
- Doctor PR: added a review comment, then a revision commit (availability validation), then merged.
- Billing: Strategy pattern with a Mock payment gateway. Closed one PR, merged a v2 branch.
- Notification: Factory pattern, tested with Mock.
- Problem: I committed on `main` by mistake several times. Fixed with `git branch -f`. Lesson: check the branch name before every commit.

## 2026-11-29 to 30
- Flask app with Swagger (new tool). The Book button did nothing in the browser although all tests passed. The terminal showed a SQLite thread error. Fixed with `check_same_thread=False`.
- run.py and test_app.py disappeared when I switched branches because they were never committed.
- Added GitHub Actions CI and one Selenium test. Selenium would have caught the thread bug.
- Created a deliberate merge conflict in README.md and resolved it by keeping both versions.

## Resources I used
- Claude (AI assistant): explained TDD, patterns and Git errors quickly. Weakness: some commands were given in the wrong order, and I had to check file paths myself.
- Flasgger / Swagger docs, pytest and Selenium documentation.

## What I would do differently
- Commit after every file, and check the branch name before committing.