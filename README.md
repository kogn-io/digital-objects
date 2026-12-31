# Digital Objects

Ontologie für digitale Objekte, die Systeme wie Postfächer oder Dateisysteme halten: wo ein Objekt
liegt, was es enthält, welche Angaben daran hängen und woher diese Angaben stammen. Zweisprachig
(Deutsch, Englisch), unabhängig von einem bestimmten Produkt.

*English: An OWL ontology for digital objects held by systems such as mailboxes or file systems —
location, containment, statements about an object and their provenance, kept in named graphs per origin.
Labels and comments are bilingual; this README and the decision log are in German. Draft, IRIs unstable
until 1.0.*

**Basis-IRI:** `https://w3id.org/kognio/digital-objects/`, Präfix `dobj:`. Die Adresse führt im Browser zu
diesem Repository, mit `Accept: text/turtle` zu `vocab/ontology.ttl`.

**Turtle:** https://kogn-io.github.io/digital-objects/vocab/ontology.ttl,
https://kogn-io.github.io/digital-objects/vocab/alignment.ttl

> Status: Entwurf. Bis Version 1.0 können sich IRIs und Struktur ohne Übergang ändern; erst ab 1.0
> werden Begriffe nur noch stillgelegt, nicht entfernt.

## Inhalt

| Datei | Inhalt |
|---|---|
| `vocab/ontology.ttl` | Klassen und Eigenschaften, maßgebliche Quelle |
| `vocab/alignment.ttl` | Verknüpfung mit PREMIS 3, PROV-O, RiC-O 1.1 und DCTERMS |
| `examples/*.trig` | erfundene Beispieldaten, geprüft wie die Vokabulare |
| `examples/holding-categories.rq` | Abfrage der geltenden Kategorien (siehe „Abfragen“) |
| `examples/rule-feedback.rq` | Abfrage, bei welchen Objekten sich eine Regel geirrt hat (siehe „Abfragen“) |
| `docs/decisions.md` | Entscheidungen mit Begründung |

## Modell in Kürze

- Ein **System** (`dobj:System`) hält **digitale Objekte** (`dobj:DigitalObject`), etwa ein Postfach
  seine Mails. Jedes Objekt hat im System eine **lokale Kennung**, die das System vergibt, und liegt an
  einem oder mehreren **Containern** (`dobj:Container`). Ein Objekt kann weitere enthalten
  (`dobj:hasPart`), etwa eine Mail ihren Anhang.
- Ein digitales Objekt ist der Träger und kann einen oder mehrere **Records** enthalten (D4). Was ein Record
  ist, erklärt die [records-Taxonomie](https://github.com/kogn-io/records).
- Wandert ein Objekt im System in einen anderen Container, kann sich seine Kennung ändern; das Objekt
  bleibt dasselbe. Wiedererkennen lässt es sich an einer **stabilen Kennung** (`dobj:stableIdentifier`),
  sonst an einer **mitgeführten Kennung** (`dobj:carriedIdentifier`) samt weiteren Angaben. Beides sind
  Hinweise, keine Identitätsversprechen (D5).
- Angaben über ein Objekt (Titel, Schlagwort, Kategorie, Empfangszeit, Gelesen-Stand) stehen in
  **Herkunftsmengen**: benannten Graphen je Herkunft, im Standardgraphen typisiert. Was das System selbst
  meldet, liegt in einer **Quellmenge**, was ein Mensch setzt in einer **Handmenge**, was eine Regel
  ableitet in einer **Regelmenge** (`dobj:DerivedSet`). Was ein Mensch ablehnt, liegt in einer
  **Ablehnungsmenge** und gilt nicht.
- Fachliche Kategorien bringt die Ontologie nicht mit; sie kommen aus offenen SKOS-Vokabularen, etwa der
  [records-Taxonomie](https://github.com/kogn-io/records).

## Abfragen

Eine Angabe gilt, wenn sie in einer Herkunftsmenge steht und in keiner Ablehnungsmenge (D6). Abgelehnte
Angaben stehen als gewöhnliche Tripel im Ablehnungsgraphen. **Nie ungefiltert über die Vereinigung aller
Graphen lesen** (etwa über einen Union-Default-Graph oder einen Reasoner über alle Graphen): dann erscheinen
abgelehnte Angaben als geltend. Die Abfrage `examples/holding-categories.rq` zeigt das Muster:

```sparql
SELECT DISTINCT ?object ?category WHERE {
    ?set a ?setType .
    ?setType rdfs:subClassOf* dobj:ProvenanceSet .
    GRAPH ?set { ?object dobj:category ?category }
    FILTER NOT EXISTS {
        ?rejection a dobj:RejectionSet .
        GRAPH ?rejection { ?object dobj:category ?category }
    }
}
```

`rdfs:subClassOf*` braucht die Ontologie im Standardgraphen; ohne sie die drei Unterklassen aufzählen.
Ein benannter Graph ohne Typ im Standardgraphen zählt nicht.

Eine Ablehnung heißt „diese Angabe ist falsch“ und gilt für alle Abnehmer. Die Korrektur läuft über die
Handmenge: Wer eine falsche Angabe ablehnt, setzt die richtige von Hand. Was eine Anwendung nur nicht
anzeigen will, gehört in ihre Ansicht, nicht in eine Ablehnungsmenge.

Abgelehnte Angaben einer Regelmenge sind die Rückmeldung an die Regel: Sie zeigen, bei welchem Objekt sich
eine Regel geirrt hat (`examples/rule-feedback.rq`). Abgelehnte Angaben einer Quellmenge sind kein
Regelfehler und erscheinen dort nicht.

```sparql
SELECT DISTINCT ?rule ?object ?property ?value WHERE {
    ?derived a dobj:DerivedSet ; dobj:derivedBy ?rule .
    ?rejection a dobj:RejectionSet .
    GRAPH ?derived { ?object ?property ?value }
    GRAPH ?rejection { ?object ?property ?value }
}
```

## Bewusst nicht enthalten

Eine Klasse kommt erst hinein, wenn ein Abnehmer sie braucht (D1). Noch offen und daher draußen:
weitere Nachrichtenfelder, Versionen eines Objekts, die Übertragung zwischen Systemen und mit ihr der
übergeordnete Container (D5), eine Eigenschaft vom digitalen Objekt zu den Records, die es enthält, und eine vom
herausgelösten Objekt zu seinem Original (D4) sowie ein Regelformat.

Bewusst nicht hier:

- **Absender:** eine Rolle am Record, die die records-Taxonomie führt (dort E40); bei einem
  weitergeleiteten Anhang ist der Aussteller Absender, nicht der Weiterleitende.
- **Bestände über mehrere Systeme:** Wer Objekte aus mehreren Systemen sammelt, ist selbst ein System (D3).
- **Platzierungsregeln:** Wohin ein Record gehört, folgt aus seiner Klassifikation in records und aus
  Platzierungsregeln (`plcm:`), nicht aus dieser Ontologie (D5).

## Prüfen

```bash
pip install rdflib==7.6.0
python3 tools/check.py
```

Die CI führt dieselbe Prüfung bei jedem Push auf `main` und jedem Pull Request aus und veröffentlicht
`main` auf GitHub Pages (nur die Turtle-Dateien unter `vocab/`).

## Lizenz

Repository unter Apache-2.0 (`LICENSE`), die Vokabulare unter `vocab/` unter CC BY 4.0 (`vocab/LICENSE`).
