# What a yEd map must keep to convert: the SBGN Process Description rules, with one exception:
# stimulation, inhibition, modulation and trigger may join two entities (from a
# logic gate stimulation and inhibition),
# CellDesigner's reduced notation in place of an Activity Flow map. yEd draws anything, so a map can look right and
# be wrong inside: a shape laid on a protein in place of a state variable, a node drawn inside
# a complex without being part of it, an arrow from another palette. Each problem is an
# element id and a reason; the element is left out of the conversion and marked red in a copy
# of the GraphML (mark).
#   python3 -m mapconv.rules <map.graphml> [<marked.graphml>]
#   python3 -m mapconv.rules --table   the converter's table of features (FEATURES), as JSON
import sys
from dataclasses import dataclass, replace
from lxml import etree
from . import graphml, report
from .graphml import DELAY, EQUIV
from .celldesigner import CLASS

PROCESSES = ('Process', 'OmittedProcess', 'UncertainProcess')
MODIFIERS = ('catalysis', 'inhibition', 'modulation', 'stimulation', 'trigger')
REDUCED = ('stimulation', 'inhibition', 'modulation', 'trigger')  # allowed between two entities, also from a logic gate
RED = '#FF0000'


# The converter's table of features: one row per feature of the notation matrix (its id, or its feature's name where
# the matrix gives no id), what each conversion does with it, in the matrix's codes: K kept, A written another way
# (said where the row's message says it), M left out or changed with a message, S left out silently, E the conversion
# fails, - not met in that direction. Directions as the matrix names them (DIRECTIONS). Read by the messages of a loss
# (lost), the count check (count.py: a row's kind counted in every format, a difference said from the row) and the
# test against the matrix. A change to what a writer does with a feature changes its row here in the same commit.
DIRECTIONS = {'cd_sbgn': ('celldesigner', 'sbgnml'), 'sbgn_cd': ('sbgnml', 'celldesigner'),
              'cd_gml': ('celldesigner', 'graphml'), 'gml_cd': ('graphml', 'celldesigner'),
              'sbgn_gml': ('sbgnml', 'graphml'), 'gml_sbgn': ('graphml', 'sbgnml'), 'to_sbml': (None, 'sbml')}
FORM = {'celldesigner': 'CellDesigner', 'sbgnml': 'SBGN-ML', 'graphml': 'GraphML', 'sbml': 'SBML'}


@dataclass(frozen=True)
class Feature:
    id: str          # the matrix's id (several ids of one row joined by commas), or its feature's name
    one: str         # its name, one and several: the words its messages and the count check use
    many: str
    codes: str       # one code per direction, in the order of DIRECTIONS
    count: str = ''  # the count check's kind for it (count.py), '' when not counted
    words: tuple = ()  # more words by which a message names it

    def code(self, direction):
        return self.codes[list(DIRECTIONS).index(direction)]


F = Feature  # the table's rows written short
FEATURES = {f.id: f for f in (
    #   id                                   one, many                                       cd_sbgn ... to_sbml
    F('macromolecule,simple-chemical,nucleic-acid-feature,unspecified-entity,complex,phenotype,empty-set',
      'entity', 'entities', 'KKKKKKK'),
    F('process,omitted-process,uncertain-process', 'process', 'processes', 'KKAKKKK', 'process'),
    F('association', 'association', 'associations and dissociations', 'KKASKKK'),
    F('reduced-notation', 'line between entities', 'lines between entities', 'KAKMKMA'),
    F('gate', 'logic gate', 'logic gates', 'KKKKKKA', 'logic gate', ('gate',)),
    F('gate-into-gate', 'logic gate into a gate', 'logic gates into a gate', '-M-MKKA', '', ('gate',)),
    F('demerging-arcs', 'logic gate with several lines out', 'logic gates with several lines out', '-A-AKKA'),
    F('equivalence', 'equivalence operator', 'equivalence operators', '-A-MKMM', '', ('equivalence',)),
    F('delay', 'delay', 'delays', '-A-AKK-'),
    F('state-variable-complex', 'complex with state variables', 'complexes with state variables', 'KMKMKKA'),
    F('unit-elsewhere', 'unit of information on a compartment', 'units of information on a compartment', '-M--KK-'),
    F('complex-multimer', 'multimer', 'multimers', 'KAKAKKA'),
    F('icon-look', 'glyph whose state variables or units have their own look',
      'glyphs whose state variables or units have their own look', '-M-SASS'),
    F('compartment', 'compartment', 'compartments', 'KKKMKKK', 'compartment'),
    F('tag,terminal', 'tag', 'tags', '-M-MKKM', 'tag', ('terminal',)),
    F('submap', 'submap', 'submaps', '-A-AKK-'),
    F('clone-markers', 'clone marker', 'clone markers', '-M-MKKS', 'clone marker'),
    F('activity', 'activity', 'activities', '-S--KK-'),
    F('State variables', 'state variable', 'state variables', 'KAKAKKA', 'state variable', ('residue', 'structural state')),
    F('Units of information, several', 'unit of information', 'units of information', 'KAKAKKA', 'unit of information',
      ('unit',)),
    F('Unknown (dashed) arc', 'dashed line', 'dashed lines', 'AAKAKAS', 'dashed line', ('dashed', 'unknown')),
    F('Line colour and width', 'coloured line', 'coloured lines', 'KMKMKKA', 'coloured line', ('line colour',)),
)}
del F
COUNTED = {f.count: f for f in FEATURES.values() if f.count}


