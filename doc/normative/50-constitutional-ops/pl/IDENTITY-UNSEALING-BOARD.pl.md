# Federacja Izb Pieczęciowych i odpieczętowanie tożsamości w DIA

## Status dokumentu

| Pole | Wartość |
| :--- | :--- |
| `policy-id` | `DIA-SEAL-BOARD-001` |
| `typ` | Ustawa wykonawcza (Poziom 3 hierarchii normatywnej) |
| `wersja` | 0.1.0-draft |
| `podstawa` | Art. IV.7-10, Art. X.7-13, Art. XVI Konstytucji DIA; `ROOT-IDENTITY-AND-NYMS.pl.md`; `ABUSE-DISCLOSURE-PROTOCOL.pl.md`; `FIP-MEMBERSHIP-AND-QUORUM.pl.md`; `UNSEAL-CASE-MODEL.pl.md` |
| `status mechanizmów` | Projekt zasad do przyjęcia. Technikę podziału wiedzy dobiera się przy wdrożeniu. |
| `przegląd procedury` | Proponowane zmiany z 2026-12-16 dla spraw chronionych, oczekujące na przyjęcie. |

---

## 1. Cel dokumentu

Dokument definiuje:

- Federację Izb Pieczęciowych jako rozproszony organ konstytucyjny IRL,
- wykonanie środka bez ujawnienia i wyjątkowe zejście `nym -> node-id`,
- progi odpieczętowania `node-id -> root-identity`,
- zasady redundancji, quorum, dywersyfikacji jurysdykcyjnej i podziału wiedzy,
- minimalny ślad audytowy i tryb odwołania.

Celem jest umożliwienie egzekwowania odpowiedzialności bez tworzenia pojedynczego
punktu nacisku, odwetu lub przejęcia.

---

## 2. Zasada bazowa

1. Nie każde nadużycie wymaga poznania `root-identity`.

2. Najpierw stosuje się ochronę lokalną na poziomie nymu. Jeżeli to za
    mało, należy dążyć do wykonania ograniczonego środka bez ujawnienia
    tożsamości. Sankcja i ujawnienie wymagają odrębnych decyzji. Każda
    z nich musi spełniać własny próg.

3. `root-identity` wolno odkrywać tylko wtedy, gdy:

    - sama identyfikacja `node-id` nie wystarcza do ochrony ludzi, wspólnoty lub
     integralności procedury,

    - podstawa i dowody spełniają wymogi pkt 4.4,

    - decyzja przejdzie przez Federację Izb Pieczęciowych.

4. Żadna pojedyncza izba nie może być jedynym depozytariuszem pełnej zdolności
    odpieczętowania.

### 2.1. Mandat i faktyczny dostęp

Niezależność prawną i organizacyjną ocenia się osobno od technicznego
dostępu. Trzeba ustalić, kto sprawuje kontrolę, jakim jurysdykcjom podlega
i kto może zestawić zapisy, również przez dostęp administracyjny lub
odzyskiwanie danych. Zakaz łączenia zapisów nie wyklucza technicznej
możliwości ich połączenia. Taka możliwość nie daje uprawnienia.

Mechanizm MUSI być tak zbudowany, aby sama zdolność wykonania środka
nie dawała ani prawa, ani technicznej możliwości ustalenia tożsamości
autora czynu. Każdy konieczny dostęp wewnętrzny wymaga odrębnego
umocowania i ograniczenia celu. Przed przystąpieniem do systemu należy
wymienić każdy wyjątek w informacji o modelu zaufania. Audyt MUSI sprawdzić
rzeczywisty dostęp względem tych ograniczeń. Każdy niewskazany dostęp
blokuje daną operację.

