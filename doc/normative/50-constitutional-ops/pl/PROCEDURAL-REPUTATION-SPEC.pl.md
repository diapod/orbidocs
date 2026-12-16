# Specyfikacja reputacji proceduralnej DIA

## Status dokumentu

| Pole | Wartość |
| :--- | :--- |
| `policy-id` | `DIA-PROC-REP-001` |
| `typ` | Ustawa wykonawcza (Poziom 3 hierarchii normatywnej) |
| `wersja` | 0.1.0-draft |
| `podstawa` | Art. VII.4-5, VII.6, VII.8, XI Konstytucji DIA; `REPUTATION-VALIDATION-PROTOCOL.pl.md`; `ROOT-IDENTITY-AND-NYMS.pl.md`; `doc/normative/30-core-values/pl/CORE-VALUES.pl.md` sekcja "Reputacja jako dźwignia, nie władza" |
| `status mechanizmów` | Dotychczasowy model danych ma charakter normatywny. Na przyjęcie czekają zmiany dotyczące przypisania czynów uczestnikom, zachowania odpowiedzialności węzłów za incydenty infrastruktury (§2.1) i prywatnego zliczania ustaleń (§2.2). Funkcje obliczania wyniku pozostają hipotezami. |
| `przegląd procedury` | Proponowane zmiany z 2026-12-16 dla spraw chronionych, oczekujące na przyjęcie. |

---

## 1. Cel dokumentu

Konstytucja wymaga reputacji proceduralnej jako zabezpieczenia trasowania zaufania
(Art. VII.4), kwalifikowalności panelowej (ENTRENCHMENT-CLAUSE 3.2) i asymetrycznej
odpowiedzialności (Art. VII.8). Brakuje jednak specyfikacji, **w jaki sposób**
reputacja proceduralna jest obliczana ze swoich źródeł.

Niniejszy dokument definiuje:

- domeny reputacji i źródła sygnałów,
- model scoringowy (oznaczony `[hipoteza]` tam, gdzie niewalidowany),
- definicję węzła aktywnego do celów reputacyjnych,
- procedurę rozruchu dla nowych węzłów (ang. cold start),
- relację między reputacją proceduralną a poziomami pewności tożsamości,
- asymetryczną odpowiedzialność dla ról zaufania publicznego,
- przenośny pakiet dowodów do mobilności międzyfederacyjnej,
- haki detekcji karteli,
- połączenie z metrykami zdrowia M1-M5 z `REPUTATION-VALIDATION-PROTOCOL.pl.md`.

---

## 2. Domeny reputacji

Reputacja **nie jest jedną globalną liczbą**. Jest rozłożona na cztery domeny,
z których każda mierzy inny wymiar wiarygodności.

| Domena | Co mierzy | Podstawa konstytucyjna |
| :--- | :--- | :--- |
| `contract` | Honorowanie kontraktów, jakość realizacji, zgodność z SLA | Art. V.2, XII.2 |
| `procedural` | Służba panelowa, udział w governance, deklaracje COI, zgodność protokołowa | Art. VII.4, VII.6 |
| `incident` | Reakcja na incydenty, korekty, ujawnianie podatności | Art. XVI.4, X.9 |
| `community` | Wkład, mentoring, dokumentacja, pomoc we wdrażaniu nowych węzłów | Art. XII.4, VI.4 |

Każda domena generuje wynik w przedziale `[0.0, 1.0]`, normalizowany w ramach
federacji.

**Tylko domena `procedural` kwalifikuje uczestnika do selekcji panelu ad-hoc**
(ENTRENCHMENT-CLAUSE 3.2: "wysoka reputacja proceduralna, nie techniczna"). Inne
domeny informują trasowanie zaufania, ale nie dają dźwigni w governance.

Jednocześnie reputacja proceduralna **nie zastępuje pewności tożsamości**.
W rolach o wysokiej stawce kwalifikowalność wymaga łącznie progu reputacyjnego
oraz odpowiedniego poziomu `IAL` zgodnie z `ROOT-IDENTITY-AND-NYMS.pl.md`.
`IAL` działa tu jako bramka kwalifikacyjna, a nie jako mnożnik wyniku.

### 2.1. Podmiot domeny reputacyjnej

Każda domena MUSI mieć jawnie określony podmiot odpowiedzialności:

| Domena | Podmiot domyślny |
| :--- | :--- |
| `contract` | `participant-id` |
| `procedural` | `participant-id` |
| `community` | `participant-id` |
| `incident` | `participant-id` dla incydentów behawioralnych, `node-id` dla incydentów infrastrukturalnych |

