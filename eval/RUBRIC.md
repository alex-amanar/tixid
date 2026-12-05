# Tixid evaluation rubric

The game: per round, 4 images are generated from ONE prompt (4 seeds). One
player picks a card and describes it in one sentence; the other players must
pick that same card from the 4 using only the description. So the good rounds
are ones where:

1. **Ambiguity pays.** Each image invites more than one reading ("is that a
   bird? a machine? a bone?"). If 4 variants are near-identical, the description
   game is impossible; if they are wildly different subjects, the shared prompt
   stops meaning anything.
2. **The 4 variants are discussable siblings.** Same prompt look, but differing
   enough in composition/orientation/palette that a sentence like "the one where
   the thing leans left" actually distinguishes them.
3. **Illustrative, not photographic.** Flat/gouache/collage looks; no photoreal,
   no faces, no text in-image.

Score each round (prompt id) 1-5 on:

- **style**: does the style clause hold across all 4 variants?
- **ambiguity**: do the images stay open to interpretation, or do they collapse
  into one obvious literal reading?
- **spread**: are the 4 variants distinct enough to be told apart by words?
- **quality**: composition, no broken anatomy/artifacts, no text glitches.

Then one line of verdict per round: keep / tweak (say how) / rewrite (say how).
Also flag any round where the 4 images accidentally share an obvious "tell"
(same corner object, same crop) that makes the game trivial.
