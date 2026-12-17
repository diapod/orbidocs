# Model sprawy odpieczętowania DIA

## Status dokumentu

| Pole | Wartość |
| :--- | :--- |
| `policy-id` | `DIA-UNSEAL-CASE-001` |
| `typ` | Ustawa wykonawcza / model danych |
| `wersja` | 0.1.0-draft |
| `data` | 2026-03-12 |
| `przegląd procedury` | Proponowane zmiany z 2026-12-16 dla spraw chronionych, oczekujące na przyjęcie. |

---

## 1. Cel dokumentu

Niniejszy dokument definiuje minimalny wspólny model sprawy odpieczętowania
(`unseal_case`) dla procedur `U1-U3`, tak aby tor dowodowy, odwoławczy i audytowy
mówił jednym językiem danych.

Dokument nie zastępuje progów ani właściwości organów opisanych w
`IDENTITY-UNSEALING-BOARD.pl.md`, `ABUSE-DISCLOSURE-PROTOCOL.pl.md` i
`PANEL-SELECTION-PROTOCOL.pl.md`; dostarcza im wspólnej struktury sprawy.

---

## 2. Zakres

Model `unseal_case` obejmuje:

- wnioski o wykonanie środka bez ujawnienia tożsamości,

- wyjątkowe wnioski o zejście `nym -> node-id` przy nadużyciu infrastruktury,

- wnioski o zejście `node-id -> custodian_ref`,

- wnioski o zejście `node-id -> root-identity`,

- odwołania, rewizje i wygasanie takich decyzji,

- minimalne pola wymagane do śladu działania, retencji i notyfikacji.

---

## 3. Definicje

1. `unseal_case`

    Sprawa dotycząca jednego czynu i minimalnego zakresu ujawnienia,
    o ile wymaga go wykonanie uprawnionej operacji.

2. `requested_scope`

    Zakres wnioskowanego ujawnienia to `none`, `node_id`, `custodian_ref`
    albo `root_identity`. Dla `U1` domyślnie wpisuje się jawnie `none`.

3. `requestor_ref`

    Proceduralny identyfikator podmiotu inicjującego sprawę.

4. `affected_ref`

    Identyfikator podmiotu, którego dotyczy sprawa na warstwie aktualnie znanej
    w systemie, np. `nym_id` albo `node_id`.

5. `case_state`

    Stan sprawy w cyklu życia: `draft`, `submitted`, `screened`, `active`,
    `decided`, `appealed`, `stayed`, `expired`, `closed`.

6. `requested_effect`

    Konkretna operacja i jej granice wskazane we wniosku na podstawie danego
    mandatu. Wykonawca może zrealizować taki wniosek bez ujawniania panelowi
    tożsamości osoby objętej środkiem.

---

## 4. Zasady

1. Każda sprawa odpieczętowania MUSI mieć pojedynczy, stabilny `case_id`.

2. Każdy wniosek MUSI zawierać `requested_effect`, `requested_scope`
    i `current_known_scope`. Brak któregokolwiek pola unieważnia wniosek.

3. Każda sprawa MUSI wskazywać podstawę konstytucyjną i wykonawczą.
    Każdy wniosek musi wskazywać mandat i termin jego wygaśnięcia.

4. Każda sprawa MUSI rozróżniać:

    - sygnały,

    - poszlaki,

    - dowody,

    - decyzje,

    - skutki wykonawcze.

5. Każda zmiana celu, skutku, odbiorcy lub zakresu, także z `none`
    na `node_id`, wymaga nowego wniosku i decyzji w tej samej sprawie.
    Zachowuje się wcześniejsze rekordy. Można prywatnie wskazać osobny
    mandat z pkt 4.5 zasad odpieczętowania. Żaden zakres `U1-U3` nie
    upoważnia do ujawnienia `participant-id`. Weryfikacja wewnętrzna
    z pkt 2.1 tych zasad nie może pozostawić tożsamości w aktach sprawy.