Profil `did:key` rozróżnia `participant:did:key` i `node:did:key`
także wtedy, gdy obie role używają tego samego klucza.
Samo zaobserwowanie komunikatu na węźle potwierdza jedynie
transport. Operator i uczestnicy nie dziedziczą po sobie reputacji ani
sankcji z racji współdzielenia infrastruktury. W profilu węzłowym
sprawdza się uczestnika pełniącego rolę, nawet gdy listę kandydatów
indeksuje się według węzłów.

**Proponowany profil nymu uczestnika, oczekujący na przyjęcie.**
Sygnały pozostają przy nymie, dopóki dla każdego czynu z osobna nie
ma podstaw do prywatnego rozstrzygnięcia. Każdy potwierdzony czyn
liczy się raz dla zweryfikowanego podmiotu we właściwej domenie i okresie.
Progi sprawdza się prywatnie. Sam wynik, skarga lub podejrzenie
powtórzenia czynu nie uprawniają do łączenia nymów. Ograniczona weryfikacja
przez prywatnego wykonawcę z [pkt 2.1 zasad odpieczętowania](IDENTITY-UNSEALING-BOARD.pl.md)
nie upoważnia do ujawnienia tożsamości. Można osobno zaskarżyć przypisanie
czynu i jego ocenę. Po korekcie należy ponownie obliczyć zależne skutki.

### 2.2. Prywatne zliczanie czynów

Operator odpowiedzialny za prywatne wykonanie i zliczanie musi być
niezależny od organów dopuszczających, wystawcy, depozytariuszy dowodów
i organów orzekających, również w zakresie administracji i odzyskiwania
danych. U tego operatora weryfikację tożsamości oddziela się od poufnego
zliczania. Zachowuje się tylko fakty potrzebne do zastosowania reguły.
Odniesienia do składowych ustaleń przechowuje się wyłącznie w postaci
skrótów obliczonych z kluczem pod odrębną pieczą. Wyklucza się jawne
odniesienia, publiczne identyfikatory i akta spraw. Dopasowanie wolno
wykonać tylko w ramach uprawnionej decyzji, odwołania lub korekty. Nikt
nie może zlecać dowolnych porównań.

Przy każdym ustaleniu właściciel sprawy poświadcza pełny skład orzekający
i jego rewizję. Skład reprezentuje w prywatnej projekcji wyłącznie pełny,
autoryzowany zestaw skrótów osób, które orzekały. Skróty te oblicza
się w dozwolonym zakresie z osobnym kluczem pod odrębną pieczą,
innym niż klucz do skrótów odniesień do ustaleń. Służą wyłącznie
sprawdzeniu zamrożonej puli kandydatów według
[pkt 3 protokołu wyboru panelu](PANEL-SELECTION-PROTOCOL.pl.md).
Trzeba zachować możliwość sprawdzenia mimo zmiany węzła oraz utraty
lub wymiany klucza osoby. Nie wolno przechowywać w projekcji listy
nazwisk ani ujawniać powiązań między sprawami.
Zbieżność dat i powtarzający się skład mogą zdradzić sprawę. Trzeba
wstrzymać środek, jeżeli operator projekcji może odtworzyć to powiązanie
z obserwowanych terminów, zbiorów skrótów i jawnych zapisów o panelach.

Po upływie okna reguły ustalenie przestaje się liczyć. Już przy przyjęciu
ustalenia retencję ogranicza się do tego okna i wymaganego czasu na
odwołanie. Po terminie usuwa się powiązania, również z kopii umożliwiających
odtworzenie. Przy opóźnieniu doręczenia lub podczas odwołania można zachować
niezbędny dowód tylko w pojedynczej sprawie na podstawie osobnej,
ograniczonej czasowo decyzji. Nie przedłuża
to retencji indeksu serii. Odbiorcy przekazuje się wyłącznie dozwolony
wynik i uzasadnienie dotyczące danej decyzji.

Jeżeli potwierdzenie może nastąpić po usunięciu danych składowych,
do sprawdzenia składu wolno osobno dopuścić tylko łączny zbiór
wyłączeń dla decyzji będącej warunkiem zastosowania środka, bez
powiązań z poszczególnymi ustaleniami. Nie przedłuża to okresu
zliczania. Zbiór usuwa się z upływem ostatecznego terminu
potwierdzenia lub w razie wcześniejszego unieważnienia.

