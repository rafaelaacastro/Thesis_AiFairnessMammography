# Analysen und Ergebnisse: Fairness-Hypothesen (Mammographie-OVERDUE, Frauen 50–74)

Stand: 28.10.2026 · Stufe FINAL (Bootstrap B = 2000, nach Holm) · Notebooks H00–H06 und H99 · Quellen: Hypothesen-md, notebook_plan_v2 (v2.3), Ausgaben der Notebooks.
Ältere Läufe (T11.1-Notebooks, 4-Modell-Pilot mit 2024-Holdout, Fixed-Fold-Läufe) stehen nur in Abschnitt 3.9 und in mit **[FRÜHERER LAUF]** markierten Absätzen. Sie sind nicht Teil der bestätigenden Analyse und nicht direkt mit H00–H06 vergleichbar.
Alle Aussagen sind deskriptiv und nicht kausal. „Signifikant" gilt nur für bestätigende Tests nach Korrektur.

---

## 1. Ausgangslage und Datenbasis

- **Kohorte:** 9.322 Frauen-Jahr-Zeilen / 7.967 Frauen (eine Frau mit widersprüchlicher Race-Angabe ausgeschlossen). Entwicklungsjahre 2018, 2020, 2022. 2024 wurde nie verwendet.
- **Modell:** LightGBM, Out-of-Fold-Vorhersagen (10 feste Folds nach Frau), Gesamt-AUROC ≈ 0,693.
- **Betriebspunkt R1:** globale Top-20 %-Auswahl über alle gepoolten Vorhersagen, k = round(0,20·N) = 1864. Primäre Kennzahl: FNR (Verpassrate, Anteil der überfälligen Frauen, die nicht aufgerufen werden).
- **Basislage (R1):** Gesamt-FNR 0,615.

| Gruppe | FNR | Lücke zur Referenz (Gruppe − Referenz) | Auswahlrate-Lücke |
|---|---|---|---|
| Hispanic vs. NH White | 0,486 vs. 0,653 | −0,17 [−0,23; −0,11] | +0,19 |
| Einkommen <200 % FPL vs. ≥200 % | 0,492 vs. 0,716 | −0,22 [−0,27; −0,18] | +0,25 |
| Alter 65–74 vs. 50–64 | 0,791 vs. 0,529 | +0,26 [+0,22; +0,30] | −0,17 |

**Wichtig für die Lesart:** Nur die Altersgruppe 65–74 hat die höhere Verpassrate. Hispanic-Frauen und Frauen mit niedrigem Einkommen werden häufiger aufgerufen und haben eine *niedrigere* FNR, aber eine höhere Fehlalarmrate (FPR Hispanic 0,29 vs. NH White 0,12). „Lücke schrumpft" heißt bei diesen beiden Gruppen daher nicht „besser für die Benachteiligten".

## 2. Drei Hebel und Methoden

| Hebel | Frage | Notebook | Methode |
|---|---|---|---|
| 1 Daten | Leidet eine Gruppe, wenn sie im Training selten ist? | H03 (L1) | Frisch gefittete Modelle (130 Fits), Entfernung ganzer Frauen nur im Training |
| 2 Variablen | Verschwindet die Lücke, wenn geschützte Merkmale fehlen? | H02 (D1) | 5 Varianten × 10 Folds = 50 Fits, gleiche Folds |
| 3 Entscheidung | Wo sitzt die Lücke, was kostet Gleichstellung der Verpassraten? | H01 (A1, F1, D4, C2) | Zerlegung, Regeln R1–R4, Kalibrierung, AUROC-Paartypen |

**Gemeinsame Methodik (H00)**
- **Bootstrap:** Personen-Bootstrap über MEPSID, eine gemeinsame Ziehung für alle Auswertungen (Differenzen innerhalb jeder Replikation). Stufe DEV (B = 200) für die Entwicklung, Stufe FINAL (B = 2000) für berichtete Ergebnisse. Konfidenzintervalle sind Perzentilintervalle, `p_boot` ist der Anteil der Replikationen auf der anderen Seite von 0 (zweiseitig).
- **Registry:** Hypothesen, Rollen, Familien, Margen und Entscheidungsregeln sind mit SHA-256 eingefroren. Jede Änderung wäre ein dokumentiertes Amendment (Amendment 1 vor jeder Hypothesenrechnung).
- **Akzeptanztest:** Kanonische Datei Phase-4-LightGBM mit `round` (Abweichung 0,0049 bei Toleranz 0,005, knapp bestanden; die Referenzwerte stammen aus einem anderen Fit).
- **Bestätigend sind nur fünf Tests:** Familie F-GAP (F-GAP-1 bis -4, Holm über vier Tests) und Familie F-DATA (F-DATA-1, ein Test). Fehlerkontrolle gilt je Familie, nicht über alle fünf. Alles andere ist EXPLORATORY oder DESCRIPTIVE (nur Intervalle).
- **Äquivalenz:** Margen ±0,03 (F1-Sensitivität, L1-FNR); „vernachlässigbar" nur, wenn das ganze 95 %-Intervall innerhalb der Marge liegt. Das ist strenger als ein Test mit 90 %-Intervall (TOST), aber kein TOST.

## 3. Ergebnisse je Hypothese

### 3.1 Bestätigende Tests (FINAL, Holm)

| Test | Aussage | Änderung [95 %-Intervall] | p_holm | Urteil nach Registry |
|---|---|---|---|---|
| F-GAP-1 (D1) | Hispanic-Lücke, noBOTH − base_refit | −0,033 [−0,066; +0,002] | 0,207 | nicht belegt, kein „keine Änderung"-Urteil |
| F-GAP-2 (D1) | Einkommenslücke, noBOTH − base_refit | +0,068 [+0,045; +0,096] | 0,004 | Lücke ändert sich |
| F-GAP-3 (F1) | Alter, Δ Sensitivität R4 − R1 | −0,010 [−0,024; +0,003] | 0,344 | vernachlässigbar (Intervall in ±0,03) |
| F-GAP-4 (F1) | Einkommen, Δ Sensitivität R4 − R1 | −0,006 [−0,019; +0,006] | 0,359 | vernachlässigbar |
| F-DATA-1 (L1) | Hispanic-FNR, Intervention − Kontrolle | −0,016 [−0,034; +0,006] | 0,160 | nicht interpretierbar (Positivkontrolle nicht bestanden) |

### 3.2 Hebel 3: Entscheidung (H01)

**A1: Zerlegung der Lücke (DESCRIPTIVE).** Lücke = Δ Auswahlraten-Anteil + Δ Rangfolge-Anteil. Boden = max(0, 1 − q/p), Rangfolgeverlust = FNR − Boden. Da q selbst eine Modellausgabe ist, ist der Auswahlraten-Anteil nicht modellunabhängig. Die Zerlegung geht exakt auf (Abweichung 0).

