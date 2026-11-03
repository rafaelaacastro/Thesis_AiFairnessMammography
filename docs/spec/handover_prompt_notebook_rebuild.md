# Übergabe-Prompt: Neuaufbau der Fairness-Notebooks (v3)

*Zum Einfügen in den Chat, der die Notebooks baut. Anhängen: `fairness_storyline_v4_decisions.md` (v4.3, **verbindliche Spezifikation**), `fairness_storyline_status.md` (Glossar der Pilot-Codes), `analysen_ergebnisse.md` (Pilotzahlen v2). Nicht verwenden: `notebook_rebuild_plan_v3.md`. Er ist veraltet und durch v4.3 ersetzt.*

---

## Deine Rolle und der Ausgangspunkt

Du hast die Fairness-Notebooks H00–H06 und H99 gebaut (Pilot, **v2**). Diese Läufe sind abgeschlossen. Sie werden als `archive/v2_pilot/` mit dem Git-Tag `v2-pilot-final` eingefroren und nicht mehr verändert.

Jetzt baust du die Analyse **neu auf (v3)**:
- auf einer **neu gefilterten Kohorte**;
- mit einer **geänderten Storyline**;
- mit mehreren **methodischen Korrekturen**, die aus drei kritischen Reviews stammen.

**Verbindlich ist `fairness_storyline_v4_decisions.md` (v4.3).** Wenn dieser Prompt und das Dokument sich widersprechen, gilt das Dokument. Wenn das Dokument etwas offen lässt, entscheidest du nicht allein: Du schlägst eine Lösung vor und markierst sie als offene Entscheidung.

v3 ist eine **vorab spezifizierte, pilotinformierte Analyse**, kein blinder Test. Jede Designentscheidung, die aus dem Pilot folgt, wird offengelegt.

---

## 1. Was sich gegenüber deiner v2-Version grundlegend ändert

Lies die Abschnitte 1, 4, 5 und 6 der Spezifikation vollständig. Die wichtigsten Unterschiede zu dem, was du gebaut hast:

| Thema | v2 (deine Version) | v3 (jetzt) |
|---|---|---|
| Storyline | drei Hebel (Daten, Variablen, Entscheidung) | Detection → Diagnosis → Mitigation. Die Hebel bleiben als Experimente, die Teilhypothesen heißen B.a.1–B.a.12 und C.1–C.3. |
| Modell | LightGBM, zwei Vorhersagedateien (Phase-4 und `base_refit`) | **Vier Modelle** (LightGBM, XGBoost, Random Forest, CatBoost). **Primäres Fairness-Modell** = beste OOF-AUROC auf 2018–2022 (vermutlich XGBoost). **Ein** Modellartefakt pro Lauf. |
| Tuning | einmal tunen, dann festschreiben | **Verschachtelte CV, Hyperparameter je äußerem Fold** getunt und gespeichert. Refits (Ablation, Kontrollen, Repräsentation) nutzen die Hyperparameter ihres Folds („controlled ablation“). |
| Bestätigende Tests | F-GAP-1–4, F-DATA-1 | **Zehn vorab spezifizierte Tests in drei Familien** (Spezifikation §7). F-DATA-1 entfällt als Bestätigungstest; B.a.7 ist explorativ. |
| Zielgruppe | feste Referenzgruppen | Tests nur auf **benannten Vergleichen** (65–74 vs. 50–64, < 200 % vs. ≥ 200 % FPL, Hispanic vs. NH White). Die „meistverpasste Gruppe“ ist nur **Politikziel**: je Trainingsfold bestimmt, eingefroren, deskriptiv. |
| Schätzziel | ungewichtet primär, gewichtet nachträglich (H06) | **Gewichtet und ungewichtet als verschiedene Schätzziele**, überall parallel. Kapazität je Schätzziel: ungewichtet 20 % der **Zeilen**, gewichtet 20 % der **gewichteten Personen**. |
| Unsicherheit | Personen-Bootstrap | Personen-Bootstrap **plus BRR** mit den 128 HC-036BRR-Replikaten (Taylor mit STRA9624/PSU9624 als Alternative). Gepoolte Varianzstruktur, Domain-Schätzung auf der Gesamtdatei, Gewichte ÷ 3. |
| Politiken | R4 in-sample, kreuzvalidiert als Prüfung | **Einsetzbar primär**: Quoten als Anteile von k auf Trainingsfolds gelernt und durch Ranking innerhalb der Gruppe gefüllt. **Oracle** als markierter Vergleichswert auf denselben Zeilen. |
| Positivkontrolle | Labelflip in L1 | Eigener Test **B.a.8**: Permutation innerhalb der Gruppe und Logit-Rauschen, Labelflip nur als Realismus-Check. Jeweils bei fester Kapazität und bei fester Schwelle. Mit Machbarkeits- und Power-Simulation. |
| A1 | Zerlegung als Hauptbefund | nur noch **Kapazitäts-Buchführung**, keine kausale Zuschreibung |
| N1, Medicare-Test (A3-2 iii) | gerechnet | **entfallen** (Begründung in der Registry) |
| Neu | — | C.1 gemeinsamer Abrechnungsrahmen (Umverteilen / Ausbauen / Modell wechseln / Inputs ändern); C.2 Stresstest; C.3 annahmenbasierte Nutzenanalyse; operative Rankingmaße (Recall/Precision bei 20 %, partielle AUROC); Labelszenario für die Evaluation (E13b, falls freigegeben); Gewinner/Verlierer-Tabelle; λ-Frontier |
| 2024 | einmal in alten Läufen angesehen | **Retrospektive zeitliche Evaluation**, genau einmal nach dem Einfrieren der Registry. Abgeschwächte Offenlegung plus Inspektionsprotokoll. |

