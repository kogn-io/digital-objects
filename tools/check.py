"""Check vocabularies and examples, then copy the Turtle files to _site/vocab/.

Checks:
- every vocab/*.ttl and examples/*.trig parses;
- every dobj class and property has rdfs:isDefinedBy and rdfs:label/rdfs:comment in de and en;
- every dobj term used in alignment.ttl or in an example is defined in ontology.ttl;
- in examples, object properties point to resources and datatype properties carry a literal of their range;
- every named graph in an example is typed in the default graph as a provenance set or a rejection set;
- recognition hints (dobj:stableIdentifier, dobj:carriedIdentifier) appear only in source sets, because
  only the system reports them (D5);
- examples/holding-categories.rq returns exactly the expected categories for rejected-category.trig;
- examples/rule-feedback.rq returns exactly the rejected rule statement of rejected-category.trig.
"""
import shutil
import sys
from pathlib import Path

from rdflib import Dataset, Graph, Literal, Namespace, URIRef
from rdflib.namespace import OWL, RDF, RDFS, XSD

ROOT = Path(__file__).resolve().parent.parent
DOBJ = Namespace("https://w3id.org/kognio/digital-objects/")
EX = Namespace("https://example.org/")
errors = []


def parse(graph, path, fmt):
    try:
        graph.parse(path, format=fmt)
        return True
    except Exception as exc:  # report every broken file, not only the first
        errors.append(f"{path.name}: {exc}")
        return False


def dobj_terms(graph_or_quads):
    for statement in graph_or_quads:
        for term in statement[:3]:
            if isinstance(term, URIRef) and str(term).startswith(str(DOBJ)):
                yield term


ontology = Graph()
if not parse(ontology, ROOT / "vocab" / "ontology.ttl", "turtle"):
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)

defined = {DOBJ.ontology, DOBJ.alignment}
for kind in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty):
    for term in ontology.subjects(RDF.type, kind):
        defined.add(term)
        if not str(term).startswith(str(DOBJ)):
            errors.append(f"ontology.ttl: {term} lies outside the dobj namespace")
        if (term, RDFS.isDefinedBy, DOBJ.ontology) not in ontology:
            errors.append(f"ontology.ttl: {term} needs rdfs:isDefinedBy dobj:ontology")
        for prop in (RDFS.label, RDFS.comment):
            if not {"de", "en"} <= {v.language for v in ontology.objects(term, prop)}:
                errors.append(f"ontology.ttl: {term} needs {prop.n3(ontology.namespace_manager)} in de and en")

vocab = Graph()
for path in sorted((ROOT / "vocab").glob("*.ttl")):
    single = Graph()
    if parse(single, path, "turtle"):
        vocab += single
        for term in dobj_terms(single):
            if term not in defined:
                errors.append(f"{path.name}: {term} is not defined in ontology.ttl")

object_props = set(ontology.subjects(RDF.type, OWL.ObjectProperty))
datatype_props = {p: ontology.value(p, RDFS.range) for p in ontology.subjects(RDF.type, OWL.DatatypeProperty)}
set_types = {DOBJ.SourceSet, DOBJ.ManualSet, DOBJ.DerivedSet, DOBJ.RejectionSet}
recognition_hints = {DOBJ.stableIdentifier, DOBJ.carriedIdentifier}
query = (ROOT / "examples" / "holding-categories.rq").read_text()
feedback_query = (ROOT / "examples" / "rule-feedback.rq").read_text()

for path in sorted((ROOT / "examples").glob("*.trig")):
    data = Dataset()
    if not parse(data, path, "trig"):
        continue
    for term in dobj_terms(data.quads()):
        if term not in defined:
            errors.append(f"{path.name}: {term} is not defined in ontology.ttl")
    for s, p, o, _ in data.quads():
        if p in object_props and isinstance(o, Literal):
            errors.append(f"{path.name}: {p} needs a resource, got literal {o!r}")
        if p in datatype_props:
            expected = datatype_props[p]
            actual = o.datatype or XSD.string if isinstance(o, Literal) else None
            if actual != expected:
                errors.append(f"{path.name}: {p} needs a {expected} literal, got {o!r}")
            elif o.ill_typed:
                errors.append(f"{path.name}: {p} has an ill-typed value {o!r}")
    default = data.default_graph
    for graph in data.graphs():
        name = graph.identifier
        if name == default.identifier or len(graph) == 0:
            continue
        if not set(default.objects(name, RDF.type)) & set_types:
            errors.append(f"{path.name}: named graph {name} is not typed as a provenance or rejection set")
    for s, p, o, g in data.quads():
        if p in recognition_hints and (g, RDF.type, DOBJ.SourceSet) not in default:
            errors.append(f"{path.name}: {p} may only appear in a source set, found in {g}")
    if path.name == "rejected-category.trig":
        for triple in ontology:  # rdfs:subClassOf* in the query needs the ontology
            default.add(triple)
        result = {(str(r.object), str(r.category)) for r in data.query(query)}
        expected = {(str(EX["mail-0815"]), str(EX.newsletter))}
        if result != expected:
            errors.append(f"{path.name}: holding-categories.rq returned {sorted(result)}, expected {sorted(expected)}")
        result = {tuple(str(v) for v in r) for r in data.query(feedback_query)}
        expected = {(str(EX.adRule), str(EX["mail-0815"]), str(DOBJ.category), str(EX.advertising))}
        if result != expected:
            errors.append(f"{path.name}: rule-feedback.rq returned {sorted(result)}, expected {sorted(expected)}")

if errors:
    print("\n".join(sorted(set(errors))), file=sys.stderr)
    sys.exit(1)

shutil.rmtree(ROOT / "_site", ignore_errors=True)
site = ROOT / "_site" / "vocab"
site.mkdir(parents=True)
for path in (ROOT / "vocab").glob("*.ttl"):
    shutil.copy(path, site / path.name)
print(f"ok: {len(vocab)} vocabulary triples, examples checked, _site/ written")