| Lücke | Gesamt | Auswahlraten-Anteil | Rangfolge-Anteil |
|---|---|---|---|
| Alter 65–74 | +0,262 | +0,476 [+0,411; +0,529] | −0,214 [−0,261; −0,154] |
| Einkommen <200 % | −0,224 | −0,347 [−0,389; −0,300] | +0,123 [+0,067; +0,169] |
| Hispanic | −0,172 | −0,218 [−0,269; −0,166] | +0,046 [−0,024; +0,111] |

Lesart: Bei Alter, Einkommen und Hispanic erklärt der Auswahlraten-Anteil mindestens die ganze Lücke, der Rangfolge-Anteil hat das umgekehrte Vorzeichen oder ein Intervall mit 0. Das ist Buchführung auf Ebene 1, keine Aussage, dass das Modell unschuldig ist.

**Regeln R1–R3 (FNR-Lücke):** R2 (20 % je Gruppe) macht die Auswahlraten gleich und bringt die Lücken nahe an 0 (Alter +0,033 [−0,001; +0,075], Einkommen +0,045 [+0,013; +0,081], Hispanic +0,033 [−0,006; +0,082]). R3 (Auswahlrate proportional zur Prävalenz) lässt die Einkommenslücke schrumpfen (−0,224 auf −0,076 [−0,114; −0,036]; gleiches Vorzeichen, Intervall schließt 0 weiterhin aus) und lässt die Alterslücke bei +0,113. Nur R2 wechselt das Vorzeichen (Hispanic −0,172 auf +0,033, Einkommen −0,224 auf +0,045). Die alte Diagnose „Hispanic-Lücke kippt unter gruppenspezifischem Top-20 %" ist zurückgezogen; neu gerechnet liegt das Intervall bei R2 über 0.

**F1: Preis gleicher Verpassraten (R4).** Gruppenschwellen, die die FNR angleichen (Gesamtkapazität 20 % fest).
- Gesamtsensitivität R1 0,384 → R4 0,375 (Alter), 0,378 (Einkommen); Race (EXPLORATORY) +0,004 [−0,008; +0,011].
- Die Kosten sind klein, weil sich Fehlalarme verschieben: FPR 65–74 0,073 → 0,178, FPR <200 % FPL 0,305 → 0,160. PPV wird ungleich (Alter R4: 65–74 0,327 vs. 50–64 0,494).
- Gleiche Verpassraten und gleicher Vorhersagewert gehen hier nicht zusammen (reale Variante des Unmöglichkeitsergebnisses).
- Die Aussage „Hebel 3 verändert die Lücken am stärksten" ist per Konstruktion trivial, weil R4 die FNR innerhalb der Dimension ausgleicht. Der Befund ist der *Preis* davon, nicht die Wirkung.
- **Einschränkung:** Schwellen werden auf denselben Vorhersagen gewählt und bewertet (in-sample). Die kreuzvalidierte Wiederholung (Abschnitt 3.5, N2) ergibt praktisch dieselben Kosten, die Einschränkung ist für Alter und Einkommen damit weitgehend entkräftet.

**D4: Kalibrierung im Aufrufbereich (EXPLORATORY).** Keine Gruppe weicht klar von perfekter Kalibrierung ab (z. B. Hispanic Score − Beobachtet +0,042 [−0,003; +0,086], O/E 0,91 [0,81; 1,01]). Kleine Gruppen (NH Asian 44, Other 33 überfällige Zeilen im Aufrufbereich) sind sehr unsicher. ECE-Intervalle sind in kleinen Gruppen verzerrt (Punktwert teils außerhalb des Intervalls) und nur als Größenordnung lesbar. Die Slope-Bootstraps nutzen nur B = 200.

**C2: Altersdiagnose (EXPLORATORY, datenbasiert).**
- AUROC innerhalb 50–64: 0,704; innerhalb 65–74: 0,656; Differenz −0,048 [−0,078; −0,019].
- Kreuzpaare: überfällige 65–74-Frau gegen nicht-überfällige 50–64-Frau nur 0,557; umgekehrt 0,788. Die beiden Typen gleichen sich aus, die Kreuzpaare heben die gepoolte AUROC im Mittel nicht an (+0,002 [−0,005; +0,009]).
- Offen bleibt, ob Etikettenrauschen, fehlende Information oder der Medicare-Wechsel das Muster erzeugen.

### 3.3 Hebel 2: Variablen (H02, D1)

Basis `base_refit` (reproduziert die Referenzwerte exakt; Hispanic-FNR 0,486). Das Modell ist deterministisch (Kontrolle: random_state 42 vs. 7, Differenz 0), es gibt keine Seed-Streuung.

| Variante | Hispanic-Lückenänderung | Einkommen-Lückenänderung | Alter-Lückenänderung | Δ AUROC gesamt |
|---|---|---|---|---|
| noRACE | −0,067 [−0,087; −0,035] | −0,008 [−0,027; +0,017] | +0,011 | −0,005 [−0,009; −0,002] |
| noPOV | +0,002 [−0,030; +0,033] | +0,067 [+0,049; +0,096] | −0,010 | −0,009 [−0,015; −0,003] |
| noBOTH | −0,033 [−0,066; +0,002] | +0,068 [+0,045; +0,096] | −0,026 | −0,012 [−0,018; −0,006] |
| noAGE (Zusatz) | +0,003 | −0,002 | −0,053 [−0,075; −0,034] | −0,005 |

Lesart:
- Die Einkommenslücke ändert sich, wenn POVCAT fehlt (F-GAP-2, p_holm 0,004). Die Auswahlrate der Frauen mit niedrigem Einkommen sinkt dabei um 0,04, ihre FNR steigt also. Das ist keine Verbesserung für diese Gruppe.
- Für Hispanic ist die Änderung nicht belegt (F-GAP-1). Die Merkmale sind aus den übrigen 14 Variablen gut vorhersagbar (Proxy-AUC Hispanic 0,899, <200 % FPL 0,850), das ist „vorhersagbar", nicht „vom Modell genutzt".
- Der Preis in Rangfolgequalität ist klein, aber das Intervall schließt 0 nicht ein (noBOTH −0,012).
- Auffällig (EXPLORATORY, nicht bestätigend): Ohne RACE ändert sich die Lücke NH Black − NH White um −0,127 [−0,170; −0,094]. Die Altersvariable gehört zur Altersdiagnose, nicht zur Frage der geschützten Merkmale.
- „Nicht wichtig" lässt sich aus der Ablation nicht schließen (Proxies, Lücke ≠ Wichtigkeit).

### 3.4 Hebel 1: Daten (H03, L1)

Design: Zielgruppe Hispanic, 25 % der Hispanic-Frauen bleiben im Training (pro Trainingsfold), Seeds 42–46, Kontrolle entfernt gleich viele Nicht-Hispanic-Frauen, 130 Fits, Seeds innerhalb jeder Replikation gemittelt, Seed-Spanne separat. Gruppe und Dosis wurden nach Kenntnis von Phase 9 gewählt.