Pierwszy projektowany wyjątek dotyczy prywatnego wykonania.
Wyraźnie umocowany prywatny wykonawca może potrzebować
wewnętrznego rozpoznania uczestnika, aby sprawdzić pierwotne upoważnienie
i zastosować środek do właściwego uprawnienia. Nie otrzymuje nymu ani
informacji pozwalających rozpoznać publiczny czyn. Nie wolno mu ujawniać
uczestnika ani otwierać osobnego depozytu identyfikacyjnego. Zmowa wykonawcy
z depozytariuszami dowodów lub przymus wywarty łącznie na te podmioty
mogą mimo to ujawnić powiązanie. Ryzyko to i rzeczywisty podział obowiązków
trzeba wyjaśnić przed podjęciem decyzji przez uczestnika. Wyjątek wygasa
z końcem sprawdzenia. W trakcie uzupełniania puli wykonawca nie może
rozpoznać uczestnika. Przed zapisem trzeba wyjaśnić
trzy zagrożenia. Podmiot przechowujący pulę może powiązać jej użycia
w obrębie epoki. Ziarno skopiowane podczas wydzielonego sprawdzenia
pozwoliłoby łączyć epoki aż do wymiany ziarna przy zmianie rewizji
zapisu. Przy uwierzytelnianiu symetrycznym posiadacz kopii mógłby też
uwierzytelnić podstawiony adres. Urząd dopuszczający przez chwilę zna
przypisanie lokalizatora puli do uczestnika. Zestawiając je z danymi
o wysyłkach u wykonawcy, oba podmioty mogłyby ustalić, kto i kiedy
otrzymuje zawiadomienia.
Wymiana ziarna nie cofnie wcześniejszych obserwacji. Żadne z tych
zagrożeń nie upoważnia do utrwalania ani wyszukiwania powiązań.

Drugi wyjątek dotyczy urzędu dopuszczającego. Zna on uczestnika,
a w czasie obowiązywania środka również objętą nim operację, zakres
i termin końcowy. Nie otrzymuje odniesienia do sprawy, podstawy decyzji,
nymu, ustalenia, punktacji, wyniku sprawdzenia progu, informacji o etapie
postępowania ani historii kontroli. Trzeba ujawnić także ryzyko
wnioskowania o etapie z samego skutku i czasu jego obowiązywania.
W mało aktywnym temacie urząd może zestawić aktywne uchwyty i czas
zastosowania środka z publicznymi zmianami statusów, a w ten sposób
rozpoznać pozycję na liście, nym i czyn. O tym ryzyku trzeba uprzedzić
przed zapisem. Polecenia przekazuje się zbiorczo w stałym rytmie
publikacji statusów, z zachowaniem terminu wycofania uprawnienia.
Urząd nie może mieć dostępu do treści zawiadomień ani informacji
o korzystaniu z odwołania.

Przed zapisem, po istotnej zmianie i przed zgodą na wydawanie partiami
lub uzupełnianie puli trzeba wyjaśnić także ryzyko związane z rezerwacją
źródeł Whisper. Urząd dopuszczający zna uczestnika, kontekst, epokę
i czas rezerwacji. Wystawca zna nym, kontekst, epokę i czas wydania.
Znając deskryptor, można ustalić na podstawie publicznego certyfikatu,
jakiej sprawy dotyczy pogłoska. Gdy w danej epoce tylko jedna osoba
zarezerwowała źródło w tym kontekście, urząd dopuszczający może
rozpoznać autora nawet bez wszczęcia postępowania. Gdy uczestnik zamawia
partię poświadczeń, urząd dowiaduje się z wyprzedzeniem, w jakich
sprawach zamierza on zabrać głos, nawet jeśli ostatecznie niczego nie
opublikuje. Sama rezerwacja nie dowodzi publikacji. Ryzyko to nie
upoważnia do identyfikowania autorów, wyszukiwania powiązań ani
przedłużania okresu retencji.

---

## 3. Model ustrojowy

### 3.1. Federacja Izb Pieczęciowych

Federacja Izb Pieczęciowych (`FIP`) jest federacją niezależnych izb IRL, które:

