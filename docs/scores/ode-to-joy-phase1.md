# Ode to Joy — Phase 1 Arrangement

Beethoven's theme from the Ninth Symphony, cut down to exactly what Phase 1 has
taught: right hand alone, treble clef, C 5-finger position, quarter and half
notes, 4/4. Nothing in it requires a skill that has not been introduced yet.

This is one of the three melodies Phase 1 names, and it is the one worth learning
first. "Mary Had a Little Lamb" fits the position too, but it circles around three
notes; "Twinkle Twinkle" jumps a fifth in the second bar. Ode to Joy moves almost
entirely by step, which is the easiest possible motion for a hand that has never
played anything, and it is unmistakably real music from the first bar.

## Files

| File | Use |
| --- | --- |
| `ode-to-joy-phase1.pdf` | Print this. One page, large staff, US Letter. |
| `ode-to-joy-phase1.png` | Quick on-screen view. |
| `ode-to-joy-phase1.mscz` | Open in MuseScore to hear it, slow the tempo, or edit. |
| `ode-to-joy-phase1.musicxml` | Plain-text source, portable to any notation app. |
| `generate-ode-to-joy.py` | Regenerates the MusicXML; asserts the Phase 1 constraints. |

To regenerate after an edit to the generator:

```bash
python3 generate-ode-to-joy.py ode-to-joy-phase1.musicxml && mscore -o ode-to-joy-phase1.pdf ode-to-joy-phase1.musicxml
```

## Hand Position

Right hand only. Thumb on Middle C, one finger per white key up to G:

```
Finger:  1    2    3    4    5
Note:    C    D    E    F    G
```

**The hand never moves.** Every note in the piece is under a finger that is
already resting on its key from the first bar to the last. There is no reaching,
no stretching, no thumb crossing, and no looking down to find a note — the only
thing your hand does is press. This is the entire reason this arrangement exists
in this key: it converts "play the piano" into "press the right one of five keys
at the right time," which is a problem you can actually solve on day one.

## The Notes

Numbers above the staff are fingers. Numbers below are beats.

| Bar | Notes | Fingers | Count |
| --- | --- | --- | --- |
| 1 | E E F G | 3 3 4 5 | 1 2 3 4 |
| 2 | G F E D | 5 4 3 2 | 1 2 3 4 |
| 3 | C C D E | 1 1 2 3 | 1 2 3 4 |
| 4 | E D D— | 3 2 2 | 1 2 3-4 |
| 5 | E E F G | 3 3 4 5 | 1 2 3 4 |
| 6 | G F E D | 5 4 3 2 | 1 2 3 4 |
| 7 | C C D E | 1 1 2 3 | 1 2 3 4 |
| 8 | D C C— | 2 1 1 | 1 2 3-4 |

Eight bars, thirty notes, two phrases. Bars 1–3 and 5–7 are **identical** — the
two phrases differ only in their last bar, where the first ends unresolved on D
and the second comes home to C. That means there are really only four bars of new
material in the whole piece, which is worth knowing before you start: it is a
third as much work as it looks like.

The half note at the end of each phrase (the hollow notehead) is held for two
beats. Keep the finger down and keep counting — "3-4" — rather than lifting on
beat 3 and waiting in silence. Notes held to their full value is what separates
music from a series of unrelated presses, and it is a habit far easier to build
now than to repair in Phase 7.

## How to Practise It

The order matters. Phase 1 explicitly warns against reading and playing at the
same time before either is automatic, so do not sit down and attempt bar 1 from
the page.

1. **Away from the keyboard**, read the score and name the notes aloud, one bar at
   a time. No hands. You are learning to see E and think *E*, nothing more.
2. **At the keyboard, without the score**, play the melody from the table above,
   watching your hand. Fingers 3 3 4 5, 5 4 3 2, and so on. You are learning the
   physical shape of the tune.
3. **Combine them.** Score on the stand, eyes on the page, hand playing by feel.
   This is the step that feels hard, and it is the actual skill.
4. **Add counting aloud** — "1, 2, 3, 4" — from the very first slow run-through.
   Counting out loud feels absurd and is the single highest-leverage habit
   available to a beginner. Do it until the pulse is internal, then stop.
5. **Play it slowly enough to be correct.** If you are stopping to find notes, you
   are playing too fast. There is no minimum acceptable tempo in Phase 1.

Practise hands-on in short sessions. Ten focused minutes on this piece is worth
more than an hour of grinding, and the motor learning consolidates between
sessions rather than during them.

## What Was Simplified, and Why

Two deliberate departures from Beethoven, both forced by the Phase 1 rhythmic
vocabulary of whole, half, and quarter notes.

**Bars 4 and 8.** Beethoven writes a dotted quarter, an eighth, then a half note
(long–short–long, a gentle limp into the cadence). Dotted notes and eighth notes
are both Phase 2. This arrangement evens them into quarter, quarter, half, which
keeps every note of the melody and only flattens the rhythm. When Phase 2
introduces dotted notes, come back and restore the original — the score will
already be familiar, so the only new thing will be the rhythm itself, which is
exactly the one-new-skill-at-a-time structure the roadmap is built on.

**The B section is missing.** The full theme is A–A–B–A. The B section needs
eighth notes and drops to a G *below* the 5-finger position, so it breaks both
Phase 1 constraints at once. What is here is the A section played twice with its
two different endings — the part everybody actually recognises, and a complete,
satisfying eight bars that ends on the tonic rather than trailing off mid-thought.

## What This Arrangement Deliberately Does Not Have

- **No left hand.** The left hand is Phase 3, and hands together is Phase 4.
  Adding a bass line now would mean practising coordination before either hand is
  fluent alone.
- **No dynamics.** *p* and *f* are Phase 2. Play everything at a comfortable
  medium volume for now.
- **No pedal.** Phase 7. The sustain pedal would cover up exactly the legato
  problems you need to hear.
- **No metronome marking.** Phase 4. An external pulse is genuinely useful once
  two hands compete for your attention; before that, counting aloud is better,
  because it forces you to generate the pulse rather than chase one.
- **No repeat signs or first/second endings.** Both phrases are written out in
  full. Reading notation that jumps around the page is a separate skill from
  reading notes, and there is no reason to bundle them.

## Done When

- You can play all eight bars from the score, slowly, without stopping to find a
  note, counting aloud throughout.
- The half notes at the ends of bars 4 and 8 are held for a full two beats.
- Consecutive notes connect — the previous key releases as the next one is pressed
  (legato), with no gap and no overlap.
- Your hand has not moved from the C position, and you have not looked down to
  find a note.

It does not need to be fast, and it does not need to be memorised. Speed is a
Phase 2 concern and memorisation is a Phase 9 one.