| Größe (Hispanic) | Intervention − Kontrolle |
|---|---|
| FNR (F-DATA-1) | −0,016 [−0,034; +0,006], p 0,160 |
| Auswahlrate | +0,022 [+0,012; +0,032] |
| FPR | +0,024 [+0,012; +0,037] |
| AUROC | −0,006 [−0,015; +0,003] |
| Änderung der Hispanic-Lücke | −0,016 [−0,038; +0,008] |

- **Positivkontrolle (Labels der verbleibenden Hispanic-Trainingszeilen vertauscht):** FNR +0,021 [−0,010; +0,053], Kriterium nicht bestanden. Die AUROC reagiert klar (−0,041 [−0,058; −0,024]). Die FNR bei fester Kapazität mischt Rangfolgequalität und Anzahl aufgerufener Frauen: Das Modell ruft dann mehr Hispanic-Frauen auf (Auswahlrate +0,023, FPR +0,041).
- **Folge:** Das Null-Ergebnis in F-DATA-1 ist nicht interpretierbar und darf nicht als „kein Effekt" gelesen werden. Das Kriterium wird nicht nachträglich geändert.
- **Placebo (paarweise, 5 Paare):** alle Intervalle enthalten 0; mittleres |Δ| Placebo 0,012 vs. 0,022 für die aktiven Einzel-Seed-Kontraste. Ein über alle Seeds gemitteltes Placebo ist per Konstruktion exakt 0 und wird nicht berichtet.
- **Seed-Streuung:** Einzel-Deltas −0,044 bis +0,010, breiter als das Bootstrap-Intervall. Das Intervall enthält weder Trainingsvarianz über die Seed-Spanne hinaus noch das Survey-Design.
- **Spillover** (EXPLORATORY): Die Auswahlrate sinkt leicht bei NH White (−0,004) und NH Black (−0,008). Die FNR-Intervalle der übrigen Gruppen schließen 0 ein.
- Aussagen wie „weniger Daten verteilen um statt zu schaden" sind zurückgezogen.
- **[FRÜHERER LAUF]** Ältere Läufe (4-Modell-Pilot, Fixed-Fold-Läufe) enthalten **keine Positivkontrolle**. Ein dort „signifikantes“ Ergebnis (z. B. Fixed-Fold LightGBM, NH Black, Intervention gegen gematchte Kontrolle, p_holm 0,00008 bei 25 %, Holm über sechs primäre Kontraste) lässt sich daher nicht von einem reinen Kapazitäts-Kompensationseffekt unterscheiden (mehr Aufrufe der Zielgruppe senken deren FNR). Genau das hat die Positivkontrolle in H03 gezeigt. Diese Zahlen sind ein Hinweis für spätere Priorisierung, kein Beleg für einen Repräsentationseffekt. Zahlen und Einordnung: Abschnitt 3.9.

### 3.5 Vertiefungen in H04 (alle EXPLORATORY-NEW, Stufe FINAL, nur Intervalle)

Nach Sicht der FINAL-Ergebnisse gewählt (datenbasiert), ohne neue Fits, ohne p_holm. Erwartungen wurden vor dem Lauf in einer Zusatzdatei (`registry_addendum_1.json`) festgehalten; `registry.json` und H01 bis H03 blieben unverändert.

| Item | Ergebnis | Erwartung | Einordnung |
|---|---|---|---|
| L1-AUROC | Hispanic-AUROC Intervention − Kontrolle −0,006 [−0,015; +0,003] (unteres Ende −0,0148); Positivkontrolle −0,041 [−0,058; −0,024]; Verhältnis 0,14 [−0,09; 0,39] | erfüllt | Kein erkennbarer Schaden für die Rangfolge *innerhalb* der Gruppe. Die AUROC sieht keine Niveauverschiebung (Auswahlrate +0,022, FPR +0,024). Einzelseed 45 allein: −0,020 [−0,034; −0,005], jenseits der Entwurfsmarge −0,02 (Marge nicht registriert, nur beschreibend). F-DATA-1 bleibt nicht interpretierbar. |
| D1-VAR | Änderung der Hispanic-Lücke: noBOTH −0,033 [−0,066; +0,002], noRACE −0,067 [−0,087; −0,035], noPOV +0,002 [−0,030; +0,033] | erfüllt | Die Lücke wird negativer (Hispanic-Frauen werden noch seltener verpasst, bei höherer Falschalarmrate). Kein Hinweis, dass dieser Unterschied ohne Race schrumpft. Beschreibend, F-GAP-1 bleibt „nicht belegt“. Die registrierte Variante (noBOTH) steht zuerst. |
| N1 | Normierter Rangfolgeverlust, Lücke 65–74 − 50–64: +0,072 [+0,015; +0,131]; gewichtet +0,025 [−0,045; +0,097] | formal erfüllt | **Schwacher Beleg, nicht als Bestätigung von C2 verwenden.** Das Maß ist 1 − PPV, wenn die Auswahlrate unter der Prävalenz liegt, sonst die FNR (stetig bei q = p, mit Knick). Bei Alter liegen die Gruppen auf verschiedenen Seiten: verglichen werden der Fehlalarm-Anteil der Älteren (≈ 0,60) und die Verpassrate der Jüngeren (≈ 0,53). Gewichtet schließt das Intervall 0 ein, das Vorzeichen unterscheidet sich vom A1-Rangfolgeanteil (−0,214). Cleaner Beleg bleibt der Vergleich innerhalb der Gruppen (C2: AUROC −0,048). |
| N2 | Kreuzvalidierte Δ Sensitivität R4 − R1: Alter −0,010 [−0,025; +0,003], Einkommen −0,005 [−0,020; +0,007] (in-sample F1: −0,010 und −0,006) | „größere Kosten“ nicht erfüllt, innerhalb ±0,03 erfüllt | Kosten out of fold praktisch wie in-sample (Differenz < 0,002). Leakage-Gate bestanden; erreichte FNR-Streuung zwischen den Gruppen 0,003 bzw. 0,002. |
| G2 | Kleinste erkennbare Lücke (≈ 2,8 × SD der Bootstrap-Lücke): NH Asian 0,142, Other 0,192, NH Black 0,091, Hispanic 0,084, Einkommen 0,066, Alter 0,059 | erfüllt | „Mit diesen Daten nicht erkennbar“ unterhalb dieser Größen, statt „unklar“. Beobachtete Lücken bei Alter (0,26), Einkommen (0,22), Hispanic (0,17) liegen weit darüber. Keine Power des beobachteten Effekts berechnet. |

### 3.6 Addendum 2 (H05; Stufe FINAL, nur Intervalle, keine p-Werte)

Erwartungen wurden vor dem Lauf in `registry_addendum_2.json` festgehalten (SHA-256 `d0232df7…`); `registry.json`, Addendum 1, H00 bis H04 und H99 blieben unverändert. A2-1 und A2-4 sind DESCRIPTIVE, A2-2, A2-3 und A2-5 EXPLORATORY-NEW; alles datenbasiert, nichts bestätigend.