### Korekta chronionej decyzji {#decision-witness}

Osobny mandat może zezwolić na zachowanie nieprzejrzystego dowodu dla
jednej rewizji decyzji wyłącznie w celu sprawdzenia, czy jej podstawa
nadal istnieje, i obsługi uwierzytelnionych korekt pierwotnych przesłanek.
Klucze każdej rewizji podlegają osobnej, niezależnej pieczy. Chwilowy
wynik kontroli widzi tylko wykonawca środka. Dowód nie zawiera czytelnego
wyniku progu, czynu, listy osób, odwracalnego odniesienia ani sposobu
wyszukiwania spraw. Nie zastępuje zbioru wyłączeń i nie przedłuża
prywatnego zliczania.

Dowód, klucze i odtwarzalne kopie usuwa się z chwilą ustania celu lub
upływu pierwotnego terminu retencji dowodów decyzji, zależnie od tego,
co nastąpi wcześniej. Brak dowodu blokuje eskalację i kończy środki bez
podstaw. Zachowuje się prawo do niezależnego przeglądu i naprawy.
Korekta może usunąć podstawę skierowania sprawy do potwierdzenia lub
zastosowania środka. Nie pozwala zmienić wybranej ścieżki w celu
nałożenia nowej sankcji za to samo ustalenie.

---

## 3. Źródła sygnałów i ich typy

Sygnał reputacyjny to **opatrzone znacznikiem czasu, udokumentowane zdarzenie** --
fakt, nie opinia. Wynika to z konstytucyjnej preferencji faktów nad narracją
(Art. XI) i z wartości rdzeniowych kładących nacisk na dane ponad stan.

### 3.1. Model danych sygnału

```yaml
reputation_signal:
  signal_id: "[unikalny identyfikator]"
  subject_kind: "participant" # participant | node
  subject_id: "[identyfikator podmiotu reputacyjnego]"
  observed_via_node_id: "[node-id, jeśli sygnał był obserwowany przez infrastrukturę]"
  federation_id: "[federacja]"
  domain: "contract"         # contract | procedural | incident | community
  signal_type: "[konkretny typ]"
  polarity: "positive"       # positive | negative
  weight: 1.0                # waga bazowa przed zastosowaniem krzywej
  evidence_ref: "[referencja do audytowalnego dowodu]"
  timestamp: "[ISO 8601]"
  source_node_id: "[kto wygenerował sygnał, jeśli dotyczy]"
  source_type: "oracle"      # oracle | protocol | peer | self_report
  ttl: "[ISO 8601 – wygaśnięcie]"
```

### 3.2. Typy sygnałów według domen

| Domena | Sygnały pozytywne | Sygnały negatywne |
| :--- | :--- | :--- |
| `contract` | `contract_fulfilled`, `quality_verified`, `sla_met` | `contract_violated`, `quality_below_threshold`, `sla_missed` |
| `procedural` | `panel_completed`, `governance_vote_cast`, `coi_declared`, `protocol_compliant` | `panel_no_show`, `coi_undeclared`, `protocol_violation`, `governance_inaction` |
| `incident` | `incident_reported`, `correction_applied`, `vulnerability_disclosed` | `incident_concealed`, `correction_refused`, `retaliation` |
| `community` | `contribution_accepted`, `mentoring_verified`, `documentation_added` | (brak aktywności nie jest negatywem -- tylko czynna szkoda generuje sygnały negatywne) |

### 3.3. Wiarygodność źródła sygnału

Sygnały z różnych źródeł mają różne bazowe wagi:

| Typ źródła | Opis | Mnożnik wagi |
| :--- | :--- | :--- |
| `oracle` | Zweryfikowane przez wyrocznię (pomiar wyniku) | 1.0 (referencja) |
| `protocol` | Wygenerowane automatycznie przez kontrolę zgodności protokołowej | 0.9 |
| `peer` | Zgłoszone przez inny węzeł | 0.7 |
| `self_report` | Zgłoszone przez sam węzeł (np. deklaracja COI) | 0.5 |

Mnożniki są parametrami federacyjnymi (`signal_source_weights`). Obowiązuje
zasada "ostrożniej tak, luźniej nie": federacja może obniżyć, ale nie podwyższyć
mnożników powyżej wartości domyślnych.

---

## 4. Model scoringowy

### 4.1. Obliczanie wyniku domeny `[hipoteza]`

Wynik domeny oblicza się z sygnałów podmiotu w obrębie okna kroczącego:

