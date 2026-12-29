# Protokół warunkowej jawności odpowiedzialności za nadużycia DIA

## Status dokumentu

| Pole | Wartość |
| :--- | :--- |
| `policy-id` | `DIA-ABUSE-DISC-001` |
| `typ` | Ustawa wykonawcza (Poziom 3 hierarchii normatywnej) |
| `wersja` | 0.1.0-draft |
| `podstawa` | Art. III.9, Art. X.4-10, Art. XVI.1-3 Konstytucji DIA |
| `data` | 2026-03-12 |
| `przegląd procedury` | Proponowane zmiany z 2026-12-16 dla spraw chronionych, oczekujące na przyjęcie. |

---

## 1. Cel dokumentu

Niniejszy dokument definiuje warunki, zakres i procedurę warunkowej jawności
odpowiedzialności za trwające lub ciężkie nadużycia w DIA. Celem nie jest lustracja
przeszłości jako takiej, lecz ochrona ludzi, wspólnoty i infrastruktury przed
kontynuowanym, ukrywanym lub ciężkim szkodzeniem.

Dokument konkretyzuje:

- próg wejścia do sprawy,
- standard dowodowy,
- role i wymóg współpodpisu,
- zakres dopuszczalnego ujawnienia,
- klasy sankcji infrastrukturalnych,
- rozdzielenie wykonania sankcji, otwarcia dowodu i ujawnienia tożsamości,
- tryb odwołania,
- warunki notyfikacji prawnej.

---

## 2. Zasada bazowa

1. Bez wiarygodnego sygnału teraźniejszego NIE prowadzi się ogólnej retrospekcji
    przeszłości użytkownika ani operatora.

2. Wiarygodny sygnał teraźniejszy obejmuje co najmniej jedno z poniższych:
    - kontynuację nadużycia,
    - ukrywanie śladów lub dowodów,
    - odwet, zastraszanie lub próbę deanonimizacji,
    - wzorzec przemocy, korupcji albo sabotażu,
    - trwanie skutków ciężkiego nadużycia,
    - dalsze czerpanie korzyści z wcześniejszego nadużycia,
    - albo kompromitację zaufanego toru odpieczętowania lub emisji nymów, jeżeli
     zagraża ona ochronie ludzi, integralności dowodów lub prawu do wyjścia.

3. Po spełnieniu warunku z pkt 2 system MOŻE badać pełną genezę sprawy i cały łańcuch
    działań, także historycznych, o ile pozostaje to związane ze sprawą.

4. Im większa rola władcza, dostęp do danych wrażliwych albo wpływ na reputację,
    routing i bezpieczeństwo innych, tym surowszy standard odpowiedzialności oraz
    dłuższy dopuszczalny horyzont oceny.

---

### 2.1. Ochrona zgłaszającego

Spór o prawdziwość wypowiedzi, skarga osoby, której wypowiedź dotyczy,
ani liczba negatywnych ocen same w sobie NIE MOGĄ uzasadniać ustalenia
tożsamości. Badanie historii sprawy wymaga odrębnej podstawy dla każdego
powiązania. Nie wolno przeszukiwać innych nymów. Odwet, próba demaskowania
lub nadużycie trybu ujawniania wymagają odrębnej oceny poza kontrolą
oskarżonego organu. Niepotwierdzenie zgłoszenia w dobrej wierze nie
stanowi nadużycia.

Poufne przyjęcie zgłoszenia i prośby o pomoc MUSI być dostępne bez
dokumentu, telefonu, poręczyciela i certyfikatu publikacyjnego, również
poza operatorem objętym zgłoszeniem. Przy realnym ryzyku odwetu domyślny
jest kanał anonimowy bez depozytu tożsamości. Gdy wymaganej ochrony
brakuje, wstrzymaj wysyłkę i wskaż bezpieczną alternatywę. Ponowna próba
nie może osłabić ochrony. Odrębna publikacja wymaga świadomej zgody.