| Item | Ergebnis | Erwartung | Einordnung |
|---|---|---|---|
| **A2-1** Outcome-Abdeckung | Anteil ohne gültiges `MMGR2YR` (Differenz zur Referenz, gepoolt): Hispanic +0,106 [+0,082; +0,130], NH Black +0,082 [+0,059; +0,105], NH Asian +0,069 [+0,031; +0,109], Other +0,052 [+0,001; +0,106], Einkommen <200 % +0,032 [+0,016; +0,050], Alter 65–74 −0,074 [−0,090; −0,058]; alle sechs Intervalle schließen 0 aus. Hauptgrund Code 0 (nicht im Fragebogen-Universum, davon meist `SAQWEIGHT` ≤ 0), z. B. Hispanic +0,093 [+0,072; +0,115]. Code 8: NH Black +0,008 [−0,001; +0,017], Alter 65–74 +0,011 [+0,004; +0,017] | „größter Unterschied bei NH Black (Code 8)“ nur formal erfüllt | Der Code-8-Effekt ist klein und für NH Black nicht belegt. Relevant ist etwas anderes: Hispanic, NH Black, NH Asian und Frauen mit niedrigem Einkommen sind in der Kohorte seltener vertreten als Frauen der Referenz (ältere Frauen häufiger). Das ist eine **Limitation für alle Gruppenlücken**; die Richtung des Einflusses ist unbekannt. Die `SAQWEIGHT`-gewichteten Parallelergebnisse sind die dafür vorgesehene Prüfung. |
| **A2-1** Prädiktoren | Nonresponse (verweigert / weiß nicht / nicht ermittelt / Fragebogenwechsel): 14 von 96 Intervallen schließen 0 aus, keines mit Betrag ≥ 0,05. Größte: `K6SUM` Hispanic +0,039 [+0,024; +0,054], Einkommen <200 % +0,031, NH Black +0,031. NIU/Skip (kein Nonresponse): `USCTRVLTIM` Hispanic +0,124 [+0,099; +0,150], Alter 65–74 −0,081 | „einige Anteile weichen ab“ erfüllt | Keine praktisch große Nonresponse-Lücke. `K6SUM` (4,5 % fehlend) ist bei Hispanic, NH Black und niedrigem Einkommen 3 bis 4 Prozentpunkte häufiger fehlend (Median-Imputation im Modell). `USCTRVLTIM` Code 0 ist ein struktureller Skip (keine feste Anlaufstelle), kein Nonresponse. |
| **A2-2** Label-Rauschen | r* (Alter 50–64 auf 0,656) symmetrisch 8,0 % analytisch [3,0; 13,5], 8,1 % simuliert; für 0,626: 14,1 % [11,7; 16,3]; für 0,685: 2,9 % [0,7; 5,3]. Nur 0→1: 10,2 % der Negativen (7,7 % aller Labels). Nur 1→0: Ziel innerhalb von 25 % der Positiven nicht erreicht. Analytische Kontrolle: maximale Abweichung 0,0007. Spiegeltabelle: bei 8 % Rauschen in 65–74 und sauberen 50–64-Labels wäre das „wahre“ AUROC 65–74 0,721 [0,687; 0,755] | r* ≈ 8 % (5–10 %) erfüllt | Symmetrisches Zufallsrauschen von etwa 8 % (Intervall 3 bis 14 %) würde die Altersdifferenz im Ranking rechnerisch erklären. Das ist eine **Plausibilitätsgröße**, kein Befund über Rauschen. Die in Selbstberichten häufigere Richtung (Überberichten, 1→0) erreicht den Zielwert allein nicht. Der Vergleich mit Literaturwerten steht noch aus. |
| **A2-3** Einkommen × Alter | Interaktion (FNR) +0,231 [+0,147; +0,308]. Einkommenslücke in 65–74 −0,068 [−0,135; −0,007], in 50–64 −0,299 [−0,357; −0,242]. Alterslücke bei niedrigem Einkommen +0,389 [+0,323; +0,445], bei hohem +0,158 [+0,105; +0,209]. Auswahlrate: Interaktion −0,261 [−0,297; −0,224]. Zellen: niedrig 50–64 Auswahlrate 0,515 (FNR 0,365), niedrig 65–74 0,164 (0,753), hoch 50–64 0,155 (0,663), hoch 65–74 0,065 (0,821) | Intervall enthält 0: **nicht erfüllt**; Vorteil in beiden Altersgruppen und höhere FNR bei älteren Frauen mit niedrigem Einkommen: erfüllt | Der Einkommensvorteil in der FNR gehört fast vollständig zu den 50–64-Jährigen. Dort wird mehr als die Hälfte der Frauen mit niedrigem Einkommen aufgerufen (rund 48 % aller 1.864 Aufrufe gehen an 19 % der Frauen). Bei den 65–74-Jährigen ist der Unterschied in der Auswahlrate klein. Die Zell-AUROC sinkt mit dem Alter in beiden Einkommensgruppen ähnlich (niedrig 0,653 → 0,608, hoch 0,680 → 0,642): In Buchführungsbegriffen liegt die Interaktion in der Zahl der Aufgerufenen, weniger im Ranking. Warum, zeigen diese Daten nicht. |
| **A2-4** Berichtstabellen | PPV unter R1 0,392 bis 0,494 (Alter 0,442 / 0,398; Einkommen 0,432 / 0,436; Hispanic 0,423, NH White 0,443, NH Black 0,392, NH Asian 0,494). Unter R4 ungleich: Alter 0,494 vs. 0,327, Einkommen 0,520 (<200 %) vs. 0,373. FNR unter R4: Alter 0,625, Einkommen 0,622, Race 0,610 bis 0,612. Auswahl vs. Rangfolge: Auswahländerung größer bei 4 von 6 Zeilen (noRACE, noPOV, noBOTH-Einkommen, noAGE), nicht unterscheidbar bei L1 und noBOTH-Hispanic | PPV 0,40–0,44: weitgehend erfüllt | Für Alter, Einkommen, Hispanic und NH White liegt der PPV unter R1 bei 0,398 bis 0,443; NH Black (0,392) und NH Asian (0,494, Intervall 0,380 bis 0,603) liegen außerhalb der erwarteten Spanne bei breiten Intervallen. Der Notebook-Text „erfüllt“ nutzt ein gelockertes Band (0,38 bis 0,50). Alle 135 Zeilen sind Kopien aus H01 bis H03. Unter R4 steigt der PPV der Frauen mit niedrigem Einkommen (0,432 auf 0,520), der der älteren fällt (0,398 auf 0,327). |
| **A2-5** altersspezifisches Modell | AUROC 65–74: altersspezifisch 0,658, `base_refit` 0,657, Phase-4 0,656. Kontrast gegen `base_refit` +0,001 [−0,010; +0,011], gegen Phase-4 +0,002 [−0,009; +0,012]; gewichtet −0,002 [−0,015; +0,011]. Trainingsgröße je Fold etwa 3.320 Zeilen, 625 Überfällige | keine klare Verbesserung: erfüllt | Ein nur auf 65–74 trainiertes Modell rankt nicht besser; Verbesserungen über etwa 0,011 AUROC sind mit diesen Daten ausgeschlossen. Aggregation ist damit nicht der dominante Treiber; Etikettenrauschen und fehlende Information bleiben offen. Größengleiche Kontrolle nicht gelaufen. |

