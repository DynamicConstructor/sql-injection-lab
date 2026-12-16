# SQL Injection: Vulnerable vs Parameterized Queries

## Interactive technical simulation — start here

**[Download/open the browser simulation source](docs/simulation.html)** · [Unified five-mission workbench](https://github.com/DynamicConstructor/DynamicConstructor/blob/main/docs/index.html)

For a no-install local demo, download the HTML file (use GitHub's download/raw-file control), then open the saved file in a modern browser. Alternatively, clone this repository and open `docs/simulation.html`. GitHub's source viewer does not execute the HTML. No server, external packages, or paid CI is needed.

Select a mission, fixture tier and mode, then start. Inspect fictional evidence, answer three technical objectives, submit for automatic scoring and export a JSON report. Training/demo mode includes explanations; assessment mode withholds them until submission. Each mission also links to a separate real coding extension in its source repository. Higher tiers vary evidence parameters in this initial release; original advanced coding scenarios are still to be added.

The simulation is safe for static hosting: no real targets, live SQL execution, untrusted HTML rendering or external network requests. Intentionally vulnerable original exercises remain local-only. Browser scores are self-reported, not identity-verified or evidence of independent authorship. No personal completion is claimed.


### Employer-review enhancement: SQL regression matrix

`defense_matrix.py` compares safe bound queries to a deliberately vulnerable teaching example using temporary fictional SQLite records. Do not expose the vulnerable demonstration to the internet.

```bash
python defense_matrix.py --json
python -m unittest discover -s tests -v
```

**Walkthrough and evidence checklist:** [Employer demonstration](docs/EMPLOYER-DEMO.md). This is an educational demonstration, not a production deployment; manually reproduce the outcomes before claiming independent implementation.

**Start here:** [Technical case study](docs/CASE-STUDY.md) · [Cloud verification](docs/VALIDATION.md) · [Reproducible demonstration](docs/DEMO-EVIDENCE.md)

**Type:** Local educational security lab. **Scope:** Only the temporary in-memory SQLite database created by this repository. No external targets.

## Objective
Compare unsafe SQL string interpolation with bound parameters and demonstrate how a query changes when user-controlled input is treated as executable SQL.

## Run
Python 3.10+; no dependencies.

```bash
python lab.py
python -m unittest discover -s tests -v
python web_lab.py --port 8765
```

The optional interactive app opens at `http://127.0.0.1:8765`. Its comparison API uses a new in-memory database for each request and displays the unsafe and parameterized responses side by side. The server deliberately binds **only to loopback**. Stop it with Ctrl+C. Never expose it through port forwarding, a reverse proxy, or public hosting.

**Expanded verification:** Eleven tests include real loopback HTTP requests, controlled predicate comparisons, ordinary input equivalence, invalid syntax handling, an input-length limit, and oversized-request rejection (HTTP 414). No external website or database is contacted.

## Findings and remediation

The vulnerable demonstration builds a query by concatenating the supplied username. The controlled lab input `' OR '1'='1` changes the WHERE condition and causes additional demonstration records to match. The fixed implementation uses a `?` placeholder, treating the entire input as literal data. The automated test checks that the payload returns no rows in the fixed version.

**Risk:** In real software, SQL injection can bypass application logic or expose data, depending on privileges and query context. **Mitigation:** Parameterized queries, least-privilege database accounts, input validation for business constraints, and tests.

**Limitations:** This is a deterministic local SQLite proof-of-concept, not a penetration test of a deployed application. Capture personal execution screenshots before presenting results as personally performed.

## Architecture

```mermaid
flowchart TD
  A[Lab input] --> B{Query construction}
  B --> C[Unsafe string concatenation]
  B --> D[Safe bound parameter]
  C --> E[SQL condition altered]
  D --> F[Literal value; no matching record]
```

## Security finding — SQLI-001

| Field | Assessment |
|---|---|
| Asset | Local, temporary SQLite `users` table |
| Weakness | SQL query assembled with untrusted input |
| Reproduction | Run `python lab.py` and compare injected lookups |
| Impact in this lab | All three synthetic accounts match an injected predicate |
| Severity | Educational example; no real-world severity assigned |
| Fix | Bound query parameters, demonstrated by `safe_lookup` |
| Verification | Regression test checks injected string returns zero matches |

This is a **reproducible lab finding**, not a claim of discovering a flaw in a third-party application.

## Evidence checklist

- [ ] Run both implementations and save terminal output screenshot
- [ ] Run the tests and save passing results
- [ ] Explain why parameterization prevents the injection
- [ ] Add one original test and commit it

## GitHub summary
Local SQLite lab showing a reproducible SQL injection flaw, fixed query, and regression tests.
