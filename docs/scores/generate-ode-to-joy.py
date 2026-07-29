#!/usr/bin/env python3
"""Generate a Phase 1 arrangement of Ode to Joy as MusicXML.

Constraints imposed by Phase 1 of the roadmap:
  - right hand only, treble clef
  - every note inside the C-G 5-finger position (thumb on Middle C)
  - quarter and half notes only (no dotted notes, no eighths -> Phase 2)
  - 4/4, key of C major
"""

# (step, octave, duration_in_quarters, finger, count_syllable)
# fingers: 1=thumb on C4 ... 5=pinky on G4
Q, H = 1, 2

MEASURES = [
    # m1  "Freu-de, schö-ner"
    [("E", 4, Q, 3, "1"), ("E", 4, Q, 3, "2"), ("F", 4, Q, 4, "3"), ("G", 4, Q, 5, "4")],
    # m2  "Göt-ter-fun-ken"
    [("G", 4, Q, 5, "1"), ("F", 4, Q, 4, "2"), ("E", 4, Q, 3, "3"), ("D", 4, Q, 2, "4")],
    # m3  "Toch-ter aus E-"
    [("C", 4, Q, 1, "1"), ("C", 4, Q, 1, "2"), ("D", 4, Q, 2, "3"), ("E", 4, Q, 3, "4")],
    # m4  "-ly-si-um"   (Beethoven: E dotted-quarter, D eighth, D half)
    [("E", 4, Q, 3, "1"), ("D", 4, Q, 2, "2"), ("D", 4, H, 2, "3-4")],
    # m5
    [("E", 4, Q, 3, "1"), ("E", 4, Q, 3, "2"), ("F", 4, Q, 4, "3"), ("G", 4, Q, 5, "4")],
    # m6
    [("G", 4, Q, 5, "1"), ("F", 4, Q, 4, "2"), ("E", 4, Q, 3, "3"), ("D", 4, Q, 2, "4")],
    # m7
    [("C", 4, Q, 1, "1"), ("C", 4, Q, 1, "2"), ("D", 4, Q, 2, "3"), ("E", 4, Q, 3, "4")],
    # m8  (Beethoven: D dotted-quarter, C eighth, C half)
    [("D", 4, Q, 2, "1"), ("C", 4, Q, 1, "2"), ("C", 4, H, 1, "3-4")],
]

TYPE = {Q: "quarter", H: "half"}


def note_xml(step, octave, dur, finger, count):
    return f"""      <note>
        <pitch>
          <step>{step}</step>
          <octave>{octave}</octave>
        </pitch>
        <duration>{dur}</duration>
        <voice>1</voice>
        <type>{TYPE[dur]}</type>
        <stem>up</stem>
        <notations>
          <technical>
            <fingering placement="above">{finger}</fingering>
          </technical>
        </notations>
        <lyric number="1" placement="below">
          <syllabic>single</syllabic>
          <text>{count}</text>
        </lyric>
      </note>
"""


def measure_xml(idx, notes):
    out = [f'    <measure number="{idx}">\n']
    if idx == 5:
        # break at the phrase, not wherever the bars happen to run out
        out.append('      <print new-system="yes"/>\n')
    if idx == 1:
        out.append("""      <attributes>
        <divisions>1</divisions>
        <key><fifths>0</fifths><mode>major</mode></key>
        <time><beats>4</beats><beat-type>4</beat-type></time>
        <clef><sign>G</sign><line>2</line></clef>
      </attributes>
      <direction placement="above">
        <direction-type>
          <words font-style="italic">Slowly, counting aloud</words>
        </direction-type>
      </direction>
      <direction placement="below">
        <direction-type>
          <words font-style="italic">legato</words>
        </direction-type>
      </direction>
""")
    for n in notes:
        out.append(note_xml(*n))
    if idx == len(MEASURES):
        out.append("""      <barline location="right">
        <bar-style>light-heavy</bar-style>
      </barline>
""")
    out.append("    </measure>\n")
    return "".join(out)