**Literaturvergleich zu A2-2 (27.10.2026, zwei Quellen gelesen, keine systematische Suche; Daten aus BRFSS/NHIS, nicht MEPS):**
- Selbstberichte zur Mammographie haben hohe Sensitivität und niedrige Spezifität: in früheren Validierungsstudien Sensitivität 81 bis 99 %, Spezifität 40 bis 63 % (Cronin et al. 2009). Njai et al. (2011) rechnen mit Sensitivität 0,97 und Spezifität 0,49 (Schwarze Frauen) bzw. 0,62 (weiße Frauen), aus einer Metaanalyse. Gemeint ist: Frauen ohne Mammographie im Register berichten häufig trotzdem eine. Das entspricht bei uns dem Umdrehen von „überfällig“ (1) zu „nicht überfällig“ (0), also der Variante 1→0.
- Überberichten gegenüber Registerdaten (Vermont-BRFSS, 2-Jahres-Frist): 15 (40–49), 20 (50–59), 17 (60–69), 27 Prozentpunkte (70–79); im NHIS-Modell dagegen 25,9 (50–59), 13,6 (60–69), 13,9 (70–79). Die Altersrichtung ist nicht einheitlich. Nach Race: 24,4 (Schwarze), 19,3 (weiße), 17,9 (Hispanic Frauen) Prozentpunkte.
- Einordnung (grobe Eigenrechnung, Prävalenz etwa 0,25): Wenn 37 bis 60 % der tatsächlich nicht gescreenten Frauen eine Mammographie angeben, wären das etwa 9 bis 15 % **aller** Labels. Die Größenordnung des Rauschens liegt also nicht unter dem r* von etwa 8 %. Für die Altersdifferenz zählt aber der **Unterschied** der Fehlerraten zwischen 50–64 und 65–74, und dafür gibt die Literatur keine einheitliche Richtung. Die Registerreferenz ist selbst unvollständig (Screening außerhalb des Registers), was die Spezifität drückt.
- Fazit: r* ≈ 8 % ist **größenordnungsmäßig nicht unplausibel**, die Literatur stützt es aber nicht als Alterseffekt. Die Quellen zeigen außerdem unterschiedliche Fehlerraten nach Race; das ist eine Limitation für die Race-Lücken (A2-1/A2-2). Die Variante 1→0 würde in den berichteten Größenordnungen (37 bis 60 % der Positiven) weit jenseits des Gitters von 25 % liegen; das Gitter wird nicht nachträglich erweitert.

### 3.7 Gewichtete Parallelprüfung (H06 Teil A, FINAL, keine Neuberechnung)

Ungewichtet (primär) gegen `SAQWEIGHT`-gewichtet, gleiche Ziehung, 66 Differenzzeilen aus bestehenden `results_long`-Zeilen (Tabelle `results/h06_FINAL/h06_A_weighting_table.md`; Angaben hier laut Zusammenfassung des VS-Code-Chats, die Tabelle selbst habe ich noch nicht geprüft). Bei 8 Zeilen wechselt das Vorzeichen, bei 5 der Einschluss der 0; die meisten betreffen Werte nahe 0.

| Aussage | ungewichtet (primär) | gewichtet | Folge |
|---|---|---|---|
| F-GAP-4 (Einkommen, Δ Sensitivität R4 − R1) | −0,006 [−0,019; +0,006] | +0,027 [+0,009; +0,048] | Vorzeichen und 0-Einschluss kippen; das gewichtete Intervall liegt nicht in ±0,03. „Vernachlässigbar“ gilt nur für die ungewichtete Primäranalyse. |
| F-GAP-3 (Alter, Δ Sensitivität R4 − R1) | −0,010 [−0,024; +0,003] | −0,024 [−0,040; −0,009] | Gleiches Vorzeichen; gewichtet schließt das Intervall 0 aus und liegt mit −0,040 nicht in ±0,03. |
| Alters-AUROC-Lücke (C2) | −0,048 [−0,078; −0,019] | −0,036 [−0,074; +0,001] | Richtung gleich, Betrag kleiner, gewichtetes Intervall schließt 0 knapp ein. „Robust schwächer“ nur mit diesem Zusatz. |
| F-GAP-1/2, F-DATA-1, A2-3-Kontraste | – | unverändert in Vorzeichen und 0-Einschluss | Die A2-3-Interaktion bleibt: gewichtet +0,186 [+0,086; +0,293]. |

Lesart: Die vorab festgelegten Entscheidungen bleiben ungewichtet. Beide Äquivalenzaussagen von F1 (Alter und Einkommen, „innerhalb ±0,03“) gelten nur ungewichtet; gewichtet liegt keines der beiden Intervalle in der Marge. Bei Einkommen kippt zusätzlich das Vorzeichen. Das wird so berichtet. `SAQWEIGHT` korrigiert nur Nonresponse nach den Gewichtungsvariablen, nicht die Selektion über Code 8.

### 3.8 Addendum 3 (H06, Teil 1 und 2, FINAL; EXPLORATORY-NEW, nur Intervalle; Angaben laut Zusammenfassung des VS-Code-Chats, Report-Datei von mir nicht vollständig geprüft)

Erwartungen stehen in `registry_addendum_3.json` (SHA-256 `37fcd826…`), eingefroren vor dem Lauf. Zeilen: H06 217 (202 + 15 aus Teil 2), `results_long_ADDENDA` 2.303 (142 + 1.944 + 217).