- działają według wspólnego minimalnego standardu konstytucyjnego,
- są rozproszone jurysdykcyjnie,
- podlegają audytowi i zasadom konfliktu interesów,
- współuczestniczą w odpieczętowaniu tożsamości pierwotnej wyłącznie przez
  quorum wieloizbowe.

### 3.2. Zakres kompetencji izb

Izba może:

- przyjmować i rejestrować wnioski o odpieczętowanie,
- sprawdzać kompletność formalną i progi wejścia,
- współdecydować o zejściu `node-id -> root-identity`,
- przechowywać udział w materiale split-knowledge,
- prowadzić ślad audytowy swoich decyzji.

Izba nie może:

- samodzielnie prowadzić zwykłych sporów reputacyjnych,
- zastępować paneli ad-hoc ani governance federacji,
- samodzielnie odpieczętować `root-identity`,
- używać materiałów tożsamościowych poza zakresem konkretnej procedury.

### 3.3. Redundancja

1. `FIP` POWINNA składać się z wielu izb globalnie.

2. Odpieczętowanie `root-identity` MUSI wymagać małego quorum ad-hoc złożonego z
    kilku izb, a nie działania całej federacji naraz.

3. Konkretne minima członkostwa, statusów i quorum określa
    `FIP-MEMBERSHIP-AND-QUORUM.pl.md`.

4. Federacja MOŻE zaostrzyć te minima, ale nie może ich poluzować.

---

## 4. Progi ujawniania

### 4.1. `U0` - brak zejścia

Sprawa pozostaje na poziomie `nymu`. Dopuszczalne są wyłącznie środki lokalne:

- rate limit,
- izolacja kontekstowa,
- lokalne wyciszenie,
- blokada pojedynczej akcji,
- monitoring.

### 4.2. `U1` – wykonanie środka bez ujawnienia

Wymagane są co najmniej `S2`, `E2`, kontrola konfliktu interesów i współpodpisy
dwóch niezależnych ról sprawy. Upoważnienie wskazuje jedną sprawę, jeden
zweryfikowany czyn, cel, uprawnionego wykonawcę i termin wygaśnięcia. Sama
skarga lub spór o prawdziwość doniesienia nie uzasadnia otwarcia.

Domyślnie `requested_scope` i `scope_granted` mają wartość `none`. Wykonawca
otrzymuje tylko upoważnienie potrzebne do wykonania zatwierdzonego środka.
Zwraca potwierdzenie dotyczące wyłącznie tej sprawy. Każdą rolę wiążą
właściwe dla niej ograniczenia z pkt 2.1. Wykonanie środka NIE MOŻE
otwierać osobnego depozytu identyfikacyjnego. Ani panel, ani skarżący
nie otrzymują uchwytu pozwalającego rozpoznać podmiot w innych sprawach.
Wyszukiwanie i wyliczanie pozostałych nymów lub stacji jest zabronione.
Nadal obowiązują progi sankcji z
[protokołu ujawniania nadużyć](ABUSE-DISCLOSURE-PROTOCOL.pl.md).

Tylko incydent infrastrukturalny może uzasadnić osobny wniosek o `node_id`.
Należy wykazać, dlaczego samo wykonanie środka bez ujawnienia nie wystarczy.
Ujawnienie powiązania wymaga spełnienia warunków art. X.7, co najmniej `S3`
i `E3`, niezależnej weryfikacji przez kilka ról i gwarancji z pkt 9.
Samo udostępnienie węzła uczestnikowi nie przenosi na operatora
odpowiedzialności za zachowanie uczestnika.

### 4.3. `U2` - zejście `node-id -> custodian_ref`

`U2` jest progiem pośrednim dla spraw, w których potrzebna jest identyfikacja
podmiotu odpowiedzialnego proceduralnie, ale nie jeszcze tożsamości pierwotnej.

`custodian_ref` oznacza tutaj trwały uchwyt proceduralny do dysponenta `node-id`,
na przykład `persistent_nym` albo federacyjny `procedural_ref`. Nie oznacza on
automatycznie `anchor-identity` ani `root-identity`.

