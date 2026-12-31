# Entscheidungen

## D1 Eine Klasse kommt nur hinein, wenn ein Abnehmer sie heute braucht

Die Ontologie wächst mit ihren Abnehmern, nicht auf Vorrat. Ein Abnehmer ist eine Anwendung oder ein
Vokabular, das die Klasse heute verwendet. Begriffe, deren Bedeutung noch nicht entschieden ist, bleiben
draußen, auch wenn sie absehbar kommen (siehe README, „Bewusst nicht enthalten“).

## D2 Nur Klassen und Eigenschaften, keine Instanzen

`vocab/` enthält das Schema. Konkrete Systeme, Container, Fähigkeiten und Objekte sind Instanzdaten der
Anwendungen; Beispiele dafür stehen unter `examples/` und sind erfunden.

## D3 Alle Systeme sind gleichrangig; ein Objekt gehört zu genau einem System

Es gibt kein führendes System. Liegt derselbe Inhalt in zwei Systemen, etwa eine Police als Mail-Anhang
und als Datei, sind das zwei digitale Objekte mit je eigenen Angaben (`examples/file-in-two-systems.trig`).
Wie die beiden zusammenhängen, regelt erst die Übertragung, die noch offen ist.

## D4 Digitales Objekt ist nicht Record

Ein digitales Objekt ist der Träger: das, was ein System einzeln ansprechen kann. Es kann einen oder
mehrere Records enthalten: Eine Mail mit einem Newsletter ist ein digitales Objekt; der Newsletter kann ein
Record sein und weitere Records enthalten. Was ein Record ist, erklärt die [records-Taxonomie](https://github.com/kogn-io/records) (`ont:Record`), nicht diese Ontologie.

Wird ein einzelner Record herausgelöst, etwa eine Rechnung aus einem Sammel-Scan, entsteht ein weiteres
digitales Objekt. Das Original bleibt ganz erhalten. Eine Eigenschaft, die beide verbindet, gibt es noch
nicht (D1).

Eine Eigenschaft, die ein digitales Objekt mit seinen Records verbindet, gibt es noch nicht; sie kommt erst,
wenn ein Abnehmer sie braucht (D1). `dobj:hasPart` ist dafür nicht gedacht: Es beschreibt nur den Aufbau aus
digitalen Objekten (Anhang einer Mail), weder enthaltene Records noch „Anlage zu“ im fachlichen Sinn. Das
Alignment nennt `rico:Instantiation` nur als `rdfs:seeAlso`.

Noch offen: `dobj:category` hängt am digitalen Objekt. Enthält es mehrere Records, ist nicht ablesbar, für
welchen die Kategorie gilt.

Geändert am 2026-12-31: Vorher setzte D4 den Record mit einem Nachweis gleich und nannte den Newsletter als
Objekt, das nichts belegt. Das ist überholt, weil records die Beschreibung von `rico:Record` aus RiC-O 1.1
übernimmt. Unverändert gilt, dass Träger und Record zweierlei sind.

## D5 Der Container ist der Ort im System, nicht ein abgeleiteter Ort

`dobj:Container` ist der Ordner oder das Verzeichnis, so wie das System es führt. Wohin ein Record gehört,
leitet ein Abnehmer aus seiner Klassifikation in der [records-Taxonomie](https://github.com/kogn-io/records)
(dort E39) und aus Platzierungsregeln ab (Präfix `plcm:`); beide beschreiben keinen Container eines
Systems. Erst wenn das Zielsystem den berechneten Ort führt, ist er ein `dobj:Container` wie jeder andere.
So hängt die Ontologie nicht davon ab, ob eine Ablage ein Baum, ein Mailordner oder ein Graph ist.

System und lokale Kennung genügen, um ein Objekt wiederzufinden, ohne seinen Inhalt zu kopieren. Die
Kennung vergibt das System und sie ist in ihm eindeutig, etwa Ordner, UIDVALIDITY und UID bei IMAP. Die
Message-ID einer Mail ist dafür ungeeignet, weil dieselbe Mail zweimal in einem Postfach liegen kann.

Verschiebt das System ein Objekt in einen anderen Container, kann sich seine Kennung ändern (bei IMAP
Ordner und UID). Das Objekt bleibt dasselbe: Seine IRI vergibt der Abnehmer, und an ihr hängen die
Angaben aus Hand- und Regelmengen, etwa eine Bewertung. Damit ein Abnehmer dasselbe Objekt nach einer
Verschiebung im selben System wiedererkennt, meldet das System Wiedererkennungsmerkmale in seiner
Quellmenge:

- `dobj:stableIdentifier`: eine Kennung, die das System selbst vergibt und die beim Verschieben im System
  gleich bleibt, etwa die EMAILID nach RFC 8474 (IMAP OBJECTID). Erstes Merkmal, wenn das System sie anbietet.
- `dobj:carriedIdentifier`: eine Kennung, die das Objekt in seinem Inhalt mitbringt und die nicht das
  System vergibt, etwa die Message-ID. Allein nicht ausreichend, weil Kopien sie teilen; ein Abnehmer
  sichert sie mit weiteren Angaben ab, etwa `dobj:receivedAt` und `dobj:size`.

Ein Merkmal ist kein Identitätsversprechen, sondern ein Hinweis: Es sagt nicht, dass zwei Objekte dasselbe
sind, und es ersetzt die Kennung nicht. Die Kennung findet das Objekt im System wieder und ist dort
eindeutig; ein Merkmal kann mehrere Objekte zugleich tragen (zwei Kopien derselben Mail) und hilft nur zu
entscheiden, ob ein Objekt mit neuer Kennung ein schon bekanntes ist. Diese Entscheidung trifft der
Abnehmer nach seinem eigenen Verfahren. Fehlt die mitgeführte Kennung oder passt sie auch mit den
absichernden Angaben auf mehrere Objekte, behandelt er das Objekt als neu; wie er mehrere Treffer einer
stabilen Kennung auflöst, entscheidet er selbst. „Kennung“ steht in beiden Namen, weil System bzw. Urheber
den Wert als Kennung vergeben; für die Ontologie bleiben beide Merkmale, nicht Kennung im Sinn von
`dobj:localIdentifier`. Merkmale gelten nur innerhalb eines Systems: Derselbe Inhalt in zwei Systemen bleibt
zwei Objekte (D3). Wie ein Abnehmer für ein bestimmtes Medium wiedererkennt, steht bei ihm, nicht hier
(`examples/moved-object.trig`).

Übergeordnete Container nennt bisher nur `dobj:containerName` in der Schreibweise des Systems. Eine
Eigenschaft für den übergeordneten Container kommt zusammen mit der Übertragung zwischen Systemen (D1).

## D6 Herkunft über benannte Graphen je Herkunft

Angaben gleicher Herkunft liegen gemeinsam in einem benannten Graphen: eine Quellmenge je System, eine
Regelmenge je Regel, eine oder mehrere Handmengen. Die Mengen sind im Standardgraphen typisiert. Eine
Angabe gilt, wenn sie in einer Herkunftsmenge steht und in keiner Ablehnungsmenge. Wie man das abfragt,
steht im README unter „Abfragen“.

- Die Herkunft jeder Angabe ist ablesbar, ohne Aussagen über Aussagen und ohne Zusatzknoten je Angabe.
- Die Folgen einer fehlerhaften Regel lassen sich zurücknehmen, indem man ihre Regelmenge leert.
- Eine Ablehnung von Hand löscht nichts aus der Regelmenge: sonst setzte die Regel die Angabe beim
  nächsten Lauf wieder, und was sie gesagt hat, wäre nicht mehr ablesbar.
- Ablehnungen liegen in einer eigenen Ablehnungsmenge, nicht in der Handmenge: ein benannter Graph kann
  in RDF 1.1 nicht zugleich gesetzte und abgelehnte Angaben tragen, ohne jede Angabe zu markieren.
  Handmengen und Ablehnungsmengen sind gleich aufgeteilt (je Person oder je Anwendung, wie der Abnehmer
  es braucht).
- Eine Ablehnung heißt „diese Angabe ist falsch“ und gilt deshalb für alle Abnehmer, nicht nur für den,
  der sie geschrieben hat. Wer eine Angabe von Hand setzt, nimmt sie aus jeder Ablehnungsmenge, und wer
  sie ablehnt, aus jeder Handmenge; so gewinnt überall die jüngere Handlung.
- Die Korrektur nach einem Nein läuft über die Handmenge: Wer eine falsche Angabe ablehnt, setzt die
  richtige von Hand (`examples/rejected-category.trig`).
- Eine abgelehnte Angabe, die in einer Regelmenge steht, ist die Rückmeldung an die Regel: Regel R hat
  sich bei Objekt X geirrt und sollte überarbeitet werden (`examples/rule-feedback.rq`). Eine abgelehnte
  Angabe einer Quellmenge ist kein Regelfehler.
- „Will ich nicht sehen“ ist keine Ablehnung. Eine Angabe auszublenden, ist Sache der Ansicht einer
  Anwendung und gehört nicht in die Ablehnungsmenge, weil die Ablehnung für alle Abnehmer gilt.
- Preis: Dieselbe Angabe kann in mehreren Mengen stehen; Abnehmer fassen Doppelte zusammen und ziehen die
  Ablehnungen ab. Wer über die Vereinigung aller Graphen liest, sieht auch Abgelehntes. Widersprechen sich
  zwei geltende Angaben bei einer einwertigen Eigenschaft (Hand sagt gelesen, Quelle ungelesen), setzt die
  Ontologie keinen Vorrang; der Abnehmer entscheidet. Herkunft, die feiner ist als eine Regel (ein
  einzelner Regellauf, eine Sicherheit je Angabe), ist so nicht abbildbar.

Verworfen: Aussagen über Aussagen (RDF-star), weil Abnehmer bewusst bei RDF 1.1 bleiben; ein eigener Knoten
je Angabe mit Wert und Herkunft, weil jede Abfrage über einen Zwischenknoten ginge, ohne Mehrwert,
solange die Regel als Herkunft genügt.

## D7 Was ein System meldet, bleibt neben seiner Deutung erhalten

Die Quellmenge hält die Angaben eines Systems unverändert. Regeln deuten sie und schreiben in ihre eigene
Regelmenge, statt die Quellangaben zu ersetzen. So lassen sich korrigierte Regeln später erneut anwenden.

## D8 Das Regelformat gehört nicht in diese Ontologie

Eine Regelmenge nennt ihre Regel (`dobj:derivedBy`), aber die Ontologie sagt nicht, was eine Regel ist.
Wer sie aufgestellt hat und ob sie geprüft ist, steht an der Regel. Deshalb hat `dobj:derivedBy` keinen
Wertebereich und kein Alignment.

## D9 Eigene Ontologie mit Alignment statt Import eines Standards

Kein Standard deckt das Modell als Ganzes. PREMIS 3 beschreibt Objekte, Dateien und Prüfsummen, aber aus
Sicht eines Langzeitarchivs, nicht gleichrangiger Systeme; Herkunftsmengen, Fähigkeiten und Kategorien
fehlen dort wie in RiC-O. Die Ontologie verweist selbst nur auf Grundbausteine (XSD, `skos:Concept` als
Wertebereich der Kategorie, DCTERMS für Metadaten); `vocab/alignment.ttl` verknüpft sie mit PREMIS 3,
PROV-O, RiC-O 1.1 und DCTERMS. `rdfs:subClassOf` und `rdfs:subPropertyOf` nur, wo die Bedeutung voll
deckt. Verwandte, aber enger oder anders gefasste Begriffe (`premis:Object`, `rico:Instantiation`,
`rico:RecordSet`, `prov:Bundle`) stehen nur als `rdfs:seeAlso`: `skos:closeMatch` machte Klassen zu
`skos:Concept`, und `prov:Bundle` hält Provenienzbeschreibungen, keine Angaben über Objekte. Nichts wird
importiert.

## D10 Form und Bedeutung getrennt

`dobj:mediaType` sagt, welche Form ein Objekt hat (IANA-Medientyp). `dobj:category` sagt, was es fachlich
ist, als Konzept eines offenen SKOS-Vokabulars. Die Ontologie bringt keine eigenen Kategorien mit: ein neues
Konzept ist ein Eintrag in einem Vokabular, keine Änderung hier. Ein Schlagwort (`dobj:keyword`) ist
die ungedeutete Angabe des Systems; eine Regel kann daraus eine Kategorie ableiten. Kategorie ist nicht `dcterms:subject`, weil
„Rechnung“ eine Art ist, kein Thema.