| Item | Ergebnis | Erwartung | Einordnung |
|---|---|---|---|
| **A3-1** Ablationen nach Einkommen × Alter (aus dem D1-Cache, ohne neue Fits) | Ohne Einkommen sinkt die Auswahlrate der Frauen mit niedrigem Einkommen in 50–64 um 0,073 (noPOV) bzw. 0,078 (noBOTH), in 65–74 praktisch nicht; ihre FNR steigt in 50–64 um 0,052 bzw. 0,067, in 65–74 um etwa 0. Die Intervalle der beiden Zellen trennen sich. | erfüllt | Das Modell nutzt das Einkommen fast nur bei den 50–64-Jährigen. Damit sitzt auch der Befund von F-GAP-2 („Weglassen von Einkommen verschiebt die Einkommenslücke“) in dieser Altersgruppe. Warum das Einkommen bei Älteren kaum wirkt, zeigen diese Daten nicht. |
| **A3-2 (i)** Alters-AUROC-Lücke je Jahr | 2018 −0,027, 2020 −0,054, 2022 −0,071 (65–74 jeweils niedriger); Intervalle 0,09 bis 0,10 breit und überlappend | keine klare Jahresabhängigkeit: erfüllt | Die Punktschätzungen werden mit dem Jahr größer, während der Anteil gültiger Outcomes fällt (80 %, 68 %, 65 %). Wegen der breiten Intervalle nicht als Selektionseffekt zu lesen. |
| **A3-2 (ii)** Zell-AUROC je 5-Jahres-Altersband (Phase-4, ungewichtet) | 50–54 0,710 [0,680; 0,739], 55–59 0,690 [0,662; 0,717], 60–64 0,707 [0,680; 0,734], 65–69 0,643 [0,611; 0,674], 70–74 0,671 [0,635; 0,704]. Benachbarte Kontraste: −0,020 [−0,059; +0,020], +0,017 [−0,022; +0,055], **−0,063 [−0,106; −0,020]** (65–69 minus 60–64), +0,028 [−0,021; +0,072] | „allmählicher Abfall, kein Sprung bei 65“: **nicht erfüllt** | Bis 64 liegt die AUROC bei 0,69 bis 0,71, ab 65 bei 0,64 bis 0,67. Nur der Schritt bei 65 schließt 0 aus. Das passt zu einem Übergang bei 65, die Bänder (305 bis 485 Überfällige) können aber weder bestätigen noch ausschließen, ob 70–74 sich erholt. Keine Ursachenaussage. |
| **A3-2 (iii)** `COVERTYPE` | Keine Medicare-Klasse: 1 Private, 2 Medicaid und other public, 3 Other coverage (leer), 4 Uninsured; 65–74: 1.765 / 1.914 / 0 / 17 Zeilen. Labels fest in Notebook 03 (Quelle der Dokumentation nicht genannt, nicht in der IPUMS-XML), keine Medicare-Spalte im Rohextrakt. Geschätzte Klassen: AUROC 0,59 bis 0,67; Uninsured 65–74: 9 Überfällige, nicht schätzbar | „Zelle nicht Medicare zu klein“: gelesen als „Uninsured 65–74 nicht schätzbar“, erfüllt | Die Medicare-Frage ist mit dieser Variable nicht prüfbar. |
| **A3-2 (iv)** Selektion auf beobachteten Merkmalen (inverse Einschluss-Gewichte) | Lücke −0,049 [−0,077; −0,020] gegen −0,048 ungewichtet; Differenz −0,002 [−0,005; +0,003]. Modell nur mit 7 von 16 Prädiktoren (AGE, RACE_ETHNICITY, REGIONMEPS, POVCAT, FAMSIZE, NCHILD, COVERTYPE) plus Jahr; Einschluss-Wahrscheinlichkeit 0,304 bis 0,933, keine Separation, 2.000 Refits konvergiert | Abweichung ≤ 0,02: erfüllt | Selektion auf diesen beobachteten Merkmalen verändert die Alters-AUROC-Lücke nicht. Frauen ohne Fragebogen unterscheiden sich gerade in den Variablen, die nicht ins Modell können; über die übrige Selektion sagt das nichts. |

### 3.9 Frühere Läufe (historisch, alles **[FRÜHERER LAUF]**; nicht bestätigend, keine Neuberechnung)

Zahlen stammen aus den Ausgaben der älteren Notebooks (Tabelle der Vorläufe) und wurden hier nicht neu gerechnet. Positive pp-Werte bei FNR bedeuten mehr verpasste Frauen. Die Setups unterscheiden sich von H00–H06 (siehe Lesehinweise unten).

| Block | Setup des alten Laufs | Ergebnis (pp = Prozentpunkte, absolute FNR-Differenz) | Einordnung heute |
|---|---|---|---|
| Downsampling | Fixed-Fold LightGBM, Intervention − gematchte Kontrolle, 25/50/75 % verbleibend | Hispanic −1,06 / −0,74 / −0,59; NH Black −4,54 / −1,55 / −1,02 | Richtung wie in H03 (Hispanic −0,016), NH Black deutlich größer. Ohne Positivkontrolle nicht als Repräsentationseffekt lesbar. |
| Dosis-Wirkung | Fixed-Fold LightGBM, Intervention − Baseline | Hispanic −1,51 / −0,81 / −0,81; NH Black −4,67 / −1,94 / −1,12 | Effekt am größten bei 25 %, kleiner bei mehr Daten. Dasselbe Muster entsteht auch bei reiner Kapazitätskompensation. Kein Test der Dosis-Wirkung. |
| Seed-Tests | 4-Modell-Pilot, 2024-Holdout, Seed-Tests mit Holm | Zwei getrennte Testfamilien: (a) 4-Modell-Pilot, 24 Tests Intervention − Baseline (Modell × Gruppe × Dosis): nach Holm keiner signifikant. (b) Fixed-Fold LightGBM, Holm über sechs primäre Kontraste, Intervention − gematchte Kontrolle: NH Black p_holm 0,00008 / 0,06927 / 0,09442 (25/50/75 %); Hispanic 0,33970 in allen drei Dosen. Beide Aussagen widersprechen sich nicht (anderer Vergleich, anderes Experiment, andere Familie). Zuordnung laut Prüfung des Vorläufer-Chats an den Notebook-Dateien; von mir nicht selbst geprüft. | Seed-Tests sind keine Populationsinferenz (Seeds, nicht Personen, werden gezogen). Nicht mit Personen-Bootstrap-Intervallen gleichsetzen. |
| Schwellen | 4-Modell-Pilot; Fixed-Fold LightGBM | Globales Top-20 %: FNR Hispanic 0,454 bis 0,486, NH Black 0,635 bis 0,674 (je Modell). Global vs. gruppenspezifisch 20 %: Hispanic 0,486 vs. 0,635; NH Black 0,674 vs. 0,658 | Passt in der Richtung zu R2 heute: Wird die Hispanic-Auswahlrate auf 20 % gesenkt, steigt deren FNR. Die alte Aussage „Lücke kippt“ bleibt zurückgezogen (Abschnitt 3.2). |
| Score-Niveau | Fixed-Fold LightGBM, mittlerer Score vs. beobachtete Rate | Hispanic 0,2973 vs. 0,2883 (+0,0090); NH Black 0,2256 vs. 0,2156 (+0,0100) | Mittel über alle Frauen der Gruppe, kein Intervall. D4 heute misst im Aufrufbereich (Hispanic +0,042 [−0,003; +0,086]). Beides ist keine Kalibrierungsaussage und nicht vergleichbar. |
| Spillover | 4-Modell-Pilot, Ziel Hispanic, 25 %, Intervention − Kontrolle | FNR NH White +0,66, NH Black +1,67, Other −0,50, Asian −1,25, insgesamt −0,18. Ziel NH Black: etwa −6,84 bei 25 % | Ohne Intervalle, kleine Gruppen. Heute (H03): FNR-Intervalle der übrigen Gruppen schließen 0 ein. Kein Hinweis auf Spillover, aber auch kein Ausschluss. |
| Gewichtung | 4-Modell-Pilot, Intervention − Baseline, 25 % | NH Black ungewichtet −6,80, gewichtet −4,17; Hispanic ungewichtet −2,73, gewichtet −0,51. Werte aus der berechneten Tabelle des Notebooks (Mittel über 40 Modell-Seed-Paare: −6,7982 bzw. gewichtet −4,1723 für NH Black; −2,7296 für Hispanic). Der erläuternde Text im selben Notebook nennt abweichend −4,39 (NH Black) und −2,81 (Hispanic); er beruht vermutlich auf einem anderen Ergebnisstand und wird hier nicht verwendet. Die gewichtete Zahl ist kein alternativer ungewichteter Effekt. Vor endgültiger Verwendung aus einer einzigen Ergebnisdatei neu erzeugen. | Die Gewichtung verkleinert die Effekte, bei Hispanic fast auf 0. Analog zu H06 heute (3.7): Größe und Aussage hängen von der Gewichtung ab. |
| Gesamtperformance | 4-Modell-Pilot, NH Black, 25 %, Intervention − Baseline | AUROC ungewichtet +0,003, gewichtet −0,003 | Beide nahe 0, ohne Intervall. Eine FNR-Verbesserung ist kein AUROC-Gewinn (Fixed-Fold, Intervention − Kontrolle: AUROC −0,0138 bei NH Black, 25 %). |
| Positivkontrolle | keine in den alten Läufen | nicht vorhanden | Einziger Läufe-übergreifender Mangel (siehe 3.4). H03 ist der erste Lauf mit Positivkontrolle. |
| Ablation ohne RACE | spätere T11.1-Fassung | keine gespeicherte Ergebnistabelle | Nichts berichtet. Für Ablationen gelten H02/D1 (3.3). |

