---
layout: converter-docs
title: "GraphML -> SBGN-ML"
permalink: /converter/docs/sbgnml/
sitemap: false
noindex: true
---
{% raw %}

`mapconv/sbgnml.py` writes a map as SBGN-ML 0.3 (Bergmann et al. 2020, J Integr Bioinform
17:20200016, doi:10.1515/jib-2020-0016), the exchange format Newt, MINERVA, CellDesigner and
cd2sbgnml read. It writes from yEd GraphML and reads the way back.

    python3 -m mapconv <map.graphml|map.xml> <out.sbgn> [--newt]
    python3 -m mapconv <map.sbgn|map.nwt> <out.graphml|out.xml> [--standard]   (also <out>-standard.graphml for a map at another scale, or always with --standard)

## Rules

- Glyphs: the yEd glyphs by name (`CLASS`); a multimer (yEd's mcount) is `<class> multimer`,
  its N:x a unit of information; EmptySet is `source and sink`; a gate is `and`, `or`, `not`
  from its label; an arc leaving a phenotype is kept, with a message (see the way back).
- Complex members are child glyphs of the complex. An entity in a compartment gets its
  `compartmentRef` (the nearest compartment around it); compartments come first, drawn under
  the rest. A compartment's label keeps its place (label bbox from the yEd label), and its outline width
  (the render extension's stroke-width). The name of a glyph (not a complex, process or gate) gets a label bbox of
  the size yEd measured, centred on the glyph as yEd draws it (not for Newt; a compartment's at its place, for Newt
  too).
- State variables and units of information keep their own size from yEd (the icon's) as their bbox, read back as it
  is; without one (a unit drawn as a boxed label, a map from another tool) a state variable takes the map's shared
  width and a unit 7 px a character, 15 px high.
- State variables: `P@S455` is value `P`, variable `S455` (the spec's own example: P@T286),
  placed where yEd has the icon, its box as wide as its text needs. Units of information where the file places them, each by its order on the glyph;
  a unit with no place is spread along the top edge, as the GraphML writer does.
- Processes and gates get the two ports the spec asks for (2.10), on the line from the inputs
  (consumptions, gate inputs) to the outputs, the stick half the glyph's side long (at least 9 px, the viewer's
  renderer's rule); the orientation follows. Ports the map gives (read from SBGN-ML: an arc's end
  more than 0.5 px outside the glyph's box) are kept, a missing one mirrored through the centre. A reversible process (no consumption) sends each product out by the
  nearer port.
- Arcs in SBGN's direction: a consumption from the entity to port 1 (yEd maps also draw it
  from the process), a logic arc from the entity into its gate, products from port 2, a
  modifier to the process glyph. An arc that meets a process from the side (more than 45 degrees off its antenna)
  turns at the antenna's tip; one message per file lists them. `trigger` is `necessary stimulation`. Bends are `next`
  points; an end at a port is the port, a yEd port is its own point, any other end is where
  the line meets the node's box.
- The drawing of the source kept: every bend, an arc's end at a yEd port at that port, a logic gate's arcs with their
  bends. Left out only: a bend exactly on the line between its neighbours (it draws nothing), and a bend within 20 px
  of a process's or gate's box that lies at or behind its antenna's tip (it drew the antenna, or the turn of a gate's
  inputs, which the antenna now draws). A bend past the tip is a corner of the line and stays.
- Rounded bends: a line yEd draws with smoothed bends gets, in its arc's extension,
  `<drawing xmlns="https://viewer-source.github.io/ns/drawing" rounded="true"/>`, as SBGN-ML has bend points and no
  corner style; a sharp line gets none. Not written for Newt, which writes no arc extension back.
- Oval compartments: a compartment drawn as an ellipse (CellDesigner's OVAL, yEd's ellipse group) gets, in its
  glyph's extension, `<drawing xmlns="https://viewer-source.github.io/ns/drawing" shape="ellipse"/>`, as SBGN-ML gives
  a compartment no shape (the specification lets it take any); a rectangular one gets none. Not written for Newt, which
  draws every compartment in its own shape.
- Hypothetical entities: an entity drawn hypothetical (CellDesigner's hypothetical, a dashed border in yEd) gets, in
  its glyph's extension, `<drawing xmlns="https://viewer-source.github.io/ns/drawing" hypothetical="true"/>`, and is
  read back as hypothetical; SBGN Process Description has no hypothetical mark.
- Node properties SBGN-ML has no element for (a process's Statement and Evidence, a Compartment named in words, an
  Activity Flow node's Decision and From, the annotation's Full name or Synonyms, a family's Member annotation, any
  other): in the glyph's extension, `<properties xmlns="https://viewer-source.github.io/ns/drawing"><property
  name="Statement">...</property></properties>`, read back as written. A process's Statement is also its notes line
  `Statement: ...`. Not written for Newt, which keeps no glyph extension.
- An arc's own properties (yEd's edge data, a Description): in the arc's extension, as a glyph's properties, read
  back as written. Not written for Newt.
- Dev id: the glyph's id. Where the id written differs from it (an id that is no XML id, as `box~2` written `box_2`;
  ids the GraphML's author keeps apart from yEd's), it is also a property of that name in the glyph's extension, so
  it comes back as it was; where the two agree, nothing is added. A node with no Dev id whose id is no XML id (yEd's
  nested `n1::n0`, written `n1__n0`) gets its own id as Dev id the same way.
- From CellDesigner, the same, from CellDesigner's own geometry (`celldesigner.read(path)`).
- For Newt, key bends only: a bend stays if leaving it out moves the line by more than
  20 px (`layout.bends`, as for CellDesigner), or the line without it runs through a node it does not
  run through now; then those within 5 px of the line through their neighbours go.
- A CellDesigner homodimer gets its N:x unit, N:2 included, as on every multimer of the yEd maps,
  so CellDesigner -> SBGN-ML and GraphML -> SBGN-ML of the
  same map agree. It goes into the GraphML from CellDesigner too.
- The map is moved to start at (20, 20): SBGN-ML's origin is the top left corner.
- Colours and font sizes: the SBML render extension on the map (the spec's Appendix B), one style per fill,
  outline (compartments), font size and label colour and weight, state variables and units by their glyph ids. A
  label's colour and bold are written as Newt writes them, `font-color` and `font-weight`.
- Annotation: RDF in each glyph's extension, `bqbiol:is` (a family: `bqbiol:hasVersion`),
  identifiers.org links in Newt's form (`http://identifiers.org/uniprot:P53396`, `CHEBI:16947`,
  `hgnc:115`, `hgnc.symbol:ACLY`), from the same annotation as the CellDesigner writer.
  Each glyph from its own identifiers; a glyph with none takes those of the first glyph of its name.
- References (the node property References, `pubmed:12345 doi:10.x/y`, on a process or a logic gate above all):
  `bqbiol:isDescribedBy` in the glyph's extension, one bag per reference, as MINERVA holds a reaction's (`identifiers.org/pubmed:12345`; PubMed,
  DOI and Reactome; others are reported as left out).
- Sites, as drawn: a state variable that shows its site (`P@S1177`) is written with it, `<state value="P"
  variable="S1177"/>`, and every SBGN tool draws P@S1177. A state variable drawn with its value only (`P`) takes its
  site from the node property PTM (`P@S1177`), each circle the first unused site of its value, in the order drawn, and
  is written with its value only, `<state value="P"/>`, the site kept as an RDF link on its glyph,
  `bqbiol:hasProperty` `urn:sbgn:site:<state variable id>:P@S1177`, so other tools draw P as the map does and keep the
  site (Newt keeps such links and drops a glyph's notes). More sites of a value than its circles: each further one is
  a link on the first circle of that value too (`urn:sbgn:site:<id>_sv0:P@Y999`). Only the sites whose value no circle
  shows go into the glyph's notes, as `PTM: Ac@K5`, so no site is lost. A PTM line with no site (`Ub`, its circle drawn)
  has no site or link to go to: then the property PTM is also kept as it is in the glyph's extension, with the other
  properties, and read back over the sites (not for Newt).
- The map has `language="process description"`, not `version`: libsbgn's schema lists no PD
  version after 1.3.

### For Newt

The SBGN-ML file also comes adjusted for Newt ("SBGN-ML (for Newt)",
`<map>-newt.sbgn`; `--newt`), made
by the Newt adapter `newt_layout.py`: `sbgnml.write(..., newt=True)` runs `adjust` on the map and
draws the arcs as Newt aims them. The plain file is the SBGN-ML of the source, its compartments
as drawn: Newt draws a compartment about 12 px larger on every side than its bbox (its compound
padding), so compartments that touch or stand close in yEd overlap there (estrogen).
- Arc ends: Newt draws only the bends and aims each end at the node's centre (sbgnviz): an end
  at a yEd port off the line to the centre (more than 5 px apart on the border) gets a bend 3 px
  outside the node where yEd's line leaves it, so the line keeps its course (eNOS: lines
  level with the process at a complex's side; `leaving`). Not at a process or gate (Newt aims at
  their ports). On the border itself Newt loses the arc.
- A bend within 5 px of the line from where Newt aims the ends (a port, else the node's centre)
  is left out too: Newt loses an arc with two bends in one place (iNOS: the IRF1
  mRNA arcs; `unaimed`).
- Processes and gates outside every compartment carry the compartment their centre lies in, else
  their first neighbour's, as Newt does (Newt otherwise puts them in a neighbour's and grows it
  over the others; `placed`).
- Compartments as Newt keeps them (`for_newt`): Newt keeps a compartment's box
  only when what it draws inside stays its padding inside every edge (24: the compartment's 14 and
  the compound 10, with half a border; 30 to be safe), counting state variables and units at their
  size and a process or gate with its ports (12 px more; sbgnml-to-cytoscape `bboxProp`,
  `calculateElementPadding`). Measured in Newt: a complex needs no more
  than a node, a process without ports none, and Newt never
  grows a compartment for a compartment inside it. Otherwise it wraps the
  contents in that direction, and edges aligned in the source drift apart or overlap. Each box is
  widened as its contents need, and edges aligned in the source (within 2 px) move together. Where
  two neighbours' contents are too close across their shared edge, everything past that edge
  (compartments, their contents, bends) moves on by what is missing, so the edges stay aligned
  (printed). Compartments side by side (neither around the other) keep the gap they have in the
  source, up to 30 px, the same way (eicosanoids platelet: CYTOSOL and DENSE
  TUBULAR SYSTEM 2.7 px apart in yEd, too far for one edge, and CYTOSOL grew into its neighbour). Processes are placed (above)
  before the boxes are fitted. A node outside every compartment that a
  compartment, once in place, grows over by more than half is covered whole, with the padding, so the
  edge does not stop inside it; one the growth only grazes, or the source draws across the edge,
  stays as it is (SREBP: the COPII vesicle grew to its process and its edge
  would cut the Sec23:Sec24 complex). Checked by loading every map in Newt and
  comparing its compartments with the file's.

## The way back: SBGN-ML -> map model

`sbgnml.read` reads SBGN-ML and Newt's .nwt (SBGN-ML with Newt's settings in
`nwt:mapProperties`, ignored) into the map model; `graphml.write` or `celldesigner.write`
then write it. Examples: the converter's own SBGN-ML of every test map, and files saved by Newt
(`tests/external/newt/pd/`).

A file of several maps (libsbgn 0.3 allows more than one `<map>`): every map is read and converted on its own, the first
under the file's name, the second and later with `-map2`, `-map3` ... before the ending (`--map N` on the command line),
each message list naming the map ("map 2 of 3 in the file (id)"). Test: `tests/sbgnml/two-maps.sbgn`.

- Glyphs back by class (`KIND`, the inverse of `CLASS`); `source and sink` is yEd's EmptySet;
  a multimer gets count N from its N:x unit, else 2; a gate keeps AND, OR, NOT as its label.
- Parents: a complex's child glyphs; else `compartmentRef`.
- State variables: value and variable back to `P@S455`, placed by the centre of their bbox.
- Colours from the render extension (a colour id or the value itself; MINERVA writes the value), every glyph's
  outline colour and width from its `stroke` and `stroke-width` (black is the default and not kept); font sizes
  from it too, names and state variables and units; a name's colour from `font-color` (a colour id or the value,
  `#fff` read as `#FFFFFF`; black the default and not kept) and its bold from `font-weight`, drawn in GraphML as the
  label's `textColor` and `fontStyle`. An arc's colour and width from the `stroke` and `stroke-width`
  of a style naming it (black and 1 not kept), drawn in GraphML and written back to SBGN-ML as a style naming the arc.