```
domain_score = f(sum_positive, sum_negative, signal_count, diversity)
```

Gdzie:

- `sum_positive` = suma `g(weight * source_multiplier * decay_factor)` dla
  wszystkich sygnałów pozytywnych
- `sum_negative` = suma `g(weight * source_multiplier * decay_factor *
  asymmetry_factor)` dla wszystkich sygnałów negatywnych
- `g(x)` = podliniowa funkcja wzrostu (patrz 4.2)
- `domain_score` = `clamp(0.0, 1.0, normalize(sum_positive - sum_negative))`

Normalizacja jest relatywna wobec rozkładu sygnałów w federacji, przeliczana
co `measurement_cycle_days`.

### 4.2. Podliniowa krzywa wzrostu `[hipoteza]`

Funkcja wzrostu `g(x)` MUSI być wklęsła, aby zapobiec koncentracji:

```
g(x) = ln(1 + x) / ln(1 + cap)
```

Dokładna postać funkcji (`ln`, `sqrt`, `tanh` lub inna) jest parametrem
federacyjnym (`growth_function`). Ograniczenie to wklęsłość: `g''(x) < 0` dla
wszystkich `x > 0`.

Gwarantuje to malejące zwroty: setny spełniony kontrakt wnosi mniej niż
dziesiąty.

### 4.3. Zanik temporalny `[hipoteza]`

Sygnały zanikają eksponencjalnie w obrębie okna kroczącego:

```
decay_factor = exp(-lambda * age_days)
```

Gdzie `lambda = ln(2) / half_life_days`. Domyślny okres połowicznego zaniku
według domen:

| Domena | `half_life_days` | Uzasadnienie |
| :--- | :--- | :--- |
| `contract` | 90 | Niedawna niezawodność liczy się najbardziej |
| `procedural` | 120 | Ślad w governance wymaga dłuższej pamięci |
| `incident` | 60 | Szybka korekta ma znaczenie |
| `community` | 180 | Długoterminowe wkłady zanikają najwolniej |

Wyjątek: sygnały otagowane `continuing_benefit` (np. utrzymywana infrastruktura
wciąż w użyciu) zachowują minimalny próg zaniku 0.3, dopóki korzyść trwa.

### 4.4. Limity koncentracji

1. Żaden pojedynczy typ sygnału nie może wnieść więcej niż 40% pozytywnego wyniku
    domeny.
2. Żaden pojedynczy węzeł źródłowy nie może wnieść więcej niż 20% sygnałów innego
    podmiotu w żadnej domenie.
3. Naruszenie tych limitów wyzwala `concentration_warning` i obcina nadwyżkę.

---

## 5. Definicja węzła aktywnego

Test dotyczy węzła. Jego aktywność nie nadaje uprawnień użytkownikom,
a przerwa w pracy węzła sama w sobie nie zawiesza ich uprawnień.

Węzeł jest `active` do celów reputacyjnych, jeśli spełnia wszystkie poniższe
warunki:

1. Wygenerował co najmniej `min_signals_per_period` (domyślnie: 3) audytowalnych
    sygnałów w `activity_window` (domyślnie: 90 dni).
2. Odpowiada na sygnały heartbeat federacji (spójnie z kryteriami aktywności
    z `FEDERATION-MEMBERSHIP-AND-QUORUM`).
3. Nie jest aktualnie `suspended` ani `retired`.

Nieaktywne węzły zachowują historyczne wyniki, ale **nie mogą ich używać do
dźwigni w governance** (waga głosu, kwalifikowalność panelowa) do czasu
reaktywacji. Reaktywacja wymaga spełnienia progu aktywności przez pełne
`activity_window`.

---

## 6. Asymetryczna odpowiedzialność

Uczestnicy pełniący role zaufania publicznego (Art. VII.8) podlegają surowszym
standardom:

1. Waga sygnałów **negatywnych** jest mnożona przez `asymmetry_factor`
    (domyślnie: 1.5).
2. Waga sygnałów **pozytywnych nie jest redukowana** -- asymetria działa tylko
    w dół.
3. Zbiór ról zaufania publicznego zostanie zdefiniowany w przyszłym dokumencie
    `ROLE-REGISTRY`. Do tego czasu kwalifikują się: członek panelu, operator
    federacji, głosujący z wagą, operator wyroczni.
4. Asymetria zaczyna działać natychmiast po objęciu roli i utrzymuje się przez
    `asymmetry_tail_days` (domyślnie: 90) po jej opuszczeniu.

