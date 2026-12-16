# Employer demo: parameterized SQL regression

Run `python defense_matrix.py --json` and `python -m unittest discover -s tests -v`.

**Problem:** Unsafe SQL string concatenation can cause input to be parsed as query syntax.

**Method:** For each benign or controlled malicious-input example, create a fresh in-memory SQLite database, compare the deliberately vulnerable lookup with a parameterized lookup, and report row counts or SQL syntax errors.

**Finding:** The predicate example changes the vulnerable WHERE clause but fails to change the parameterized result. This demonstrates parameter binding and an explicit regression test, not an exploited production service.

**Scope:** Fictional users, loopback-only lab, no network targets or third-party systems. Never deploy the intentionally vulnerable comparison endpoint publicly.

**Interview walkthrough:** Explain why placeholders differ from string escaping, why input allowlists do not replace parameterization, how least privileges reduce blast radius, and why a local proof of concept is not a production penetration test.

**Owner evidence:** Personally run tests and compare output, identify a case limitation, and implement or explain a new regression. Attribute AI-assisted code accurately.