---

## 2. Unverhandelbare Regeln

1. **Keine Outcome-Leckage.** Kein Outcome aus Evaluationszeilen darf in Modellfit, Hyperparameter, Modellwahl, Wahl der Politikzielgruppe, Quoten, Zielniveaus oder Schwellen einfließen. Das wird mit **Assertions im Code** abgesichert, nicht nur beschrieben.
2. **Folds nach Frau.** Wiederholte Zeilen derselben Frau liegen immer im selben Fold. MEPS-Panels wurden wegen COVID verlängert, deshalb kann eine Frau in mehreren Jahren auftauchen.
3. **2024 wird nie zur Auswahl verwendet**, auch nicht für die Modellwahl. 2024 wird erst angefasst, wenn die Registry v3 eingefroren ist, und dann genau einmal gerechnet.
4. **Oracle und einsetzbar immer auf identischen Zeilen**, immer klar beschriftet.
5. **Kapazität exakt k** in jeder Politik und jedem Fold. Rundung, Gleichstände und fehlende Gruppenzugehörigkeit sind vorab geregelt (Spezifikation §4.2).
6. **Konsistente Schätzziele.** Keine Mischformen (Politik auf Stichprobenzeilen, gewichtet ausgewertet), es sei denn ausdrücklich benannt.
7. **Survey-Design:** gepoolte Struktur (HC-036), Domain-Schätzung über ein Flag auf der Gesamtdatei, nie vorher auf die Kohorte filtern.
8. **Alles berichten.** Negative, nicht schlüssige, nicht erreichbare und nicht definierte Ergebnisse bleiben stehen. Es gibt ein Inventar aller Läufe.
9. **Klassen sauber halten:** PS (vorab spezifiziert, pilotinformiert), PS-new, E, D. P-Werte gibt es nur für PS und PS-new. Holm gilt innerhalb der Familien aus §7.
10. **Keine kausale Sprache** in Ausgaben und Notebook-Texten. Keine Formulierung wie „Medicare-Effekt“. „Identifizieren“, nicht „vorhersagen“.
11. **Die Spezifikation nicht stillschweigend ändern.** Jede Abweichung wird als Amendment-Vorschlag mit Begründung vorgelegt, bevor sie umgesetzt wird.

---

## 3. Reihenfolge der Arbeit

### Phase 0: Gate A (vor jedem Analyse-Code)

Liefere diese Punkte **zuerst** und **halte danach an**, bis das Team freigibt:

