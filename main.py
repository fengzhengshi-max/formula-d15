#!/usr/bin/env python3
"""Write one reusable AI image formula: same face, style and light.

The entry is a single tight text (gate: 1-1000 chars). Two clauses are
locked verbatim; only the braced slots may change between scenes.
"""
import os

FORMULA = """SAME FACE: Mara Vale, 34
FACE-LOCK (verbatim): long oval face,high cheekbones,wide-set almond hazel eyes,thick straight brows,narrow nose,full lower lip,left-jaw mole,warm olive skin,visible pores,centre-part black jaw bob,no fringe.
STYLE+LIGHT-LOCK (verbatim): matte gouache,dry-brush grain;only ink-teal/ochre/rust/cream;warm 3200K key left 45°,teal rim right,deep shadow,high contrast;no gradient/neon/pastel/gloss.
TEMPLATE: FACE+STYLE+LIGHT+{scene=rainy bookshop}{pose=3/4,chin level}{wardrobe=rust coat}{camera=50mm waist-up,eye-level};braces only. Negative:other/younger woman,beauty filter,glossy 3D,extra fingers,text.
3 SCENES (locks verbatim):1 rainy bookshop,rust coat,umbrella.2 dawn rooftop garden,teal shirt,watering can.3 night train,ochre scarf,book in lap.
CHECK any NO=regenerate: left-jaw mole? eye-spacing/brows/nose/lips/bob unchanged? warm key left,teal rim right? only 4 colours? matte,not glossy? 5 fingers,no text?
REUSE: new FACE-LOCK,same rest;holds for any character.
"""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