---

## 7. Rozruch i inicjalizacja nowych węzłów

Nowy podmiot rozpoczyna bez wypracowanego wyniku. Rozruch dotyczy
podmiotu z §2.1. Sama zmiana węzła nie rozpoczyna go od nowa.

### 7.1. Wynik rozruchowy

Nowy podmiot otrzymuje w każdej właściwej domenie `bootstrap_score`
równy **medianie najniższego kwartyla** aktywnych podmiotów tego
samego rodzaju w tej domenie. Zapobiega to:

- barierom wejścia z zerowym wynikiem (co narusza metrykę M2),
- zawyżonym wynikom wejściowym (co umożliwia eksploatację bootstrap).

### 7.2. Zanik rozruchowy

Wynik rozruchowy zanika liniowo ku rzeczywistemu wynikowi podmiotu w okresie
`bootstrap_decay_period` (domyślnie: 90 dni):

```
effective_score = actual_score + max(0, bootstrap_remaining) * (bootstrap_score - actual_score)
bootstrap_remaining = 1 - (days_since_join / bootstrap_decay_period)
```

### 7.3. Ograniczenia governance w okresie rozruchowym

Uczestnik w okresie rozruchowym (`bootstrap_remaining > 0`) **nie może**:

- być wybrany do panelu ad-hoc,
- oddawać głosu ważonego (tylko głos równy),
- pełnić ról zaufania publicznego.

Ograniczenia te zapewniają, że dźwignia w governance wymaga faktycznej, zdobytej
reputacji proceduralnej.

### 7.4. Bramka poziomu pewności tożsamości

1. Wysoka reputacja proceduralna nie daje sama z siebie dostępu do ról wysokiego
    zaufania.

2. Federacja MUSI sprawdzać kwalifikowalność jako iloczyn dwóch warunków:

    - próg reputacyjny,

    - minimalny poziom `IAL` dla danej roli lub procedury.

3. Dla paneli ad-hoc, operatorów federacji, wyroczni i podobnych ról system
    POWINIEN przechowywać w rekordzie reputacji migawkę bieżącego poziomu
    `assurance_level`.

### 7.5. Delikatna dźwignia stała dla wyższych poziomów IAL

1. Federacja NIE MOŻE mnożyć wyniku reputacyjnego przez poziom `IAL`.

2. Federacja MOŻE przyznać uczestnikowi o wyższym `IAL` niewielką, stałą premię
    proceduralną (`fixed_power_bonus`), ale tylko wtedy, gdy:

    - premia jest jawnie opisana w polityce federacji,

    - nie przekracza `0.01` (`1%`) całkowitej mocy danego mechanizmu,

    - nie zastępuje progu reputacyjnego ani progów domenowych,

    - jest audytowalna i cofana wraz z utratą kwalifikacji `IAL`.

### 7.6. Limity powierzchni newcomera i sygnały sponsoringu

Cold start dotyczy powierzchni wpływu, nie tylko reputacji zagregowanej.
Nowy albo niskodowodowy podmiot POWINIEN zaczynać z computed read modelem
`participant-entry-profile.v1` oraz projekcją runtime
`participant-effective-limits.v1`.
Ta projekcja odmawia albo silnie ogranicza powierzchnie wysokiego fan-out takie
jak `unsolicited-dm`, `broadcast`, `marketplace`, `governance`,
`panel-eligibility` i `public-trust`.

W proponowanym profilu brak dowodu unikatowości pozostawia dostęp do
działań o niskim ryzyku, poufnej pomocy i odwołania. Nie obniża
reputacji. Limity dla nowych uczestników z R015
stosuje się po sprawdzeniu warunków dostępu do danej funkcji. Niski
limit, sponsoring ani kontrola adresu e-mail lub telefonu nie zastępują
potwierdzenia unikatowości w zakresie wymaganym dla chronionej publikacji.

Sponsoring może przyspieszyć wejście na nazwaną powierzchnię, ale nie zastępuje
reputacji opartej o dowody ani bramek IAL.
Gdy sponsorowany podmiot wyrządza potwierdzoną dowodowo szkodę w świeżym oknie
sponsoringu, system MOŻE emitować pochodne sygnały reputacyjne takie jak:

- `procedural/sponsorship-negligent`
- `procedural/sponsorship-mitigated`
- `procedural/sponsor-ring-suspected`