- A fill naming a linear gradient: in GraphML yEd's gradient fill, its first stop as `color` and its last as `color2`,
  drawn from the top left corner to the bottom right; in every other output one colour, halfway between the two. A
  radial gradient is read as that one colour too, and a yEd gradient fill (GraphML) gives other outputs that colour.
- A glyph's `properties` in that namespace: each `property` into the node property of its name, over what the other
  elements give; an arc's into its own properties, written to GraphML as the edge's data.
- An arc whose extension holds `<drawing rounded="true"/>` in that namespace is drawn in GraphML with smoothed bends;
  every other arc sharp.
- A compartment whose glyph's extension holds `<drawing shape="ellipse"/>` in that namespace is drawn as an ellipse:
  yEd's ellipse group in GraphML, the OVAL class in CellDesigner.
- Annotation: `bqbiol:is` (one entity) and `bqbiol:hasVersion` (a family) from identifiers.org
  links (db:id, the older db/id) or MIRIAM URNs, into the node properties `annotation.py` reads. Every other link, of
  any database and under any qualifier, is kept as read in the node property Identifiers (one line per bag: its
  qualifier, then its links) and written back as its own bag to SBGN-ML, SBML and CellDesigner (a link that is no
  MIRIAM URN is left out of CellDesigner, said). A family written one link per bag (MINERVA) has the links of one
  database as its members (the first of HGNC symbol, HGNC, UniProt, ChEBI), its other links kept as read. `isDescribedBy` (either
  qualifier set) on a glyph into its property References; the note line `PTM:` into the property PTM. A state's
  `variable` is read into the state variable's text (`P@S1177`, drawn). A site link (`urn:sbgn:site:`) gives its site
  to the state variable it names, else to the first one of its value that shows no site; these sites go into the
  property PTM in the order of the circles, then the note's, and the circle keeps its value alone. GraphML keeps no
  place per circle, so of two circles of one value where only the second has a site, the site comes back on the first.