## 3. Progi stawki i dowodów

### 3.1. Poziom stawki (`stake-level`)

| Poziom | Znaczenie | Skutek proceduralny |
| :--- | :--- | :--- |
| `S0` | brak istotnej szkody lub związku ze wspólnotą | brak sprawy |
| `S1` | niska szkoda, brak trwałych skutków | obserwacja lub korekta lokalna |
| `S2` | realna szkoda dla procedur, reputacji lub pojedynczych osób | przegląd i możliwe ograniczenia ochronne |
| `S3` | ciężka szkoda, wzorzec nadużyć albo istotne ryzyko dla ludzi lub infrastruktury | możliwe ujawnienie i sankcje infrastrukturalne |
| `S4` | bezpośrednie zagrożenie życia, zdrowia, wolności albo integralności systemu | natychmiastowa izolacja, możliwa notyfikacja prawna |

### 3.2. Poziom dowodów (`evidence-level`)

| Poziom | Znaczenie | Minimalny standard |
| :--- | :--- | :--- |
| `E0` | plotka | brak działania poza rejestracją sygnału |
| `E1` | poszlaka | pojedynczy sygnał bez niezależnego potwierdzenia |
| `E2` | uprawdopodobnienie | co najmniej dwa zgodne sygnały lub jeden artefakt wymagający weryfikacji |
| `E3` | twardy dowód | artefakt audytowalny lub dwa niezależne źródła, z których jedno ma postać materialnego śladu |
| `E4` | dowód wysoki | wieloźródłowy materiał audytowalny, spójny pod względem czasu, autorstwa i integralności |

### 3.3. Reguły decyzji

1. Wejście w pełną historię sprawy wymaga co najmniej `S2` i `E2`.

2. Ujawnienie tożsamości, faktów albo odpowiedzialności poza torem wewnętrznym wymaga
    co najmniej `S3` i `E3`.

3. Notyfikacja prawna wymaga co najmniej `S3` i `E3`, jeżeli sprawa dotyczy ciężkiego
    czynu naruszającego ludzi, wspólnotę, infrastrukturę, integralność dowodów albo
    procedur, w szczególności przemocy, poważnej korupcji, wyłudzenia, kradzieży,
    wymuszenia, odwetu wobec sygnalisty, deanonimizacji albo sabotażu. Dla pozostałych
    przypadków próg domyślny wynosi `S4` i `E3`, chyba że prawo właściwe wymaga
    niższego progu dla obowiązkowego zawiadomienia.

4. Dla ról zaufania publicznego oraz operatorów z dostępem do danych lub routingu próg
    wejścia w pełną historię sprawy może zostać obniżony do `S2` i `E2`, ale próg
    ujawnienia zewnętrznego pozostaje nie niższy niż `S3` i `E3`.

---

## 4. Role i wymóg współpodpisu

1. Każda sprawa MUSI mieć przypisane co najmniej role:
    - `Triage`,
    - `Evidence`,
    - `RedTeam`.

2. Dla ujawnienia zewnętrznego, sankcji `S3+` albo notyfikacji prawnej wymagany jest
    współpodpis co najmniej dwóch z trzech ról:
    - `Evidence`,
    - `RedTeam`,
    - `Governance` lub `Legal`, jeżeli rola istnieje w federacji.

3. Osoba z konfliktem interesów, relacją zależności, osobistym sporem lub interesem
    finansowym w sprawie MUSI zostać wyłączona.

4. Brak dostępnej roli `Legal` nie blokuje sprawy, ale blokuje notyfikację prawną,
    chyba że federacja ma ustawowy obowiązek zawiadomienia.