1. **Datenprüfungen** (Spezifikation §9, Punkte 4, 25, 26; §4.1):
   - Ist das Mammographie-Item (MMGR2YR) mit Universum, Wortlaut und SAQ-Skip-Logik 2018–2024 vergleichbar? Dokumentiere Abweichungen.
   - Tauchen Personen-IDs sowohl in 2022 als auch in 2024 auf? Wie viele?
   - Welche Raking-Variablen gehen in SAQWEIGHT ein?
   - Auf welchen Daten und um wie viel war XGBoost besser als die anderen Modelle?
   - Prädiktor-Audit: Gibt es Variablen aus demselben Jahr, die den Screening-Zeitpunkt oder screeningbezogene Inanspruchnahme kodieren?
2. **Kohortenfluss (frozen):** Zahl der Zeilen und gewichtete Anteile je Gruppe vor und nach jedem Filterschritt; Gründe für fehlende Outcomes (Code 0 / Code 8 / Gewicht 0 / Nonresponse).
3. **Datenfluss-Diagramm je Fold:** Für jede vorhergesagte Zeile ist festgehalten, welche Daten den Modellfit, das Tuning, die Modellwahl, die Politikzielgruppe und die Quoten bestimmt haben. Das gilt getrennt für OOF und für 2024.
4. **BRR-Validierung:**
   - Wie werden die Replikatgewichte mit SAQWEIGHT gebildet?
   - Funktioniert die Domain-Schätzung auf der Gesamtdatei?
   - Plausibilitätstest an einer einfachen gewichteten Rate, wenn möglich gegen einen veröffentlichten MEPS-Wert.
5. **Machbarkeits- und Power-Simulation für B.a.8** auf den Pilotvorhersagen: Mit welcher Wahrscheinlichkeit erkennt jeder Endpunkt (FNR bei fester Kapazität, FNR bei fester Schwelle, AUROC in der Gruppe) jede Beschädigung bei jeder Dosis? Diese Simulation wird offengelegt; sie ist keine Ergebnisfischerei.
6. **Begründung der Margin:** ±0,03 Gesamtsensitivität, übersetzt in erreichte überfällige Frauen pro 1.000 bei der beobachteten Prävalenz.
7. **Entwurf `registry_v3.json`:**
   - alle Hypothesen mit Klasse und Familie, die Holm-Planung, die Margin;
   - Dosen, Zielniveaus für C und Einheiten des Abrechnungsvektors;
   - Disclosure-Sätze und eine Chronik des Vorwissens (was aus H00–H06 und aus den früheren 2024-Läufen bekannt war);
   - die gestrichenen Analysen mit Begründung;
   - die offenen Entscheidungen mit ihren Rückfallpositionen (siehe §6 dieses Prompts).

### Phase 1: Code-Basis und Validierung gegen den Pilot

- Baue `src/` (Module siehe §4).
- **Lass den neuen Code auf der Pilot-Kohorte (9.322 Zeilen, LightGBM, Pilot-Einstellungen) laufen und reproduziere die v2-Zahlen**, mit Toleranz ≤ 0,005:
  - FNR-Lücken unter R1;
  - A1-Komponenten;
  - Punktschätzer von F-GAP-1 bis 4;
  - FPR und PPV unter R4;
  - Deltas der Positivkontrolle innerhalb der Seed-Spanne.
- Größere Abweichungen sind ein Bug oder eine undokumentierte Pilotentscheidung. Klären, bevor es weitergeht.
- Unit-Tests: siehe §5.

### Phase 2: Registry v3 einfrieren (nach Freigabe durch das Team)

SHA-256 der Registry. Ab hier ist jede Änderung ein Amendment.

### Phase 3: Läufe auf der neuen Kohorte, in dieser Priorität

1. Kohortenfluss + B.a.10
2. Modelle (nested) + B.a.1–B.a.3
3. B.a.4 + C.1
4. B.a.8 + C.2
5. B.a.9 (läuft über alle Ergebnisse)
6. B.a.5, B.a.11, C.3
7. B.a.6, B.a.7, B.a.12 (inkl. E13b, falls freigegeben), Kapazitäts-Sweep

Nach jedem Schritt eine kurze Meldung: Was lief, die Kernzahlen mit Intervallen unter beiden Schätzzielen, Auffälligkeiten, offene Fragen.

### Phase 4: 2024, genau einmal

Eingefrorene Modelle, Quoten und Regeln anwenden. Berichten: geplant vs. realisiert (Budget, Gruppensensitivität), alle vier Modelle, G2 für 2024.

---

## 4. Repository-Struktur