6. Odnotowuje się wygaśnięcie każdego upoważnienia i poufne potwierdzenie
    doręczenia zawiadomienia. Termin odwołania biegnie od potwierdzonego
    doręczenia. Przed ujawnieniem należy odnotować spełnienie warunków
    pkt 9 zasad odpieczętowania, w tym wynik rozpatrzenia sprzeciwu.
    Pilny wyjątek wymaga zapisu podstawy, zatwierdzenia, terminów doręczenia
    i niezależnej kontroli oraz faktycznych wyników. Sama decyzja nie pozwala
    ujawnić danych podczas wstrzymania.

7. Każdy odbiorca widzi tylko fakty potrzebne w jego roli i odniesienia
    ograniczone do tej sprawy i odbiorcy. Osoba pokrzywdzona otrzymuje
    potwierdzenie środka naprawczego. Panel potwierdzający widzi bieżące
    podstawy i dozwolony wynik sprawdzenia progu. Seria ustaleń i kontrola
    konfliktów pozostają poufne. Przy odwołaniu stosuje się
    [pkt 9 protokołu ujawniania nadużyć](ABUSE-DISCLOSURE-PROTOCOL.pl.md).
    Widok wybrany po podglądzie wygasa po ustaniu celu. Odnotowuje się
    wybór i zakres bez dołączania serii do akt sprawy.

8. Wydanie danych pod przymusem odnotowuje się jako osobny, poufny incydent
    według pkt 10.1 tego protokołu. Faktyczne ujawnienie trzeba odróżnić od
    przyznanego zakresu. W incydencie odnotowuje się odroczenie powiadomienia,
    kontrolę i doręczenie. Nie wolno wstecznie oznaczyć odrzuconego wniosku
    jako zatwierdzonego.

### Kompletność w sprawach chronionych {#case-views}