def direction(source, target):
    # the matrix's direction from a map's format to a file's (count.format_of's names); None for one it has no column for
    if target == 'sbml':
        return 'to_sbml'
    return next((d for d, st in DIRECTIONS.items() if st == (source, target)), None)


def lost(fid, items, target, instead=''):
    # the message of a feature a format has no form for, in one wording for every writer: how many, the row's name, the
    # format, what is written in its place (instead) or left out, the elements named
    f, n, items = FEATURES[fid], len(items), list(dict.fromkeys(items))  # each element counted, each name said once
    if not n:
        return
    report.say('left out', '%d %s: no %s form, %s (%s)' % (
        n, f.one if n == 1 else f.many, target, instead or 'left out', ', '.join(items[:5]) + (' ...' if len(items) > 5 else '')))


def written(fid, items, target, how):
    # the message of a feature written another way (the table's A), in the same wording as lost
    f, n, items = FEATURES[fid], len(items), list(dict.fromkeys(items))
    if n:
        report.say('changed', '%d %s: %s in %s (%s)' % (n, f.one if n == 1 else f.many, how, target,
                                                      ', '.join(items[:5]) + (' ...' if len(items) > 5 else '')))


def table():
    # the rows as the test against the matrix reads them: {id: {direction: code}}
    return {f.id: dict(zip(DIRECTIONS, f.codes)) for f in FEATURES.values()}


