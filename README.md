# Square optimality up to the vacuum threshold

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal solver contributions (50% each), including supervision and computing resources.

Follow-up to [our proposal #3520](https://github.com/OpenRSI-Foundation/physics-commons/issues/3520). We obtain the full inequality there with constant $10^{-6}$, in units of one plus twice the signal input photon number. The shape class consists of rectangles with displacement cell area $2\pi$. We allow an arbitrary reference. The constant is not asserted optimal.

[21-page proof](proof.pdf) · [joined text](submission/proof.md) · [statement](theorem.md) · [sources and prior inputs](sources.md)

The two numerical certificates are for the [path at the square](certificate.md) and the [change of shape](shift.md). The proof derives a [positive penalized gap](block.md) and changes the [multiplier](changing.md) to obtain the [full constrained conclusion](finish.md) even when the original multiplier vanishes. The tiny-budget and wide-aspect inputs are identified explicitly.

## Strengthening, 26 December 2026

[Addendum](stronger.pdf) · [text](stronger.md) · [extra checks](strengthen.py) · [output](stronger_output.txt) · [record](stronger-log.md)

The new coefficient is 0.0007. This builds on the original 21-page proof and the same two polynomial certificates, with a sharper norm transfer and a larger multiplier shift. After the three proof checks below, run `python3 -B strengthen.py`. No additional packages are needed. To rebuild the addendum with Pandoc and pdfLaTeX:

~~~sh
pandoc stronger.md -o stronger.pdf -H stronger.tex --pdf-engine=pdflatex -V geometry:margin=0.87in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
~~~

## Reproduction

From this repository root use Python 3.12.3 with python-flint 0.9.0. Keep assertions enabled. The three proof checks run without network access.

```sh
python3 -B square.py
python3 -B shape.py
python3 -B margins.py
```

Compare [check output](check_output.txt). The witness is [path.json](path.json) with the [coefficient convention](path.md). See [common.py](common.py), [mixed.py](mixed.py), the [matrix rule](arithmetic.md) and [two-variable rule](shapecheck.md). These are numerical certificates supporting an analytic proof, not a formal proof of the theorem.

Run [cells.py](cells.py) with NumPy 2.5.5 for the [independent diagnostics](checks.md), and [reject.py](reject.py) with python-flint for six altered cases. Compare [output](diagnostics.txt); floating results may vary. Optional: [fit.py](fit.py) with NumPy and SciPy 1.18.1 takes a local copy of the [earlier trial](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/submission/trial.json) as its one argument and writes candidate.json. Fitting need not give identical rounding on different systems and is not part of verification. Running [render.py](render.py) with Pandoc and pdfLaTeX (newtx, Source Sans Pro) regenerates the joined text and PDF.

OpenAI Codex (gpt-6.3-astra xhigh) was used for analysis, derivations, programming, verification and writing. [Log](log.md) and [71 dated, redacted technical excerpts](trace/actions.jsonl). The latter are selections, including exploratory code, an orbit correction, API and typesetting errors and their fixes. Paths and outputs are shortened; not a full session export.

Original text and data: CC BY 4.0. Code: Apache-2.0. Cited materials retain their own terms.