**Lesehinweise (gelten für alle Zeilen):**
1. Verschiedene Splits: 2024-Holdout-Pilot und Fixed-Fold-Läufe sind verschiedene Setups. Ähnliche Zahlen sind keine Replikation. 2024 wurde in den älteren Läufen schon eingesehen, in H00–H06 nie.
2. Verschiedene Unsicherheit: Seed-Tests und Personen-Bootstrap beantworten verschiedene Fragen.
3. Verschiedene Vergleiche: „Intervention − Baseline“ und „Intervention − gematchte Kontrolle“ sind verschiedene Kontraste. Der erste enthält den Effekt weniger Trainingsdaten insgesamt, der zweite nicht.
4. pp sind absolute Differenzen, keine relativen Veränderungen.

**Was daraus folgt:** Die älteren Läufe zeigen durchgehend dasselbe Muster (FNR der Zielgruppe sinkt, Auswahlrate und FPR steigen, AUROC kaum verändert) und bei NH Black einen größeren Effekt als bei Hispanic. Das ist ein Grund, Hebel 1 mit NH Black und mit Positivkontrolle später gezielt zu wiederholen (Abschnitt 6, Punkt 7; Outlook in Hypothesen-md §10). Das ist nach der Abgabe vorgesehen und wird nicht jetzt eingeschoben. Als Befund für diese Arbeit zählen die Zahlen nicht.

## 4. Gesamtbild der drei Hebel

- **Daten (1):** Kein belegter Schaden für die FNR, aber das Design hat bei der FNR nicht gezeigt, dass es einen Effekt sehen kann. Selektion und FPR der Hispanic-Frauen steigen, wenn ihre Daten fehlen. **[FRÜHERER LAUF]** Die älteren Läufe zeigen dasselbe Muster, bei NH Black stärker (3.9); mangels Positivkontrolle ist das ein Hinweis für spätere Priorisierung, kein Beleg.
- **Variablen (2):** Das Weglassen von POVCAT verschiebt die Einkommenslücke belegt, das Weglassen von Race die Hispanic-Lücke nicht belegt. Proxies halten die Information im Modell.
- **Entscheidung (3):** In Buchführungsbegriffen entsteht ein Großteil jeder Lücke aus der Zahl der aufgerufenen Frauen (der Rangfolge-Rest ist quotenabhängig und kein Rangmaß). Gleiche Verpassraten kosten wenig Gesamtsensitivität (kreuzvalidiert bestätigt), verschieben aber Fehlalarme; der Vorhersagewert wird ungleich (Alter unter R4: 65–74 0,327 vs. 50–64 0,494); für Einkommen und Hispanic liegt die PPV-Richtung nicht in diesem Dokument und wird in A2-4 berichtet. Ob man angleichen soll, ist eine Wertentscheidung außerhalb der Daten.
- **Alter und Einkommen (A2-3):** Die Alterslücke ist nicht einheitlich: sie beträgt +0,389 bei niedrigem und +0,158 bei hohem Einkommen. Der FNR-Vorteil der Frauen mit niedrigem Einkommen (Lücke −0,22) entsteht fast vollständig bei den 50–64-Jährigen (−0,299 gegen −0,068 bei 65–74), weil dort die Auswahlrate sehr hoch ist (0,515). Beschreibend, ohne Ursachenaussage.
- Die Vergleichbarkeit der Hebel ist nur deskriptiv (Dosen nicht äquivalent). In der Abbildung dominiert Hebel 3 die Skala, weil er die Lücke per Konstruktion schließt.

## 5. Einschränkungen (gelten für alles)

- Intervalle enthalten kein Survey-Design (PSU/Strata) und keine Trainingsvarianz außer der berichteten Seed-Spanne in L1.
- Ein Modell (LightGBM), ein Betriebspunkt (globales Top-20 %, `round`). Die Referenzwerte des Akzeptanztests stammen aus einem anderen Fit, die Phase-4-Datei besteht knapp.
- H01 nutzt die Phase-4-Datei, H02 und H03 nutzen `base_refit` (Hispanic-Lücke −0,172 vs. −0,167). Die Zusammenführung muss das ausweisen.
- 5 bestätigende Tests in zwei Familien, Fehlerkontrolle je Familie.
- **[FRÜHERE LÄUFE]** Mehrere Protokollstände (2024-Holdout-Pilot mit Top-20 % je Bedingung, später Fixed-Fold mit globaler Kapazität; AUROC als früher Endpunkt, später FNR). Ergebnisse nicht austauschbar; sie gelten nur als historische Sensitivitätsinformation (3.9). Die Zahlen stammen aus den gespeicherten Notebook-Tabellen, nicht aus einer einheitlich neu erzeugten Ergebnisdatei; Text und Tabelle eines alten Notebooks weichen in einem Punkt ab (3.9, Gewichtung). Für die Arbeit gelten sie nur als Kontext.
- Ebenen 1–2 (wo liegt die Lücke, was bewirkt ein Eingriff), nicht „warum verhalten sich Frauen so".
- Der Äquivalenzbefund in F1 beruht auf dem 95 %-Intervall, nicht auf TOST.
- Offene Datenfragen: OVERDUE-Codes und fehlende Werte (SPKENGWELL 19 %, USCTRVLTIM_GROUPED 15 %). **Neu (A2-1):** Der Anteil ohne gültiges Outcome liegt bei Hispanic (+10,6 Prozentpunkte), NH Black (+8,2), NH Asian (+6,9), Other (+5,2) und Einkommen <200 % (+3,2) höher als in der jeweiligen Referenz, bei Alter 65–74 niedriger (−7,4). Hauptgrund ist Code 0 (nicht im Fragebogen-Universum). Die Kohorte ist also je Gruppe unterschiedlich selektiert; die Richtung des Einflusses auf die Lücken ist unbekannt. Predictor-Nonresponse ist dagegen klein (kein Unterschied ≥ 0,05).
- **Neu (A2-2/A2-5):** Dass Rauschen die Alterslücke im Ranking erklären *könnte* (r* ≈ 8 %), ist eine Plausibilitätsgröße, kein Nachweis. Für den Vergleich mit Literaturwerten zur Selbstauskunft liegt noch keine Recherche vor.