def problems(m, outside=None, drawing=True):
    # outside, a list: the elements part of a compartment but drawn outside it go there, kept (CellDesigner places a
    # species in a compartment by name, wherever it is drawn: 45 on ACSN's invasion map), not into the problems.
    # drawing: also what is checked because yEd draws anything (a shape for a state variable, a node inside a group it
    # is no part of, a shape laid on an entity); False for a file whose format says what each glyph is (CellDesigner,
    # SBGN-ML), where only the notation's rules are checked (checked)
    N, out = m.nodes, []
    ents = {i for i, d in N.items() if d.kind in CLASS}
    procs = {i for i, d in N.items() if d.kind in PROCESSES}
    ops = {i for i, d in N.items() if d.kind == 'Operator'}
    groups = {i for i, d in N.items() if d.kind == 'Compartment' or (d.kind == 'Complex' and any(e.parent == i for e in N.values()))}

    def up(i):  # the groups around i, nearest first
        q = N[i].parent
        while q in N:
            yield q
            q = N[q].parent
    inside = lambda a, b, t=1.0: (b[0] - t <= a[0] and a[0] + a[2] <= b[0] + b[2] + t and
                                  b[1] - t <= a[1] and a[1] + a[3] <= b[1] + b[3] + t)

    for i, d in N.items():
        if d.kind in ('StateVariable', 'UnitOfInformation'):
            out.append((i, 'a %s drawn as a node of its own: make it a label of its entity' % d.kind)); continue
        if i not in ents | procs | ops | groups and d.kind not in ('Compartment', 'Tag'):
            out.append((i, 'not an SBGN glyph (%s)' % d.kind)); continue
        if d.kind == 'SimpleChemical' and any(t.split('@')[0] for t, _, _ in d.states):
            out.append((i, 'a simple chemical carries no state variable'))
        if not drawing:  # the rest is the drawing's: where a node lies
            continue
        p = N[d.parent] if d.parent in N else None
        if p is not None and not p.outline and not inside(d.box, p.box):  # an oval's members come from the drawing
            why = (i, 'part of %s but drawn outside it' % (p.labels[0] if p.labels and p.labels[0] else p.kind))
            (outside if outside is not None and p.kind == 'Compartment' else out).append(why)
        if i in procs | ops:
            continue
        # the innermost group whose box holds this node on the drawing must be one it belongs to
        around = [g for g in groups if g != i and i not in up(g) and not N[g].outline and inside(d.box, N[g].box, 0)]
        if around:
            g = min(around, key=lambda g: N[g].box[2] * N[g].box[3])
            if g not in up(i) and (N[g].kind == 'Complex' or d.kind != 'Compartment'):
                out.append((i, 'inside %s on the drawing but not part of it' % (N[g].labels[0] if N[g].labels and N[g].labels[0] else N[g].kind)))
    # a smaller node laid on an entity it does not belong to, its centre on the entity's border
    # or inside it: a shape in place of a state variable (two nodes touching are layout)
    flagged = {i for i, _ in out}
    for a in (i for i in N if drawing and i not in groups and i not in flagged and N[i].kind != 'Tag'):  # a terminal lies on its submap
        x, y, w, h = N[a].box
        for b in ents - groups:
            bx, by, bw, bh = N[b].box
            if a != b and b not in up(a) and w * h < bw * bh and \
                    bx - 2 <= x + w / 2 <= bx + bw + 2 and by - 2 <= y + h / 2 <= by + bh + 2:
                out.append((a, 'laid on %s without being part of it' % (N[b].labels[0] or N[b].kind))); break

    bad = {i for i, _ in out}
    epn = ents
    for e in m.arcs:
        s, t, h = e.source, e.target, e.head
        if s in bad or t in bad:
            continue
        why = None
        if N[s].kind == 'Compartment' or N[t].kind == 'Compartment':
            why = 'an arc ends on a compartment (CellDesigner joins species only)'
        elif h is not None and h not in ('production',) + MODIFIERS:
            why = 'an arrow outside the SBGN palette (%s)' % h[6:]
        elif h is None:  # consumption, or a logic arc into an operator: drawn either way
            pair = {s, t}
            tags = sum(N[x].kind == 'Tag' for x in pair)
            if tags == 2:
                why = 'a line between two tags: an equivalence arc joins an entity and a tag'
            elif tags == 1:
                if not pair & epn:
                    why = 'a tag is joined to an entity by an equivalence arc'
            elif s in epn and t in epn:  # an Activity Flow equivalence arc (to a submap) read into yEd
                why = 'a plain line between two entities (an equivalence arc) has no CellDesigner or SBGN PD form'
            elif not (pair & procs and pair & epn) and not (pair & ops and pair & (epn | ops)):
                why = 'a plain line must join an entity and a process (or a logic gate)'
        elif h == 'production':
            if s in epn and t in procs:
                why = 'a production arrow points away from its process'
            elif not (s in procs and t in epn):
                why = 'a production arrow must run from a process to an entity'
        elif (s in epn or s in ops) and t in epn:  # reduced notation, between entities or from a logic gate
            if h not in REDUCED:
                why = 'a %s arc must end on a process' % h
        elif not (s in epn | ops and t in procs):
            why = 'a %s arc must run from an entity (or a logic gate) to a process' % h
        if why:
            out.append((e.id, why))
    # a process needs something in and something out (reversible: products on both sides)
    ok = [e for e in m.arcs if e.id not in {i for i, _ in out}]
    for p in sorted(procs - bad):  # in a fixed order, as the messages are compared
        cons = sum(1 for e in ok if e.head is None and p in (e.source, e.target))
        prod = sum(1 for e in ok if e.head == 'production' and e.source == p)
        if not (cons and prod or prod >= 2):
            out.append((p, 'a process needs a reactant and a product (a source or sink when there is none)'))
    for o in sorted(ops - bad):
        if N[o].labels[:1] == [EQUIV]:
            # the equivalence operator (the spec, 2.9.4): entities in, one plain line out to the generic entity
            ends = [e.target if e.source == o else e.source for e in ok if o in (e.source, e.target)]
            if any(x not in epn for x in ends):
                out.append((o, 'an equivalence operator joins entities only'))
            elif sum(1 for e in ok if e.source == o) != 1 or len(ends) < 3:
                out.append((o, 'an equivalence operator needs two or more entities in and one line out (drawn from it)'))
        # its output: a modifier arc (to a process, or reduced to an entity) or a plain line into another gate
        elif not any(e.source == o and (e.head in MODIFIERS or e.head is None and e.target in ops) for e in ok):
            out.append((o, 'a logic gate needs an arc out of it'))
        elif N[o].labels[:1] == [DELAY] and sum(1 for e in ok if o in (e.source, e.target)) != 2:
            out.append((o, 'a delay (Activity Flow) has one input and one arc out of it'))
    return out