- Arcs: ports back to their glyph, bends from `next` points; an end where the file puts it (a yEd port), unless it
  lies on the line from the glyph's centre toward its next point, which the centre (0, 0, the yEd convention) draws
  the same (Newt stops short of a glyph for the arrowhead); an end at a process's or gate's port at the port itself (an arc's start always, its end for a consumption or
  logic arc; a modifier aimed at a port ends on the glyph), so each file keeps its own antenna length;
  `necessary stimulation` is `trigger`. A
  compartment's outline width from the render extension's stroke-width; its name placed by its label's bbox, which
  the GraphML writer keeps as a top left, top or top right label (yEd places an internal label by its position).
- A name's label bbox gives its size in the GraphML (yEd's NodeLabel width and height), where it is at most a
  quarter, or one character, over the converter's estimate from its letters; a larger box is taken as drawn round
  more than the name, and the estimate is used.
- Association, dissociation and perturbing agent are shown as themselves: read as the maps' glyphs (the
  generic process, a phenotype) with the node property "SBGN class" holding the class; the GraphML writes a perturbing
  agent as yEd's PerturbingAgent, the viewer's renderer draws the association's filled circle and the dissociation's
  circle in a circle from the property, and SBGN-ML is written with the class again (arcs leaving a perturbing agent
  kept). In CellDesigner they stay the generic process and a phenotype.
