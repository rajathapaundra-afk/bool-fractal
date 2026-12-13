# Bool Fractal (BFₖ)

How closely can a finite transition graph approximate a chosen Hausdorff dimension? This research code turns a target in [1, 3] into a list of active gate bits. Two checkers replay the resulting dimension bounds.

**Status** · Research draft · Internal checks only · External peer review and novelty assessment pending

> **AI disclosure.** OpenAI ChatGPT and Codex contributed substantially to the mathematical constructions, proof drafts, literature search, software, tests and documentation. Both checkers share that development history. Passing tests provide computational evidence. Human mathematical review is still needed. [Read the disclosure](AI_DISCLOSURE.md).

[Manuscript (LaTeX)](BFk.tex) · [Catatan penelaah dalam bahasa Indonesia](REVIEW.id.md) · [How to contribute](CONTRIBUTING.md)

## Try a target

Use Python 3.10 or newer from the repository root. The scripts use only the standard library.

```sh
python -B density.py 2.5 --ambient 3 --epsilon 1e-9 --out target.json
python -B verify_density.py target.json
```

For this example the generator selects k = 8 and 155 active bits. The certificate encloses the dimension within 4.27 × 10⁻¹⁴ of 2.5. The JSON stores exact fractions as strings. The printed summary rounds for display.

The list `active_bits` encodes the graph with the entrance open. Remove index 3 (the fourth bit, counting from zero) and only a self-loop remains reachable from the root. The dimension of the loop closure then equals one. Each target needs its own background mask.

## Reproduce the checks

```sh
python -B example.py
python -B test_density.py
python -B verify_density.py
python -B matrix_audit.py
```

| File | What it checks |
| --- | --- |
| [example.py](example.py) | The three-digit example on page 2 |
| [test_density.py](test_density.py) | 777 constructions, 11 regenerated cases and four negative controls |
| [verify_density.py](verify_density.py) | Directed bounds using a positive test vector |
| [matrix_audit.py](matrix_audit.py) | Reachability, rotation witnesses and rational elimination on all reachable states, plus five negative controls |

The checkers target this construction and its certificate format. [gates8.json](gates8.json) contains ten cases and [fine8.json](fine8.json) one higher-precision case. Use `tectonic BFk.tex` to build the draft locally. Tectonic may download TeX components on first use.

## Scope

The result concerns the ideal closure of loop centerlines. A finite drawing has different dimension properties. Density across increasing state budgets allows arbitrary approximation. It does not give exact representations of all real numbers or establish priority. The [review notes](REVIEW.id.md) discuss prior work and open questions.

This repository contains the Phase 9 research draft and its reproducibility code. The Fractal Studio application and its assets are outside this release.

## Reuse and attribution

- Python source, tests and automation use the [MIT License](LICENSE).
- Original manuscript including its LaTeX source, documentation and bundled JSON data use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Credit **rajathapaundra-afk and Bool Fractal contributors**, identify the source revision, link the [license](https://creativecommons.org/licenses/by/4.0/) and indicate changes.
- Third-party papers retain their own terms. References link to the originals.

See [CITATION.cff](CITATION.cff) for citation metadata. For an academic citation, include the exact Git revision used.

[Local packaging and future GitHub publication guide (Indonesian)](GITHUB.id.md)