def checked(m):
    # a CellDesigner or SBGN-ML map with the notation's rules checked (problems, drawing=False): each break said as a
    # warning, nothing left out, as the file says what each glyph is; the map itself returned
    by = {}  # one line per rule broken, its elements named, as the losses are said
    for (i, why), x in zip(found := problems(m, drawing=False), elements(m, found)):
        by.setdefault(why, []).append(x)
    for why, its in by.items():
        report.say('warning', 'not SBGN Process Description, %d: %s: %s' % (
            len(its), why, '; '.join(its[:5]) + (' ...' if len(its) > 5 else '')))
    return m


def arc_kind(N, e):
    # an arc's kind in the words of the count check (count.py): its head, a consumption, or a gate's logic arc
    if e.head:
        return e.head
    return 'logic arc' if 'Operator' in (N[e.source].kind, N[e.target].kind) else 'consumption'


def arc_words(N, e):
    # the arc's kind followed by 'arc' once: 'stimulation arc', 'logic arc'
    k = arc_kind(N, e)
    return k if k.endswith(' arc') else k + ' arc'


def name(N, n):
    # a node as found on the drawing: its label, a complex without one by its members, else its kind
    if N[n].labels and N[n].labels[0]:
        return ' '.join(N[n].labels[0].split())
    parts = [name(N, k) for k, d in N.items() if d.parent == n] if N[n].kind == 'Complex' else []
    return ':'.join(parts) or N[n].kind


def elements(m, found):
    # each problem's element by its id and as it is found on the drawing: a node by its name, an arc by its ends
    N, arcs = m.nodes, {e.id: e for e in m.arcs}
    what = lambda i: name(N, i) if i in N else '%s %s → %s' % (arc_words(N, arcs[i]), name(N, arcs[i].source),
                                                                     name(N, arcs[i].target))
    return ['%s (%s)' % (i, what(i)) for i, _ in found]


def lines(m, found):
    # each problem as one line: its element, then the rule
    return ['%s: %s' % (x, r) for x, (_, r) in zip(elements(m, found), found)]


def clean(m, found):
    # the map without the problem elements and the arcs at removed nodes; a removed complex takes
    # its members with it, what a removed compartment holds moves to the compartment around it
    gone, N = {i for i, _ in found}, m.nodes
    def left_out(i):  # a problem element, or a member of a complex that is one
        q = i
        while q in N:
            if q in gone and (q == i or N[q].kind == 'Complex'):
                return True
            q = N[q].parent
        return False
    def kept(q):  # the nearest enclosing node that stays
        while q in gone:
            q = N[q].parent
        return q
    nodes = {i: d if kept(d.parent) == d.parent else replace(d, parent=kept(d.parent)) for i, d in N.items() if not left_out(i)}
    arcs = []
    for e in m.arcs:
        if e.id in gone:
            continue
        lost = [x for x in (e.source, e.target) if x not in nodes]
        if lost:  # named one by one, so the count check finds every line that goes with a left-out element
            report.say('left out', '%s (%s %s → %s): its end %s left out, the line with it' % (
                e.id, arc_words(N, e), name(N, e.source), name(N, e.target), ' and '.join(name(N, x) for x in lost)))
            continue
        arcs.append(e)
    return joined(replace(m, nodes=nodes, arcs=arcs))