Minimalny próg:

- `stake-level >= S3`,

- `evidence-level >= E3`,

- kontrola COI,

- współpodpis wielo-rolowy,

- uzasadnienie, że `node-id` nie wystarcza.

Skutki dopuszczalne:

- ujawnienie `custodian_ref` podmiotom uprawnionym,
- blokada ról lub uprawnień na poziomie dysponenta,
- wszczęcie przygotowania wniosku do `FIP`.

### 4.4. `U3` - pełne odpieczętowanie `node-id -> root-identity`

`U3` jest progiem najwyższym.

Minimalny próg:

- `stake-level >= S3` i `evidence-level >= E3`, gdy istnieje obowiązek prawny
  albo trwała krzywda, której nie da się zatrzymać sankcją infrastrukturalną,

lub

- `stake-level >= S4` i `evidence-level >= E3` w pozostałych sprawach.

Dodatkowo wymagane są:

- brak mniej inwazyjnej drogi osiągnięcia celu,

- decyzja quorum `FIP`,

- ścisły zakres ujawnienia,

- wykazana dostępność niezależnego quorum odwoławczego.

### 4.5. Przypisanie czynu uczestnikowi

Żadna decyzja `U1-U3` nie upoważnia do ujawnienia `participant-id`.
Weryfikacja z pkt 2.1 nie może odsłonić autora publicznego czynu.
Przypisanie jednego czynu do tego identyfikatora wymaga osobnego, jawnie
przyjętego mandatu, co najmniej `S3` i `E3`, niezależnej weryfikacji przez
kilka ról, kontroli konfliktu interesów, wykazania konieczności i gwarancji
z pkt 9. Wynik wolno przekazać wskazanemu odbiorcy tylko w określonym celu
i terminie. Jeżeli wynik identyfikuje też dysponenta lub ujawnia tożsamość
pierwotną, obowiązują dodatkowo odpowiednie zabezpieczenia `U2` lub `U3`.

---

## 5. Quorum i dywersyfikacja

### 5.1. Quorum minimalne

Domyślne quorum dla `U2` i `U3`, a także statusy izb i tryb awaryjny, określa
`FIP-MEMBERSHIP-AND-QUORUM.pl.md`. Niniejszy dokument zachowuje wyłącznie zasadę,
że pełne odpieczętowanie nie może być wykonywane przez pojedynczą izbę ani przez
quorum pozbawione różnorodności jurysdykcyjnej i organizacyjnej.

### 5.2. Wyłączenia

Izba podlega wyłączeniu, gdy:

- ma konflikt interesów,
- pozostaje w relacji zależności z wnioskodawcą lub stroną sprawy,
- pochodzi z tej samej zwartej grupy kontrolnej co inna izba w quorum,
- jest objęta wiarygodnym sygnałem kompromitacji.

### 5.3. Tryb awaryjny

Jeżeli izba jest niedostępna, zastraszana albo objęta odwetem:

- sprawa przechodzi do quorum zastępczego,
- zdarzenie jest logowane jako `seal-body-disruption`,
- federacja uruchamia ochronę operacyjną i prawną.

---

## 6. Split knowledge

1. Żadna izba nie może samodzielnie odtworzyć powiązania
    `node-id -> root-identity`. Kontrolę nad udziałami, kopiami zapasowymi
    i ścieżkami odzyskiwania sprawdza się według pkt 5
    [zasad quorum](FIP-MEMBERSHIP-AND-QUORUM.pl.md).

2. System POWINIEN stosować model podzielonej wiedzy, np.:

    - threshold encryption,

    - secret sharing,

    - escrow wielostronny.

3. Kompromitacja pojedynczej izby nie może sama z siebie umożliwiać poznania
    `root-identity`.

4. Techniczna implementacja split-knowledge jest wymienna, ale MUSI zapewniać:

    - brak pojedynczego punktu odczytu,

    - możliwość rotacji udziałów,

    - ślad użycia udziałów,

    - możliwość wycofania izby z systemu.

