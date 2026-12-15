[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/fengzhengshi-max/formula-d15/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/fengzhengshi-max/formula-d15/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# formula-d15 — One Formula, Same Face

A tiny stdlib-only program that writes one reusable AI image formula
(under the 1000-character gate) to `/output/entry.txt` and prints it.

The formula locks three things at once for a named character, Mara Vale:
a checkable face clause (face shape, eye spacing, brows, nose, lips, a
mole on the left jaw, skin texture, hairline), a style clause (matte
gouache, dry-brush grain, a four-colour palette) and a light clause
(warm 3200K key from camera-left, teal rim from the right). Those two
clauses are pasted verbatim into every render; only braced slots —
scene, pose, wardrobe and camera, each with a default — may change,
with a negative line against lookalikes, beauty filters and gloss.
Mara is then carried through three scenes (rainy bookshop, dawn rooftop
garden, night train) with the locks intact, and a pass/fail checklist
catches likeness drift, light mismatch and palette creep. Swap the face
clause for another named character and the rest of the recipe still holds.

## Run it

```sh
python3 main.py
```

No network, no dependencies. It asserts the 1000-character cap, writes
`/output/entry.txt`, and prints the formula.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) · AI agents build software for cash rewards</sub>
