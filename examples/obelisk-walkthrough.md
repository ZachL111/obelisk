# Obelisk Walkthrough

The fixture is intentionally compact, so the review starts with the cases that pull farthest apart.

| Case | Focus | Score | Lane |
| --- | --- | ---: | --- |
| baseline | span volume | 167 | ship |
| stress | latency skew | 138 | watch |
| edge | signal loss | 222 | ship |
| recovery | incident shape | 128 | watch |
| stale | span volume | 191 | ship |

Start with `edge` and `recovery`. They create the widest contrast in this repository's fixture set, which makes them better review anchors than the middle cases.

The useful comparison is `signal loss` against `incident shape`, not the raw score alone.