- A biological activity (Activity Flow) is drawn as its entity and keeps the node properties "SBGN class"
  (biological activity) and "SBGN unit" (its unit of information's entity, none for a protein's activity), so an
  editor that edits the GraphML can write it back as an activity with its unit. SBGN-ML written from
  GraphML is Process Description, the activity as its entity.
- Newt's SBML maps (map language `sbml`, Newt's SBML palette, made from an SBML file or drawn with it) have
  CellDesigner's classes and are read as CellDesigner's are: protein, receptor, ion channel and truncated protein a
  macromolecule (a truncated protein with the unit truncated, not drawn, so it stays apart from its full protein); gene
  and RNA a nucleic acid feature with the unit ct:gene or ct:mRNA; simple molecule and ion a simple chemical; a drug a
  simple chemical when it has a compound identifier (ChEBI, PubChem, KEGG, DrugBank), else an unspecified entity;
  unknown molecule an unspecified entity; phenotype sbml a phenotype; complex sbml a complex; degradation a source and
  sink; truncated process the generic process; the unknown logical operator CellDesigner's unknown gate (a ? in yEd,
  no SBGN glyph). An "active" class gets the state variable active, a "hypothetical" one a dashed border. A residue
  variable is a state variable of the site its label names (Newt writes the site only, no value); a binding region,
  which SBGN has no glyph for, is left out and said. Test: `tests/external/newt/sbml/newt-sbml-classes.sbgn` and the
  four SBML maps among Newt's samples.