## 6. Fehlende Analysen und mögliche Vertiefungen

Nach Priorität. EXPLORATORY-NEW heißt: nicht registriert, nur mit Intervallen berichten.

**Erledigt in H05 (Abschnitt 3.6):** Label-Abdeckung, Label-Rauschen (Plausibilität), Einkommen × Alter, Berichtstabellen, altersspezifisches Modell. Offen daraus: Literaturvergleich zu r*; optional A2-3 getrennt nach Alter für die Ablationen (wer verliert Reichweite, wenn Einkommen wegfällt?); Survey-Design-Bootstrap (PSU/Strata vorhanden). Die `ceil`-Sensitivität (H99) und die Phase-4-Prüfung (9,7e-17) sind erledigt.

**Erledigt in H04 (Abschnitt 3.5):** kreuzvalidiertes R4 (Punkt 1), AUROC als Detektionsmaß in L1 (Punkt 6, ohne weitere Seeds), normierter Rangfolgeverlust (Punkt 13, mit der dort genannten Einschränkung), kleinste erkennbare Lücke für kleine Gruppen (G2), Hispanic-Lücke je Variante. **Empfehlung:** keine weiteren explorativen Tests; zuerst die Punkte 4 (Survey-Design-Bootstrap, falls PSU/Strata im Datensatz) und 5 (Erklärung Phase-4 vs. `base_refit`), dann einfrieren und schreiben. Alle folgenden Punkte bleiben als Ausblick.

**A. Absicherung der bestehenden Ergebnisse**
1. R4 kreuzvalidiert: Gruppen-Aufrufanzahlen aus anderen Folds wählen, auf dem Testfold anwenden. Zeigt, wie viel von den −0,010 / −0,006 in-sample ist.
2. Sensitivitätslauf mit `ceil` (k = 1865): Aussagen dürfen sich nicht ändern.
3. TOST bzw. 90 %-Intervall für die beiden Äquivalenzbefunde als Zusatz.
4. Survey-Design-Bootstrap (PSU/Strata) als Robustheit für die fünf bestätigenden Tests.
5. Verifizieren, dass Phase-4-Datei und `base_refit` sich nur durch die ausgeschlossene Frau unterscheiden.

**B. Hebel 1 vertiefen**
6. AUROC als zusätzliches Detektionsmaß für L1 (EXPLORATORY-NEW): Wie viel AUROC-Verlust erkennt das Design?
7. Andere Dosis (50 %, 75 %) und andere Gruppe (NH Black) als Dosis-Wirkungs-Kurve, mit registriertem AUROC-Test und Positivkontrolle. Die älteren Läufe (3.9) geben dafür den Anlass (NH Black größerer Effekt, fallend mit der Dosis). Priorität: nach der Abgabe, nicht vorher.
8. Auswahlrate-Verschiebung: kommt sie vom Gruppenindikator oder von der Zusammensetzung der Trainingsdaten? (D1 beantwortet die erste Hälfte.)
9. Hinzufügen statt Entfernen von Daten.

**C. Hebel 2 vertiefen**
10. Weitere Proxies entfernen (z. B. COVERTYPE, SPKENGWELL) als Reserve.
11. Warum ändert sich NH Black − NH White ohne Race so stark? Beschreibend (Auswahlrate, FPR, Ebenen).
12. Gruppen-Auswahlraten in den Ablationen mit AUROC je Gruppe zusammen darstellen.

**D. Hebel 3 und Alter vertiefen**
13. Normierter Rangfolgeverlust (Rangfolgeverlust / (1 − Boden)) zur Abstimmung von A1 und C2 (EXPLORATORY-NEW).
14. Pareto-Kurve mit gemischten Aufruf-Zahlen (λ-Interpolation) als Hauptabbildung, nicht nur Endpunkte.
15. Altersdiagnose: Trennung von Etikettenrauschen, fehlender Information und Medicare-Wechsel, z. B. getrennte Auswertung nach Versicherungsstatus oder Alter 62–64 / 65–67 (braucht neue Daten oder Feinuntergruppen).
16. D4 für kleine Gruppen mit Zusammenfassung statt Gruppen-ECE.

**E. Außerhalb der Fairness-Kernfrage**
17. Zweites Modell (z. B. logistische Regression) als Robustheitscheck der Hebel-Aussagen.
18. 2024-Holdout nur einmal und nur nach Abschluss aller Entscheidungen verwenden.

## 7. Verfahrensstand

- H00–H03 und H99 laufen auf FINAL, Registry-Hash unverändert. DEV-Kopien liegen in `dev_B200/`. H04 (Vertiefungen, Abschnitt 3.5) läuft auf FINAL und schreibt `results_long_H04.parquet`; Erwartungen stehen in `registry_addendum_1.json`.
- H05 (Addendum 2, Abschnitt 3.6) läuft auf FINAL und schreibt `results_long_H05.parquet` sowie `results_long_ADDENDA.parquet` (H04 + H05); `results_long_ALL` (H99) bleibt unverändert. Zeilenzahlen: H00 256, H01 944, H02 758, H03 626, H04 142, H05 1.944, ALL 2.584. Addendum 1 enthält drei dokumentierte retroaktive Einträge (ECE-Kontraste entfernt, Seed-Zeile in H03, Phase-4-Prüfung in H02).
- H06 (Addendum 3, Abschnitt 3.8) ist komplett auf FINAL gelaufen (Teil 1 und 2, 19 Mini-Review-Punkte bestanden). Zeilen: H06 217, ADDENDA 2.303.
- Nach Kenntnis der FINAL-Ergebnisse gelten alle Änderungen an bestätigenden Analysen als Amendments mit Begründung.
- Zurückgezogene Aussagen: „Hispanic-Lücke kippt unter Top-20 % je Gruppe" (T1), „weniger Daten umverteilen statt zu schaden", „Hebel 3 verändert die Lücken am stärksten" (trivial).
