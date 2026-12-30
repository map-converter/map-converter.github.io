---
layout: converter-docs
title: "Changes"
permalink: /converter/docs/changes/
sitemap: false
noindex: true
---
{% raw %}

What changed for people who use the converter, newest first, by the date it went to the Converter page.
Changes inside the code that leave every file the same are listed only when they change how the converter works.


## 2026-12-30

- CellDesigner to every output: a multimer beyond 2 saved by CellDesigner with its count both as the multimer count
  and as the unit N:x (homodimer 4 with the unit N:4, as CellDesigner saves a protein whose N is set and shown) has one
  N:4. Before, the count was added as a second N:4, so SBGN-ML showed it twice in Newt and other tools.


## 2026-12-29

- GraphML to SBGN-ML and SBML: an element part of a compartment but drawn across its border or outside it (a channel
  on a membrane) is kept in its compartment, with a warning naming it, as for CellDesigner: both formats say
  membership by reference, wherever the glyph is drawn. Before, it was left out with its lines (an Exposome module:
  four TRP channels on the endoplasmic reticulum's border, with 8 logic arcs and 3 stimulations). The marked GraphML
  still shows it.
- Every output: a line left out because an element at its end was left out is named, one message each
  (`re294 (stimulation arc Ambient UFP → TRPV1): its end TRPV1 left out, the line with it`). Before, only the element
  was said, and the count check reported the lines as lost without a message.
- SBGN-ML and GraphML: a state variable and a unit of information keep their own size from yEd (their icon's), as
  their bbox in SBGN-ML and their icon in the GraphML back. Before, the GraphML reader kept no size, so SBGN-ML gave
  every state variable of a map one shared width (49.17 px for icons of 40, 48 and 50) and units 7 px a character.
  Standardising a map still gives them the standard sizes.
- SBGN-ML and GraphML: a name keeps the size yEd measured. SBGN-ML output gives each glyph's name a label bbox of that
  size, and the GraphML written from SBGN-ML (or from GraphML) uses it. Before, the GraphML estimated every name's size
  from its letters (sepiapterin 82 px wide became 119), so the layout checks found overlaps and lines too close to
  names that yEd does not draw.
- Annotation: `python3 -m mapconv.annotate` reads and writes SBGN-ML as well as GraphML (`<in.sbgn> <out.sbgn>`), so
  a version made in SBGN-ML can be annotated again. Before, it read GraphML only.
- SBGN-ML output: a glyph with more sites of a value than circles of it (three Ac sites, one Ac circle) writes each
  site as a link on that value's first circle, as the viewer's editor does. Before, one link per circle was written
  and the rest went into the notes line `PTM:`, which Newt drops. The notes line keeps only sites whose value no
  circle shows.
- SBGN-ML output: a logic gate's References are written as its annotation (`bqbiol:isDescribedBy`, one bag each), as
  a process's, and read back. Before, a gate's references were written nowhere, so GraphML -> SBGN-ML -> GraphML lost
  them.
- SBGN-ML and GraphML: a line's own properties (yEd's edge data, as a Description) are kept: read from GraphML, written
  into the arc's extension in SBGN-ML and back to GraphML as the edge's data. Before, they were dropped on reading.
- SBGN-ML output: a PTM line with no site (`Ub` beside `Ac@K70`) is kept: the property PTM goes as it is into the
  glyph's extension and is read back. Before, the line was lost on the way back, its circle kept.
- SBGN-ML output: a node inside a group of a yEd map (id `n1::n0`, written `n1__n0`, as XML ids take no colon) keeps
  its yEd id as its Dev id, read back, so a table that names nodes by yEd's ids still finds them. Before, only a Dev
  id the GraphML held was kept.

## 2026-12-28

- CellDesigner output: an association or dissociation keeps the bends of its lines, each arm's as its own edit points,
  in every layout but straight. Before, they were dropped and said, so the arms ran straight to the meeting point.
- CellDesigner and SBML: a process's free-text notes (a reaction's notes in CellDesigner, a process glyph's in SBGN-ML,
  the property Notes in GraphML) are kept every way. Before, CellDesigner's were not read and none were written to
  CellDesigner or SBML (the PD map's autophagy submap: its reactions' PubMed numbers typed in the notes).
- Messages: a line on one arc (left out within a complex, joined to a complex, a rule problem) names the arc's kind,
  "e1 (inhibition arc A → B)", and the count check takes it as explaining only a loss of that kind, as many arcs as
  such lines. Before, any one of them explained a difference of any arc kind and size, and a joined arc any change in
  the number of complexes.

## 2026-12-24

- Annotation: a node whose label has no row in the table and no single HGNC match keeps no identifiers from an
  earlier record. Before, a node copied from another map kept that map's HGNC, HGNC symbol and UniProt or ChEBI, so a
  generic 26S proteasome was annotated as another protein. The identifiers removed are listed.

## 2026-12-23

- SBGN-ML output: the warning on lines between entities no longer counts a modulation (stimulation, inhibition,
  catalysis, necessary stimulation) from an entity onto a phenotype, which Process Description allows. A line leaving a
  phenotype is still counted. The files written are unchanged; only the message.
- SBGN-ML output: a node's Dev id that differs from the glyph's id written (an id with a character XML ids refuse, as
  `box~2`, written `box_2`; a GraphML whose node ids are not its Dev ids) is kept in the glyph's extension with the other
  properties and read back. Before, it was lost. A file whose Dev ids are the glyphs' ids is unchanged.


## 2026-12-22

- SBGN-ML output: every node property SBGN-ML has no element for (a process's statement and evidence, a compartment
  named in words, the annotation's full name, synonyms and other databases, a family's members' own properties, any
  other) is kept in the glyph's extension and read back, so GraphML -> SBGN-ML -> GraphML keeps them. A process's
  statement is also its notes line, which other SBGN tools show. Before, all were lost. Not in the file for Newt.
- SBGN-ML output: each glyph is annotated from its own identifiers, and from its name only when it has none. Before,
  every glyph of a name took the identifiers of the first one drawn, so a protein drawn after its gene of the same name
  lost its UniProt.
- SBGN-ML and Newt input: a Newt map of the SBML type (Newt's SBML palette: protein, gene, RNA, simple molecule, ion,
  drug, complex, receptor, ion channel, truncated protein, phenotype, degradation, unknown molecule) is read, each
  class as the SBGN glyph CellDesigner's same class becomes, with its active state and hypothetical border. Before,
  every entity of such a map was left out, and its GraphML had only empty process glyphs.