W chronionym U1 model minimalny opisuje jedną logiczną sprawę.
`case_id` i trwała historia pozostają u podmiotu prowadzącego sprawę.
Dla każdego odbiorcy stosuje się lokalne odniesienia i
[kontrolę wniosku](IDENTITY-UNSEALING-BOARD.pl.md#request-views),
także przy audycie i odtwarzaniu decyzji. Sprawdza się wszystkie
wymagane pola w obrębie właściwych widoków. Dla wykazania kompletności
nie wolno przekazywać całości akt, wspólnego klucza ani skrótu
umożliwiającego ponowne powiązanie.

---

## 5. Minimalny model danych

```yaml
unseal_case:
  case_id: "[stabilny identyfikator sprawy]"
  policy_id: "DIA-UNSEAL-CASE-001"
  constitution_basis:
    - "Art. III"
    - "Art. X"
  source_documents:
    - "IDENTITY-UNSEALING-BOARD.pl.md"
    - "ABUSE-DISCLOSURE-PROTOCOL.pl.md"
  request_id: "[rozpatrywany wniosek]"
  mandate_ref: "[konkretny mandat]"
  act_ref: "[czyn]"
  requested_effect: "[operacja i granice]"
  requested_scope: "[none | node_id | custodian_ref | root_identity]"
  purpose: "[konkretny cel]"
  recipient_ref: "[uprawniony odbiorca]"
  current_known_scope: "[nym | node_id | custodian_ref]"
  case_state: "[draft | submitted | screened | active | decided | appealed | stayed | expired | closed]"
  requestor_ref: "[proceduralny identyfikator wnioskodawcy]"
  affected_ref:
    kind: "[nym | node_id]"
    value: "[identyfikator]"
  federation_ref: "[identyfikator federacji lub null]"
  jurisdiction_refs:
    - "[identyfikator jurysdykcji]"
  stake_level: "S2"
  evidence_level: "E2"
  current_signal:
    summary: "[krótki opis sygnału teraźniejszego]"
    observed_at: "[ISO 8601]"
    continuity_claim: false
  evidence_bundle_refs:
    - "[referencja do pakietu dowodów]"
  decision_refs:
    - "[referencja do decyzji]"
  sanction_refs:
    - "[referencja do sankcji]"
  legal_notice_refs:
    - "[referencja lub []]"
  coi_check_ref: "[referencja do kontroli COI]"
  panel_ref: "[referencja do panelu albo FIP quorum]"
  created_at: "[ISO 8601]"
  updated_at: "[ISO 8601]"
  appeal_window:
    opens_at: "[ISO 8601 | null]"
    closes_at: "[ISO 8601 | null]"
  expiry: "[ISO 8601]"
  retention_profile: "[short | medium | long | legal_hold]"
```

---

## 6. Decyzje w sprawie

Każda decyzja MUSI mieć własny rekord. Przy zatwierdzeniu środka bez
ujawnienia oba zakresy zachowują wartość `none`. Wykonawca może na przykład
potwierdzić ograniczenie częstotliwości bez wskazywania osoby. Zakres
`scope_granted` nie może wykraczać poza wniosek. Wykonanie i ujawnienie
danych rejestruje się osobno od zatwierdzenia. Przed doręczeniem daty
odwołania pozostają puste. Brak dat nie zamyka okna odwołania.

```yaml
decision_record:
  decision_id: "[identyfikator decyzji]"
  case_ref: "[case_id]"
  request_id: "[wniosek wskazujący skutek, zakres i odbiorcę]"
  fip_snapshot_id: "[wymagane dla U2 i U3 | null]"
  threshold_applied: "[U1 | U2 | U3]"
  outcome: "[approved | denied | partial | stayed | remand]"
  scope_granted: "[none | node_id | custodian_ref | root_identity]"
  rationale: "[krótki opis uzasadnienia]"
  signer_refs:
    - "[rola lub organ]"
  decided_at: "[ISO 8601]"
  expiry: "[ISO 8601]"
  appealable_until: "[ISO 8601 | null]"
  review_refs: []  # zawiadomienie, sprzeciw, wstrzymanie, wyjątek, kontrola
  disclosure_refs: []  # tylko dokonane ujawnienia
  side_effect_refs:
    - "[sankcja / notyfikacja / blokada]"
```

---

## 7. Reguły retencji

1. `unseal_case` MUSI mieć profil retencji adekwatny do stawki i skutków.

2. Sprawy zakończone odmową i bez dalszych skutków POWINNY mieć krótszą retencję
    niż sprawy zakończone `U2` albo `U3`.

3. Rekord decyzji `U3` MUSI być objęty retencją co najmniej `legal_hold` albo
    równoważnym trybem archiwum zabezpieczonego.

4. Przechowywanie decyzji nie przedłuża mandatu ani nie oznacza domyślnego
    zachowania powiązania do ponownego użycia. Potwierdzenie i chronione
    odniesienia przechowuje się osobno od zapieczętowanego dowodu. Terminy
    otwarcia i usunięcia obejmują też kopie odtworzeniowe. Wstrzymanie
    usuwania wymaga własnej jawnej podstawy, zakresu i terminu przeglądu.

---

## 8. Relacje do innych dokumentów

- `IDENTITY-UNSEALING-BOARD.pl.md` definiuje progi `U1-U3` i organy właściwe.

- `ABUSE-DISCLOSURE-PROTOCOL.pl.md` definiuje warunki wejścia w sprawę i zakres
  dopuszczalnych ujawnień.

- `PANEL-SELECTION-PROTOCOL.pl.md` definiuje sposób tworzenia panelu, jeśli sprawa
  nie trafia od razu do `FIP`.

- `TRACE-MINIMUM.pl.md`, gdy powstanie, powinien ujednolicić minimalny ślad dla
  `unseal_case` i `decision_record`.
