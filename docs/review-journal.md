# Review Journal

I treated `obelisk` as a project where the smallest useful behavior should still be inspectable.

The local checks classify each case as `ship`, `watch`, or `hold`. That gives the project a small review vocabulary that matches its observability focus without claiming live deployment or external usage.

## Cases

- `baseline`: `span volume`, score 167, lane `ship`
- `stress`: `latency skew`, score 138, lane `watch`
- `edge`: `signal loss`, score 222, lane `ship`
- `recovery`: `incident shape`, score 128, lane `watch`
- `stale`: `span volume`, score 191, lane `ship`

## Note

The useful failure mode here is a wrong decision on a named case, not a vague style disagreement.