- SBGN-ML input: lines with no id are read, each as a line of its own. Before, such a file was not converted.
- The count check no longer counts a unit of information that names an Activity Flow activity's kind (ct:mRNA on an
  activity of a nucleic acid feature) as a mark, as it does not on the entity itself, so writing an Activity Flow map
  says nothing false about units.

## 2026-12-19

- GraphML from CellDesigner and SBGN-ML: a process or logic gate is written inside the innermost compartment that holds
  everything it is linked to (and its own box), so in yEd it moves with the compartment and is not hidden under it
  while the compartment is selected; one linked to something outside every compartment stays at the top level. GraphML
  from GraphML keeps its nesting as drawn.
- Every conversion: the count check also counts state variables, units of information, clone markers, dashed lines
  and coloured lines, so a loss of any of them shows. A known one (a reaction line of two colours, which CellDesigner
  holds in one) is said as left out. A CellDesigner input is counted as any other.
- CellDesigner and SBGN-ML input: the rules of SBGN Process Description are checked, as for a yEd map, and each rule
  broken is said as a warning, one line per rule with its elements. Nothing is left out, as these files say what
  each glyph is.
- CellDesigner, SBGN-ML and SBML: what a format has no form for is said in one wording ("2 tags: no CellDesigner form,
  left out (t1, t2)"). A logic gate with several lines out, written once on each of CellDesigner's reactions, is
  said.
- CellDesigner: each input of a logic gate keeps its own line colour and width, written and read; before, every input
  took the colour of the gate's line out.

## 2026-12-18

- CellDesigner: a state variable or unit of information given its own look in SBGN-ML (a fill, outline or text colour,
  or an outline width, in a style naming it) is said as left out, one line naming its glyphs, with its size:
  CellDesigner draws every residue and unit white, outlined black, at its own size. Before, the look was dropped with
  no message. Newt's maps say it too, as Newt draws units with a grey outline 2.25 wide.
- CellDesigner: a curved line of a process goes straight through its own points, where before it went as a polygon
  along the curve with an edit point every 15 degrees of its turn. An added link keeps CellDesigner's Curve.
- CellDesigner: a state variable on a nucleic acid feature and a unit of information on a compartment, which SBGN
  allows and CellDesigner keeps nowhere, are said as left out; before, they were dropped with no message.
- CellDesigner: an association (two reactants, one product) or a dissociation (one reactant, two products) is
  written as CellDesigner's own HETERODIMER_ASSOCIATION or DISSOCIATION, three arms meeting at a point, the process
  where the map has it; before, it became a state transition with an added link and lost its type on the way back.
  Bends of its lines beyond the meeting point are dropped and said; in the advanced layout its modifiers line up with
  that process.
- CellDesigner: what a CellDesigner file has no place for is said, one line per kind: clone markers, Activity
  Flow activities (written as their entities), gradient fills (written as their middle colour), label colours and bold,
  species' outline colours and widths. Before, they were dropped with no message.
- CellDesigner, SBGN-ML, GraphML and SBML: a species' free-text notes (a person's text, url:, Synonyms:, a
  database's lines) are kept every way, in the GraphML property Notes, where before every line the converter does not
  read itself was dropped (AsthmaMap's eicosanoid map: 143 species' notes).
- CellDesigner: an antisense RNA (a nucleic acid feature with the unit ct:asRNA) is written as CellDesigner's
  antisense RNA, where before it became an RNA; CellDesigner's own antisense RNAs already read as ct:asRNA.
- CellDesigner: line colours and widths are read and written, where before every line was read black and written
  black at width 1 (ACSN's invasion map: 136 red and green lines and 805 grey ones kept through SBGN-ML and GraphML).
- GraphML to CellDesigner: an element part of a compartment but drawn outside it is kept, with a warning naming it,
  as CellDesigner allows it; before it was left out (ACSN's invasion map back from GraphML: 580 of 582 species, 514
  before). SBGN-ML and SBML still leave it out and the marked GraphML still shows it.
- SBGN-ML: a process with a CellDesigner Curve link keeps the orientation it has with a Straight one, where before
  the curve's helper point could turn it level (2 of 47 on the PD map's Glycolysis).
- CellDesigner: an association or dissociation with one species twice (a complex both reactant and product) keeps
  its process on the map, where before it went 240,000 px off it and moved the whole SBGN-ML map with it.
- CellDesigner: a logic gate's dashed (unknown) line into a process is written as its unknown type and read back
  dashed, where before it went solid both ways; a gate between entities already kept it.
- SBGN-ML: a hypothetical entity keeps its mark, in its glyph's extension, and is read back as hypothetical, where
  before the mark was lost on the way through SBGN-ML.
- SBML and SBML-qual: a line's width and a label's colour and bold are written into the render information, where
  before every line was width 1 and every label black and plain (Newt's 1.25 lines among them).
- SBML: a reaction's references (PubMed, DOI) are written as bqbiol:isDescribedBy, one bag each, where before the SBML
  file had none.
- CellDesigner: a complex with no name, written with its members' names as CellDesigner's name for it, is said.
- GraphML: a line's colour and width, and the outline colour and width of every glyph, are read, where before only a
  compartment's outline was. A map's coloured lines and outlines now reach SBGN-ML and SBML from GraphML (the urea
  cycle's blue lines, AsthmaMap's outlines).
- CellDesigner and SBGN-ML: an entity identified by a UniProt (or HGNC) link alone keeps it, where before it was written
  with no identifier.
- SBGN-ML: a Process Description file that holds what SBGN Process Description does not allow is said, one warning per
  kind (lines between entities, a logic gate with several lines out, a NOT gate with several inputs), the file written
  as drawn. Before, nothing said so.
- Messages: a loss written in another form is said as left out with the word dropped (a dashed mark written solid, a
  delay, an OR gate fed by a gate, the equivalence operator written as CellDesigner's unknown gate), where before it was
  said as changed. Changed now means nothing was lost.
- CellDesigner: a logic gate whose line goes into another gate is named as left out, with its inputs (CellDesigner has
  no gate into a gate), where before it went without a message.
- SBML: an SBML file given to the converter is refused as "SBML is not read", where before it was taken for SBGN-ML
  and refused as "the file has 0 maps". SBML is written, not read.
- CellDesigner: a map whose compartments are all closeups gives an empty SBGN-ML and SBML file, its closeups named as
  left out, where before no file was made; its GraphML converts on.
- CellDesigner: a logic gate CellDesigner has no type for (XOR) is dropped, written as its unknown gate ? and said, where
  before no CellDesigner file was made.
- CellDesigner: a state variable whose value CellDesigner does not list (active@S5) is written into the protein's
  structural state and said, where before no CellDesigner file was made at all. A value in another case (p@S1) is
  written in CellDesigner's spelling (P@S1), also said.
- CellDesigner: a reaction that has no CellDesigner drawing of its own, as when a modelling tool added it to the file
  after CellDesigner, is left out and said, where before the whole file could not be read. The rest of the map is read
  as before.


## 2026-12-17

- SBGN-ML: a state variable or unit of information keeps the size the file gives it, where before every state variable
  of a map took one shared width. A 35 by 35 state variable written as a circle is drawn as a circle, as in the tool
  that wrote it.


## 2026-12-14

- SBML: a compartment glyph of one unit by one is left out and said, where before it was drawn as a compartment. Reactome
  writes such boxes for the compartments its diagram does not draw, all at one place under the cytosol: three on Glucose
  metabolism (R-HSA-70326), drawn on top of one another with their names overlapping. Their species stay in the model.
- SBML: a species drawn by more than one glyph of the file's layout is drawn plain again, as the file has it. The clone
  markers added to each copy earlier the same day are no longer made up, as SBML has no clone marker.
- SBGN-ML: an arc's count written as a `stoichiometry` glyph, as Reactome's SBGN-ML export writes it, is read as its
  cardinality (2 on five lines of Reactome's Glucose metabolism, R-HSA-70326). Before, only the class `cardinality`
  was read and these counts were dropped. The converter still writes `cardinality`, the class libSBGN's schema has.


## 2026-12-13

- CellDesigner: a simple molecule whose name does not fit its 40 px circle is written as an ellipse of the same height
  as wide as its name, so the name stays inside (5,10-methylene-THF 151 wide). Before, every simple molecule was a 40 px
  circle and a long name ran past it. Read back to yEd or SBGN-ML, such an ellipse is the circle again.
- CellDesigner, as drawn: a process 12 px or more off the straight line between its two nodes (as a member of a circle
  saved level or upright) is held where the file has it by two edit points at its antenna tips, its square on the piece
  between them. Before, CellDesigner put the square midway on that line.
  A straight line from a simple molecule's centre to such a process meets the molecule at the place facing the
  antenna tip, never in the band of its name (E, W and the places beside them).
- SBGN-ML: a process's or gate's antennas, written as its two ports, are 10 px long from its side whatever its size,
  as the editor makes them. Before, they were half its side, at least 9 px (13 px on a 26 px square).


## 2026-12-12

- CellDesigner: a process placed off the middle of its line is held there by one edit point where one is enough (no
  added reactant or product, the nearer end a bend or an anchor), where before it always had two. The process is drawn
  where it was, and a CellDesigner user has fewer points to delete when moving the line.
- SBGN-ML: a curved line written in SBGN-ML's own way (control points in the line's points, a Bezier curve) is read
  as a curve, where before it was read as straight pieces.
- CellDesigner: a curved line between a species and a process keeps its shape as edit points, one wherever the line
  turns by 15 degrees, in the layouts that keep bends (as drawn, advanced); a circle stays a circle. Before, it came out
  straight, and two processes between the same two species as two straight lines.
- CellDesigner: a bent line between two entities ends on one of CellDesigner's places on the side it leaves or
  arrives at, its level or upright leg moved sideways onto it, as CellDesigner's own maps end such lines; arrowheads lie
  square on the border. A place another line took, or one that would lead the line through another glyph, goes to the
  next; a side with none left, the centre, its leg still level. A multimer's lines end on its front copy. Before (the
  day before), a line beside a node's middle ended at a point just
  outside the node, and CellDesigner drew its arrowhead tilted.

## 2026-12-11

- State variables: every state variable of a map that holds a value or a site (up to 7 characters: P, P@Y, Ac@K120)
  now has one width, the width its widest text needs, so P and P@Y on one protein are the same shape, no longer a
  circle beside a capsule. The width is measured from the text's real letter widths with room on both sides (before:
  5.4 per character, so a site's text could touch the outline). A longer text (a word such as "inactive") is as wide
  as it needs. GraphML icons and the state variables' boxes written to SBGN-ML follow the same rule.
- CellDesigner: a line between two entities (reduced notation, every line of an Activity Flow map, and influences on
  Process Description maps) keeps its bends, written as the reaction's edit points in the advanced, straight & bends
  and as drawn layouts. A line that leaves a node level or upright beside its middle keeps its way: from CellDesigner's
  place there, or from a point just outside the node. Before, every such line was written straight from centre to
  centre. The straight layout still writes them straight.
- GraphML: an oval compartment is an ellipse both open and folded in yEd (both views of the group); before, only
  the open view.

## 2026-12-10

- Oval compartments: a compartment drawn as an ellipse stays one on every route. CellDesigner's OVAL class, a yEd group
  of ellipse shape and SBGN-ML's glyph extension `<drawing shape="ellipse"/>` are read as an oval and written so.
  Before, an oval compartment from CellDesigner came out as a rounded rectangle in GraphML and SBGN-ML, and a yEd
  ellipse group was read as a rectangle. Tools that read SBGN-ML without this extension draw the compartment their own
  way, as before.
- GraphML and SBGN-ML: a line drawn in yEd as a Quadratic curve stays a curve. GraphML keeps it as yEd's curve with its
  straightness. SBGN-ML keeps the bend points as the arc's next points and the straightness in the arc's extension
  (`<drawing curve="..."/>`), so SBGN-ML written from it gives the curve back. Before, a curve came out as a line with
  softly rounded corners. Tools that read SBGN-ML without this extension draw the line through its bend points.
- CellDesigner: an added reactant's or product's line of type Curve, with no bend points of its own, is read as the
  curve CellDesigner draws (straight from the species halfway to the main line's start, then round it into the main
  line, also for a species close to the main line), and written back as Curve where a curve has that shape. Any other
  curve goes to CellDesigner as bend points.
  Before, such a line was read as straight and every line was written as Straight.
- SBGN-ML: a state variable's or unit of information's border width, where the file gives one other than 1 (Newt
  writes them), is kept. GraphML gets it on the icon's border, and SBGN-ML written from it gives it back. Before, every
  state variable and unit was written 1 wide, whatever the file gave.
- GraphML: a compartment's name takes one of nine places (the corners, the middle of each side, the centre), by the
  third of the compartment its middle stands in across and down; before, six (top or bottom only), so a name beside
  the middle of a side went to the top or the bottom. An SBGN-ML label box is taken as the name's size only where it
  fits the name.
- SBGN-ML: a glyph of class `empty set`, the name SBGN Process Description Level 1 Version 2 gives the source and
  sink, is read as one. Before, only `source and sink`, the name in libSBGN 0.3's schema, was read and an `empty set`
  was left out with a message. Files are still written with `source and sink`, as the schema has it.

## 2026-12-09

- SBGN-ML, Activity Flow: an activity's unit of information with no text keeps its size as well as its place. GraphML
  gets both in the node property `SBGN unit at` (the centre on the activity's box, then the width and height, as
  ratios of the box's). A unit with no place given is written at the top right, 0.3 of the activity's height, twice as
  wide (as high for a simple chemical), where the viewer draws it; before, at the top's middle, 40 by 16. A value that
  is not a number no longer stops the export.
- SBGN-ML, Activity Flow: the place of an activity's unit of information with no text (the one that gives the
  activity's entity by its shape) is kept. GraphML gets it as the node property `SBGN unit at`, the unit's centre on the
  activity's box, so a drawing of the GraphML can put the entity's shape there; written back to SBGN-ML the unit stays
  at that place, no longer moved to the top's middle. CellDesigner and SBML outputs are as before.
- SBGN-ML: clone markers are kept. A glyph's `<clone>` (with its label, if any) becomes the GraphML node properties
  SBGN clone and SBGN clone label, and is written back as `<clone>` in SBGN-ML, so a map converted to GraphML and back
  keeps its markers. Before, every clone marker was left out with a message. A map's clone marker colour, where the
  file gives one in its extension (`clone-colour`, the viewer's drawing namespace), is kept too.
- SBGN-ML: a name's colour is written as the colour itself (`font-color="#ffffff"`), as Newt writes it, no longer as a
  reference to a colour definition. Newt reads only the colour itself there, so names written white or coloured by the
  converter showed black in Newt. Files with a reference are still read.
- SBGN-ML to GraphML: a fill with a linear gradient becomes yEd's gradient fill, its first and last colour, in place of
  one colour halfway between them. Other outputs keep that one colour, and a yEd gradient fill read from GraphML
  gives them that colour too.
- SBML-qual: each input's sign is found by trying its regulator off and on in every state of the others, no longer
  read from how the rule is written. A regulator a rule names but never depends on is an input of sign unknown and
  said as a problem; rules given by another tool are compared with the lines drawn, and each disagreement is said.
  A line drawn with a sign the rule does not follow is said too. The Activity Flow reference maps give the same files;
  a map with lines that contradict each other gets the signs its rules have.
- SBGN-ML and GraphML: a name's colour and bold go both ways. SBGN-ML's `font-color` and `font-weight` (as Newt
  writes them) become the GraphML label's text colour and bold style, and a GraphML label's text colour and bold
  become a style with `font-color` and `font-weight`. Before, every name came out black and plain, so white names
  on dark fills could not be read, and yEd maps lost their coloured names in SBGN-ML.

- CellDesigner files: a line at an ion starts or ends on the ion's circle, a circle of its box's smaller side in the
  box's middle, as CellDesigner draws it. Before, the end was taken on the ellipse of the whole box, so on an ion wider
  than high (CellDesigner's Ca2+ is 46.25 by 36.25) a line at its side ended up to 5 off and its bends moved with it.
- CellDesigner files: a drug inside a complex whose identifiers are kept in its notes (where CellDesigner keeps a
  member's) becomes a simple chemical when one is a compound database's identifier, as a drug outside a complex does.
  Before, it became an unspecified entity.
## 2026-12-08

- SBGN-ML and GraphML: a line's rounded bends go both ways, line by line. A GraphML line with smoothed bends is
  written to SBGN-ML with a small drawing extension on its arc, and such an arc is read back as a line with smoothed
  bends. Before, every line from SBGN-ML came out sharp. The SBGN-ML for Newt carries none, as Newt writes no arc
  extension back.
- CellDesigner files: a line at a receptor (a protein of type receptor) starts or ends where CellDesigner places that
  anchor on the receptor's shape (its top dips at the middle, its sides end above the bottom's point), so the line's
  bends land where the author drew them and lines drawn with right angles keep them. Before, the anchor was taken on
  the box, up to a fifth of its height off, and every bend of the line moved with it.
- CellDesigner files: a dissociation with bend points on its reactant's line has its process where CellDesigner draws
  it, the segments of that line counted from the point where the three lines meet. Before, they were counted from the
  reactant, and the process could sit next to the complex.
- SBGN-ML and GraphML from CellDesigner files: where a receptor's anchor lies inside its box (the top's dip, the
  bottom's point), the arc starts on the box's edge along its line, so other tools do not draw it inside the
  macromolecule. Its bends stay where the anchor puts them.

## 2026-12-07

- SBGN-ML files: a position or size written with a decimal comma (`w="60,5"`), as some tools write numbers in a
  language that uses one, is read as 60.5. Before, the file was refused with "could not convert string to float". A
  value that is no number (empty, `60px`) is still refused.

## 2026-11-28

- CellDesigner files: a drug is read as a simple chemical when the file gives it a ChEBI, PubChem compound, KEGG compound
  or DrugBank identifier, else as an unspecified entity (a mixture, a class of drugs or a peptide is not one molecule).
  Before, every drug became a simple chemical.

## 2026-11-27

- CellDesigner files: an irreversible heterodimer association or dissociation is written as SBGN's association or
  dissociation glyph (SBML: SBO:0000177 and SBO:0000180), the author's choice kept. Before, both became a generic
  process. A truncation, and a reversible association, stay a process.

- CellDesigner files: a reaction whose type is an arrowhead (inhibition, trigger, catalysis, modulation, physical
  stimulation) drawn from one entity to another is read as one arc of that kind between them, as MINERVA draws it.
  Before, inhibition, trigger, catalysis and modulation of this kind became a process glyph with a consumption and a
  production arc, the arrowhead lost (the PD map's autophagy: two inhibitions and two triggers into autophagy).

- Newt, SBGN-ML and CellDesigner files: a line drawn to or from a member inside a complex is joined to the complex,
  and a line between two members of one complex is left out, as for yEd files (SBGN PD 2.1, 2.3.4: a complex's
  subunit has no arcs); each said in the messages. Before, the CellDesigner file named the member as the reaction's
  modifier, a species its SBML does not have (Newt's sample of CaMK signalling).

- Every file made is counted against its input, by kind (entities by class and name, compartments, processes, logic
  gates, arcs by type), from the two files' XML: a difference no other message explains is said in red, so a lost arc
  or two merged nodes no longer go unseen ([Messages](/converter/docs/messages/#the-count-check)). A CellDesigner file's SBML core
  is checked against its CellDesigner annotation, reaction by reaction.
- SBGN-ML: a site the map does not draw (a circle showing P, its site P@S1177 in the property PTM) is written as a site
  link on the glyph (`urn:sbgn:site:...`), not on the state variable, so Newt and other tools draw P as the map does,
  where they drew P@S1177 inside a circle sized for P; read back into PTM. A site the map draws stays on its state
  variable, its box as wide as its text.
- A state variable's box in SBGN-ML is as wide as its text needs (a long value or a drawn site ran out of its 45 px box).
- An arc drawn in yEd to a member of a complex is joined to the complex, said in the messages, where it went to the
  member (which neither SBGN nor CellDesigner allows).
- CellDesigner files: a compartment's name that reached past the compartment's right or bottom edge is written inside
  it, where CellDesigner itself moved it when the file was first saved (SREBP's Golgi and COPII-coated vesicle).

- CellDesigner files (straight & bends, advanced, as drawn): a reaction's second and further reactants and products
  keep the input's bends, each leg level or upright, where they were drawn as one straight line into the reaction (the
  binding of cAMP to PKA, of insulin to its receptor: long diagonals across the map).
- Such a line with bends on a metabolite leaves its circle above, below or at the lower quarter of a side, where the
  name is not, as main lines and modifiers already did.
- A node with several units of information: CellDesigner draws one per node, so the others went missing in the
  CellDesigner file; now they are kept in the species' notes ("Unit of information, drawn: ...") and drawn again when
  the file is read back, when every glyph of that species has them (else they are left out, as before).
- Names broken over lines keep their breaks in CellDesigner (written as CellDesigner's `_br_`), where they were
  joined on one line and ran out of their shape (the phenotypes Histone acetylation, Cholesterol biosynthesis); a
  CellDesigner name with `_br_` comes to GraphML and SBGN-ML broken there too, where `_br_` stayed in the name.
- Two modifiers ending on the same side of a process glyph go to that side's two corners in CellDesigner, where their
  circles were drawn on top of each other (nNOS: PP1C and PP2AC).
- A line whose end the input put inside its node, nearer the far side, takes CellDesigner's place where the line
  meets the node, where it took the far side's and ran through the node (SREBP: sterol binding through SCAP and
  SREBP2).
- CellDesigner files (straight & bends, advanced): a process glyph that a modifier, a logic gate or a second
  reactant or product meets stays where the input has it, held by two edit points beside it, where CellDesigner put
  it midway on its line and those lines ran across the map to it (cAMP: PDE3B's line to cAMP -> AMP, 186 px).
- A modifier's line that the input starts level or upright from a point off its node's centre leaves from the
  CellDesigner place nearest that line, where it left from the centre and ran through its neighbours (mevalonate:
  PP2A's line to HMGCR, below PP2C and HMGCR).
- CellDesigner to GraphML and SBGN-ML: an association or dissociation has its process where CellDesigner draws it,
  on the single line before or after the point where the three lines meet, where it sat on that point (up to 250 px
  off in the PD map's autophagy submap; 12 of ReconMap 2's 22 such reactions 30 px or more).

## 2026-11-26

- A process's references (PubMed, DOI) are written as `bqbiol:isDescribedBy` in CellDesigner and SBGN-ML, the
  qualifier for evidence about the biology, where they were written as `bqmodel:isDescribedBy`, which says the paper
  describes the map itself. Files holding either are read as before.
- Activity Flow maps are written as Activity Flow: an SBML-qual model, or an Activity Flow map from SBGN-ML or GraphML,
  converted to SBGN-ML gave a Process Description map (macromolecules and stimulations) that Newt and libSBGN read as
  the wrong language; now each activity is a biological activity with its entity in its unit of information, the arcs
  positive, negative and unknown influences, a delay kept. Process Description maps are written as before.
- SBGN-ML files of several maps: every map is converted, not only the first; the second and later come with -map2,
  -map3 ... in their names, and the messages say which map each file is.
- Older CellDesigner files (SBML Level 2 Version 1, CellDesigner's older layout: 35 of ACSN 2.0's archived maps,
  ferroptosis and DNA repair among them) are read; they were refused with "NoneType ... iterfind". A file that is not
  SBML at all is refused saying so.
- Identifiers are kept: links the converter had no property for (NCBI Gene, Ensembl, RefSeq, GO, PubMed on a
  species, ...) were left out on the way to GraphML and SBGN-ML; now every one goes into the node property
  Identifiers, bag by bag with its qualifier, and is written back to SBGN-ML, SBML and CellDesigner. A family that
  MINERVA writes one link per bag keeps all its members (before, only the last link: the PKA regulatory subunits were
  one member).
- Which boxes are one entity, by identifiers (the summary counts and the check): boxes join when they share an
  identifier and differ in none of a database both have. ACSN's families, each member in its own bag, are no longer
  joined by one UniProt they happen to share (JNK, ERK1/2 and p38 were one entity), and two proteins under one wrong
  HGNC ID but two UniProt accessions stay two. An identifier under `isDescribedBy` no longer names the box (in
  AsthmaMap's eicosanoid map, 11-epi-PGF2alpha and 11beta-PGF2alpha, one ChEBI under isDescribedBy, are now two).

## 2026-11-23

- CellDesigner: a truncated protein (a fragment, CellDesigner's protein type Truncated, such as CDK5R1 (p25) or a
  52 kD fragment) is no longer merged with its full protein, though both carry one identifier. It is drawn as before,
  a plain macromolecule, and carries the unit not drawn "truncated" (the property Unit of information in GraphML, a
  notes line in SBGN-ML), as two cleavage fragments of one protein already did.


## 2026-11-21

- Activity Flow maps keep their submaps and terminals: a file saying `language="activity flow"` drew a submap as a
  phenotype and dropped its terminals; now it is read as Process Description maps are, the equivalence arcs to the
  terminals kept, also when converting to SBGN-ML Process Description.
- CellDesigner files keep submaps and perturbing agents: CellDesigner draws both as a phenotype, and the species now
  carries the line `SBGN class: submap` (or `perturbing agent`) in its notes, so converting back to SBGN-ML gives the
  submap or perturbing agent again with all its arcs. A phenotype without that line stays a phenotype, arcs in and out
  kept.
- GraphML: a submap is drawn as yEd's Submap and read back as a submap, with or without terminals, its arcs kept
  (before: a Submap without terminals became a phenotype). Changed to the Phenotype in yEd, it is a phenotype again.
  SREBP's "Transcription of target genes" and "Cholesterol biosynthesis" are submaps in SBGN-ML now.

- CellDesigner files keep the sites: every site of a species (its state variables' P@S1177 and the property PTM)
  goes into the species' notes as one line, `PTM: P@S1177 Pa@C26`, which CellDesigner keeps on saving and does not draw;
  read back into the property PTM (GraphML) and onto the state variables' sites (SBGN-ML). The residues still carry no
  name, as CellDesigner would draw it over the species' name.

- CellDesigner to GraphML and SBGN-ML: a reversible reaction's reactant line, drawn out of the process, now keeps its bend
  points in order from the process; they were reversed, so the line doubled back and crossed the map (ReconMap 2: 287 of
  its 1,948 reversible reactions have two or more bends there, GULN3D among them).
A CellDesigner reaction with only a metaid (no id, which SBML requires) is read by its metaid: VMH's ReconMap 2
failed whole on one such reaction (re227) and now converts to GraphML (22,707 nodes).

- SBGN-ML keeps a map's sites and references: a site from the property PTM on its state variable (`variable`),
  the sites no circle shows in the glyph's note `PTM:`, a process's references as `bqmodel:isDescribedBy`; both read back.

- A cardinality's place along its line is kept: SBGN-ML's cardinality bbox is read as a place on the line and written
  there again; a yEd label keeps it as ratio and side. Converter-written SBGN-ML boxes now sit on the line as written
  (iNOS, eNOS, phosphoinositides, TAG, estrogen: the cardinality boxes moved by a few px).
- Cardinality (the number on a consumption or production line) is kept in every format: a number label on a yEd
  line, SBGN-ML's cardinality glyph and CellDesigner's stoichiometry, each read and written; only where one is set. SBML core's stoichiometry takes the number too.
- SBGN-ML read: colours in the render extension's earlier namespace (libSBGN's 0.2 examples) are read, and a gradient
  fill is read as the colour halfway between its first and last stops (it was drawn white).
- SBML-qual: an Activity Flow map (SBGN-ML, Newt, GraphML) also gives SBML-qual, its Boolean model with its drawing
  (lines, bends and gates in Layout), button SBML-qual; `--qual` on the command line (docs/SBML.md, SBML-qual).

- Units of information keep the place their file gives them (SBGN-ML, GraphML), in place of being spread along the top; a
  unit with no place, or at its default slot, is spread along the top as before. CellDesigner keeps its one unit at the
  top (its angle for another side is not known yet), said in the messages when the file had it elsewhere.
- SBGN-ML read: a new id for a glyph whose id another glyph has is never one of the map's port or arc ids.
- SBGN-ML read: two glyphs with the same id are both kept, the later under <id>_2, and each arc naming the id goes
  to the glyph its end meets (the PD 2.1 specification's muscle example draws its myosin and ATP association again).
- SBGN-ML read: a file with an XML comment among a glyph's children (libSBGN's adh, clone-marker, edgerouting,
  reversible-verticalpn test files) is read; it stopped with an error before.
- SBGN-ML read: an arc keeps its width from the render extension (the stroke-width of a style naming the arc), drawn in
  GraphML and written back to SBGN-ML, so GraphML made from Newt's files has its 1.25 px lines
 .

## 2026-11-20

- CellDesigner read: every species shows every residue of its protein, empty where it sets no state, as CellDesigner
  draws them; protein entries of one name and type (files of other tools) count as one protein. SBGN-ML and GraphML
  made from CellDesigner files gain the state variables they lacked
 .
- SBML: every input (GraphML, CellDesigner, SBGN-ML, Newt) also gives SBML Level 3 with Layout and Render, drawn as
  its SBGN-ML file, button SBML, tick box → SBML on the page; `python3 -m mapconv <map> <out.sbml>`. State variables,
  multimer counts and other details SBML core cannot hold go into the species' notes; logic gates are drawn, their
  inputs written as modifiers (docs/SBML.md, Writing).

- CellDesigner: a line's end off a species' centre goes to the nearest of its 16 places; no edit point is added just
  outside a node to hold the input's port any more (as drawn: a level line into a larger node; modifiers leaving off the
  centre at the process glyph's height). A bend next to that end moves into line with the place. The messages list
  places shared by several lines and line ends moved more than 5 px. In the advanced file a node moved so a level
  line into a larger node stays level is moved in line with the place that line meets, not that node's centre.

## 2026-11-18

- SBGN-ML: one file drawn as the input map, "SBGN-ML" (`<map>.sbgn`, the blue button), and one for Newt (`<map>-newt.sbgn`,
  newt-adjusted); the straight SBGN-ML files are gone (four buttons were two). Logic gate arcs keep their bends; a bend at or
  behind a process's or gate's antenna tip joins the antenna; an arc leaving a phenotype is kept with a warning; arcs
  meeting a process from the side are listed in one message.

- CellDesigner written as CellDesigner 4.4.2 saves it in three more places, so a file opened and saved there comes back
  unchanged: the identifiers in a complex member's notes one element per line (they were on one line after the
  family's name), a species' notes text ending with a line break, and a species' catalysed reactions in the order the
  reactions are written. What the files hold is the same (108 reference and test files changed by line breaks and that
  order only).

## 2026-11-16

- SBGN-ML read: an arc keeps its colour from the render extension (a style naming the arc), drawn in GraphML and
  written back to SBGN-ML, so GraphML made from Newt's files has their grey lines
 .
- GraphML written: a compartment's name low in its compartment is placed at the bottom (left, middle or right) and no
  longer centred because of its distance from the top; its height unchanged.

## 2026-11-15

- SBGN-ML read (Activity Flow): a biological activity's GraphML node keeps its class and its unit of information's entity
  as the node properties "SBGN class" and "SBGN unit", so the viewer's editor saves an Activity Flow map as Activity
  Flow; the drawing is unchanged.
- SBGN-ML read (Activity Flow): a perturbation is drawn, as yEd's perturbing agent, and keeps its class back to SBGN-ML;
  it was left out before.

## 2026-11-14

- GraphML: an unspecified entity's name at 14 as every other glyph's (its template had 12, in a box sized for 14).
- A unit of information is at least as wide as N:2 (25 by 16 in GraphML, 21 wide in SBGN-ML), so an empty one is a box
  to type into, not a sliver; units of three characters or more as before.
- SBGN-ML read: every glyph keeps its outline colour and width from the file, not only compartments, so GraphML made
  from Newt's files has their grey outlines.
- SBGN-ML (advanced) keeps every bend of the map, not only the key ones; the files for Newt and the straight ones as
  before. Compartments keep their outline width.
- SBGN-ML read: an arc starts and ends where the file says (a point on a glyph's side stays there), compartments keep
  their outline width, and a compartment's name stays at the left, middle or right of its top as in the file. So a
  GraphML or CellDesigner file made from SBGN-ML draws the file's own arc ends.
- SBGN-ML: association, dissociation and perturbing agent keep their class through GraphML (the node property "SBGN
  class"; a perturbing agent as yEd's own glyph) and back to SBGN-ML, so they can be drawn as themselves.
- SBGN-ML read (Process Description): an equivalence arc between two glyphs that are drawn (an entity and a submap)
  is a plain line, as in Activity Flow; one to a tag or a submap terminal is still left out with them.
- SBGN-ML read: glyphs drawn inside a glyph that holds no members in SBGN (a submap used as a frame, as in the spec's
  layout example) are read beside it; before, the file could not be converted.

## 2026-11-10

- CellDesigner files: a line leaving a metabolite keeps its first bend level with where it leaves the circle (no
  small jog); the two bend points that hold a process glyph where yEd has it never fall inside the reaction's own
  species (a line no longer runs through a complex); a modifier arc with bends ends on the side of the process
  glyph it arrives from, so its arrowhead shows (a protein catalysing its own step).
- CellDesigner files: in the notes of a protein inside a complex, every line (a family's name, a member's sites)
  now ends with a line break, so CellDesigner keeps it when the file is saved. Before, it dropped the last line,
  the one written right against the identifiers ("Family: PKA regulatory subunits"). The identifiers were never lost.

## 2026-10-29

- A node property "Unit of information" (one per line) for units the drawing does not show: two forms of one
  protein with one identifier (cleavage fragments) stay two species, and the units go into CellDesigner's notes on
  one line, read back from there.
  No reference file changed.

## 2026-10-28

- Compartment colours as CellDesigner draws them:
  from CellDesigner the outline takes the compartment's colour and the fill the light band CellDesigner shows (a
  quarter of the colour over white), where before the whole box had the colour, the dark one of its lines; to
  CellDesigner the colour is chosen so that its band shows the yEd fill. Newt and SBGN-ML compartments keep their
  outline colour. Reference files: every file with a compartment.
- Font sizes kept on every conversion: names,
  state variables and units at the input map's sizes (CellDesigner, yEd, SBGN-ML and Newt), where before the map
  got one size (CellDesigner files 12, GraphML 14 or the glyph's template). The tick box is now **standard node
  and font sizes**: its GraphML has names 14, state variables and units 10. Reference files: every CellDesigner
  file from GraphML (14), GraphML from CellDesigner and Newt, SBGN-ML (font sizes in the render styles).
- CellDesigner to GraphML: an unknown species has no outline, as CellDesigner draws it, and a transparent colour
  (six digits, or alpha 00) gives no fill; before, a black outline and an invalid colour (`#FFFF`), so name tags
  drawn as bare text in CellDesigner came out as boxes. No reference file changed.
- CellDesigner to GraphML and SBGN-ML: bends within 3 px of one line are aligned on it (lanes of arcs, segments
  meant level), and GraphML made from CellDesigner or Newt has sharp bends, as those programs draw them
 . Lines at a
  phenotype attach to its hexagon, where CellDesigner draws them, not to its box corners (both ways). Reference
  files: every GraphML from CellDesigner, SBGN-ML or Newt (sharp bends), and bends under 3 px in the GraphML and
  SBGN-ML from the Atlas CellDesigner files, PD02 eicosanoids and the PD map's autophagy and histamine submaps.
- CellDesigner to GraphML: an arc between two entities (reduced notation, influences) keeps its CellDesigner
  drawing: its ends at the connection points, its bends where CellDesigner shows them. Before, the bends were
  read from the node centres and came out shifted, so lines drawn level in CellDesigner came out slanted.
  Reference files: the PD map's autophagy and histamine submaps (GraphML and SBGN-ML).
- CellDesigner to GraphML: identifiers the GraphML has no property for (MINERVA's Ensembl, NCBI Gene, RefSeq, InChI,
  STITCH; GO, PubChem) are named in the messages, per database with the number of species; before, they went
  without a word. Empty layers (CellDesigner's default two) are no longer reported as left out.
- GraphML: a compartment or complex folded in yEd shows its own name; before, the template's (CYTOSOL, LABEL).
  Reference files: every GraphML with a compartment or complex (the folded name only), and the messages of
  PD02 eicosanoids and the PD map's autophagy and histamine submaps.

## 2026-10-27

- References on reactions (PubMed, DOI, PMC, Reactome): CellDesigner to GraphML puts them on the process glyph as
  the node property References (`pubmed:27260166 doi:10.1016/...`), GraphML to CellDesigner writes that property
  as `bqmodel:isDescribedBy`, one bag per reference, as MINERVA maps hold them. Before, they were left out. A
  reaction drawn as an arc keeps none, said in the messages. Reference files: the GraphML of the PD map's
  autophagy and histamine submaps and their messages.

## 2026-10-26

- Logic gates with more than two inputs: a CellDesigner test file (an OR of five), read and written on every route;
  no file changed. In CellDesigner every gate, NOT included, is drawn from two inputs, more added with the
  add-reactant tool (checked in CellDesigner). A NOT with one input, as SBGN draws it, goes to CellDesigner as written:
  CellDesigner opens and saves it (a second test file, saved by CellDesigner); no file changed.

## 2026-10-25

- Every GraphML file (from CellDesigner, SBGN-ML and Newt, corrected, standard sizes): a complex's name at the bottom
  inside it, as in CellDesigner; before, at the top. Reference files: every GraphML with a named complex (75 files).
  Where the name touches the lowest member (from SBGN-ML and Newt) the complex is left as drawn; the layout skill's
  complex packing gives it room.
- CellDesigner's unknown logic gate (the question mark) is a logic operator labelled ? in the GraphML (was UNKNOWN)
  and goes back to CellDesigner as the same gate; before, it was left out there. GraphML and SBGN-ML to CellDesigner:
  an equivalence operator becomes the unknown gate, its line to the generic entity a dashed stimulation; before, it
  was left out. Reference files: the test map of an equivalence operator (its CellDesigner files gain the gate).
- CellDesigner to GraphML and SBGN-ML: a logic gate (AND, OR, NOT) on a reaction's modifiers, as CellDesigner saves
  it with bends, sits where CellDesigner draws it; before, it was placed at the map's top left corner, its lines
  drawn across the whole map. The line from the gate to the process and the lines from its inputs keep their bends
  and connection points. Official files: histamine signalling (PD map), its AND gate (the map no longer reaches
  out to that corner, so every coordinate of its SBGN-ML moves by the same amount).
- CellDesigner to GraphML and SBGN-ML: a species annotated in another order than the Atlas files (MINERVA lists
  RefSeq or Entrez first) keeps its HGNC ID, HGNC symbol and UniProt; before, only the identifiers before the
  first HGNC symbol were read. Official files: PD02 Eicosanoids (AsthmaMap) gains 64 HGNC symbols and 17 HGNC IDs,
  histamine signalling (PD map) one HGNC symbol; nothing else changed.
- Converter page: the three routes are tick boxes, all ticked at first. Only the files of the ticked routes are
  made (a large CellDesigner map gives its GraphML files without waiting for SBGN-ML). A file no ticked route
  takes says in red which box to tick. The tick boxes are together on the right, the note on the buttons under
  the drop area.
- Converter page: ticking a box makes only the files the maps on the page do not have yet; unticking one hides
  its buttons. The browser keeps the tick boxes as last left.
- Converter page: "straight line" on the buttons and the tick box reads "straight". Files and their names unchanged.
- Converter page: an ⓘ after "Additional CellDesigner layouts" and "Options" opens what each box gives, on a phone too.
  "Standard node sizes" reads "standard node sizes", like the other boxes.
- SBGN-ML written about three times faster on large maps (the test for nodes a straightened line would cross).
  Every file the same.

## 2026-10-24

- Converter page: the SBGN-ML button made for Newt reads "newt-adjusted" under SBGN-ML (was "Newt"), so it is not
  taken for the Open in Newt button. Files and their names unchanged.
- Converter page: ticking or unticking a CellDesigner layout or Standard node sizes converts the maps
  already on the page again, so their buttons follow the boxes without dropping the maps again.
- Converter page: the three CellDesigner fallbacks (straight line, straight & bends, as drawn) are made only
  when ticked under "Additional CellDesigner layouts". CellDesigner (advanced) and the SBGN-ML files are always made.
- Four CellDesigner files:
  CellDesigner (advanced, the small moves that straighten lines, as before this day), straight line,
  straight & bends (the input's key bends, no node moved) and as drawn (process glyphs and ports held by
  edit points, for round trips between editors). Only advanced moves nodes.
- CellDesigner to GraphML and SBGN-ML: a line attached to a multimer ends on its front shape, as
  CellDesigner draws it (5 official maps changed: glycolysis cardiac, mevalonate, glycogen liver and muscle, BCAA);
  a bend at most 3.5 px outside a node reads as the line's port.
- CellDesigner: the added edit points stay 3 px outside the nodes, so no line runs to a node's centre.
- Multimers: the count as the unit N:3 with CellDesigner's prefix N (no "free input").
- No node is moved in conversion:
  the small moves that straightened lines for CellDesigner are gone, and with them the button CellDesigner
  (positions kept). CellDesigner (advanced) holds the process glyph where yEd has the process, and lets a
  line reach a large node beside its centre, by edit points CellDesigner draws over or along.
- Multimers beyond 2 in CellDesigner: drawn as dimers at the yEd size, the count as the unit of
  information N:x.
- Design: the tidy moves are an add-on of their own (`cd_tidy.py`) after the CellDesigner adapter, which
  moves no node but for the room of a complex's name. Every file the same.
- Documentation: these pages.

## 2026-10-23

- Standard sizes: metabolites are 40 x 40 circles (were 36 x 36 circles and stadiums sized to the name),
  also in the straight GraphML from CellDesigner and in CellDesigner files.

## 2026-10-22

- GraphML (standard sizes) for a GraphML map too, when the tick box Standard node sizes is ticked.
- Dashed (unknown) arcs kept in the biology and the check, and in SBGN-ML as an arc note.
- A family's name and its members' sites go into the notes of CellDesigner species and SBGN-ML glyphs,
  and are read back.
- SBGN-ML: a compartment inside another gets its parent compartment.
- CellDesigner: free-text units of information written and read as CellDesigner saves them.
- GraphML: state variables 18 x 18 (up to two letters) or a capsule 18 high, units of information 16
  high, the width from the text.
- Files for Newt: the margin measured in Newt (none extra for complexes, none for inner compartments).
- Clone markers are not written.

## 2026-10-21

- SBGN-ML and SBGN-ML for Newt: the Newt adjustments only in the files for Newt
 . New buttons: SBGN-ML (Newt),
  SBGN-ML (plain), each also in straight line, and Open in Newt.
- yEd's Submap glyph read as a phenotype, as in CellDesigner.
- "Process glyph" in every message.

## 2026-10-20

- GraphML (standard sizes): made for a map drawn at another scale, or for every map when asked.
- SBGN-ML: phenotypes kept without their outgoing arcs. Grown compartments cover a node they cut.
- CellDesigner: stimulation, modulation, trigger and unknown arcs between entities and out of a gate.
- CellDesigner reader: the bends of added reactant and product links.
- CellDesigner (positions kept) in place of the tick boxes for the small moves.

## 2026-10-19

- The restructured converter on the page: one model of biology and drawing, one CellDesigner species
  per molecule, every message with a kind, the routes from the converter
 .
- Fixed: SBGN-ML to GraphML on a map with a multimer simple chemical.

{% endraw %}