- Arcs with no id (libSBGN's schema asks for one; some files have none) are each read under an id of their own,
  `arc_e1`, `arc_e2`, ..., the first ids no element of the file has, in the order of the map's arcs, so each stays a
  line of its own.
- An equivalence arc between two drawn glyphs (an entity and a tag or terminal) is a plain line.
- Tags and terminals: a tag is yEd's Tag (a box with a point; plain points right, the style property inverse left,
  the property orientation up or down, SBGN-ML's four orientations), its equivalence arc a plain line. A Process
  Description submap's terminal is a Tag too, a top-level node at the submap's border with the node property SBGN class
  terminal (yEd has no terminal). Read from GraphML, a tag inside a submap's box and meeting one of its sides, or one
  marked terminal and touching it, is that submap's terminal, and the submap stays a submap (else read as a phenotype,
  below); written to SBGN-ML, each terminal goes into its submap's glyph with its orientation, a line between an
  entity and a tag as an equivalence arc from the entity. CellDesigner and SBML core have no tag: tags, terminals and
  their arcs are left out there, said once (`graphml.without_tags`).
- Clone markers: read and written, their label with them (the node properties SBGN clone and SBGN clone label);
  CellDesigner has none, so they are left out there and said.
- A state variable's or unit's own look (a style naming its glyph id: fill, outline colour and width, text colour and
  size) and its own size (its bbox): the sizes, a first text size and outline width per glyph are read and drawn in
  GraphML; CellDesigner keeps none per icon (each residue and unit drawn white, outlined black, at its own size), so
  a glyph whose icons have their own colours or outline width is said there as left out, its sizes with it.
- Left out and printed: what the maps do not draw (annotation glyphs), and arcs of other classes. Association and dissociation are read as the
  generic process (MINERVA, Newt).