5. Domyślnym skutkiem `U1` jest wykonanie środka w konkretnej sprawie
    bez ujawnienia tożsamości. Ustalenie `node-id` wymaga osobnego
    uzasadnienia infrastrukturalnego na zasadach
    [organu odpieczętowania](IDENTITY-UNSEALING-BOARD.pl.md).
    Progi środka, otwarcia i ujawnienia ocenia się oddzielnie. Obowiązują
    wszystkie właściwe minima, w tym dla `I4` i ujawnienia zewnętrznego.
    Poziom `D0` nie uprawnia do poznania tożsamości przez zespół sprawy.

6. Naruszenie zaufanego mechanizmu wydawania nymów lub pieczy nad
    dowodami wymaga niezależnego audytu. Stosuje się [procedurę
    awaryjną §3.3](EMERGENCY-ACTIVATION-CRITERIA.pl.md) właściwą dla
    danego profilu. Audyt nie rozszerza uprawnień do otwierania dowodów.

7. Ocenę pojedynczego czynu oddziela się od decyzji o środku zależnym
    od serii. Panel orzekający o czynie widzi czyn i niezbędne dowody
    bez historii osoby, wyniku sprawdzenia progu ani etapu sankcji.
    Organ potwierdzający otrzymuje niezbędne podstawy bieżącej sprawy,
    zweryfikowany wynik sprawdzenia progu i proponowany środek. Seria
    pozostaje poufna. Potwierdzenie dla osoby pokrzywdzonej nie zdradza
    wyniku sprawdzenia progu ani etapu sankcji.

8. Gdy środek zależy od kilku ustaleń, z niezależnego potwierdzenia wyłącza
    się każdego, kto orzekał o którymkolwiek z nich. Konflikty sprawdza się
    poufnie przed wyborem panelu i ponownie przed potwierdzeniem. Ujawnia
    się tylko wynik kwalifikacji do tej roli. Bez niezależnego quorum
    wstrzymuje się potwierdzenie. Upływ terminu ani brak osób do rozpatrzenia
    sprawy nie uchylają wyłączeń. Przed każdym losowaniem stosuje się
    [poufne sprawdzenie z pkt 3](PANEL-SELECTION-PROTOCOL.pl.md)
    do całej puli, również rezerwowej.

9. W sprawach chronionych każdy środek S3+ wymaga osobnych
    współpodpisów. Zawiadomienie o pojedynczym ustaleniu podpisuje
    organ prowadzący sprawę niezależnie od historii. Polecenie dotyczące
    środka łącznego podpisuje się w uprawnionym widoku wykonania.
    Jeżeli potrzebne jest niezależne potwierdzenie, role osób
    współpodpisujących przydziela się przed głosowaniem. Wymaga się
    zarówno wyniku głosowania, jak i tych zgód. Nie wolno zastępować
    brakującej zgody przydziałem roli po głosowaniu ani wcześniejszym
    podpisem.

---

## 5. Model danych sprawy