Takie sygnały MUSZĄ być limitowane, powiązane z podstawą dowodową i
zaskarżalne.
Powinny lądować na sponsorze tylko wtedy, gdy dowód dotyczy jakości aktu
sponsoringu, a nie każdego późniejszego zachowania sponsorowanego.

---

## 8. Przenośny pakiet dowodów

Reputacja jest lokalna dla federacji, ale podmioty mogą przenosić się między
federacjami. Przenośność jest realizowana przez **przenośny pakiet dowodów**,
nie przez nagi wynik.

### 8.1. Zawartość pakietu

Do pakietu trafiają tylko dowody dopuszczone dla danego odbiorcy i celu.
Należy wyłączyć prywatne powiązania nymów, odnośniki ciągłości
i zapieczętowane dowody oraz wszelkie odnośniki lub historie umożliwiające
odtworzenie prywatnej serii. Zgoda na wgląd przy odwołaniu nie uprawnia
do eksportu.

```yaml
reputation_export_package:
  subject_kind: "participant" # participant | node
  subject_id: "[identyfikator podmiotu reputacyjnego]"
  source_federation_id: "[federacja, która wygenerowała pakiet]"
  exported_at: "[ISO 8601]"
  package_signature: "[podpis kryptograficzny federacji źródłowej]"
  signal_history:
    - signal_id: "[...]"
      domain: "[...]"
      signal_type: "[...]"
      polarity: "[...]"
      weight: "[...]"
      evidence_ref: "[...]"
      timestamp: "[...]"
      source_type: "[...]"
  attestations:
    - type: "panel_service"
      description: "[...]"
      issued_by: "[identyfikator federacji lub panelu]"
      date: "[...]"
    - type: "sanction_served"
      description: "[...]"
      issued_by: "[...]"
      date: "[...]"
  appeals_history: []
  sanctions_history: []
  repairs_history: []
  roles_held: []
```

### 8.2. Zachowanie federacji przyjmującej

Federacja przyjmująca:

1. **Importuje** historię sygnałów jako dowody.
2. **Przelicza** wynik podmiotu według własnych parametrów (funkcja wzrostu, zanik,
    progi).
3. **Nie akceptuje** wyniku federacji źródłowej jako własnego.
4. **Może** zastosować `foreign_signal_discount` (domyślnie: 0.8) do
    importowanych sygnałów, odzwierciedlając ograniczoną weryfikowalność.
5. Traktuje importowany pakiet jako **przyspieszony rozruch**, nie transfer
    reputacji.

---

## 9. Haki detekcji karteli

### 9.1. Detekcja wzajemnego podbijania

System MUSI flagować pary lub grupy węzłów, w których:

- wzajemne sygnały pozytywne przekraczają `mutual_boost_threshold` (domyślnie:
  30% pozytywnych sygnałów każdego węzła pochodzi od drugiego),
- sygnały są zgrupowane czasowo (w `cluster_window`, domyślnie: 48 godzin).

Zaflagowane wzorce generują `cartel_flag` na dotkniętych węzłach i wyzwalają
przegląd.

### 9.2. Detekcja zamkniętego przepływu grupowego

System MUSI wykrywać zamknięte grupy, w których sygnały reputacyjne krążą
głównie wewnątrz grupy:

- udział sygnałów wewnątrzgrupowych > `closed_group_threshold` (domyślnie: 60%),
- rozmiar grupy < `max_cartel_group_size` (domyślnie: 10 węzłów).

### 9.3. Wymóg dywersyfikacji źródeł

Aby sygnał wniósł pełną wagę, węzeł musi mieć sygnały od co najmniej
`min_source_diversity` (domyślnie: 5) różnych węzłów źródłowych w tej samej
domenie w oknie kroczącym. Poniżej tego progu waga sygnału jest redukowana
proporcjonalnie.

### 9.4. Detekcja sponsor-ring

Sweep kartelowy POWINIEN badać również grafy sponsoringu.
Bazowym detektorem MVP jest nietypowa prędkość sponsorowania. Dodatkowe
wskaźniki mogą obejmować powtarzalne sponsorowanie wewnątrz tego samego gęstego
klastra, szkody pochodzące od sponsorowanych skoncentrowane w jednym klastrze
oraz mutual boosting między sponsorami i sponsorowanymi.

Wyniki sponsor-ring mogą obniżać przyszłą wagę sponsoringu, wymagać dodatkowych
niezależnych sponsorów albo uruchamiać przegląd istniejących faktów
sponsoringu.
Nie POWINNY automatycznie propagować odpowiedzialności dalej niż jeden poziom
bez osobnego ustalenia proceduralnego.