```
archive/v2_pilot/          H00–H06, H99, Registry v2 + Addenda, Ergebnisse (Tag v2-pilot-final)
data/                      Extraktion, Filter (02_filter.py mit Kohortenfluss je Gruppe)
src/
  metrics.py               FNR, FPR, PPV, Auswahlrate, AUROC je Gruppe, xAUC,
                           Recall/Precision@k, partielle AUROC im oberen Bereich
  model.py                 4 Modelle, verschachtelte CV mit Tuning je Fold, OOF-Vorhersagen
  rules.py                 R1–R4, Quoten als Anteile, Füllen innerhalb der Gruppe,
                           λ-Interpolation, Ausbauen (Schwelle nur für G), Kapazitäts-Sweep
  accounting.py            A1-Buchführung; C-Abrechnungsvektor inkl. „nicht erreichbar“ / „nicht definiert“
  perturb.py               B.a.8: Permutation innerhalb der Gruppe, Logit-Rauschen, Labelflip
  inference.py             Personen-Bootstrap, BRR (HC-036BRR), Taylor (optional), Holm, TOST, G2
  weighting.py             SAQWEIGHT, ÷ Anzahl Jahre, Kapazität in gewichteten Personen, Domain-Flag
  io.py                    ein results_long_v3.parquet (Spalten u. a.: estimand, inference,
                           policy_mode {oracle, deployable_oof, deployable_2024}, model, fold, seed)
tests/                     Unit-Tests und Leckage-Assertions
registry/                  registry_v3.json (+ Amendments)
analyses/                  Rechenschicht (nur rechnen, nichts erzählen)
  N00_cohort_model         Kohortenfluss, 4 Modelle, Modellwahl, Kalibrierung (D4)
  N01_detection            B.a.1, G2, B.a.9-Grundlagen
  N02_measurement          B.a.10, B.a.12 (+ E13b)
  N03_location             B.a.2 (A1, AUROC je Gruppe, operative Maße, xAUC, Altersbänder), B.a.6
  N04_models               B.a.3 (inkl. gruppenspezifisches Modell mit größengleicher Kontrolle)
  N05_ablation             B.a.5
  N06_representation       B.a.7
  N07_redistribution       B.a.4, λ-Frontier, Gewinner/Verlierer-Tabelle
  N08_endpoint_validity    B.a.8, C.2
  N09_accounting           C.1, C.3, B.a.11
  N10_sensitivity          ceil vs. round, Kapazitäts-Sweep, LightGBM-Brücke
  N11_temporal_2024        nur nach dem Einfrieren, einmalig
results/
storyline/                 Darstellungsschicht: liest nur results/, erzeugt Tabellen und Abbildungen
  S0 Setting · S1 Detection · S2 Diagnosis · S3 Mitigation · S4 Robustness
  S5 Brücke v2 → v3 · S6 Claims-Tabelle
```

**Zuordnung alt → neu:**

| v2-Code | v3 |
|---|---|
| B1 / R1-Lücken | B.a.1 |
| A1, C2, A3-2 (i, ii), A2-3 | B.a.2 / B.a.6 |
| A2-5 | B.a.3 |
| R2–R4, F1, N2, A2-4 | B.a.4 / C.1 |
| D1, D1-VAR, A3-1, Proxy-AUC | B.a.5 |
| L1, Positivkontrolle, Placebo | B.a.7 (die Positivkontroll-Logik geht nach B.a.8) |
| H06 Part A | B.a.9 |
| A2-1, A3-2 (iv) | B.a.10 |
| A2-2 | B.a.12 |
| N1, A3-2 (iii) | entfallen |

---

## 5. Implementierungsdetails, die du nicht frei wählst

