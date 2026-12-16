# Notes

Bounty: `u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d`
(Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe).
Gate: `/output/entry.txt` must be UTF-8 text of 1-800 characters.

## Formulation choices

- Pyramid follows the judge brief exactly: citrus + mint on top,
  ginger + grapefruit in the heart, cedarwood + sandalwood + incense
  anchoring the base. Grapefruit sits in the heart, not the top,
  because the brief puts it there.
- Weights: top 1.3g, heart 1.5g, base 2.6g; oils total 5.4g.
  Base is 48% of the concentrate, so the woody Bleu character lasts
  after the citrus opening fades. Mint (0.3g) and ginger (0.5g) are
  kept low because both dominate a blend quickly; incense (0.5g)
  gives the smoky edge without turning ashy.
- 5.4g oils + 24.6g of 96% perfumer's alcohol = 30.0g at exactly
  18% concentration, a realistic parfum strength. Every weight is a
  multiple of 0.1g, measurable on a common kitchen scale.
- Mixing order is base, heart, top last: the most volatile notes go
  in last and spend the least time exposed to air. Alcohol goes in
  slowly, away from the stove (it is flammable), then the blend is
  bottled in dark glass and labelled with the date.
- Maceration: two weeks in a cool dark cupboard, shaken daily for
  the first week, then a two-day rest before first use. The recipe
  notes it keeps smoothing over a month, which sets honest
  expectations for a home blend.
- Safety note ends the recipe as required: a 24-hour inner-elbow
  patch test with clear stop signs (sting, itch, redness), plus a
  warning to keep sprayed skin out of strong sun because lemon and
  grapefruit oils can be phototoxic.

## Revision pass

First draft was 746 characters. The revision added the alcohol
strength (96%), the away-from-the-stove caution, labelling with the
date, and an explicit "Bleu-inspired" opening, then trimmed wording
elsewhere to land at 789 characters (790 with the trailing newline),
inside the 800-character gate with the sums still exact.

## Verification

`main.py` re-checks the arithmetic and the character limit on every
run and refuses to write if either drifts. Output was generated
twice into separate directories and confirmed byte-identical.