---

## 10. Model danych rekordu reputacyjnego

```yaml
reputation_record:
  subject_kind: "participant" # participant | node
  subject_id: "[identyfikator podmiotu reputacyjnego]"
  federation_id: "[federacja]"
  snapshot_at: "[ISO 8601]"
  status: "active"             # active | inactive | bootstrapping | suspended
  identity_assurance_level: "IAL0"
  identity_anchor_ref: null
  fixed_power_bonus: 0.0
  domains:
    contract:
      score: 0.0               # [0.0, 1.0]
      signal_count: 0
      positive_sum: 0.0
      negative_sum: 0.0
      last_signal_at: "[ISO 8601]"
    procedural:
      score: 0.0
      signal_count: 0
      positive_sum: 0.0
      negative_sum: 0.0
      last_signal_at: "[ISO 8601]"
    incident:
      score: 0.0
      signal_count: 0
      positive_sum: 0.0
      negative_sum: 0.0
      last_signal_at: "[ISO 8601]"
    community:
      score: 0.0
      signal_count: 0
      positive_sum: 0.0
      negative_sum: 0.0
      last_signal_at: "[ISO 8601]"
  roles: []                    # bieżące role do obliczania asymetrii
  bootstrap_remaining_days: 0
  cartel_flags: []
  concentration_warnings: []
```

---

## 11. Połączenie z metrykami zdrowia (M1-M5)

M1 i M5 zachowują populacje węzłów określone przez
`REPUTATION-VALIDATION-PROTOCOL`. Gdy obliczenie metryki wymagałoby
przypisania wyniku uczestnika współdzielonemu węzłowi, metrykę należy
oznaczyć jako niedostępną. Miary dla uczestników wymagają osobnej walidacji.

| Metryka | Źródło danych z tej specyfikacji |
| :--- | :--- |
| M1 (Gini) | Rozkład `domain_score` wśród wszystkich aktywnych węzłów |
| M2 (Czas do progu wpływu) | Czas od pierwszego sygnału do osiągnięcia `panel_procedural_threshold` |
| M3 (Detekcja karteli) | Liczba `cartel_flag` względem łącznej liczby sygnałów |
| M4 (Korelacja reputacja-jakość) | Korelacja między `contract.score` a wynikami zweryfikowanymi przez wyrocznie |
| M5 (Rotacja górnej warstwy) | Wejścia/wyjścia węzłów w górnym decylu `procedural.score` |

---

## 12. Tryby awarii i środki zaradcze

| Tryb awarii | Środek zaradczy |
| :--- | :--- |
| Gaming wolumenu trywialnych sygnałów | Minimalne progi znaczności per typ sygnału; malejące zwroty przez krzywą podliniową; limity koncentracji (sekcja 4.4) |
| Atak Sybila wzajemnymi sygnałami | Haki detekcji karteli (sekcja 9); wymóg dywersyfikacji źródeł |
| Tania reputacja bez silnego zakotwiczenia tożsamości | Wspólny próg: reputacja + `IAL`; role wysokiej stawki wymagają obu warunków |
| Eksploatacja rozruchu | Ograniczenie `bootstrap_min_age`; domena proceduralna wymaga faktycznej służby panelowej |
| Zanik karzący długoterminowych kontrybutorów | Wyjątek `continuing_benefit`; domena `community` ma najwolniejszy zanik |
| Weaponizacja asymetrii przeciw rolom zaufania publicznego | Asymetria dotyczy tylko sygnałów negatywnych; procedura odwoławcza bez zmian |
| Nieprzejrzystość wyniku eroduje zaufanie | Podmiot ma chroniony wgląd w podstawę i wagi własnego wyniku |
| "Zakupy reputacyjne" między federacjami | Przenośny pakiet dowodów, nie przenośny wynik; federacja przyjmująca przelicza lokalnie |
| Zlanie reputacji operatora i uczestnika | Osobne rekordy według `subject_kind` i `subject_id` |

---

## 13. Parametry federacyjne

