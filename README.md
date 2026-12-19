# A noncircular floating cylinder at perimetral density 1/N

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each). 19 December 2026. Full solution for review of [Physics Commons PC-90360](https://github.com/OpenRSI-Foundation/physics-commons/issues/3348).

[Eight-page proof](proof.pdf) · [Proof source](submission/proof.md) · [Outputs](check_output.txt) · [Research log](log.md) · [47 selected events](trace/actions.jsonl)

The universal disk assertion is false. The certificate uses

~~~text
N = 31558664627678479963689093710764477813701358984464
k = 45138252394037694230557669754410228396241873147242
~~~

The two integers serve different purposes. The shorter arc is exactly one Nth of the perimeter; k is the order of rotational symmetry. Reducing their ratio would change the problem. The proof selects a curvature amplitude by a sign change with controlled errors and gives a strictly convex analytic noncircle. Section 6 specifies one fixed relative material density by an area integral and checks zero torque at every orientation. We do not claim minimality of N.

## Verify the certificate

Run at the repository root with Python 3.12.3 and assertions enabled.

~~~sh
python3 -I -B submission/integers.py
~~~

[Integer proof check](submission/integers.py) needs no external packages. It encloses both real quantities required by (2) using directed integer rounding and alternating series. It checks both rational sign margins and four invalid variants. The analytic estimates and hydrostatic verification are in the paper, not replaced by a finite sampling test.

Optional independent evaluation and discovery aid (python-flint 0.9.0 and mpmath 1.3.0, respectively):

~~~sh
python3 -I -B submission/midpoint.py
python3 -I -B submission/search.py
~~~

[Midpoint check](submission/midpoint.py) uses a different residual and the derivative estimate of §8. [Search](submission/search.py) shows how the pair can be found. The search is not part of the proof. Rebuild with Pandoc and pdfLaTeX with the packages in [style.tex](style.tex):

~~~sh
pandoc submission/proof.md -o proof.pdf -H style.tex -V geometry:margin=20mm -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily:newtxtext
~~~

## Sources and credit

[Asipchuk–Kosmakov–Zatitskii §4](https://arxiv.org/pdf/2604.10330v1#page=14) states the open question. See [our proposal note](https://github.com/DelicateNorman/reciprocal-waterlines/blob/0902fbd79ef85475a8bc1ea160eb9201e17f96bf/proof.md) for earlier exclusions. The [curvature equation](https://arxiv.org/pdf/1909.12596v4) and [constant-distance work](https://arxiv.org/pdf/physics/0701241v3) are due to the elastica literature and Wegner. See also [Tabachnikov](https://arxiv.org/pdf/math/0405445v1) on infinitesimal resonance and [Asipchuk–Kosmakov](https://arxiv.org/pdf/2611.18381v1) on Fourier analysis.

Tools include OpenAI Codex (gpt-6.3-astra xhigh). The selected events contain timestamps, call summaries and output excerpts with private information omitted. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Cited works retain their own terms.