---

## 7. Przebieg procedury

### 7.1. Wniosek

Wniosek `U1-U3` MUSI zawierać:

- `case_id`,
- próg `U`,
- uzasadnienie konieczności,
- poziomy `stake-level` i `evidence-level`,
- wynik kontroli COI,
- żądany skutek, odniesienie do czynu, cel, odbiorcę, termin i zakres,
- wskazanie mniej inwazyjnych środków już użytych albo odrzuconych.

#### Chronione wnioski U1 {#request-views}

Kompletność wniosku sprawdza się łącznie w uwierzytelnionych widokach.
Dowody dla poszczególnych odbiorców muszą wiązać czyn, mandat, żądany
skutek, cel, odbiorcę, termin i decyzję z tym samym materiałem.
Identyfikator sprawy pozostaje lokalny. Organ prowadzący i recenzenci
sprawdzają podstawy, depozytariusze sprawdzają objęty zgodą czyn,
a wykonawca sprawdza zakres polecenia bez dostępu do czynu. Każdy
współpodpisujący sprawdza mandat we własnym widoku. Brak zgód lub
połączenie zgód z różnych wniosków skutkuje odmową. Widoków nie wolno
łączyć wspólnym identyfikatorem, skrótem ani pełnymi jawnymi aktami.

Przed orzeczeniem doręczenie składu do zgłoszenia sprzeciwu wymaga
osobnego ustalenia konieczności, co najmniej S2/E2, kontroli konfliktów
i dwóch niezależnych zgód. Nie uprawnia do zapisania przewinienia ani
zastosowania środka. Każdy nowy cel wymaga ponownej kontroli. Sam
obowiązek zawiadomienia nie uprawnia do otwarcia.

Proceduralna zgoda U1 obejmuje jedną rewizję składu i jedną wysyłkę.
Nowa próba lub zmiana składu wymaga nowej zgody, nawet gdy poprzednia
jeszcze nie wygasła. Ponowienie tej samej wysyłki nie stanowi odrębnej
próby. Zastępstwo nie przedłuża prawa do otwarcia.

### 7.2. Kontrola formalna

Właściwy panel lub izba wejściowa sprawdza:

- kompletność,
- dopuszczalność progu,
- czy wystarczą środki lokalne lub działanie bez ujawnienia,
- czy istnieje oczywisty konflikt interesów albo brak podstawy.

### 7.3. Rozstrzygnięcie

1. `U1` może być rozstrzygany wewnątrz federacji bez udziału `FIP`.

2. `U2` wymaga właściwego dla niego quorum `FIP`. Izba nadzorująca nie
    może zastąpić quorum.

3. `U3` wymaga quorum `FIP`.

### 7.4. Zakres ujawnienia

Każde dopuszczone ujawnienie podlega pkt 9 i MUSI być:

- adresowane do konkretnego odbiorcy,
- ograniczone do minimum koniecznego,
- opatrzone `expiry`,
- objęte śladem dalszego użycia.

---

## 8. Model danych

### 8.1. Rejestr izby

```yaml
seal_chamber_record:
  chamber_id: "[identyfikator]"
  jurisdiction: "[jurysdykcja]"
  federation_affiliation: "[federacja lub podmiot]"
  # candidate | active | restricted | suspended | retired
  status: "active"
  public_key: "[klucz publiczny]"
  trust_class: "constitutional"
  valid_from: "[ISO 8601]"
  valid_until: null
```

### 8.2. Wniosek o zejście