| Parametr | Domyślnie | Dopuszczalny zakres | Zasada |
| :--- | :--- | :--- | :--- |
| `growth_function` | `ln` | `ln`, `sqrt`, `tanh` | Musi być wklęsła |
| `decay_half_life_contract` | 90 dni | >= 60 dni | Ostrożniej tak, luźniej nie |
| `decay_half_life_procedural` | 120 dni | >= 90 dni | " |
| `decay_half_life_incident` | 60 dni | >= 45 dni | " |
| `decay_half_life_community` | 180 dni | >= 120 dni | " |
| `activity_window` | 90 dni | >= 60 dni | " |
| `min_signals_per_period` | 3 | >= 2 | " |
| `bootstrap_decay_period` | 90 dni | >= 60 dni | " |
| `asymmetry_factor` | 1.5 | >= 1.2 | " |
| `asymmetry_tail_days` | 90 dni | >= 60 dni | " |
| `panel_procedural_threshold` | 0.6 | >= 0.5 | " |
| `mutual_boost_threshold` | 30% | <= 30% | " |
| `closed_group_threshold` | 60% | <= 60% | " |
| `min_source_diversity` | 5 | >= 3 | " |
| `foreign_signal_discount` | 0.8 | [0.5, 1.0] | " |
| `concentration_cap_per_type` | 40% | <= 40% | " |
| `concentration_cap_per_source` | 20% | <= 20% | " |

---

## 14. Otwarte pytania

1. **Dokładna postać funkcji podliniowej**: `ln`, `sqrt` czy `tanh`? Wymaga
    symulacji (Faza 0 z REPUTATION-VALIDATION-PROTOCOL). Obecnie parametr
    federacyjny.

2. **Wyniki ujemne**: Czy domena `incident` powinna dopuszczać wyniki poniżej 0.0
    (tj. `[-1.0, 1.0]`), aby uchwycić "netto szkodliwy"? Obecny projekt: wyniki
    w `[0.0, 1.0]`.

3. **Waga sygnałów wyroczni**: Czy sygnały generowane przez wyrocznie powinny mieć
    mnożnik wyższy niż 1.0? Argument za: są zweryfikowane wynikiem. Argument
    przeciw: zaufanie do wyroczni jest zmienną.

4. **Rejestr ról**: Asymetryczna odpowiedzialność zależy od listy ról zaufania
    publicznego. Do czasu napisania `ROLE-REGISTRY` obowiązuje tymczasowa lista
    z sekcji 6.3.

5. **Interakcja międzydomenowa**: Czy ciężkie sygnały negatywne w `incident`
    powinny wpływać na domenę `procedural`? Obecny projekt: domeny są niezależne.
    Argument za kontaminacją: węzeł ukrywający incydenty nie powinien służyć
    w panelach.

---

## 15. Relacja do innych dokumentów

- **Konstytucja Art. VII.4-5**: Niniejszy dokument operacjonalizuje reputację jako
  domenowo specyficzną, zanikającą, ograniczoną koncentracyjnie i odporną na
  kartele.
- **`REPUTATION-VALIDATION-PROTOCOL.pl.md`**: Dostarcza metryki zdrowia (M1-M5),
  które mierzą, czy niniejsza specyfikacja działa zgodnie z intencją. Funkcje
  scoringowe oznaczone `[hipoteza]` podlegają przebiegowi walidacji tamże.
- **`ENTRENCHMENT-CLAUSE.pl.md`**: Wynik domeny `procedural` jest kryterium
  kwalifikowalności do selekcji panelu ad-hoc.
- **`ROOT-IDENTITY-AND-NYMS.pl.md`**: Reputacja proceduralna jest liczona osobno,
  ale dla ról wysokiej stawki działa wspólnie z poziomem `IAL`; wiele nymów
  jednego źródła nie może mnożyć wpływu bez dodatkowej procedury.
- **`PANEL-SELECTION-PROTOCOL.pl.md`** stosuje `panel_procedural_threshold`
  wobec uczestnika pełniącego służbę w panelu.
- **`EXCEPTION-POLICY.pl.md`**: Sygnały związane z wyjątkami (zarówno tworzenie,
  jak i prawidłowa obsługa wyjątków) zasilają domeny `procedural` i `incident`.
- **`FEDERATION-MEMBERSHIP-AND-QUORUM.pl.md`**: Definicja statusu `active` jest
  spójna z kryteriami aktywności federacyjnej.
- **`AUTONOMY-LEVELS.pl.md`**: Wyniki przeglądu post-kryzysu A3 zasilają domeny
  `procedural` i `incident`.
- **`ABUSE-DISCLOSURE-PROTOCOL.pl.md`** wiąże potwierdzone incydenty
  z podmiotami według §2.1. Sam wniosek o ujawnienie nie dowodzi nadużycia.
- **`NORMATIVE-HIERARCHY.pl.md`** umieszcza tę ustawę na poziomie 3.