# Page geometry, in MusicXML "tenths" (40 tenths = one staff height).
# A larger staff than the engraving default, because this is read by a beginner.
MM, TENTHS = 9.0, 40          # 40 tenths = 9.0mm  ->  staff space 2.25mm
MM_PER_TENTH = MM / TENTHS
PW = round(215.9 / MM_PER_TENTH)   # US Letter, portrait
PH = round(279.4 / MM_PER_TENTH)
MARGIN = 70                        # ~15.75mm

body = "".join(measure_xml(i, m) for i, m in enumerate(MEASURES, start=1))

doc = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN"
  "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="4.0">
  <work>
    <work-title>Ode to Joy</work-title>
  </work>
  <identification>
    <creator type="composer">Ludwig van Beethoven</creator>
    <encoding>
      <software>piano roadmap</software>
      <supports element="print" attribute="new-system" type="yes" value="yes"/>
    </encoding>
  </identification>
  <defaults>
    <scaling>
      <millimeters>{MM}</millimeters>
      <tenths>{TENTHS}</tenths>
    </scaling>
    <page-layout>
      <page-height>{PH}</page-height>
      <page-width>{PW}</page-width>
      <page-margins type="both">
        <left-margin>{MARGIN}</left-margin>
        <right-margin>{MARGIN}</right-margin>
        <top-margin>{MARGIN}</top-margin>
        <bottom-margin>{MARGIN}</bottom-margin>
      </page-margins>
    </page-layout>
  </defaults>
  <credit page="1">
    <credit-type>title</credit-type>
    <credit-words default-x="{PW/2}" default-y="{PH-90}" justify="center"
      valign="top" font-size="26">Ode to Joy</credit-words>
  </credit>
  <credit page="1">
    <credit-type>subtitle</credit-type>
    <credit-words default-x="{PW/2}" default-y="{PH-145}" justify="center"
      valign="top" font-size="12" font-style="italic">Phase 1 &#8212; right hand, C 5-finger position</credit-words>
  </credit>
  <credit page="1">
    <credit-type>composer</credit-type>
    <credit-words default-x="{PW-MARGIN}" default-y="{PH-185}" justify="right"
      valign="top" font-size="11">Ludwig van Beethoven</credit-words>
  </credit>
  <credit page="1">
    <credit-words default-x="{MARGIN}" default-y="200" justify="left" valign="bottom"
      font-size="9">Thumb on Middle C, one finger per white key up to G. The hand never moves.
Numbers above the staff are fingers. Numbers below are beats &#8212; count them aloud.
Bars 4 and 8 even out Beethoven's dotted rhythm; the dotted version arrives in Phase 2.</credit-words>
  </credit>
  <part-list>
    <score-part id="P1">
      <part-name print-object="no">Piano</part-name>
      <part-abbreviation print-object="no">Pno.</part-abbreviation>
      <score-instrument id="P1-I1">
        <instrument-name>Piano</instrument-name>
      </score-instrument>
      <midi-instrument id="P1-I1">
        <midi-channel>1</midi-channel>
        <midi-program>1</midi-program>
        <volume>80</volume>
        <pan>0</pan>
      </midi-instrument>
    </score-part>
  </part-list>
  <part id="P1">
{body}  </part>
</score-partwise>
"""

import sys
open(sys.argv[1], "w").write(doc)

# sanity: every bar is exactly 4 beats, every note inside C4-G4
NAMES = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4}
for i, m in enumerate(MEASURES, 1):
    beats = sum(n[2] for n in m)
    assert beats == 4, f"measure {i} has {beats} beats"
    for step, octv, dur, finger, _ in m:
        assert octv == 4 and step in NAMES, f"measure {i}: {step}{octv} outside position"
        assert finger == NAMES[step] + 1, f"measure {i}: {step} has finger {finger}"
print(f"ok: {len(MEASURES)} bars, {sum(len(m) for m in MEASURES)} notes, all C4-G4")