def joined(m):
    # the map with every arc at a complex's member joined to the complex, or left out (to_complex); for every input
    # before it is written (GraphML in clean, CellDesigner and SBGN-ML in routes), not when a file is only shown
    nodes, ends, out = m.nodes, {(e.source, e.target, e.head) for e in m.arcs}, []
    for e in m.arcs:
        j = to_complex(nodes, e)
        if j is not e and j is not None and (j.source, j.target, j.head) in ends:  # the complex has that arc already
            report.say('left out', '%s (%s arc %s → %s): drawn to a member, the same arc as its complex\'s, left out' % (
                e.id, arc_kind(nodes, e), name(nodes, e.source), name(nodes, e.target)))
            continue
        if j is not None:
            ends.add((j.source, j.target, j.head))
            out.append(j)
    return replace(m, arcs=out) if out != m.arcs else m


def to_complex(N, e):
    # an arc drawn to a complex's member joins the complex (the outermost, for a complex in a complex): a process
    # consumes, makes or is modified by the complex, never by one of its parts; its bends kept, its end on the
    # complex's border as any arc's. None for an arc within one complex
    def outer(i):
        q, out = N[i].parent, None
        while q in N:
            if N[q].kind == 'Complex':
                out = q
            q = N[q].parent
        return out
    s, t = outer(e.source), outer(e.target)
    if not s and not t:
        return e
    lab = lambda n: name(N, n)
    if (s or e.source) == (t or e.target):  # between two parts of one complex, or a part and its complex
        report.say('left out', '%s (%s arc %s → %s): within the complex %s, left out' % (
            e.id, arc_kind(N, e), lab(e.source), lab(e.target), lab(s or t)))
        return None
    for member, c in ((e.source, s), (e.target, t)):
        if c:
            report.say('changed', '%s (%s arc %s → %s): drawn to %s, a member of %s, joined to the complex' % (
                e.id, arc_kind(N, e), lab(e.source), lab(e.target), lab(member), lab(c)))
    return replace(e, source=s or e.source, target=t or e.target,
                   source_at=(0.0, 0.0) if s else e.source_at, target_at=(0.0, 0.0) if t else e.target_at)


def mark(path, found):
    # the GraphML with each problem element drawn red and its reason as its description
    # (yEd shows it on hover); nothing else changes
    NS, G = graphml.NS, '{%s}' % graphml.NS['g']
    t = etree.parse(path)
    root = t.getroot()
    keys = {(k.get('for'), k.get('attr.name')): k.get('id') for k in root.findall('g:key', NS)}
    why = dict(found)
    for tag, style in (('node', 'BorderStyle'), ('edge', 'LineStyle')):
        k = keys.get((tag, 'description'))
        if k is None:
            k = keys[tag, 'description'] = 'd_problem_' + tag
            root.insert(0, etree.Element(G + 'key', {'attr.name': 'description', 'attr.type': 'string', 'for': tag, 'id': k}))
        for x in root.iter(G + tag):
            if x.get('id') not in why:
                continue
            for s in x.iterfind('g:data//y:' + style, NS):
                s.set('color', RED); s.set('width', '3.0')
            d = x.find('g:data[@key="%s"]' % k, NS)
            if d is None:
                d = etree.Element(G + 'data', key=k); x.insert(0, d)
            d.text = why[x.get('id')]
    return etree.tostring(t, xml_declaration=True, encoding='UTF-8').decode('utf-8')


if __name__ == '__main__':
    if sys.argv[1:] == ['--table']:  # the table as JSON, for the test against the matrix
        import json
        print(json.dumps(table(), indent=1)); sys.exit()
    m = graphml.read(sys.argv[1])
    found = problems(m)
    print('\n'.join(lines(m, found)))
    if len(sys.argv) > 2 and found:
        with open(sys.argv[2], 'w', encoding='utf-8') as f:
            f.write(mark(sys.argv[1], found))
