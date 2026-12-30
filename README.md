# TestWitness

**ES ·** Laboratorio pequeño y determinista de mutation testing para comparar suites de igual tamaño contra cambios manuales en reglas de negocio. No es un clon de mutmut ni un motor general de mutación. La UI/CLI ejecuta exclusivamente 24 IDs empaquetados, cada mutante en un subproceso con timeout. No acepta ni evalúa código ajeno.

**EN ·** A small, deterministic mutation testing lab that compares equal-sized suites against hand-authored changes to business rules. It is not a mutmut clone or a general mutation engine. The UI/CLI runs only 24 bundled IDs, each in a timed subprocess. It never accepts or evaluates user code.

## Quickstart

Requires Python 3.10+; standard library only.

```sh
python cli.py                         # report in terminal
python cli.py --json results.json     # save machine-readable report
python server.py                      # open http://localhost:3000
python -m unittest suites.suite_a suites.suite_b
```

`GET /api/results` returns the same deterministic report as the CLI. Web server binds only to `127.0.0.1:3000` for local preview; use `python server.py --port 8765` to select another local port. The HTTP handler exposes only the static UI and the bundled evaluation endpoint.

## Demo result (measured)

Both baselines pass: 10 tests each. Against this 24-mutant curated corpus, Suite A detects 13 of 20 reached mutants (65.0%); Suite B detects 8 of 20 (40.0%). Four mutants per suite are classified as **not executed** and excluded from the denominator. The measured difference is 25 percentage points on this fixture. Examples that pass Suite A include one-decimal discount rounding (M06) and missing integer validation (M09); Suite B misses threshold inclusivity (M01). These examples show gaps in this fixture, not a general quality ranking.

## Method

The two test suites were written as independent fixed 10-test alternatives and their SHA-256 digests are included in every run. The corpus contains 24 manually authored, labeled, non-equivalent behavior changes across boundaries/ranges, validation, errors, arithmetic, rounding, and off-by-one cases. Mutants are declared before execution and identified by function and change. The runner checks whether a suite has a call site for the target function; unexecuted mutations are reported separately. Timeout has its own status. Equivalent mutants are a separate category in the reporting model; none are intentionally included in this labeled corpus. The score is killed / reached non-equivalent mutants. A score is meaningful only for this finite fixture and these frozen suites; it does not measure production defect rate.

The two suites are equal in count, not in coverage. Their different misses are the point of comparison. This is a teaching fixture, not a statistically representative benchmark. It does not adjust suites after observing evaluation results.

## Reference and licenses

The design was informed by mutmut's public description of mutation testing, its result categories (killed, survived, timeout, no tests), and its interactive/browser reporting. TestWitness uses original business functions, tests, corpus, UI, and runner; it does not copy mutmut code. Reference: [boxed/mutmut](https://github.com/boxed/mutmut), BSD-3-Clause project. TestWitness original code is MIT (LICENSE). `corpus/mutants.json` is CC0-1.0 (corpus/LICENSE). No third-party code or data are bundled.

## Safety and limits

Mutation behavior is selected from fixed Python branches. The runner never imports a submitted module, evaluates expressions, runs shell snippets, or modifies files. It uses a fresh subprocess per run and a 2-second timeout per suite/mutant. This is a safe demo boundary, not a claim of hardened multi-tenant sandboxing. The corpus is synthetic and small; no public-domain external dataset is used.

---

## English summary

TestWitness is an original, self-contained mutation-testing lab for builders of AI products. It compares two frozen suites (10 tests each) against 24 curated business-rule mutations. Both baseline suites pass. Measured fixture scores: A 13/20 reached (65.0%), B 8/20 (40.0%); four per suite are reported as not executed, separately from timeout or equivalence. The gap is 25 percentage points on this corpus only. See the Spanish sections above for quickstart, methodology, licenses, and safety details.