```yaml
identity_unsealing_request:
  request_id: "[identyfikator]"
  case_id: "[sprawa]"
  threshold: "U3"              # U1 | U2 | U3
  target_nym: "[nym_id | null]"
  target_node_id: "[node_id | null]"
  mandate_ref: "[konkretny mandat]"
  act_ref: "[czyn]"
  requested_effect: "[operacja i granice]"
  requested_scope: "[none | node_id | custodian_ref | root_identity]"
  current_known_scope: "[nym | node_id | custodian_ref]"
  purpose: "[konkretny cel]"
  recipient_ref: "[uprawniony odbiorca]"
  expiry: "[ISO 8601]"
  stake_level: "S4"
  evidence_level: "E3"
  less_invasive_means_checked: true
  coi_check: "pass"
  submitted_by: []
  submitted_at: "[ISO 8601]"
```

### 8.3. Decyzja quorum

```yaml
seal_quorum_decision:
  decision_id: "[identyfikator]"
  request_id: "[referencja]"
  chambers: []
  jurisdictions: []
  outcome: "approved"          # approved | denied | partial | stayed | remand
  # none | node_id | custodian_ref | root_identity
  scope_granted: "root_identity"
  fip_snapshot_id: "[wymagane dla U2 i U3 | null]"
  expiry: "[ISO 8601]"
  rationale_ref: "[referencja]"
  signatures: []
```

---

## 9. Odwołanie

1. Każda osoba objęta decyzją musi mieć poufny kanał sprzeciwu i odwołania,
    również po utracie klucza lub uprawnienia. Przed nieodwracalnym
    ujawnieniem należy jej doręczyć proponowany zakres, podstawę, bezpieczne
    streszczenie dowodów i sposób odwołania zgodnie z pkt 9 protokołu
    ujawniania nadużyć. Na sprzeciw przysługuje co najmniej 14 dni od
    potwierdzonego doręczenia. W tym czasie ujawnienie jest wstrzymane.
    Terminowy sprzeciw przedłuża wstrzymanie do czasu niezależnego
    rozpatrzenia. Brak doręczenia, milczenie organu lub niedostępność
    panelu nie zezwalają na ujawnienie. Pilna, odwracalna izolacja
    jest możliwa na odrębnej podstawie.

2. Odwołanie rozpoznaje nowy skład. Dla `U2` i `U3` wymagane jest nowe quorum
    bez izb uczestniczących w pierwotnej decyzji. Bezpośrednio przed
    ujawnieniem należy ponownie sprawdzić mandat, konieczność, zakres
    i ważność decyzji.

3. Tylko niezależnie potwierdzone bezpośrednie zagrożenie poważną krzywdą,
    której nie da się zapobiec odwracalnymi środkami, pozwala na ujawnienie
    przed zawiadomieniem lub rozpatrzeniem sprzeciwu. Należy udokumentować
    konieczność i minimalny zakres. Wszystkie wymogi dowodowe, mandatu,
    niezależności i quorum pozostają w mocy. Polityka MUSI z góry ograniczać
    czas odroczenia zawiadomienia i niezależnej kontroli. Oba obowiązki
    należy wykonać w terminie, zachować pełny czas na odwołanie po doręczeniu,
    a przekroczenie terminu zapisać jako odrębny incydent. Bez określonych
    terminów i dostępnego składu odwoławczego odmawia się wcześniejszego
    ujawnienia.

4. Odwołanie może opierać się na:

    - kontr-dowodzie,

    - błędzie proceduralnym,

    - konflikcie interesów,

    - nieproporcjonalności zakresu ujawnienia,

    - naruszeniu reguł dywersyfikacji quorum.

---

## 10. Relacja do innych dokumentów

- **`ROOT-IDENTITY-AND-NYMS.pl.md`**: dokument definiuje warstwy `nym -> node-id -> root-identity`; ten akt definiuje, kto i przy jakim progu może schodzić między tymi warstwami.
- **`ABUSE-DISCLOSURE-PROTOCOL.pl.md`**: poziomy `stake-level`, `evidence-level`, sankcje infrastrukturalne i notyfikacje prawne są wspólną podstawą.
- **`IDENTITY-ATTESTATION-AND-RECOVERY.pl.md`**: split-knowledge i odpieczętowanie muszą być zgodne z pamięcią wcześniejszego poświadczenia i integralnością `anchor-identity`.