- Perturbing agent, submap and phenotype: CellDesigner has one glyph for all three (PHENOTYPE). In GraphML each has
  yEd's own glyph: yEd's PerturbingAgent and Submap are read as the phenotype with the node property SBGN class
  (perturbing agent, submap), written to SBGN-ML as that glyph with every arc, in and out, and to CellDesigner as a
  PHENOTYPE with the note line `SBGN class: ...`; a glyph changed to the Phenotype in yEd is a phenotype again. A
  Submap with terminals on its border is a submap with its terminals (above). SREBP's "Transcription of target genes"
  and "Cholesterol biosynthesis", yEd Submap glyphs with direct arcs, are submaps. Written to SBGN-ML, an arc leaving
  a plain phenotype is kept and printed: an SBGN phenotype takes no outgoing arc, so libsbgn's PD rules flag it, and
  whether it stands for a perturbing agent, a submap or neither is not guessed from its arcs. Direct arcs to and from
  a submap, without tags, are kept as drawn (libsbgn's PD rules flag them too; Newt opens them).

### Activity Flow

SBGN AF Level 1 Version 1.2 (Mi et al. 2015, doi:10.1515/jib-2015-265). An activity is drawn as the entity it comes from, CellDesigner's way: its
unit of information's shape gives the glyph (macromolecule, nucleic acid feature, simple chemical,
unspecified entity, complex; perturbation as a phenotype, as in CellDesigner; no unit: a protein), the
unit's label (the molecule's name) stays a unit of information. Positive, negative and unknown influence
become stimulation, inhibition and modulation between entities; necessary stimulation, logic arcs,
AND, OR, NOT, phenotype and compartments as in PD. A delay is a yEd Operator labelled τ, drawn as the
equivalence operator (the test file `tests/yed/delay.graphml`): one plain line in, one arc out (an
influence). CellDesigner and SBGN PD have no delay: there its input is joined to its target with the type of
the arc out of it (`graphml.without_delays`). Submaps, their terminals and tags as in PD
(yEd's Submap and Tags), whichever way the file names its language (`language="activity flow"` or the
specification's address in `version`). An equivalence arc is a plain line, yEd's consumption arc, from the
activity to the terminal or tag; CellDesigner and SBML core leave tags, terminals and their arcs out, as in PD.
Written back as Activity Flow: a map with activities (the node property "SBGN class" biological activity, as this
reader and the SBML-qual reader give it) and no process glyph is written with `language="activity flow"`, each entity
as a biological activity whose unit of information names its entity (none for a protein), stimulation, inhibition and
modulation as positive, negative and unknown influence, a delay as itself. Every other map is written as Process
Description. Tests: `tests/external/newt/af/` (Newt's TGF-beta map), `tests/test_sbml_qual.py` (SBML-qual to
SBGN-ML).

Hybrid PD-AF maps (Newt's `hybrid pd-af`, `hybrid sbgn`): an activity joined to a
PD entity by a performance arc is that entity, as in CellDesigner's reduced notation (one node for the
molecule and its activity): the activity box goes, its arcs start or end at the entity, straight, and a
message names both. An activity with two performance arcs is kept, its performance arcs left out (which
entity it stands for is not guessed). The rest of a hybrid map is read as PD: activities as above,
submaps as submaps. Tests: Newt's EGFR-PI3K/AKT-MAPK and insulin receptor samples in
`tests/external/newt/repository/`.

Activity labels (AF and hybrid): "activity" at the end of an activity's label goes
("SHC activity" is SHC), since the node is the molecule; a message lists them.

### Equivalence operator (PD 2.9.4)

yEd's SBGN palette draws it as an Operator labelled ≡ (Monospaced 18; the test file
`tests/yed/equivalence-operator.graphml`), the members joined to it by plain lines, one plain line
drawn from it to the generic entity. SBGN-ML: class `equivalence`, logic arcs in and one out, no label.
CellDesigner has no equivalence: written there as its unknown gate **?**, the line to the generic entity a
dashed stimulation.

## Checks