- **Quoten:** Anteile von k je Gruppe, gelernt auf Trainingsdaten. In der Evaluationskohorte wird die Gruppe durch Ranking innerhalb der Gruppe gefüllt, bis die Summe genau k ergibt. Rundung nach einer vorab festgelegten Regel (z. B. Largest-Remainder-Verfahren); Gleichstände deterministisch auflösen.
- **Gewichtete Kapazität:** Auswahl nach Score, bis der gewichtete Anteil 20 % erreicht. Die Grenzperson nach einer festgelegten Regel behandeln.
- **B.a.8:**
  - Permutationsanteil p ∈ {0,1; 0,25; 0,5} der Scores der Gruppe, nur unter Gruppenmitgliedern permutiert.
  - Logit-Rauschen σ ∈ {0,25; 0,5; 1,0} × SD der Gruppen-Logits; andere Gruppen bleiben unverändert; keine Rekalibrierung.
  - Feste Schwelle = Schwelle des unbeschädigten Modells bei 20 %. Das Kontaktvolumen darf variieren und wird berichtet.
  - Outcomes immer auf den **unveränderten** Labels.
  - 10 Seeds, gepaart.
  - A1-Zerlegung von ΔFNR.
- **C-Vektor (C.1):**
  - ΔTP_G, ΔFNR_G, ΔAuswahl_G, ΔTP_Rest, ΔTP gesamt, zusätzliche Kontakte, FP-Kontakte, PPV gesamt und je Gruppe, Lücke von G zu jeder anderen Gruppe.
  - Austauschverhältnisse nur, wenn der Nenner positiv und schätzbar ist; sonst ein Status-Feld.
  - Pro 1.000 Frauen und absolut.
  - Zielniveaus: −5 pp, −10 pp und volle Schließung, dazu die Kurve.
- **C.3:** Parametergitter für Wert pro identifizierter Überfälliger, Kosten pro Kontakt, Kosten pro FP-Kontakt und Antwortrate. Ausgabe: bevorzugte Option und Umschaltpunkte. Keine Begriffe der Decision Curve Analysis verwenden.
- **Unit-Tests:**
  - realisierte Kontakte = k je Gruppe und Fold;
  - R4 gleicht die FNR innerhalb der Toleranz an;
  - A1-Residuum = 0;
  - Chouldechova-Identität reproduziert den PPV;
  - BRR: 128 Replikate, Gewichtsskalierung korrekt;
  - Permutation verändert die Score-Verteilung der Gruppe nicht (Test der Verteilungsgleichheit);
  - Assertions, dass Evaluationsoutcomes nie in Quoten, Schwellen, Modellwahl oder Politikziel gelangen.
- **Logging je Fold und Jahr:** Politikzielgruppe, Zusammensetzung der Referenz, k, Gewichtssummen, Outcome-Zählungen, Modellversion.

---

## 6. Offene Entscheidungen: vorschlagen, nicht entscheiden

| ID | Frage | Rückfallposition, falls bis zum Einfrieren nicht entschieden |
|---|---|---|
| E2 | Primäres Rankingmaß | AUROC innerhalb der Gruppe primär; Recall/Precision bei 20 % und partielle AUROC sekundär; xAUC deskriptiv |
| E3 | Klasse von B.a.3 | explorativ |
| E13b | Szenario für Evaluationslabels | aufnehmen, deskriptiv |
| Kapazitäts-Sweep | 10/20/30 % | aufnehmen, deskriptiv |
| M1 | primäres Modell | beste OOF-AUROC 2018–2022; innerhalb 0,005 → LightGBM; **nie nach 2024** |
| 2022/2024-Überlapp | Frauen in beiden Jahren | im 2024-Test ausschließen und berichten |

---

## 7. Was du an das Team zurückgibst

- **Nach Phase 0:**
  - ein kurzer Gate-A-Bericht: Ergebnisse der Prüfungen, Kohortenfluss, Datenfluss-Diagramm, BRR-Validierung, Power-Simulation, Begründung der Margin, Registry-Entwurf, offene Entscheidungen;
  - danach anhalten.
- **Nach Phase 1:** die Reproduktionstabelle v2 vs. neuer Code mit Abweichungen.
- **Nach jedem Schritt in Phase 3:** die Kernzahlen unter beiden Schätzzielen und beiden Inferenzverfahren, Auffälligkeiten, Amendment-Vorschläge.
- **Am Ende:**
  - die Claims-Tabelle (S6): jede Aussage mit Evidenz, Klasse, Werten unter allen Schätzzielen und zulässiger Formulierung;
  - die Brückentabelle v2 → v3 (S5);
  - das Inventar aller Läufe.

**Sprache der Ausgaben:** deskriptiv, ohne kausale Formulierungen. Unsicherheit steht immer mit dabei. Pilotzahlen sind immer als „v2“ markiert.
