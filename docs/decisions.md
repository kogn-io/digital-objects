# Entscheidungen

## D1 Eine Klasse kommt nur hinein, wenn ein Abnehmer sie heute braucht

Die Ontologie wächst mit ihren Abnehmern, nicht auf Vorrat. Ein Abnehmer ist eine Anwendung oder ein
Vokabular, das die Klasse heute verwendet. Begriffe, deren Bedeutung noch nicht entschieden ist, bleiben
draußen, auch wenn sie absehbar kommen (siehe README, „Bewusst nicht enthalten“).

## D2 Nur Klassen und Eigenschaften, keine Instanzen

`vocab/` enthält das Schema. Konkrete Systeme, Ablageorte, Fähigkeiten und Objekte sind Instanzdaten der
Anwendungen; Beispiele dafür stehen unter `examples/` und sind erfunden.

## D3 Alle Systeme sind gleichrangig; ein Objekt gehört zu genau einem System

Es gibt kein führendes System. Liegt derselbe Inhalt in zwei Systemen, etwa eine Police als Mail-Anhang
und als Datei, sind das zwei digitale Objekte mit je eigenen Angaben (`examples/file-in-two-systems.trig`).
Wie die beiden zusammenhängen, regelt erst die Übertragung, die noch offen ist.

## D4 Digitales Objekt ist nicht Record

Ein digitales Objekt ist der Träger: das, was ein System einzeln ansprechen kann. Ob es etwas belegt, ist
eine fachliche Frage; ein Newsletter ist ein digitales Objekt, belegt aber nichts. Das Verhältnis zwischen
digitalem Objekt und Record ist noch offen und wird erst modelliert, wenn ein Abnehmer es braucht.
Deshalb ist `dobj:hasPart` nur Aufbau (Anhang einer Mail), nicht „Anlage zu“ im fachlichen Sinn, und das
Alignment nennt `rico:Instantiation` nur als `rdfs:seeAlso`.

## D5 Der Ablageort ist der Ort im System, nicht ein abgeleiteter Ort

`dobj:Container` ist der Ordner oder das Verzeichnis, so wie das System es führt. Ein Ablageort, der aus der
Bedeutung eines Dokuments folgt (etwa „Haushalt › Mobilität › Auto“), gehört in ein Fachvokabular.
System und lokale Kennung genügen, um ein Objekt wiederzufinden, ohne seinen Inhalt zu kopieren. Die
Kennung vergibt das System und sie ist in ihm eindeutig, etwa Ordner, UIDVALIDITY und UID bei IMAP. Die
Message-ID einer Mail ist dafür ungeeignet, weil dieselbe Mail zweimal in einem Postfach liegen kann.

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
  es braucht). Wer eine Angabe setzt, nimmt sie aus der Ablehnung, und umgekehrt; so gewinnt immer die
  jüngere Handlung.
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