`python3 -m unittest` converts every map in `tests/maps/` to its `expected.sbgn`, reads it
back to the same meaning (`mapconv.check`), and validates it against libsbgn's schema (`tests/sbgnml/`, libsbgn commit 2aae05b, LGPL 2.1 or
Apache 2.0). libsbgn's semantic rules for PD (`validation/rules/sbgn_pd.sch`, XSLT 2) run
with Java and its Saxon jar:

    java -cp saxon9he.jar net.sf.saxon.Transform -s:sbgn_pd.sch -xsl:iso_schematron_message_xslt2.xsl -o:pd.xsl allow-foreign=true
    java -cp saxon9he.jar net.sf.saxon.Transform -s:<map>.sbgn -xsl:pd.xsl

(`iso_schematron_message_xslt2.xsl` is inside libsbgn's `validation/lib/ant-schematron.jar`.)
On the test maps they find the maps' own departures from SBGN PD, not
conversion errors: entities outside every compartment on a map that has compartments
(carnitine, glutaminase, eicosanoids, urea cycle, SREBP, BCAA SLC25A44, nNOS Ca2+), and
SREBP's stimulation arcs to and between submaps (reduced notation).

The files for Newt of every Atlas map, and the way back as GraphML for yEd, are made by
`sh tools/sbgn_test.sh <folder>`.
`tests/external/newt/pd/` also holds the samples as Newt saves them in CellDesigner and GPML. 

## Notes

A process's `<notes>` carries its statement (`Statement: ...`). A glyph's `<notes>` (XHTML body) carries the family name and the members' sites, the same lines as in
CellDesigner (docs/CELLDESIGNER.md, Notes), and the entity's own sites that no state variable holds (`PTM: ...`); read
back into Family, Member annotation and PTM. Every other line (a person's free text, `url:`, `Synonyms:`, a database's
blocks) is read into the GraphML property Notes, as read, and written back after those lines; a line break (`<br/>`) or a
paragraph ends a line.
An arc drawn dashed (CellDesigner's unknown catalysis, inhibition and the other unknown types; SBGN PD has
no unknown arc) carries the note "Unknown (a dashed arc)" and is read back dashed.

## Compared with momapy and SBGN PD 2.1

What the converter's biology model (model.py) records was compared with momapy 0.16.1 (A. Rougny; `sbgn/pd/model.py`,
`celldesigner/model.py`) and with SBGN PD Level 1 Version 2.1 (Balci, Rougny et al. 2026,
doi:10.1515/jib-2025-0018; source github.com/sbgn/process-descriptions, commit 1558ba5):
- Recorded as momapy does: names, state variables with sites, units of information, annotations
  (qualifier, resource), complex members with their own states, multimer count, family and members,
  logic gates, equivalence, source and sink, reversible processes, nested compartments, dashed arcs, and a
  consumption's or production's cardinality (momapy's stoichiometry): an arc's `cardinality` glyph, read and written (a
  `stoichiometry` glyph, as Reactome's export names it, read as the same and written as `cardinality`, the only class
  libSBGN's schema has for it), CellDesigner's stoichiometry other than 1, a number labelled on a yEd line; written only where one is set, its box
  beside the line, at its place along it (the bbox read back as that place; the middle by default).
- Not recorded: the kind of process (omitted, uncertain;
  read and written, not compared).
- In momapy, not on the maps: CellDesigner protein types (receptor, ion channel, truncated), gene and
  RNA regions, CellDesigner reaction types (transport, transcription, translation, heterodimer
  association, truncation), units of information on compartments.
- SBGN PD 2.1 (changes from 2.0: wording of must and should, a state variable with only a name, a unit
  of information rule, connectivity table, empty set without clone marker): duplicated entity pool
  nodes are allowed only with a clone marker (Duplication rules), which the converter's SBGN-ML writes only where the
  input has one, never adding it
  (287 entities drawn more than once on the 28 reference GraphML maps; tools
  add them automatically, and if the converter ever writes them, it does so automatically, never as an
  option); the rule that a state variable
  on one EPN is on all its equivalent EPNs holds on all 28 maps.

{% endraw %}