W chronionym U1 rekord logiczny sprawdza się w
[osobnych widokach](UNSEAL-CASE-MODEL.pl.md#case-views).
`case-id` pozostaje u podmiotu prowadzącego sprawę.

Każda sprawa MUSI posiadać minimalny rekord:

| Pole | Opis |
| :--- | :--- |
| `case-id` | stabilny identyfikator sprawy |
| `opened-at` | czas otwarcia sprawy |
| `present-signal` | typ sygnału teraźniejszego |
| `stake-level` | ocena stawki `S0-S4` |
| `evidence-level` | ocena dowodów `E0-E4` |
| `role-risk` | związek sprawy z rolą i władzą nad innymi |
| `scope-justification` | uzasadnienie zakresu danych i retrospekcji |
| `coi-check` | wynik kontroli konfliktu interesów |
| `multisig-by` | role i osoby współpodpisujące decyzję |
| `disclosure-scope` | poziom ujawnienia `D0-D4` |
| `sanction-level` | poziom sankcji infrastrukturalnej |
| `appeal-window` | termin na odwołanie |
| `retention-class` | klasa retencji materiału |
| `jurisdiction` | jurysdykcja potencjalnie właściwa |
| `notification-mode` | tryb notyfikacji prawnej lub `none` |

---

## 6. Zakres ujawnienia (`disclosure-scope`)

| Poziom | Znaczenie |
| :--- | :--- |
| `D0` | brak ujawnienia poza zespołem sprawy |
| `D1` | ujawnienie wewnętrzne z redakcją tożsamości |
| `D2` | ujawnienie federacyjne z pseudonimową atrybucją i opisem ryzyka |
| `D3` | ujawnienie identyfikujące we wspólnocie, jeżeli jest konieczne dla ochrony ludzi lub infrastruktury |
| `D4` | ujawnienie identyfikujące + notyfikacja prawna zgodnie z pkt 10 |

1. Zakres ujawnienia MUSI być związany ze sprawą, proporcjonalny i minimalny.

2. Zakazane jest ujawnianie materiału obyczajowego, relacyjnego lub prywatnego bez
    bezpośredniego związku z ocenianym nadużyciem.

3. Sam fakt pełnienia roli zaufania nie znosi zasady minimalnego ujawniania; zwiększa
    wyłącznie zakres odpowiedzialności i wymóg transparentności proceduralnej.

---

## 7. Sankcje infrastrukturalne (`sanction-level`)

| Poziom | Znaczenie |
| :--- | :--- |
| `I0` | brak sankcji |
| `I1` | ostrzeżenie i monitoring |
| `I2` | ograniczenie uprawnień lub zawieszenie konkretnej funkcji |
| `I3` | kwarantanna reputacyjna lub zawieszenie roli |
| `I4` | odcięcie trasowania, blokada federacyjna lub izolacja węzła |

1. Sankcja MUSI odpowiadać poziomowi `stake-level`, odwracalności szkody i jakości
    dowodów.

2. Sankcja `I4` wymaga co najmniej `S3`, `E3` i współpodpisu zgodnie z pkt 4.

3. Sankcja może zostać nałożona przed publikacją zewnętrzną, jeśli wymaga tego ochrona
    ludzi albo integralności dowodów.

4. Jeżeli sprawa ujawnia powtarzalny mechanizm nadużyć, rozstrzygnięcie POWINNO
    wskazywać także potrzebną korektę systemową, podmiot odpowiedzialny za jej
    przeprowadzenie i termin przeglądu skutków. Jeżeli korekta wykracza poza mandat
    zespołu sprawy, POWINNO wskazywać właściwą ścieżkę eskalacji, zamiast przypisywać
    mu nowe uprawnienia. Ochrona poszkodowanych NIE MOŻE czekać na zakończenie
    naprawy systemowej, a odpowiedzialność NIE MOŻE być przenoszona na inne osoby
    bez indywidualnych podstaw dowodowych.

5. Rozpowszechnienie naruszeń jest przesłanką do przeglądu warunków współpracy,
    nie samodzielną podstawą zaostrzenia lub złagodzenia sankcji wobec konkretnego
    uczestnika. Korekta systemowa nie zastępuje dowodowego rozstrzygnięcia sprawy,
    ścieżki odwołania ani określenia warunków bezpiecznego powrotu po naprawie.

6. <span id="prior-warning"></span>O ile [art. X.10 Konstytucji](../../40-constitution/pl/CONSTITUTION.pl.md#const:art-10.10)
    nie pozwala pominąć etapu `notice` na podstawie jawnego dowodu
    bezpośredniego zagrożenia, potwierdzenie odbioru ostrzeżenia przez
    osobę MUSI poprzedzać czyn stanowiący podstawę przejścia do etapu
    `restricted`.
    Polityka MOŻE zamiast tego uznać zweryfikowane przyjęcie pełnego
    zawiadomienia o wcześniejszym ustaleniu przez punkt odbioru tej
    osoby. Wówczas zapis zweryfikowanego przyjęcia MUSI być ściśle
    wcześniejszy niż czyn. Późniejsze orzeczenie nie nadaje ostrzeżeniu
    mocy wstecznej.

---

## 8. Retencja i dane

1. Dane sprawy wolno gromadzić wyłącznie w zakresie koniecznym do weryfikacji sygnału,
    ochrony ludzi, zachowania integralności dowodów i wykonania obowiązków prawnych.

2. Klasy retencji:
    - `R0` - sprawa odrzucona: 90 dni,
    - `R1` - sprawa zamknięta bez sankcji ciężkiej: 2 lata,
    - `R2` - sprawa z sankcją `I3-I4`: 7 lat,
    - `R3` - sprawa objęta legal hold lub torem prawnym: do zakończenia postępowania + 7 lat.

3. Materiał wykraczający poza zakres sprawy MUSI zostać zredagowany lub usunięty bez
    zbędnej zwłoki.

4. Korelaty danych wolno wykorzystywać wyłącznie wtedy, gdy ich związek ze sprawą został
    jawnie opisany w `scope-justification`.

5. Retencja akt sprawy nie przedłuża dostępu do depozytu. Zabezpieczenie
    konkretnego dowodu wymaga osobnej decyzji przed końcem jego retencji,
    z określeniem sprawy i ostatecznego terminu. Nie wolno utrzymywać
    nieuzasadnionego skutku po utracie dowodów potrzebnych do obrony.

---

## 9. Tryb odwołania

1. Osoba objęta ujawnieniem lub sankcją MUSI otrzymać:
    - opis zarzutu,
    - informację o materiale dowodowym w zakresie nieszkodzącym ofierze, sygnaliście
     lub integralności sprawy,
    - termin i ścieżkę odwoławczą.

2. Termin odwołania (`appeal-window`) wynosi co najmniej 14 dni od
    potwierdzenia przez osobę odbioru pełnego zawiadomienia. Samo
    przyjęcie zawiadomienia przez punkt odbioru nie rozpoczyna biegu
    tego terminu. Zastępca nie może przyjąć ostrzeżenia ani potwierdzić
    odbioru w imieniu tej osoby.
    Wcześniejsza izolacja przy bezpośrednim zagrożeniu nie skraca tego
    terminu. Brak doręczenia nie oznacza rezygnacji z odwołania.

3. Odwołanie rozpoznaje nowy skład, z wyłączeniem osób uczestniczących w decyzji
    pierwotnej.

4. Odwołanie może dotyczyć przypisania czynu, oceny czynu lub skutku.
    Można je wnieść bez dawnego klucza i bez ujawnienia panelowi stałego
    identyfikatora. Podstawą może być kontrdowód, błąd proceduralny,
    błędne powiązanie, konflikt interesów w zespole sprawy lub
    nieproporcjonalność środka bądź ujawnienia.

5. Przed nieodwracalnym ujawnieniem organ MUSI zapewnić niezależny skład
    odwoławczy i wstrzymać wykonanie do upływu terminu sprzeciwu, a po
    jego wniesieniu do rozstrzygnięcia. Wyjątek wymaga udokumentowanej
    bezpośredniej groźby poważnej szkody, braku wystarczającego środka
    odwracalnego i wszystkich wymaganych zgód. Z góry wyznacz ostateczne
    terminy niezależnej kontroli i bezpiecznego zawiadomienia. Odroczenie
    nie uchyla prawa do odwołania. Wygaśnięcie upoważnienia w czasie
    wstrzymania wymaga nowej decyzji przed ujawnieniem.

6. Odwołujący się może podważyć jedno ustalenie, przypisanie czynu lub
    proporcjonalność łącznego środka bez pokazywania serii. Organ odwoławczy
    otrzymuje sporne ustalenie albo regułę, zweryfikowany wynik sprawdzenia
    progu i skutek potrzebne do oceny proporcjonalności. Może zażądać
    ponownego poufnego sprawdzenia i korekty. Odmowa pokazania serii nie
    obciąża odwołującego się. Skutek bez wystarczającej podstawy musi ustać.

7. Tylko odwołujący się może wybrać wspólne przedstawienie wskazanych
    ustaleń. Najpierw należy mu pokazać poufny podgląd dokładnie tego, co
    zobaczą wskazani recenzenci, i wyjaśnić, jakie powiązania mogą
    wywnioskować. Taki widok wymaga odrębnej, świadomej decyzji i ochrony
    praw osób trzecich. Wybór ten nie upoważnia do odpieczętowania,
    dalszego wykorzystania ani publikacji.

8. Przed zaszyfrowaniem zawiadomienia właściciel sprawy musi sprawdzić,
    czy osoba zatwierdziła ten jednorazowy adres i klucz zwrotny.
    Samo zapewnienie pośrednika nie wystarcza. Termin na odwołanie
    biegnie dopiero od potwierdzenia odbioru przez tę osobę.
    Trasą doręczenia przekazuje się wyłącznie
    nieprzejrzystą kopertę. Ani doręczenie, ani posiadanie koperty
    nie dowodzi uprawnienia do odwołania.

9. Rola niezależna od właściciela sprawy, urzędu dopuszczającego
    i paneli orzekających sprawdza jednorazowy dowód uprawnienia do
    odwołania związany z daną sprawą. Panel poznaje tylko wynik tej
    kontroli. Po utracie klucza osoba może ponownie poufnie potwierdzić
    ciągłość w urzędzie dopuszczającym i uzyskać nowe środki odbioru
    zawiadomienia i wniesienia odwołania. Każde potwierdzenie ciągłości
    skutkuje wymianą zapieczętowanej puli w tym samym stałym rytmie.
    Nowy dowód uprawnienia sprawdza wyłącznie niezależny weryfikator.
    Osoba objęta obowiązującym środkiem musi móc wystąpić o zawiadomienie
    nawet bez wcześniejszego doręczenia i bez znajomości numeru sprawy.
    Urząd nie otrzymuje informacji o sprawie ani sygnału, że chodzi
    o zawiadomienie lub odwołanie. Odzyskanie dostępu nie daje wglądu
    w inne sprawy.

#### Kontynuacja odwołania w sprawie chronionej {#protected-appeal}

Przy zweryfikowanej wymianie umożliwia się osobie uzyskanie niezależnego
dowodu uprawnienia do odwołania dotyczącego tylko danej decyzji. Przy
wnoszeniu odwołania i przed każdą odpowiedzią sprawdza się świeży dowód
kontroli oraz jednorazowy adres dla dozwolonej czynności. Nadawca
otrzymuje dowód ograniczony do tej wysyłki, a panel tylko wynik kontroli
uprawnienia. Wygaśnięcie pierwotnej drogi doręczenia lub środka nie
zamyka drogi odwoławczej. W tym celu nie wolno ponownie otwierać
wygasłego powiązania ani przedłużać retencji.

Po utracie dowodu niezależny organ przyjmuje odwołanie i zachowuje datę
wniesienia. Do czasu weryfikacji wstrzymuje udostępnianie chronionego
materiału. Bada brak dowodów, wstrzymuje wykonanie przy kwestionowanym
powiązaniu, kończy środki bez podstaw i zapewnia naprawę. Utrata dostępu
nie oznacza zrzeczenia się prawa.

#### Zarzut po doręczeniu zastępcy {#roster-challenge}

Po [doręczeniu zastępcy](PANEL-SELECTION-PROTOCOL.pl.md#due-service)
przekazuje się stronie poufnie orzeczenie, skład, podstawy zastępstwa,
odpowiedź zastępcy i pouczenie o prawie zakwestionowania doręczenia
lub składu. Termin z §9 biegnie dopiero od potwierdzonego odbioru
pełnego zawiadomienia przez stronę. Zarzut można wnieść wcześniej.
Uwzględnienie go przez niezależny panel powoduje uchylenie orzeczenia,
korektę zależnych środków i ponowne rozpoznanie w nowym składzie.
Zachowuje się pierwotne ograniczenia mandatu, dowodów i sankcji.
Po upływie retencji zapewnia się niezależny przegląd i naprawę bez
przywracania dostępu.

### 9.1. Kontrola organów

Niezależny organ bada również odmowy, próby obejścia procedury i brak
zawiadomienia. Ustalone nadużycie podlega odrębnej procedurze sankcyjnej
i naprawczej. Osoba pokrzywdzona otrzymuje bezpieczne potwierdzenie
wyniku i dostępnych środków ochrony. Za stałe okresy publikuj opóźnione
liczby wniosków, odmów, otwarć według zakresu, odwołań, korekt
i stwierdzonych nadużyć. Tam, gdzie publikacja jest dozwolona, osobno
podawaj liczby żądań zewnętrznych otrzymanych, zakwestionowanych
i wykonanych. Kategorie mogą się pokrywać. Łącz okresy lub pomijaj
małe grupy oraz sumy, z których można odtworzyć ukryte wartości, także
przez porównanie wydań.

---

## 10. Notyfikacje jurysdykcyjne

1. `notification-mode = none` jest wartością domyślną.

2. Notyfikacja prawna jest dopuszczalna wyłącznie wtedy, gdy łącznie:
    - czyn spełnia próg z pkt 3.3,
    - istnieje dająca się wskazać jurysdykcja właściwa,
    - notyfikacja nie narusza silniejszego obowiązku ochrony ofiary, sygnalisty albo
     toczącego się postępowania,
    - decyzja została współpodpisana zgodnie z pkt 4.

3. Federacja POWINNA preferować tryb udokumentowanego przekazania materiału do
    właściwego organu nad publicznym ogłoszeniem, jeśli lepiej chroni to ludzi i
    integralność sprawy.

4. Każda notyfikacja MUSI zostawić ślad zawierający:
    - `jurisdiction`,
    - `legal-basis`,
    - `notified-at`,
    - `notified-by`,
    - `payload-hash`.

### 10.1. Zewnętrzne żądania wydania danych

Otrzymanie żądania nie uprawnia w ramach tego protokołu do otwarcia
depozytu, łączenia zapisów ani obejścia pkt 9. Niezależnej kontroli
podlegają pochodzenie żądania, jurysdykcja, podstawa i zakres. W miarę
możliwości należy dążyć do zawężenia żądania lub je zakwestionować.
Żądanie, kontrolę i rzeczywistą odpowiedź dokumentuje się oddzielnie
z ograniczeniem dostępu. Zasady te nie rozstrzygają o mocy prawnej
zewnętrznego żądania.

Każde wydanie danych pod przymusem stanowi odrębny incydent. Zakres
faktycznego ujawnienia i dostępne środki naprawcze wymagają niezależnej
kontroli. Osobę, której to dotyczy, należy poufnie powiadomić, gdy tylko
będzie to dozwolone. W razie zakazu powiadomienia trzeba zapisać podstawę
i zakres odroczenia oraz wyznaczyć obowiązkowy termin niezależnej kontroli.
Kontrolę powtarza się do ustania zakazu. Pełny okres odwołania biegnie od
doręczenia. Odroczenie nie rozszerza uprawnień do ujawnienia ani nie
zastępuje trybu pilnego.

---

## 11. Zasada końcowa

Protokół nie służy karaniu za dawną biografię jako taką. Służy wykrywaniu i
ograniczaniu nadużyć, które trwają, są ukrywane, nadal przynoszą korzyść sprawcy albo
pozostają istotne dla bezpieczeństwa ludzi i integralności wspólnoty.
