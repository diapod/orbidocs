# Whisper: wymiana sygnałów społecznych i inicjowanie współpracy po przekroczeniu progu

<a id="whisper-social-signal-exchange-and-threshold-bootstrap"></a>

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/20-memos/orbiplex-anon.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`

Powiązane:
- `doc/project/40-proposals/078-weak-signal-harvester.md`
- `doc/project/40-proposals/079-cross-federation-alliance.md`
- `doc/project/30-stories/story-014-dormant-contest-entry.md` (scenariusz akceptacyjny
  [rezonansu uśpionych faktów](#dormant-fact-resonance-2026-10-27))

## Status {#status}

Proponowany (szkic). Wersja bazowa i kontynuacje po MVP mają osobne trackery;
żadna z poniższych kontynuacji nie stanowi deklaracji ukończenia runtime'u.

## Data {#date}

2026-03-23

Rewizja: 2026-10-28 ([przegląd kontraktów i rozstrzygnięcia F-01–F-24](013-whisper-social-signal-exchange/contract-review-2026-10-28.md)).

## Streszczenie {#executive-summary}

Proposal definiuje kształt v1 `Orbiplex Whisper`: warstwę wymiany sygnałów
społecznych z jawnymi granicami prywatności, służącą pogłoskom, wczesnemu
wykrywaniu wzorców i późniejszemu inicjowaniu zrzeszeń.

Kluczowe decyzje:

1. Whisper wymienia słabe sygnały społeczne, a nie potwierdzone fakty.
2. Whisper musi zachowywać jawną semantykę pogłoski w całym przepływie.
3. Przed publikacją Whisper lokalnie redaguje treść i przepisuje ją za zgodą użytkownika.
4. Kontrole antysybilowe v1 powinny opierać się na budżetach i politykach, a nie
   semantycznym wykrywaniu duplikatów.
5. Przekroczenie progu powinno prowadzić do deterministycznej propozycji rozpoczęcia
   współpracy, a nie automatycznego dołączania ludzi.
6. Anonimowość typu onion lub oparta na przekaźnikach powinna znajdować się za
   osobnym capability prywatności wyjścia. Whisper żąda jej przez intencję routingu,
   zamiast implementować ją we własnym wnętrzu.
7. Whisper przenosi też ograniczone oświadczenia `trace` o utworzeniu, wysłaniu,
   otrzymaniu lub posiadaniu artefaktu. Domyślnie ślad ujawnia tylko digest;
   treść inline wymaga jawnej zgody i nadal jest twierdzeniem, a nie receiptem
   ani poświadczeniem.

## Kontekst i problem {#context-and-problem-statement}

Orbiplex ma już wymianę odpowiedzi w pokojach, przepływy zamówień, koncepcje
archiwizacji i rosnące wsparcie dla artefaktów z bogatą informacją o pochodzeniu.
Brakuje jednak ograniczonego sposobu wymiany między węzłami słabych sygnałów
istotnych społecznie, takich jak:

- "ludzie w różnych miejscach mogą doświadczać tego samego nadużycia organizacyjnego",
- "użytkownicy mogą napotykać ten sam szkodliwy wzorzec moderacji",
- "problem godności lub bezpieczeństwa może mieć charakter rozproszony, a nie odosobniony",
- "odmowa wysłania karetki, po której występują ciężkie powikłania, może powtarzać się jako systemowy problem ratownictwa, a nie pojedynczy pech",
- "niezależni wynalazcy w różnych krajach zdają się dochodzić do tego samego podejścia technicznego bez wcześniejszego kontaktu",
- "kilka społeczności niezależnie uruchomiło strukturalnie podobne rozwiązania niezaspokojonej potrzeby".

Druga klasa sygnałów – zbieżność pomysłów – jest równie ważna jak pierwsza.
Sygnały problemowe służą wczesnemu wykrywaniu i zbiorowej reakcji, a sygnały idei
służą współtworzeniu: łączeniu ludzi, którzy niezależnie doszli do podobnego
pomysłu, zanim ich drogi nieodwracalnie się rozejdą. Obie polaryzacje wymagają
pełnoprawnej obsługi.

Bez jawnej warstwy sygnałów społecznych węzły albo:

- zachowują takie sygnały wyłącznie lokalnie i nie korelują ich,
- albo improwizują komunikację ad hoc, ryzykując nadmierne ujawnienie, słabe
  pochodzenie danych i przypadkowe wzmacnianie pogłosek.

System potrzebuje warstwy pośredniej:

- słabszej niż dowód,
- mocniejszej niż prywatna intuicja,
- na tyle ograniczonej, by uwzględniała prywatność,
- i na tyle jawnej, by umożliwiała progowanie i inicjowanie zrzeszeń.

## Cele {#goals}

- Zdefiniować `Whisper` jako osobną rodzinę protokołów wymiany sygnałów o charakterze pogłoski.
- Zachować jawną semantykę pogłoski i nigdy przypadkowo nie spłaszczać jej do dowodu.
- Włączyć lokalną redakcję i zgodę użytkownika do ścieżki publikacji.
- Obsłużyć rejestrację zainteresowań i wykrywanie progów bez przedwczesnego ujawnienia.
- Umożliwić deterministyczne inicjowanie zrzeszeń po osiągnięciu masy krytycznej.
- Zachować modułową anonimowość transportu dzięki capability prywatności wyjścia.

## Poza zakresem {#non-goals}

- Proposal nie definiuje pełnego zarządzania sprawami dowodowymi.
- Nie definiuje ostatecznych procedur zarządzania ani orzekania.
- Nie definiuje semantycznego wykrywania duplikatów pogłosek w v1.
- Nie wymaga transportu typu onion dla każdego komunikatu Whisper.
- Nie definiuje całego kontraktu dostawcy przekaźnika/prywatności poza jego granicą z Whisper.
- Nie definiuje zbierania korpusów źródłowych z dokumentów, poczty ani
  skonfigurowanych kanałów. Weak Signal Harvester (Proposal 078) jest wcześniejszym
  narzędziem wykrywania, które może przygotować lokalne ustalenia do przeglądu przed
  przyjęciem ich przez Whisper.

## Decyzja {#decision}

Orbiplex powinien traktować `Whisper` jako wyspecjalizowaną warstwę wymiany
sygnałów społecznych z następującym cyklem życia v1:

1. lokalne przyjęcie pogłoski
2. lokalna redakcja i redukcja idiolektu
3. zatwierdzenie oczyszczonego wyniku przez użytkownika
4. publikacja `whisper-signal`
5. opcjonalna rejestracja `whisper-interest` na węzłach odbiorczych
6. `whisper-threshold-reached`
7. `association-room-proposal`
8. jawne, lokalne dołączenie człowieka do pokoju lub procesu następnego etapu

Anonimowość transportu pozostaje osobną odpowiedzialnością:

- `Whisper` wyraża intencję routingu i wymagany poziom prywatności,
- wyjście Node realizuje ten poziom przez zainstalowane capability prywatności
  wyjścia lub przekaźnika,
- Node rozstrzyga, czy wymagany poziom można spełnić, zdegradować, czy należy odmówić.

## Proponowany model {#proposed-model}

### Klasy komunikatów {#message-classes}

Rodzina protokołów Whisper ma dwie pełnoprawne klasy komunikatów o różnej semantyce:

- **sygnał społeczny** – `whisper-signal.v1`, którego `signal/polarity` ma wartość
  `problem` lub `idea`; może uczestniczyć w korelacji, progowaniu i inicjowaniu zrzeszeń;
- **oświadczenie o śladzie** – `whisper-trace.v1`, ograniczone twierdzenie o pochodzeniu:
  artefakt został utworzony, przekazany transportowi, odebrany lub był posiadany we
  wskazanym czasie. Nigdy nie uczestniczy w progowaniu sygnałów społecznych.

`public-gossip.v1` pozostaje osobnym, jawnym kontraktem publikacji publicznej.
Nie jest klasą komunikatu Whisper i nie powstaje niejawnie ani z sygnału, ani ze śladu.

Ślad jest słabszy niż `execution-receipt.v1`, receipt dostarczenia lub poświadczenie.
Podpis obejmującej go koperty identyfikuje autora twierdzenia; nie dowodzi zajścia
opisywanego zdarzenia. Opcjonalna lista `evidence/refs` może wskazywać niezależnie
weryfikowalne receipts lub poświadczenia bez kopiowania ich payloadów.

Ujawnianie śladu ma dwa tryby:

- domyślny `digest-only` przenosi digest artefaktu, długość w bajtach oraz opcjonalne
  metadane formatu/schematu;
- `digest-and-content` dodatkowo przenosi ograniczone bajty base64 i wymaga
  `consent/ref` zwalidowanego przez host autora przed publikacją.

Ujawnienie samego digestu oznacza minimalizację danych, nie anonimowość. Digest
przewidywalnego materiału lub materiału o małej entropii nadal może umożliwiać
odgadywanie i korelację między kontekstami. Klasyfikacja, odbiorca i polityka
ujawniania dotyczą więc obu trybów, nie tylko treści inline.

W trybie `digest-and-content` wskazany fakt zgody lub autoryzacji musi wiązać
konkretny digest artefaktu, zakres ujawnienia, autora lub reprezentowany podmiot
oraz okno ważności. Gdy treść dotyczy kilku osób, lokalna polityka może wymagać
uprawnienia od wszystkich właściwych podmiotów albo odmówić ujawnienia inline.
Sam ciąg referencji nie nadaje uprawnień. Limit formatu v1 wynosi 32 KiB;
polityka hosta/federacji może go obniżyć, ale nie podwyższyć.

V1 celowo nie definiuje widocznego w sieci artefaktu zgody. `consent/ref` jest
lokalnym uchwytem audytowym nadawcy i nie musi dawać się zdalnie rozwiązać;
nie powinien ujawniać identyfikatora uczestnika ani prywatnego rekordu polityki.
Federacja, która w przyszłości potrzebuje przenośnego dowodu zgody, musi zdefiniować
osobny podpisany kontrakt, zamiast reinterpretować tę nieprzezroczystą referencję.

Schemat wymaga SHA-256 i zadeklarowanej długości bajtowej. Implementacja musi
zdekodować bajty inline, egzekwować limit hosta i porównać długość oraz digest
przed przyjęciem lub publikacją śladu. Publiczny relay może zwalidować kontrakt
i podpis, lecz nie może wywnioskować, że nieprzezroczysta referencja zgody wskazuje
ważną lokalną decyzję; ten autorytet pozostaje na hoście nadawcy.

### 0. Polaryzacja sygnału {#0-signal-polarity}

`whisper-signal` ma jedną z dwóch podstawowych polaryzacji:

- **`problem`** – sygnał opisuje rozproszoną szkodę, usterkę lub zagrożenie godności.
  Celem cyklu życia jest wczesna korelacja, a po osiągnięciu masy krytycznej –
  zbiorowa reakcja lub działanie ochronne. Stopień sygnału wyraża ryzyko ochronne
  i pilność. Można uruchomić ścieżki pomocy w nagłych przypadkach.
- **`idea`** – sygnał opisuje zbieżny pomysł, twórcze odkrycie lub wyłaniające się
  podejście, do którego wiele osób lub grup zdaje się dochodzić niezależnie.
  Celem cyklu życia jest zaproponowanie współtworzenia lub współpracy stronom,
  które jeszcze się nie odnalazły. Stopień sygnału wyraża siłę zbieżności,
  potencjał współtworzenia lub pilność skojarzenia zainteresowanych uczestników.
  Protokoły alarmowe nigdy nie są uruchamiane.

`signal/polarity` jest obowiązkowym polem `whisper-signal.v1`. Obie polaryzacje
współdzielą cykl życia, lecz różnią się pilnością, podejściem do redakcji
i charakterem powstającego pokoju zrzeszenia:

- problem → pokój wsparcia, koordynacji lub reakcji ochronnej,
- idea → pokój współtworzenia lub współpracy.

### 1. Semantyka pogłoski pozostaje jawna {#1-rumor-semantics-remain-explicit}

Artefakty Whisper nie są artefaktami dowodowymi.

Protokół musi zachowywać niższą klasę epistemiczną, taką jak:

- pogłoska,
- słaby sygnał,
- skorelowany sygnał,
- dopiero później, gdy uzasadnia to procedura, potwierdzona sprawa.

To granica bezpieczeństwa semantycznego. System nie może uznać pogłoski za
"potwierdzoną" tylko dlatego, że powtórzyło ją wiele węzłów.

### 2. Lokalna redakcja przed publikacją {#2-local-redaction-before-publication}

Surowy tekst wprowadzony przez użytkownika lub operatora powinien domyślnie pozostawać lokalnie.

Lokalny Weak Signal Harvester (Proposal 078) może wcześniej przygotować kandydackie
ustalenia z dokumentów, poczty lub innych skonfigurowanych źródeł. Takie ustalenia
nie są artefaktami Whisper. Trafiają do Whisper dopiero po lokalnym imporcie,
grupowaniu, przeglądzie i jawnym działaniu użytkownika/operatora. Harvester nie
może bezpośrednio publikować `whisper-signal.v1`.

Przed publikacją Whisper powinien wykonać ograniczony lokalny workflow obejmujący:

- anonimizację,
- parafrazę,
- spłaszczenie idiolektu,
- przegląd prywatności i ryzyka.

Wynik tego workflowu powinien zostać przejrzany i zaakceptowany przez użytkownika,
zanim zostanie wyemitowany jakikolwiek artefakt kierowany do sieci.

Anonimizacja ochronna w tym workflowie dotyczy ludzi i chronionych lokalnych kontekstów. Nie powinna bezrefleksyjnie usuwać nazw firm, szpitali, operatorów karetek ani innych instytucji, gdy podmioty te mogą być częścią szkodliwego wzorca i nie wymagają ochrony.

Gdy szkic przygotował lokalny pomocnik, taki jak `Monus`, polityka dalszych etapów
nadal powinna rozróżniać sygnały autorstwa użytkownika, zaobserwowane przez operatora,
wyprowadzone przez Monusa oraz wyprowadzone przez Monusa wraz z Sensorium.

W zakresie semantyki ról wychodzący `whisper-signal` powinien zachowywać obie informacje:

- `sender/node-id` dla aktora infrastrukturalnego przenoszącego publikację,
- pseudonimową rolę autorską przez `rumor/nym`, dołączony `nym-certificate`
  i podpis `nym` obejmujący ciało wychodzącego artefaktu.

Gdy Whisper korzysta ze ścieżki nymu, bazowy `participant-id` powinien pozostawać
po lokalnej lub wystawiającej stronie granicy, zamiast być ujawniany w samym
artefakcie sieciowym `whisper-signal`.

[Profil alfy z P112](112-nymosium.md#admission) wymaga dla publicznych
sygnałów nymu klasy `accountable-nym`. Sprawdź uprawnienie do publikacji
przed jej dokonaniem, a status źródła przy wyznaczaniu progu. Samo
wygaśnięcie certyfikatu lub zakaz nowych publikacji pozostawia w rachunku
źródło spełniające pozostałe warunki. Do końca epoki uwzględniaj decyzję
o wycofaniu wpływu źródła, także po wygaśnięciu certyfikatu.
W tym samym kontekście i epoce P015 zachowaj jedno źródło mimo odnowienia
certyfikatu lub zmiany klucza uczestnika. Prywatne dowody sprawy pozostają
poza sygnałem. Sam ślad nie zwiększa liczby źródeł.

Po alfie opcjonalny [profil z P112](112-nymosium/nym-personas-and-operation-proofs.md#counting)
pozwoliłby autorowi wybrać stały klucz publiczny. Źródło uprawnione
w danej sprawie i epoce licz niezależnie od tego klucza. Wymagaj
osobnych uprawnień do publikacji sygnału i każdego odrębnego aktu
ujawnienia. Zachowaj niezależny nym do przekazywania pogłoski.
W NP03 ustal jeden profil liczenia i sprawdź przypadek współistnienia
ze starszymi rekordami. Nie sumuj niezgodnych wyników, aby spełnić
warunek ujawnienia. Nadal obowiązuje wymóg świeżego klucza.
Zarezerwuj miejsce dla źródła przed ujawnieniem wybranego klucza
wystawcy. W [NP08](112-nymosium/nym-personas-and-operation-proofs.md#public-correlation)
porównaj zmiany statusu występujące pojedynczo i w grupach. Wycofanie
wpływu w dwóch sprawach może powiązać obie historie. Późniejsza
korekta nie cofnie tego ujawnienia.

Przed dopuszczeniem stałego klucza w Whisperze przeprowadź
[przegląd z P112-018](112-nymosium/persona-proof-feasibility.md#inference).
W NP09 powtórz [N17](112-nymosium/alpha-baseline.md#reservation-views).
Porównaj przypadek, w którym tylko jedna osoba poprosiła o wydanie
grantu, z niewykorzystanym grantem i z dwoma możliwymi autorami.
W tym profilu rezerwacji dokonuje tylko licznik. Jako punkt odniesienia
zachowaj widok z zamrożonej rewizji 2 P112-017. Jeżeli sam urząd
uprawnień potrafi wiarygodnie przypisać uczestnikowi klucz publiczny, odrzuć
profil zgodnie z G1 nawet po wyświetleniu ostrzeżenia PV2. Takie
powiązanie może ujawnić wszystkie akty podpisane tym kluczem.
Zachowaj szkic lokalnie. Autor musi sam wybrać ewentualny inny tryb.

W [pierwszym projekcie profilu H opartym na r2 P112-017](112-nymosium/persona-privacy-baseline.md#h-profile)
sprawdź osobno [cztery konfiguracje](112-nymosium/persona-privacy-hidden-use.md#profiles).
W `H` i `H+hold` rola urzędu uprawnień w obsłudze wniosku kończy
się na jego kwalifikacji. W [NP09](112-nymosium/persona-privacy-hidden-use.md#vectors)
zamień miejscami osoby wnioskujące o granty dla W1 i W2, zachowując
te same publiczne pogłoski. Sprawdź, czy urząd uprawnień może wykryć
zamianę na podstawie czasu, odmów lub publicznych zmian statusu.
Porównaj wyniki odpowiednio z `r2` i `r2+hold`.

W NP08 zachowaj wpływ obu źródeł przy I2, a przy I3 wycofaj go
w ciągu 15 minut od decyzji, gdy autor jest offline i oba granty już
wygasły. Temat kontrolny Z pozostaje bez zmian. Wykonalność ukrycia
zakresu użycia pozostaje kwestią otwartą. Dla każdej konfiguracji
dopuszczonej do implementacji powtórz oba testy z S011
w [P112-020](112-nymosium.md#tracker).

Przy sprawdzaniu warunków ujawnienia pogłoski
[P112-024](112-nymosium/private-threshold-counting.md#contract)
przewiduje wspólne obliczenie przez kilka stron (MPC). O tym,
które źródła należy pominąć, rozstrzyga się wewnątrz tego obliczenia.
[P112-025](112-nymosium/hidden-use-counting-experiment.md#fixture)
określa scenariusze dla profilu H. Po odrzuceniu r1 P112-027
zachowuje [próby kontrolne](112-nymosium/hidden-use-counting-experiment.md#execution)
na danych syntetycznych. Porównaj przypadek, w którym wycofanie
wpływu zmienia wynik, z takim, w którym próg
nadal jest osiągnięty. Wynik nie zawiera liczby źródeł ani listy
pominiętych. W obu profilach H stosuj I3 prywatnie
[wszędzie, gdzie liczy się bieżący wpływ źródeł](013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers).
Czytelnik sprawdza dowód dla rundy wymaganej w chwili zatwierdzenia
ujawnienia. Ani I3, ani korekta decyzji nie powodują publicznej
zmiany statusu poszczególnych źródeł. Sprawdź, [co może wywnioskować
podmiot liczący](112-nymosium/private-threshold-counting.md#owner-view)
ze znanego mu zbioru zgłoszeń i kolejnych wyników. Sprawdź
[koordynację](#private-coordination) osobno, a potem zestaw obserwacje
z obu prób. Eksperyment nie zmienia dotychczasowych zasad.

<a id="private-benefits"></a>

[Przykład z P114](114-private-reputation-and-benefits-across-nyms.md#collection)
dotyczy propozycji na okres po alfie. Autor publicznej pogłoski może
zgodzić się na odrębne uznanie swojego wkładu. Sama publikacja ani
osiągnięcie progu źródeł nie uprawniają do zapłaty. Dowód uprawnienia
do nagrody pozostaje poza sygnałem i rachunkiem źródeł. Wyłącz z tej
ścieżki chronione zgłoszenia. Publikacja przez opiekuna nie daje mu
prawa do odbioru nagrody w imieniu osoby zgłaszającej.

### 2.1. Pochodzenie webowe zachowane przy publikacji {#web-origin-publication}

Przyjęte rozszerzenie projektu, 2026-11-04; P013-WEB-001/002 mają status `todo`.
Nie jest to twierdzenie o obecnych formatach sieciowych ani wcześniejszej akceptacji M4.
Whisper konsumuje [przejrzane szkice P078](078-weak-signal-harvester.md#web-source-retention-and-origin)
wsparte [pieczą P084 nad oryginałem](084-sensorium-web-observation-connector.md#web-original-custody).
Przy admisji publikacji profil wymaga aktualnego, potwierdzonego przez właściciela
sprawdzenia pieczy nad oryginałem oraz dokładnie przejrzanego podsumowania pochodzenia.
Publikacja nie może niejawnie usuwać pochodzenia ani zastępować pochodzenia webowego
wartością `direct-user`. Tożsamość przeglądu wiąże zatwierdzoną treść, podsumowanie
pochodzenia i deklarację pieczy; zmiana któregokolwiek wymaga nowego przeglądu,
a nie niejawnego ponowienia.

P013 jest właścicielem wspólnego, ograniczonego podsumowania pochodzenia dla lokalnych
szkiców, podpisanych sygnałów Whisper i publikacji `public-gossip`. Proponowane osie:

| Proponowane pole | Semantyka / początkowy słownik |
|---|---|
| `origin/source-kinds` | Niepusty, ograniczony zbiór: `web`, `personal-report`, `document`, `mail`, `sensorium`, `unknown`; mieszane pochodzenie pozostaje jawne |
| `origin/collection-method` | `manual-selection`, `configured-monitoring`, `media-monitoring`, `mixed`, `unknown`; sam web nie oznacza monitoringu ani mediów dziennikarskich |
| `origin/processing` | Ograniczony zbiór istotnych przekształceń: `extracted`, `summarized`, `grouped`, `model-assisted`, `redacted`; pusty oznacza brak zadeklarowanej transformacji, nie dowód nienaruszonego źródła |

Te nazwy/słowniki są zaleceniami do zamrożenia schematu w P013-WEB-001.
Należy ponownie używać jednego zamkniętego podkontraktu podsumowania pochodzenia
oraz czystego walidatora/projektora we właściwych rodzinach publikacji, zamiast
kopiować pola lub kodować semantykę w dowolnych `gossip/tags`. Istniejące
`source/class` i `gossip/source-kind` pozostają odrębnymi osiami autorstwa/postawy
źródłowej; kontekstowe `source/ref` pozostaje tożsamością źródła-uczestnika P015,
a nie URL-em, digestem ciała ani identyfikatorem artykułu. Etykieta pochodzenia
nie zmienia `epistemic/class`, pewności ani autorytetu.

Podsumowanie obejmuje zwykły podpis publikacji; zapisuje ono uwierzytelnione
twierdzenie publikującego, nie niezależnie dowiedzione pochodzenie webowe.
Widoki publiczne wyświetlają stałą etykietę, np. "Źródło webowe" lub "Monitoring
mediów", a osobno "Przy wsparciu AI", gdy to zadeklarowano. W starszych rekordach
pochodzenie jest nieznane, nigdy domyślnie osobistym świadectwem. Promocja do
`public-gossip` zachowuje przejrzane podsumowanie przez tę samą ścieżkę
publikującego/Schema Gate. Odczytujący nie pobiera materiału źródłowego, by je
wyświetlić. Surowe oryginały, dokładne URL-e, lokalne identyfikatory ustaleń,
prywatne referencje artefaktów, digesty ciał i czas zbierania nie towarzyszą
etykiecie automatycznie; każdy element wymaga niezależnego przeglądu ujawnienia.

[P100: Text Origin Labels](100-text-origin-labels-and-propagation.md) proponuje
etykietę śledzoną przez hosta, która może służyć jako kontrola spójności dla
`model-assisted`: tekstu, którego etykieta wskazuje model, nie wolno
opublikować bez tej deklaracji. Etykieta nie zastępuje zweryfikowanej linii
inferencji, której `model-assisted` już wymaga, a podpisane sygnały nadal niosą
wyłącznie to podsumowanie.

Przed commitem publikacji ponownie zweryfikuj ograniczoną czasowo deklarację
pieczy u jej właściciela i powiąż wynik z konkretną przygotowaną publikacją.
Wygasły/brakujący materiał oznacza odmowę nowej promocji w tym profilu. Jeśli
zacommitowana publikacja jest później dostarczana lub odtwarzana po wygaśnięciu,
nie przepisuj podpisanych bajtów ani nie udawaj dalszej dostępności źródła;
bieżąca dostępność należy do osobnego uprawnionego widoku. Wygaśnięcie retencji
nie wycofuje rekordu publicznego ani nie daje bezterminowej pieczy. Ewentualny
silniejszy minimalny horyzont retencji publikacji musi być jawną dopuszczoną
polityką, a nie wnioskiem z czasu życia pogłoski.

Zebranie nie jest potwierdzeniem: kopie lub streszczenia jednego artykułu nie
stają się niezależnymi relacjami dlatego, że publikują je różne węzły. Wykorzystaj
lokalne pochodzenie/deduplikację Harvestera i istniejące polityki korelacji;
nie publikuj prywatnych hashy do globalnej deduplikacji ani nie utożsamiaj
pochodzenia treści ze zliczaniem różnych uczestników P015. Rozszerzenie ujawnia
pochodzenie; nie rozwiązuje niezależności kopii syndykowanych ani Sybili.
Pilna ochrona zachowuje dotychczasową ścieżkę i autorytet, bez niejawnego
uchylania znaczenia deklaracji pochodzenia.

### 2.2. Pola pakietowe w pogłosce zatwierdzanej przez autora (planowane) {#p013-ext-001}

Whisper jest pierwszym proponowanym zastosowaniem
[kontraktu rozszerzeń P085-047](085-operator-sovereign-extensibility-and-experiment-packages.md#p085-047).
Pola przewidziano dla następcy zamkniętego schematu `whisper-signal.v4`.
Middleware lub przepływ JSON-e może zaproponować pole przed przeglądem.
Autor widzi nazwę, wartość, wydawcę definicji i krąg odbiorców. Zmiana
unieważnia zatwierdzenie poprzedniego podglądu. Sygnał zachowuje
[nym kontekstowy](015-nym-certificates-and-renewal-baseline.md#contextual-whisper-continuation-2026-10-25)
i klasę epistemiczną. Już sama nazwa pola może ujawniać przynależność do grupy.

Publikacja wymaga osobnego dopuszczenia rozszerzeń w następcy `public-gossip.v2`
pod [P035](035-agora-topic-addressed-record-relay.md#public-gossip-extensions).
Do publicznej pogłoski trafiają tylko pola jawnie zatwierdzone dla tej
publiczności. Nierozpoznane pola prywatnego sygnału pozostają poza publikacją.
Obie obecne wersje zachowują zamknięte schematy.

W pilotażu ze schroniskiem zarówno węzeł uczestnika, jak i Agora uznają
definicję zewnętrznego wydawcy, gdy ich federacja poświadczy jej dokładny
skrót. Wcześniej decyzja lokalna obowiązuje tylko na węźle lub w usłudze
operatora, który ją podjął. Widok osobno wskazuje wydawcę definicji, podmiot
dopuszczający ją do użycia i autora informacji o trzech wolnych miejscach.

| ID | Zadanie | Status | Kryteria odbioru |
| :--- | :--- | :--- | :--- |
| P013-EXT-001 | Zastosować P085-047 w zatwierdzonym sygnale i przy odrębnej zgodzie na publikację | todo | Przepływ proponuje informację o trzech wolnych miejscach w schronisku. Drugi węzeł bez middleware weryfikuje offline podpisany sygnał i definicję pola. Przypisuje liczbę autorowi, a definicję jej wydawcy. Bez definicji nadal odczytuje podstawową treść pogłoski. Zmiana po przeglądzie uniemożliwia podpisanie na podstawie starej zgody. W publicznym odczycie nie ma wartości ani nazwy pola, którego autor nie ujawnił. Przypisanie potwierdzenia liczby miejsc schronisku wymaga osobnego poświadczenia. |

### 3. Ograniczone kontrole antysybilowe w v1 {#3-bounded-anti-sybil-controls-in-v1}

Wersja bazowa v1 powinna stosować prostsze kontrole zamiast semantycznej deduplikacji:

- budżety pogłosek według zakresu autora i okna czasowego,
- budżety przekazywania,
- limity głębokości nymów pochodnych,
- TTL przeskoków,
- opcjonalny deterministyczny `signal/similarity-key` do progowania na poziomie
  fixture'ów lub jawnie zdefiniowanego polityką,
- progowanie uwzględniające zaufanie i politykę.

Proposal jawnie odrzuca twardą semantyczną bramkę duplikatów w v1, ponieważ:

- równoważność semantyczna jest kosztowna i niejednoznaczna,
- fałszywe trafienia byłyby operacyjnie szkodliwe,
- system najpierw potrzebuje czytelnych kontraktów klasyfikacji pogłosek,
  budżetów i zakresu ujawniania.

### 4. Zainteresowanie bez ujawnienia {#4-interest-without-disclosure}

Węzły odbiorcze powinny móc powiedzieć:

- "to może mieć znaczenie lokalnie"
- "interesuje mnie dalsza korelacja"

bez ujawniania osoby, sprawy ani wewnętrznych notatek.

Pozwala to korelować sygnały, zanim zostaną ujawnione tożsamości.

### 5. Deterministyczne inicjowanie po przekroczeniu progu {#5-deterministic-threshold-bootstrap}

Po osiągnięciu masy krytycznej system nie powinien:

- automatycznie łączyć ludzi w pokoju,
- ani wybierać ad hoc autorytetu inicjującego.

Zamiast tego uczestniczące węzły powinny deterministycznie wyznaczyć mały zbiór
inicjujący, który publikuje `association-room-proposal` zawierające:

- początkową politykę pokoju,
- założenia ujawnienia,
- termin wygaśnięcia inicjacji,
- oczekiwania dotyczące moderacji lub świadków.

Dla Agora M4 pierwsza funkcja progowa jest celowo wąska: co najmniej dwa różne
uprawnione węzły publikują publiczne/federacyjne rekordy `whisper-signal.v1`
z tym samym `topic/class` i deterministycznym `signal/similarity-key` w ograniczonym
oknie czasowym. To reguła testu smoke implementacji, a nie deklaracja semantycznego
wykrywania duplikatów w produkcyjnym Whisper.

Rekordy progu i propozycji są publicznymi metasygnałami, nie publicznymi pogłoskami.
`whisper-threshold-reached.v1` oznacza, że projekcja lub wystawca twierdzi, iż
zaobserwowano korelację określoną polityką. `association-room-proposal.v1` oznacza
propozycję zredagowanej powierzchni koordynacji służącej tylko inicjacji. Żaden
z tych rekordów nie publikuje bazowej narracji społecznej; `public-gossip.v1` jest
osobnym, późniejszym krokiem publikacji wymagającym jawnego uprawnienia człowieka,
zbiorowości lub polityki. Krok ten może być niezależny od Whisper albo następować
po dobrowolnym zrzeszeniu. `association-room-proposal` jest zatem możliwym
poprzednikiem publicznej pogłoski, nie warunkiem koniecznym.

Role podpisujących są celowo rozdzielone. Źródłowy `whisper-signal.v1` podpisuje
nym źródła lub inny dopuszczony autor. Pochodny `whisper-threshold-reached.v1` lub
`association-room-proposal.v1` podpisuje autorytet projekcji, ponieważ jest to
twierdzenie o wyniku projekcji, a nie pierwszoosobowa wypowiedź społeczna.
Pierwsza implementacja może używać jednego węzła projekcji lub delegowanego klucza
projekcji, lecz protokół powinien pozostać zgodny z przyszłymi autorytetami
komitetowymi, stałymi lub wyłanianymi reputacyjnie, które dołączają dowody wyboru
i kworum inline.

#### 5.1. Prywatna koordynacja w profilu H po alfie {#private-coordination}

**Tylko model kontrolny, 2026-12-31.** [Decyzja w P112-025 r1](112-nymosium/hidden-use-counting-experiment.md#design-review)
wyklucza koordynację opartą na dokładnym wyniku w H i H+hold.
Poniższa procedura określa, co można zaobserwować w syntetycznej
historii. Pomijamy próby emisji pary. Oba warianty pozostają
wyłączone. W r2 badamy [zaproszenie](#h-invitation).

**Propozycja z 2026-12-30.** Wspólnota może dowiedzieć się, że
wystarczająco wiele niezależnych źródeł uzasadnia propozycję
utworzenia pokoju. Nie musi przy tym poznawać dokładnej liczby
źródeł ani listy uwzględnionych wpisów. M4 i dotychczasowy profil
kontekstowy v2 pozostają bez zmian.

1. Przyjęcie polityki ustala krąg odbiorców, próg, harmonogram
   i miejsce na pierwszą emisję dla danego kontekstu i epoki.
   Autorytet projekcji sprawdza niezależne umocowanie. Nie może
   dopisywać, przesuwać ani wybiórczo odwoływać prób. Przyszłe
   próby koordynacji można odwołać tylko przez uprawnione zamknięcie
   całej fazy. Autorytet sprawdza, czy odbiorcom wolno ujawnić
   samą sprawę. Nawet skrót może ją zdradzić. Jeśli zakres zgody
   na to nie pozwala, wstrzymuje publikację obu rekordów.
2. W wyznaczonym terminie zleca [P112-024](112-nymosium/private-threshold-counting.md#purposes)
   sprawdzenie progu w celu `coordination`. Przed zliczeniem
   źródeł trzeba sprawdzić [zgodę na udział](013-whisper-social-signal-exchange/author-disclosure-conditions.md#coordination-independence)
   dla każdego zgłoszenia. Chroniona pogłoska jest domyślnie
   wyłączona (`excluded`). Jawne `allowed` pozwala ją uwzględnić
   w obliczeniu. Liczą się odrębne uprawnione źródła w danej epoce,
   również źródło inicjujące, jeśli spełnia warunki. Nie stosuje
   się reguł ADC wyłączających autora i podnoszących próg
   w kolejnych epokach.
3. Przy zatwierdzaniu autorytet ponownie sprawdza czas i kompletność
   danych. Tylko po zweryfikowaniu pozytywnego wyniku może zapisać
   ogłoszenie i propozycję pokoju w jednej operacji. Na wszystkie
   repliki przypada jedno sprawdzenie w wyznaczonym terminie.
   Wynik ujemny wyczerpuje tę próbę i pozostawia możliwość pierwszej
   emisji w kolejnym terminie. Utrata odpowiedzi nie uprawnia do
   ponownego pytania. Niepewność co do zatwierdzenia wstrzymuje emisję.
4. Odbiorca sprawdza podpisaną parę offline według stanu z chwili
   decyzji. Późniejszy spadek poniżej progu nie zmienia historii
   ani nie pozwala na ponowną emisję. Jeśli kolejna czynność wymaga
   aktualnego poparcia, wstrzymaj ją do czasu dopuszczenia osobnego
   sprawdzenia. Dołączenie do pokoju i ujawnienie chronionej treści
   wymagają odrębnych zgód.

**Zgoda na udział w H, 2026-12-31.** Zgodnie z [P013-COORD-002 r1](013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
autor wiąże klucz sprawy z pierwotnym zgłoszeniem niezależnie od
wyboru. Po rejestracji sprawy może nim prywatnie podpisać zmianę
zgody dla danego zgłoszenia, kręgu odbiorców i epoki. Uprawnienie
do publikacji z P015 pozostaje bez zmian. Profil określa zamknięty zbiór
organów prowadzących sprawy. Bez ADC profil H domyślnie wskazuje
organ niezależny od autorytetu projekcji. Przy ADC sprawę nadal
prowadzi organ liczący. Oba układy sprawdź w [HC08](112-nymosium/hidden-use-counting-experiment.md#inference).
Przy dwóch źródłach i znanej sankcji I3 nawet czytelnik może
z braku pary po terminie doręczenia wywnioskować, że osoba objęta
sankcją zabrała głos w sprawie. Dla każdego obserwatora sprawdź
najwyższą dopuszczalną częstość jednoczesnego obowiązywania obu
zgód. Gdy do progu potrzeba zgody obu osób, sama propozycja
pokoju ujawnia decyzję każdej z nich. Już jeden dopuszczalny
wynik może przesądzić o wcześniej nieznanym fakcie. To wystarcza
do odrzucenia r1. Porównanie przypadków o identycznych wynikach
dotyczy tylko dodatkowych informacji ujawnianych przez mechanizm.

Organ ustala kolejność zmian prywatnie, poza statusem dostępnym
odbiorcom. Tylko udzielenie zgody wymaga wskazania aktualnej
rewizji. Podpisane polecenie wycofania musi wygasać we wcześniejszym
z ustalonych terminów zakończenia sprawy i epoki.
Organ przyjmuje polecenie raz, niezależnie od rewizji, gdy sprawa
jest aktywna i pierwsze doręczenie nastąpiło przed tym terminem.
Dla każdego pierwotnego zgłoszenia zarezerwuj osobne zasoby na
wycofanie zgody i ponowienia. Obciążaj tę rezerwę dopiero po
sprawdzeniu podpisu kluczem sprawy i zakresu polecenia.
Jedno źródło może udzielić zgody dwa razy w danym kontekście,
kręgu odbiorców i epoce. Na podstawie historii poleceń dla tego
zgłoszenia odmów ponownego udzielenia zgody, jeśli poprzedniej
nie wycofano i nie minął jej termin. Nie sprawdzaj przy tym, czy
została uwzględniona. Odmowa, ponowienie tego samego polecenia
i wycofanie zgody nie zużywają limitu.
Odświeżenie polityki z zachowaniem [warunków epoki](013-whisper-social-signal-exchange/long-lived-rumors.md#participation-terms)
zachowuje zgodę. Zmiana warunków wymaga uprawnionego zamknięcia
fazy i nowej zgody w kolejnej epoce.

Przy obliczeniu uwzględnij zgodę obowiązującą nieprzerwanie od
chwili cięcia do chwili oceny. Przy zatwierdzaniu pary autorytet
projekcji sprawdza wszystkie zmiany od czasu oceny. Utrata
uwzględnionego wkładu lub zgody na jego użycie unieważnia
przygotowany wynik. Jeśli między oceną a zatwierdzeniem wycofano
zgłoszenie w zakresie decyzji i odbiorcy mogą to zobaczyć, wstrzymaj
emisję także wtedy, gdy zgłoszenia nie uwzględniono. Samo dodanie
zgłoszenia ani oczekująca zgoda nie zmieniają podstawy decyzji.
Nie podmieniaj wkładów ani nie licz źródeł ponownie.
Jeśli nie można ustalić kolejności, odrocz decyzję. Luka w historii
nie oznacza braku zgody. Jej wycofanie ani wygaśnięcie nie wycofuje
zgłoszenia i nie zmienia warunku ujawnienia treści.

**Rewizja 1 P112-024.** We wszystkich replikach powiąż [wyznaczoną próbę](112-nymosium/private-threshold-counting.md#opportunity)
z oboma pierwotnymi miejscami na emisję. Wymagaj [kompletnej historii](112-nymosium/private-threshold-counting.md#input-coverage)
do chwili decyzji i [poświadczenia chwili oraz kolejności](112-nymosium/private-threshold-counting.md#commit)
zatwierdzenia pary. Rezerwację wlicz do limitu autorytetu projekcji
i limitu kontekstu. Zachowaj rezerwę dla ADC. Limity jawnego
organu projekcji sprawdzaj wprost. Tylko ADC wymaga [sprawdzania limitów autora bez łączenia jego zgłoszeń](112-nymosium/private-threshold-counting.md#author-quota).
Niezależna polityka ustala dokładny takt albo przewiduje jedno
niejawne losowanie na rundę. Po ostatnim naborze losuje się takty
dla wszystkich zakwalifikowanych zgłoszeń, także wcześniejszych.
Porównaj [nabór na epokę i na rundę](112-nymosium/private-threshold-counting.md#booking-calendar).
Zachowaj cały harmonogram, oba miejsca na emisję i łączne zużycie
limitu epoki między naborami.
Dla każdego możliwego przydziału sprawdź limity, pojemność paczek
przy szczytowym obciążeniu i zapas czasu przed następną rundą.
Przed usunięciem zapisu musi wystarczyć czasu na poświadczenie
(atomowe lub sekwencyjne) i rozliczenie. Właściciel nie może
żądać ponownego losowania. Każdy poświadczony przedział musi się
mieścić w tej samej rundzie i w oknie próby.
Na niezależnej projekcji sprawdź spóźnione poświadczenia,
wielokrotne przerywanie prób
i [brak wymaganego wkładu](112-nymosium/private-threshold-counting.md#contribution).
Po usunięciu zapisów prób sprawdź [niezależny nadzór](112-nymosium/private-threshold-counting.md#availability-review)
nad dostępnością, w tym wykrywanie pominiętych prób i luk w danych.
W [P112-026](112-nymosium/private-reconciliation.md#experiment)
rozlicz każdą zaplanowaną próbę, nawet jeśli nie ogłoszono pary.

W profilu odniesienia po dodatnim wyniku właściciel projekcji ma
obowiązek zatwierdzić parę, o ile miejsce na emisję pozostaje wolne
i nadal wolno uwzględnić zgłoszenia oraz pokazać parę wskazanym
odbiorcom. Sprawdź też ważność pozostałych uprawnień. Ewentualną
swobodę decyzji określ przy dopuszczeniu harmonogramu. Porównaj [zaniechanie obowiązkowej czynności](112-nymosium/private-threshold-counting.md#completion)
z uprawnionym wstrzymaniem emisji i utratą wiadomości. Nadzór nie
powoduje automatycznej publikacji ani dołączenia do pokoju.
Para liczy się w kohorcie raz, choć zajmuje oba miejsca P015,
również po zmianie operatora.
Wymagaj odrębnego zamknięcia rozliczeń koordynacji także w pustej
epoce. Warunki ADC nie powiększają kohorty koordynacji.
Zgodnie z [regułami retencji](112-nymosium/private-threshold-counting.md#retention)
przechowuj osobno zapisy prób, liczniki epoki i trwały zapis pary.
Przed dopuszczeniem obu zastosowań łącznie sprawdź [MV3](112-nymosium/private-threshold-counting.md#joint-inference).
Dodatni wynik koordynacji i ujemny wynik ADC wyznaczają przedział
możliwej liczby źródeł. Sprawdź różne progi przy znanych wcześniej
ograniczeniach oraz osobno dopuszczalną późniejszą epokę. Przy
równych progach bazowych poznamy dokładną liczbę źródeł. Tylko
w pierwotnej epoce wynika z tego również udział źródła autora.
Odrzuć połączenie, jeśli pozwala jednoznacznie ustalić którykolwiek
z tych wcześniej nieznanych, chronionych faktów.

**Proponowane artefakty.** W `whisper-threshold-reached.v3` sprawdź
publiczny zakres, epokę i jej koniec, autorytet projekcji, odwołanie
do polityki, próg, jego identyfikator i rundę decyzji. Ogranicz rozmiar
dowodu osiągnięcia progu w tej rundzie. Powiąż z nim krąg odbiorców,
treść planowanej propozycji i poświadczony przedział czasu
zatwierdzenia. Odbiorca musi móc
sprawdzić offline umocowanie, politykę i wymaganą rundę również
po wygaśnięciu ich ważności. Sam dowód z etapu przygotowania nie
potwierdza zatwierdzenia. Pomiń `sources/distinct-count`,
`basis/record-ids`, znaczniki źródeł i publiczne zobowiązania, które
pozwalają odgadnąć zbiór przez sprawdzanie kolejnych kombinacji.
Zachowaj strukturę `association-room-proposal.v2` tylko przy jawnej
regule wiążącej oba rekordy. Pole `threshold/record-id` wskazuje
ogłoszenie. Nie może wskazywać zgłoszenia źródłowego. Wymagaj
zgodności autorytetu, profilu, kontekstu, epoki i identyfikatora
progu. W H odrzucaj stare i nieznane zestawienia wersji.

**Zalecenia implementacyjne i odbiór.** Wykorzystaj
[reguły pierwszej emisji z P015](015-nym-certificates-and-renewal-baseline.md#h-coordination)
i [podział odpowiedzialności z S011](../60-solutions/011-whisper/011-whisper-impl.md#private-coordination).
W modelu oddziel historyczną parę od bieżącego statusu. Ani odczyt,
ani subskrypcja nie mogą uruchamiać MPC. Uwzględnij tylko
[zachowane próby kontrolne](112-nymosium/hidden-use-counting-experiment.md#execution)
z [HC01–HC08](112-nymosium/hidden-use-counting-experiment.md#coordination-acceptance).

#### 5.2. Zaproszenie do rozmowy w profilu H {#h-invitation}

**P013-COORD-003, propozycja z 2026-12-31.** Społeczność może
zaprosić ludzi na rozmowę o rzece w ramach zaplanowanych spotkań,
nawet jeśli nikt niczego nie zgłosił. Temat, odbiorców, treść
i termin zaproszenia zatwierdzamy niezależnie od zgłoszeń.
Wpływ każdego zgłoszenia na prawdopodobieństwo wysyłki wymaga
[osobnej zgody](013-whisper-social-signal-exchange/long-lived-rumors.md#invitation-permission).
Wybór pozostaje prywatny. Lista zgłoszeń nie służy do wyboru
odbiorców.

Przed dopuszczeniem tej formy zaproszenia publikujemy dla
odbiorców wersję reguły określającą zakres, zasady planowania
terminu, próg i obie wartości prawdopodobieństwa. Wyjaśniamy, że
w danej sprawie jest tylko jedna próba, którą można przerwać.
Każde zaproszenie zawiera ten sam odnośnik do reguły, bez
identyfikatora osoby i bez śledzenia odczytów. Nie ujawniamy
wylosowanego taktu, zastosowanej stawki ani historii zgód.
Zwykłe powiadomienia o pozostałych spotkaniach rozsyłamy zgodnie
z kalendarzem, niezależnie od wyniku próby i bez użycia danych
prywatnych.

**Dopuszczenie i odpowiedzialność.** Przed naborem niezależnie
zatwierdzamy w P013 [podział na grupy spraw](112-nymosium/private-threshold-counting.md#suggestion-booking).
Uwzględniamy także pośrednie powiązania, wcześniejsze zobowiązania
i inne nazwy tych samych spraw. W modelu odniesienia społeczność
może mieć najwyżej dwie grupy w całym planie. Wliczamy także grupy,
których przydziału nie wykorzystano. Podział grupy, zmiana nazwy
ani odnowienie polityki nie przywracają limitu. Odrzucamy późniejszy
wniosek, który łączyłby obie grupy. Dla każdej wybieramy jeden cel.
Pytamy o zgodę tylko na ten cel, niezależnie od tego, czy ktoś
poprosił o przypomnienie. Limit grup obowiązuje tylko w obrębie
tej społeczności. Z góry zapewniamy zasoby dla każdej
możliwej prośby. Wycofanie wniosku nie zmienia przydziału innych.

Za decyzję o zaproszeniu odpowiada organ projekcji. Zapisuje ją
poza parą wpisów P015 i dziennikami członkostwa oraz ujawnień.
Przyjęcie harmonogramu ustala warunki. Dopiero gdy nadejdzie
termin, organ rezerwuje wykonanie.
W zarezerwowanym terminie [prywatne obliczenie w r2](112-nymosium/private-threshold-counting.md#suggestions)
rozstrzyga raz, czy wysłać zaproszenie. Organ projekcji nie
poznaje liczby źródeł ani wyniku porównania z progiem. Jeśli dane
są kompletne, zaproszenie może się pojawić nawet przy zerowej
liczbie uprawnionych źródeł. Zachowujemy procedurę cofania zgody.
Liczymy tylko zgłoszenia, które przez cały czas spełniały warunki.
Gdy mamy komplet danych, ale nie znamy kolejności wycofania zgody
i decyzji, pomijamy to zgłoszenie.
Przy niepewnym upoważnieniu lub niepełnych danych wstrzymujemy
działanie. Paczka ma ten sam rozmiar i format przy wysyłce,
ciszy i przerwaniu. Ponowienie zachowuje tę samą decyzję. Nie powstaje
para z r1, zapewnienie o zgłoszeniach ani wpis w publicznym
liczniku zainteresowania. Utworzenie pokoju i dołączenie do niego
wymagają osobnych uprawnień i zgód. Zaproszenie nie upoważnia do
ujawnienia treści.

W [próbie obserwatora P112-025 r2](112-nymosium/hidden-use-counting-experiment.md#action-observers)
doręcz zaproszenie w 43499, jeżeli zapadła decyzja o wysyłce.
W 43500 i 43501 zablokuj zarówno pierwsze doręczenie, jak
i ponowienie. Organ sprawy poznaje wiadomość tylko wtedy, gdy
ma do niej dostęp jako odbiorca. Przy stałym składzie audytorium
zmień zgodę jednej osoby i oceń, co można z tego wywnioskować.
Zastąpienie jednego autora drugim pozostaje osobną próbą I3.
Przy braku uprawnionych źródeł sprawdź wszystkie dziesięć
wartości z HA01. Gdy doręczenie działa bez zakłóceń, w trzech
próbach zaproszenie trafia do całego audytorium, a w siedmiu
zapada cisza.

W [próbie P112-027](112-nymosium/hidden-use-finite-experiment.md#references)
wyprowadzamy liczby, kolejność, doręczenia i widoki obserwatorów
niezależnie od modelu P112. Przed porównaniem utrwalamy wersję
modelu odniesienia i oceniamy [założenia o użyteczności](112-nymosium/hidden-use-finite-experiment.md#utility).
Osobno uzasadniamy, jak często próg jest osiągany, ile warte
jest trafne zaproszenie i ile kosztuje zbędne. Uwzględniamy koszt
obsługi, utracone doręczenia i dopuszczalną liczbę zbędnych
zaproszeń. Zgodność obliczeń nie rozstrzyga o użyteczności.
Zachowujemy zwykły kalendarz spotkań. Porównujemy brak zaproszeń,
wysyłkę ze stałym prawdopodobieństwem i wysyłkę za każdym razem.
W manifeście kandydata do [P112-029](112-nymosium/hidden-use-protected-experiment.md#routes)
ustalamy obciążenie związane z zaproszeniami, terminy i oczekiwane
straty. W HP04–HP07 porównujemy przebieg bez aktywności odbiorców
z przebiegiem przy pełnym obciążeniu. P104-033 obejmuje niezależną
ocenę zmierzonych kosztów. Badanie z udziałem ludzi wymaga
osobnej decyzji.

| ID | Zadanie | Status | Zależności | Kryteria odbioru |
| --- | --- | --- | --- | --- |
| P013-COORD-001 | Opracować model kontrolny odrzuconej koordynacji w H | todo | [P112-024 r1](112-nymosium/private-threshold-counting.md#design-review), pierwsza emisja P015 i P013-COORD-002 r1 | Właściciele P013, P015 i S011 dostarczają do [P112-027](112-nymosium/hidden-use-counting-experiment.md#execution) niezależne historie syntetyczne. Odtwarzają MV2, wnioskowanie o zgodzie w HC02 i oceny HC08, w tym próby z wynikiem zerowym. Łączą je z P013-ADC-012 w MV3. W P112-018 odnotowują odrzucenie w G1. Pomijają wykonanie emisji pary. |
| P013-COORD-002 | Dostarczyć [model odniesienia dla prywatnej zgody na udział w r1](013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation) | todo | P013-LLR-006, P013-LLR-008, S026, [zakres P015](015-nym-certificates-and-renewal-baseline.md#h-coordination), P112-024 r1 | Właściciele P013 i S011 modelują prywatną kolejność zmian, wspólny limit dwóch jednostek, odmowę bez obciążenia limitu, wyścigi z wycofaniem, wygaśnięcie przy ocenie i zatwierdzeniu, ponowienia i odtwarzanie. Sprawdzają zalew żądań dla tego samego zgłoszenia, wygaśnięcie w obu trybach, widoczne wycofania wpisów uwzględnionych i pominiętych, odświeżenie polityki podczas nieobecności autora i zamknięcie fazy. Sprawdzają zamknięty zbiór organów, wspólną kontrolę, odpytywanie o status sprawy przez odbiorców i brak pary po terminie doręczenia. Osobno oceniają wnioskowanie o zgodzie i o autorstwie. Uwzględniają najwyższą dopuszczalną częstość współwystępowania zgód, pewność wniosku z pojedynczej obserwacji oraz próby z identycznym wynikiem. Do P013-COORD-001 dostarczają tylko historie kontrolne. W P112-027 sprawdzają wspólne mechanizmy w zakresie wykorzystanym w r2. Wyprowadzają [wyniki HI01 i HC](112-nymosium/hidden-use-counting-experiment.md#participation-review) dla obu sprawdzeń zgody, również przy rozdzieleniu organów, I2, I3, korekcie i kasowaniu danych. Z właścicielami P112-017 i P112-018 sprawdzają widoki poszczególnych ról. Zadanie nie uprawnia do użycia klucza w działającym systemie. |
| P013-COORD-003 | [Neutralne zaproszenie](#h-invitation) w H | todo | Kolejność i limity P013-COORD-002, [P112-024 r2 zamrożona w P112-028](112-nymosium/private-threshold-counting.md#suggestion-review), P015 i S011 | Przed porównaniem utrwalić wersję [niezależnego modelu zaproszeń dla P112-027](112-nymosium/hidden-use-finite-experiment.md#references). Wyprowadzić wyniki dla [HA01–HA03 i HA06–HA08](112-nymosium/hidden-use-counting-experiment.md#action-tests). Dla zaproszeń wyprowadzić [MS01 i MS03–MS07](112-nymosium/private-threshold-counting.md#suggestion-tests) z pominięciem prób dotyczących próśb o przypomnienie. Sprawdzić limit grup, niezależność przydziałów, zerową wagę, I3, wygaśnięcie zgody, obie kolejności wycofania i zatwierdzenia, niepewną kolejność, stałą treść i odnośnik do reguły, zatwierdzoną ciszę, jedną decyzję dla wszystkich replik, zwykłe spotkania i osobną zgodę na dołączenie do pokoju. Wyprowadzić [stawki po korekcie w HA02](112-nymosium/hidden-use-counting-experiment.md#action-cuts) i sprawdzić ostatnie doręczenie w 43499. Porównać widoki operatora z prawem odbioru i bez niego. Odrzucić emisję pary z r1 i przypisanie zainteresowania na podstawie zaproszenia. Ustalić osobno obciążenie dla zaproszeń (I) w HP04–HP07 w P112-029. |

### 6. Jawna bramka zgody {#6-explicit-consent-gate}

Przekroczenie progu może uzasadniać pokój następnego etapu, ale nie niejawne dołączenie.

Człowiek musi dobrowolnie wyrazić zgodę w chwili, gdy:

- ujawnia się więcej informacji,
- tożsamości są korelowane bardziej bezpośrednio,
- lub następuje dołączenie do dedykowanego pokoju.

## Dystrybucja i lokalne przechowywanie {#distribution-and-local-storage}

Pogłoska jest artefaktem treści; sposób dotarcia do odbiorców jest osobną kwestią.
Proposal zamraża dwa równorzędne mechanizmy dystrybucji i jedną regułę lokalnego
przechowywania.

### Agora jako jedna z powierzchni dystrybucji {#agora-as-one-distribution-surface}

Pogłoska MOŻE zostać opublikowana jako pełnoprawny rekord Agory (proposal 035), z:

- `record/kind = "whisper"`,
- `content/schema = "whisper-signal.v1"`,
- `author/participant-id` przenoszącym `rumor/nym` jako tożsamość
  `nym:did:key:...` (proposal 035 §2, inwariant 9),
- `author/nym-proof` przenoszącym w pierwszej kolejności inline materiał
  `nym-certificate.v1` wystarczający do weryfikacji bieżącego nymu bez zdalnego
  wyszukiwania oraz opcjonalne referencje do dłuższego rodowodu, audytu lub historii reputacji,
- `signature` koperty wytworzonym kluczem prywatnym nymu,
- przyjęciem dopuszczonym przez bramkę poświadczeń (proposal 041), która przyjmuje
  certyfikat nymu jako artefakt poświadczenia w skonfigurowanym trybie ingestu tematu.

Gdy pogłoska podróżuje przez Agorę, tożsamość, autorstwo, czas, kanoniczny identyfikator
rekordu i podpis znajdują się w **kopercie**, a nie w ciele treści `whisper-signal.v1`.
Odpowiada to uzgodnieniu granicy koperta–treść zastosowanemu do `resource-opinion.v1`
w proposalu 026 §2.

| Odpowiedzialność | Miejsce |
|---|---|
| pseudonimowa tożsamość autora | koperta `author/participant-id` = `nym:did:key:...` |
| powiązanie autoryzacji nymu | koperta `author/nym-proof` z materiałem certyfikatu preferującym inline i opcjonalnymi referencjami |
| czas autorstwa | koperta `authored/at` |
| kanoniczny identyfikator sygnału | koperta `record/id` |
| podpis kanonicznych bajtów | koperta `signature` (Ed25519 kluczem nymu) |
| routing tematu | koperta `topic/key` (konwencjonalnie `ai.orbiplex.whispers/<topic-class>` dla pogłosek publicznych/federacyjnych; `private/<name>` dla artefaktów wyłącznie bezpośrednich INAC, których Agora nigdy nie może przenosić) |
| semantyka pogłoski | ciało treści walidowane przez `whisper-signal.v1` |

Dystrybucja przez Agorę jest odpowiednia, gdy:

- `disclosure/scope` pogłoski to `federation-scoped`, `cross-federation`
  lub `public-aggregate-only`,
- autor chce adresowalnej obecności w indeksie podmiotów pod publicznym tematem,
- polityki ingestu operatorów relayów (proposal 041 §4–§5) odpowiadają ryzyku
  i wymaganiom routingu pogłoski.

Przy ujawnieniu `cross-federation` jednym z lokalnych wejść admisji może być
`alliance-policy.v1` z Proposala 079. Nie zastępuje ona własnych kontroli Whisper
dotyczących autora, ujawnienia, redakcji ani publikacji i nie przenosi autorytetu
Seed Directory ani Agory.

Dystrybucja przez Agorę NIE jest odpowiednia dla pogłosek o `disclosure/scope` równym `private-correlation`; POWINNY one podróżować w bezpośredniej
wymianie między węzłami.

Jest to celowo **POWINNO, a nie MUSI**. W publicznych wdrożeniach Agory semantyka
`private-correlation` jest niezgodna z właściwościami publikacji Agory (publiczne
wyliczanie tematów, obecność w indeksie podmiotów, digest tematu), dlatego takie
wdrożenie POWINNO odmawiać ingestu tych pogłosek. Zamknięta/wewnątrzorganizacyjna
federacja (np. wdrożenie firmowe z uwierzytelnionym, niepublicznym relayem Agory
pod własną polityką ingestu) MOŻE przenosić pogłoski `private-correlation`
wewnętrznie, ponieważ powierzchnia ekspozycji relaya jest już zawężona do
organizacji. Reguła dotyczy zatem semantyki ujawnienia, nie mechanicznie koperty
`agora-record.v1` – ufamy operatorom niepublicznych federacji w tej decyzji.

### Bezpośrednia wymiana między węzłami jako druga powierzchnia dystrybucji {#direct-node-to-node-exchange-as-the-second-distribution-surface}

Pogłoska MOŻE podróżować bezpośrednio między uczestniczącymi węzłami, bez relaya
Agory. **Format sieciowy pozostaje tą samą kopertą `agora-record.v1`**, więc
kanonikalizacja, reguły podpisu i samodzielna weryfikacja są identyczne;
różnią się tylko transport i zakres adresowalności:

- transport: uwierzytelniony kanał między węzłami realizowany przez capability
  prywatności wyjścia (zob. niżej "Granica transportu"),
- zakres: zbiór odbiorców wynika z bezpośredniego wyboru węzłów lub rejestracji
  zainteresowania (`whisper-interest.v1`), nie z subskrypcji tematu publicznego,
- retencja: podlega lokalnej polityce Memarium każdego odbiorcy; nie istnieje
  wspólne podłoże egzekwujące jednolitą retencję u wszystkich odbiorców.

Wymiana bezpośrednia jest odpowiednia, gdy:

- `disclosure/scope = "private-correlation"`,
- routing wymaga anonimowości z `hard-fail`, a żaden relay Agory jej nie gwarantuje,
- pogłoska jest wczesną sondą wzorca i nie przekroczyła jeszcze progu
  uzasadniającego trwałą obecność publiczną.

### Bezpośrednie kopie publicznych pogłosek {#f2f-whisper}

W [P042-F2F-003/004](042-inter-node-artifact-channel.md#f2f-tracker)
użyj rekordu dopuszczonego do ujawnienia wraz z dowodami potrzebnymi do
weryfikacji. Zachowaj rozróżnienie między publicznym sygnałem a jawną
publikacją `public-gossip`. Nie upubliczniaj w tym celu prywatnego sygnału.
Jeszcze przed zaoferowaniem kopii sprawdź krąg odbiorców, zgodę autora
i wymogi anonimowości. Bezpośrednie doręczenie może ujawnić związek
węzła z nymem.
W F2F08 i F2F10 sprawdź [zgodę na przekazanie](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
każdemu nowemu kręgowi odbiorców. Obciąż limit uwierzytelnionego
kontaktu przekazującego kopię. Zwrot deponentowi nie daje nowej
zgody na ujawnienie ani nie tworzy nowego źródła.
Przed dodaniem INAC zastosuj [reguły wyboru planu P042](042-inter-node-artifact-channel/f2f-admission-baseline.md#plans).
W F2F01 odrzuć wysyłkę do znajomego bez klasyfikacji. W F2F10 zakaz
ujawnienia wyklucza nawet zapytanie o obsługę takiej kopii.

W [F2F08 i F2F10](042-inter-node-artifact-channel.md#f2f-acceptance)
usuń duplikaty przed zastosowaniem reguły liczenia źródeł w kontekście.
Kolejna droga dostarczenia nie dodaje źródła. Nie sumuj wyników z różnych
kręgów odbiorców ani epok. Ponowne dostarczenie nie przywraca wycofanego
wpływu. Zachowaj odrębną ścieżkę prywatnej wymiany PEX.

### Odkrywanie zainteresowań i ograniczone prywatne rozpowszechnianie {#interest-discovery-and-bounded-private-dissemination}

Dla pogłosek `private-correlation` zainteresowanie tematem odkryte przez Agorę
stanowi **kwalifikowalność, nie uprawnienie do dostarczenia**.

Rekord zainteresowania tematem Agory może wskazywać, że węzeł chce i potrafi
odbierać prywatne pogłoski danej klasy tematu przez INAC lub inną dopuszczalną
ścieżkę prywatnej wymiany. NIE MOŻE oznaczać obowiązku dostarczenia mu każdej
pasującej prywatnej pogłoski. Węzeł źródłowy odpowiada tylko za **ograniczone
początkowe rozpowszechnienie** zgodnie z lokalną polityką wyjścia.

Węzeł wybierający odbiorców prywatnej pogłoski POWINIEN wybrać mały, ograniczony
polityką zbiór, korzystając z kryteriów takich jak:

- zgodność klasy tematu,
- akceptowany `disclosure/scope`,
- obsługa prywatnego transportu,
- lokalny budżet wyjścia,
- zadeklarowana pojemność przyjęć,
- poziom zapewnień węzła lub operatora,
- różnorodność federacji, jurysdykcji, klasy operatora lub przedziału reputacji,
- deterministyczne próbkowanie epok, aby popularne tematy nie trafiały zawsze
  do tych samych odbiorców.

Szerszą świadomość POWINNO się osiągać przez progowane artefakty zagregowane
oraz kontynuację bramkowaną zgodą, nie przez rozsyłanie surowych prywatnych sygnałów.
Milion węzłów wyrażających ogólne zainteresowanie popularnym tematem nie tworzy
zatem obowiązku dostarczenia miliona komunikatów.

### Redystrybucja wspomagana przez posiadacza {#holder-assisted-redistribution}

Węzeł, który odbiera i przechowuje prywatną pogłoskę, MOŻE później działać jako
dodatkowy posiadacz i redystrybutor, ale tylko gdy spełnione są wszystkie warunki:

- podpisana pogłoska i lokalna polityka Memarium pozwalają na przekazywanie
  lub ponowne dostarczenie z przechowania,
- operator odbiorcy jawnie włącza dostępność posiadacza dla właściwej klasy pogłosek,
- węzeł publikuje w Agorze wyłącznie ograniczony sygnał dostępności, nie samą
  prywatną pogłoskę,
- węzeł egzekwuje te same ograniczenia ujawnienia, routingu, budżetu, zgody
  i audytu, które obowiązywały węzeł źródłowy.

Sygnał dostępności posiadacza jest wskazówką odkrywania, a nie publiczną kopią-cieniem
pogłoski. POWINIEN unikać surowego `signal/text`, surowych słów kluczowych, czasów
właściwych dla sprawy i innych metadanych umożliwiających rekonstrukcję. Bezpieczny
kształt v1 powinien zawierać raczej:

- klasę tematu lub zgrubną rodzinę tematów,
- akceptowany profil prywatnego transportu,
- zakres ujawnienia akceptowany przez posiadacza,
- limity pojemności i tempa,
- klasę zapewnień / relaya / świadka,
- opcjonalny nieprzezroczysty token dostępności do korelacji z bezpośrednią kontynuacją.

Publikacja dostępności posiadacza prywatnej pogłoski sama jest aktem ujawnienia.
Publiczne wdrożenia Agory POWINNY traktować dostępność posiadacza konkretnego
sygnału jako wrażliwą i mogą odmówić, jeśli nie jest dostatecznie zgrubna,
opóźniona, progowana lub jawnie autoryzowana polityką pogłoski. Zamknięte /
wewnątrzorganizacyjne federacje MOGĄ używać dokładniejszych beaconów dostępności,
gdy ich polityki wejścia i widoczności czynią tę ekspozycję dopuszczalną.

Redystrybucja wspomagana przez posiadacza nie wymaga rekordu dostępności w Agorze.
Zaufany węzeł MOŻE skontaktować się bezpośrednio z peerem przez INAC i zaoferować
transfer prywatnej pogłoski z ograniczoną wskazówką tematu, np. "mam prywatną
pogłoskę dla klasy tematu X w zakresie ujawnienia Y". Peer MOŻE następnie zażądać
artefaktu, zignorować ofertę lub poprosić o przegląd operatora przed żądaniem.

Ścieżka oferta/żądanie/transfer jest niezależna od pochodzenia pogłoski:
przechowywana pogłoska mogła powstać lokalnie, przyjść bezpośrednio lub przez
zaufany relay, zostać przywrócona z pieczy Memarium albo uzyskana od późniejszego
posiadacza. Istotne są podpisany artefakt, jego polityka przekazywania, lokalna
polityka posiadacza i polityka przyjęć odbiorcy.

Polityką decyzji odbiorcy MOŻE być:

- **polityka domyślna** – deterministyczne lokalne reguły automatycznie żądają
  oferowanej pogłoski lub odmawiają,
- **zgoda operatora** – węzeł powiadamia operatora i żąda dopiero po jawnej zgodzie,
- **automatyzacja doradcza** – lokalny model doradczy przez Inquirium ocenia ofertę
  względem polityki i zaleca lub uruchamia żądanie, podlegając skonfigurowanym
  limitom autonomii i rejestrowaniu audytowemu.

Sama oferta NIE MOŻE zawierać surowego `signal/text`, surowych słów kluczowych ani
innych metadanych umożliwiających rekonstrukcję. Nie powinna być bardziej szczegółowa,
niż wymaga minimum potrzebne peerowi do decyzji o zażądaniu artefaktu.

Ta sama pogłoska MOŻE z czasem przechodzić między powierzchniami dystrybucji:
to, co zaczęło się jako wymiana bezpośrednia między węzłami, a potem przekroczyło
próg (§5), MOŻE zostać ponownie opublikowane w Agorze jako `whisper-durable`
(rodzaj rekordu zarejestrowany w proposalu 035 §3), z przejściem bramkowanym
jawnym krokiem zgody (§6).

### Memarium jako magazyn lokalny {#memarium-as-local-storage}

Niezależnie od powierzchni dystrybucji **lokalnym magazynem pogłoski** – zarówno
własnej, jak i odebranej – jest Memarium węzła (proposal 036). Memarium przechowuje:

- podpisaną kopertę `agora-record.v1` bez zmiany bajtów (requirements-014
  NFR-004), tak aby pogłoska pozostawała weryfikowalna i możliwa do ponownego
  wysłania niezależnie od tego, czy najpierw podróżowała przez Agorę, czy bezpośrednio,
- ślad działań cyklu życia pogłoski (szkic, redakcja, zgoda, publikacja,
  przekazanie, zliczanie zainteresowań, wykrycie progu),
- polityki prywatności określające, czy pogłoskę można odtworzyć, przekazać
  lub ujawnić poza węzłem.

Memarium jest autorytatywnym lokalnym archiwum; Agora (jeśli używana) jest
replikowaną powierzchnią publikacji. Pogłoska nigdy niezapisana w Memarium nie
istniała z perspektywy lokalnego węzła. Pogłoska zapisana w Memarium pozostaje
odtwarzalna dla przepływu ponownego dostarczenia z przechowania (proposal 040),
zależnie od bieżącej polityki retencji i ujawnienia węzła; zgoda autora i bieżąca
polityka ingestu odbierającego relaya zachowują moc przy każdym ponownym wysłaniu.

#### Wspólne archiwum publiczne {#shared-public-archive}

P013-ARCHIVE-001 odpowiada za jednego konsumenta wszystkich dopuszczonych
publicznych pogłosek przyjętych przez lokalną Agorę. Działa bez uczestnika
i sesji autora. Subskrypcja jedynie budzi konsumenta. W każdym okresowym
przebiegu S020 konsument wykrywa też tematy utworzone po starcie dzięki
[portowi P035 z wykazanym pokryciem](035-agora-topic-addressed-record-relay.md#covered-local-admission-feed).
Pracuje rotacyjnie nad tematami, w ograniczonych porcjach i czasie wyznaczonym
przez harmonogram. Przerwaną stronę wznawia po ostatnim trwale rozliczonym
ciągłym fragmencie. Jeśli nie może kontynuować, zgłasza niepełne pokrycie
i odmowę właściciela. Nie naprawia luki celowanym zapytaniem sieciowym.
Decyzja operatora o odłączeniu w zatrzymanej instalacji według P035
trwale kończy to podłączenie. Zachować ostatni uzasadniony kursor
i zgłaszać niepełne pokrycie także po odzyskaniu pojemności relaya.

Właściciel instalacji jawnie podłącza źródło P035. Przygotowanie wymaga
osobnej, aktualnej decyzji dla zarejestrowanego źródła i chronionych
katalogów archiwum oraz zarządcy. Katalogi muszą być rozłączne ze sobą
oraz z danymi modułu, całym profilem uczestników, sąsiednim katalogiem
aktywacji i ewentualnym katalogiem klucza P007. Przy przygotowaniu i starcie
po rozwiązaniu dowiązań trzeba wykluczyć zagnieżdżenie w obu kierunkach.
Przez cały okres uprawnienia obowiązują tak ustalone ścieżki archiwum
i zarządcy. Zarządca instalacji zapewnia stabilność i ochronę ich katalogów
nadrzędnych.

Przed zajęciem blokady zapisu zatrzymanego relaya zarządca sprawdza
rozwiązane ścieżki i rodzaj żądanej operacji. Porównuje oba kanoniczne
katalogi, przydział zarejestrowanego relaya, generację źródła, kolekcję
i liczbę zarezerwowanych miejsc z niezależnym wyborem. Dopuszcza krótszy
termin. Utworzenie i wznowienie wymagają osobnych zgód. Po przeglądzie
host ponownie sprawdza przypisanie. Odmowa lub zmiana przypisania na tej
granicy pozostawia oba katalogi i źródło bez zmian. Przed każdym
sprawdzeniem aktualności decyzji i po nim host sprawdza też nadzór
i termin. Po rozpoczęciu zapisów przerwanie może pozostawić zainstalowaną
kolekcję lub zatwierdzone podłączenie.

Przy zatrzymanym relayu przed utworzeniem kolekcji trzeba sprawdzić
ciągłość zachowanych pozycji i pojemność.
Przed podłączeniem źródła zarządca pieczętuje instalację i inicjuje kursor.
Przerwane podłączenie można dokończyć tylko dla tej samej zapieczętowanej
instalacji z nienaruszoną historią członkostwa i początkowym kursorem.
Po zapisaniu postępu wymagana jest pierwotna rezerwacja. Przy braku
pieczęci lub kursora należy zachować stan do wyjaśnienia. Przygotowanie
nie uprawnia do uruchomienia zadania.

W instalacji uczestników inspekcja źródła, przygotowanie przy zatrzymanym
relayu i uruchomienie wymagają [zarządcy instalacji P007](007-pod-identity-and-tenancy-model.md#local-ownership-and-role-selection).
Każda decyzja dotyczy bieżącego uruchomienia daemona. Zarządca sprawdza
ostateczną konfigurację hosta wraz z archiwum wybranym dla tej instalacji.
Przy każdym restarcie ustala to powiązanie na podstawie własnej,
niezależnej ewidencji. Proponowany plik startowy nie może ustanowić
ani zmienić tego powiązania.

Gdy jeden zarządca zatwierdza tę parę, decyzja musi obowiązywać aż do
łącznego przekazania daemona, nadzoru i kontroli archiwum. Otwarcie hosta
z zatrzymanym relayem jest krokiem pośrednim. Sprawdzać decyzję przed
inspekcją, przy każdej kontroli uprawnień podczas tworzenia i wznawiania
oraz przed dopuszczeniem do pracy i po nim. Obowiązuje najwcześniejszy
z właściwych terminów. Po wygaśnięciu lub cofnięciu decyzji nie wydawać
uchwytów. Zapis mógł już się zakończyć. Przed wznowieniem osobno sprawdzić
stan przerwanego przyłączenia.

Po przekazaniu uchwytów termin otwarcia przestaje obowiązywać.
Zarówno nadzór, jak i osobne uprawnienie do archiwizacji muszą pozostać aktywne.
Utrata któregokolwiek lub rozpoczęcie zamykania daemona blokuje dalsze
odczyty, zapisy i zwalnianie pozycji przy najbliższej kontroli, także
w już otwartym widoku. Restart wymaga
nowego dopuszczenia nawet przy zachowaniu tożsamości i kluczy.
Nadzór działa również bez zarejestrowanych uczestników i sesji przeglądarki.

Przed włączeniem zadania do harmonogramu i w każdym przebiegu host
sprawdza istniejący kursor, historię członkostwa P036 i pokrycie
inwentarza dla wskazanego konsumenta.
Sprawdza instancję relaya i rezerwację miejsc w tym samym obrazie bazy
co zwolnione pozycje. Zwolnienie pozycji przed trwałym zapisem postępu
blokuje przebieg. Zaległości ani utrata odpowiedzi na potwierdzenie nie
muszą blokować startu. Przy starcie host nie tworzy zastępczego kursora,
nie przesuwa go i nie potwierdza zwolnienia pozycji.

Sukces uruchomienia S020 dotyczy jednego ograniczonego przebiegu.
Wynik podaje, czy w inwentarzu odczytanym na początku tego przebiegu
pozostały pozycje oczekujące na zwolnienie, także w innych tematach.
Nieudany przebieg nie potwierdza pokrycia. Wcześniejszy sukces nie
rozstrzyga późniejszej luki. Z wyniku nie można wnioskować o późniejszych
przyjęciach ani o bieżącej dostępności konkretnego rekordu.
Wynik pomija liczniki, nazwy tematów i kursory.

Tylko ten konsument zapisuje do [wspólnej kolekcji P036](036-memarium.md#shared-public-archive-producer).
Przy tych samych publicznych danych, polityce, zegarze i stanie funkcja
`public_archive_binding` daje ten sam wynik dla rekordów własnych i odebranych.
Zachowuje podpisane publiczne dane pochodzenia. Nie otrzymuje lokalnego źródła
przyjęcia, prywatnego przebiegu autorstwa ani kursora. Lokalne dane dostawy
pozostają poza wspólnym członkostwem. Każdą przyjętą publiczną kopertę
`agora-record.v1` zachowujemy bajt w bajt, również wcześniejsze wypowiedzi
i odwołania poparcia. Pomijamy szkice, prywatne wiadomości, odmowy
i zgłoszenia oczekujące na przyjęcie. P013-PA-003 może jedynie
odczytywać lokalne obserwacje cyklu życia. Nie dopisuje ani nie naprawia
brakującej koperty. Zapamiętanie, odmowa, brak wyboru i zapomnienie pozostawiają
wspólne archiwum bez zmian.

B24 wymaga lokalnej publikacji v2 na profilu v4 i rzeczywistego odbioru v5
na profilu v6 z drugiego węzła przez nazwaną publikację AD na tym relayu
SQLite, w tym oryginału, sprostowania i odwołania poparcia. Zakwalifikowany
transport służy tu jako narzędzie próby. Powtórzyć bez lokalnych autorów,
przy wstrzymanym konsumencie, późnym utworzeniu tematu, restarcie i odbudowie.
Porównać całe wspólne ślady dla tego samego dokumentu przy obu pochodzeniach,
łącznie z historią wycofań. Wykazać, że przy wstrzymanym konsumencie ścieżka
autora nie zapisuje. Zachowane potwierdzenia Agory mogą nadal sugerować
lokalne autorstwo na węźle z jednym uczestnikiem. Przy zapominaniu pokazać
to ograniczenie. B23 i B24 nie dowodzą usunięcia ani nierozróżnialności
tych potwierdzeń.

#### Prywatna pamięć autorstwa {#private-authorship-memory}

P013-PA-003 odpowiada za usuwalną referencję dla DFR-003. To jedyne
prywatne powiązanie dopuszczonego uczestnika z pogłoską w archiwum na
potrzeby tego widoku. Nie uprawnia do podpisania, sprostowania, odwołania
poparcia ani ponowienia. Przed wysłaniem zapieczętować w partycji
uczestnika faktyczny wybór `remember` lub `decline` związany z nieprzezroczystą
intencją. Umożliwić dyskretną rezygnację. Przy braku wyboru nie odtwarzać
go z wartości domyślnej, ponowienia ani podpisu. Wybór pozostaje poza
Agorą, AD i dokumentem autora.

Dla `remember` przed zapisem pierwszej próby zarezerwować miejsce na
prywatną referencję i jej późniejszy znacznik zapomnienia. Przy braku
miejsca odmówić przed wysyłką i umożliwić ponowny, jawny wybór `decline`
bez użycia tej puli. Rezerwacja nie nadaje uprawnień, nie przesądza
o wyborze i nie rozpoczyna retencji. Ponowienie może użyć tego samego
miejsca do końca pierwotnego okna uzgadniania. Przed wysyłką sprawdzić
rezerwację ponownie. Jej brak blokuje wysyłkę i utworzenie referencji.
Po awarii przed utrwaleniem intencji pozostaje co najwyżej pusta rezerwacja,
która wygasa wraz z oknem również bez sesji Vaulta.

Czas pochodzi z pierwszego potwierdzenia [lokalnego commitu SQLite](035-agora-topic-addressed-record-relay.md#guarded-local-sqlite-publication)
przypisanego do intencji. Referencja zawiera wyłącznie zapieczętowane
`record/id`, `recorded/at`, `retain/until` i `retention/decision-ref`.
Bez kopii etykiety, tekstu, nyma, certyfikatu, miejsc, transportu i danych
podpisu. Cykl życia wiąże usuwalna, zapieczętowana decyzja według
[reguły P036](036-memarium.md#removable-authorship-decision).
Do wyszukiwania i tłumienia odtworzenia stosować odrębne domeny i sekret
Vaulta uczestnika. Klucz hosta przy znaczniku ciągłości nie może indeksować
publicznych identyfikatorów. Rotacja zachowuje ciągłość znaczników albo
wstrzymuje uzgadnianie.

Po restarcie odczytać zamrożoną intencję, wybór, pierwsze dokładne
potwierdzenie, cykl lokalnego rekordu i znacznik zapomnienia. Wykluczyć
podpis, zdalne pobranie, ponowną wysyłkę i zapis do archiwum.
Wyłącznie przy `remember` ponownie sprawdzić w serializowanym zapisie
uprawnienie, termin, ten sam obecny cykl życia, brak znacznika i ważność
decyzji. Dopuścić najwyżej jedną referencję na uczestnika i rekord.
Dyspozycję usunąć po rozstrzygnięciu, zapomnieniu lub zamknięciu okna,
najpóźniej z nagrobkiem P015. Spóźnione potwierdzenie ani zapis w archiwum
nie otwierają ponownie okna.

Także po restarcie pokazać publikację i pamiętanie osobno.
Niepotwierdzony commit pozostaje nieustalony. Przy potwierdzonej
publikacji oczekującej na zapis podać termin uzgodnienia. Chwilowy brak
dostępu wstrzymuje odczyt bez zatrzymania zegara. Przy sukcesie podać
faktyczny termin. Definitywne zamknięcie okna bez referencji oznacza
niepowodzenie tylko przy potwierdzonym przyjęciu i oczekującej
dyspozycji zapamiętania. Rozstrzygać je pod tą samą serializacją co zapis.
Dla nieobecnej osoby przechować prywatne powiadomienie bez akcji do
potwierdzenia lub najwyżej 24 godziny od zamknięcia. Bez treści, nyma,
identyfikatorów i odsyłaczy. Brak dostępu do stanu nie dowodzi porażki.

Przy zapomnieniu, wygaśnięciu lub potwierdzonym końcu rekordu atomowo
zamknąć dostęp i wszystkie drogi odtworzenia. Przy przyjęciu operacji
zarezerwować miejsce na prywatny znacznik aż do końca ostatniego okna
uzgodnienia i nieprzezroczysty uchwyt sprzątania działający przy
zablokowanym Vaulcie. Po wygaśnięciu znacznika nadal odrzucać dawne
operacje. Usunąć powiązanie, cykl, dyspozycje, historię decyzji, indeksy
i pochodne. Sprawdzić fizyczne usunięcie z aktywnego magazynu, plików
pomocniczych i tymczasowych. W SQLite nadpisać usuwane komórki, domknąć
odczyty i usunąć tymczasowe dzienniki. W trybie WAL wykonać checkpoint
i skrócić WAL. Po utrwaleniu autoryzowanej decyzji o usunięciu właściciel
nie może udostępnić wpisu nawet po awarii lub zablokowaniu commitu SQL.
Do czasu utrwalenia dokładnego stanu końcowego pokazywać trwające usuwanie.
Wznowić je przed udostępnieniem partycji bez ponownej decyzji człowieka.
Przy niespójności stanu odzyskiwania odmówić dostępu. Czytelnik, który
otworzył wcześniejszą migawkę, może zachować jej bajty do końca odczytu.

Instalacja może obsługiwać nieprzezroczyste uchwyty sprzątania bez
otwierania Vaulta uczestnika. Terminy chronić również poza Vaultem.
Uwierzytelnić harmonogram względem instalacji, partycji i dokładnego
inwentarza. Brak lub niezgodność harmonogramu wyklucza usuwanie.
Przed udostępnieniem referencji sprawdzić jej zapieczętowany termin,
nawet gdy sprzątanie jest opóźnione. Otwarcie harmonogramu nie
uprawnia do odczytu treści ani do nowej decyzji o retencji.

Uzgadnianie wymaga osobnego lokalnego uprawnienia P024
`whisper.participant.memory-reconcile` z celem `settle-own-local-memory`
u odbiorcy prywatnej pamięci. Zaufany interfejs uczestnika może zlecić
`reconcile` po uzyskaniu wyniku publikacji i po powrocie w pierwotnym
oknie. Stosować rodzinę poleceń i wyników opisaną poniżej dla strony.
Wiązać uchwyt i rewizję pracy, skrót podpisanych bajtów i miejsce jak
w [poleceniu lokalnym](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#participant-local-publication-commands).
Wymagać aktualnej dzierżawy interaktywnej. Tylko nadzorca dostarcza
zgodny profil, bieżącą politykę i uprawniony lokalny odczyt archiwum.
Uzgadniać zapisany wybór pod blokadą P015 także po zatrzymaniu wysyłek.
Nie zmieniać wyboru, nie kontaktować się z relayem, nie zużywać próby
wysyłki ani nie wywodzić dostępu do pamięci z prawa publikacji lub obserwacji.

Zwrócić wynikową rewizję pracy i jeden prywatny wynik uzgodnienia.
`awaiting-receipt` wymaga osobnego sprawdzenia przyjęcia. `awaiting-archive`
zawiera `reconcile/until`, a `remembered` zawiera `retain/until`.
`no-request` oznacza brak czynnej dyspozycji i powiązania.
`closed` oznacza blokadę odtworzenia. Żaden z tych stanów nie orzeka
niepowodzenia publikacji. Utrata dostępu wstrzymuje wydanie wyniku.
Po utracie odpowiedzi odświeżyć wybór pracy i ponowić uzgodnienie
na podstawie zachowanego potwierdzenia.

Przy powrocie do potwierdzonego przyjęcia lokalnego nadzorca może
przed logowaniem dopuścić ten osobny cel i przypiąć zainstalowane
archiwum. Bierny odczyt rozróżnia oczekiwanie na wspólny rekord
i gotowość do wykonania zapisanej dyspozycji po nadejściu rekordu.
Podczas oczekiwania pokazać pierwotny termin uzgodnienia. Po nadejściu
rekordu udostępnić jednorazową czynność tylko do wcześniejszego z dwóch
terminów (uzgodnienia i pierwszej retencji według zastosowanej polityki).
Ten drugi wyliczyć od pierwotnego przyjęcia bez tworzenia decyzji.
Pokazać wcześniejszy termin. Dla istniejącej referencji uwzględnić jej
zapisany termin i obowiązujące skrócenie. Po upływie prywatnej retencji
nadal pokazywać potwierdzenie przyjęcia bez czynności zapisu, również
przed sprzątaniem. Sam odczyt nie potwierdza usunięcia ani trwałej
blokady odtworzenia. Wykonać tę samą komendę z pierwotnym
uprawnieniem i ponownie sprawdzić aktualną politykę retencji. Formularz
nie przyjmuje wyboru pamiętania. Przy zapisanej referencji pokazać jej
własny termin retencji. Niedostępność czytnika archiwum może ukryć
prywatny wynik bez zmiany zapisanego potwierdzenia. Nowa sesja z samym
uprawnieniem obserwacji nie ujawnia stanu pamiętania.

Przygotować prywatny widok poza blokadami właścicieli. Przed jego
wydaniem ponownie sprawdzić pierwotną sesję, generację uprawnienia,
dzierżawę, rewizję pracy i zastosowaną politykę retencji. Pod blokadą
partycji uczestnika odczytać bieżący wynik pamiętania i dokładny termin.
Przy oczekiwaniu na zapis i przy zachowanej referencji sprawdzić również
cykl życia wspólnego rekordu. Zapomnienie lub przedłużenie referencji
może zmienić wynik przy tej samej rewizji pracy. Wstrzymać wydanie
nieaktualnego widoku i wymagać ponownego wyboru pracy. Sama kontrola
nie rozlicza wyboru, nie tworzy referencji po nadejściu rekordu do
archiwum i nie cofa wykonanej czynności.

Przed zapisem oczekującej zmiany limitu sprawdzić wszystkie partycje,
także wycofane. Numery zablokowanych pozycji w katalogu podać wyłącznie
zarządcy. Po nieudanej kontroli zachować poprzednią politykę. Awaria po
zapisie wymaga wznowienia dokładnie tej samej zmiany.

Najpierw zapisać zweryfikowane podpisane potwierdzenie lokalne w P015.
Dla zapisanej dyspozycji pamiętania oznaczyć następnie prywatną rezerwację
pod blokadą partycji na potrzeby rozliczenia terminu. W razie błędu
potwierdzenie i nierozliczona dyspozycja oznaczają nieustalony wynik
pamiętania. Przy powrocie uzgodnić go z potwierdzenia w pierwotnym
terminie. Awaria prywatnego magazynu nie ukrywa przyjęcia. Sama rezerwacja sprzed aktualizacji
nie potwierdza przyjęcia. Utworzenie referencji, blokada odtworzenia
i zamknięcie okna zużywają ten sam slot. W chwili zamknięcia tylko
nierozliczona rezerwacja z potwierdzeniem powoduje powiadomienie
o niepowodzeniu. Usunąć jej znacznik. Opóźnione sprzątanie liczy czas
od pierwotnego końca okna także przy zablokowanym kluczu uczestnika.

Łączyć niepowodzenia w jeden prywatny komunikat, dopóki choć jedno
niepotwierdzone przez uczestnika zdarzenie ma mniej niż 24 godziny.
Nie zwracać liczby, rekordu, czasu ani uchwytu pracy. Przy aktywnej
dzierżawie odblokowanego uczestnika `whisper.participant.memory-notice`
pozwala odczytać komunikat przez `notice` bez dostępu do archiwum.
Tylko odpowiedź dodatnia zawiera nieprzezroczyste `notice/binding`
bieżącej sesji i generacji. `whisper.participant.memory-acknowledge`
uprawnia do potwierdzenia przez `acknowledge` wyłącznie tej generacji.
Po utracie odpowiedzi lub dezaktualizacji wiązania powtórzyć odczyt.
Żadne z poleceń nie wymaga pierwotnego dziennika ani nie pozwala
zmieniać referencji.

Polecenia `review-extension` i `extend` wymagają odrębnych uprawnień
P024 `whisper.participant.memory-review-extension` i
`whisper.participant.memory-extend`, odblokowanego klucza uczestnika
i potwierdzenia, że rekord w archiwum nadal istnieje w tym samym cyklu
życia. Żądanie wskazuje uchwyt sesyjny i dodatni łączny okres w sekundach
od pierwotnego przyjęcia. Pokazać dotychczasowy termin, żądany i skuteczny
okres, ewentualne ograniczenie i nowy termin wyłączny. Odmówić, jeśli
termin nie rośnie. Przegląd nie zapisuje decyzji. Wiąże sesję, kopertę,
cykl życia, aktywną politykę, warunki oraz wyłączny termin przeglądu.
Wygasa najpóźniej po pięciu minutach lub z końcem referencji, zależnie
od tego, co nastąpi wcześniej.

Potwierdzenie powtarza wiązanie, termin przeglądu, uchwyt i żądanie.
Odtworzyć historię według pierwotnych dopuszczonych wersji polityki
i sprawdzić warunki ponownie przy zapisie pod blokadą partycji.
Dopisać jedną prywatną decyzję, razem zastąpić kopertę i termin oraz
usunąć poprzednie ostrzeżenie. Po utracie odpowiedzi ponownie pobrać
stronę. Stary uchwyt nie pozwala dopisać drugiej decyzji. Żadne z tych
poleceń nie pozwala publikować, przywracać wygasłej referencji ani
zapisywać w archiwum.

Prywatne trasy P024 `whisper.participant.memory-list` i
`whisper.participant.memory-forget` wymagają odrębnych aktualnych uprawnień,
żywej dzierżawy uczestnika i polecenia związanego z sesją. Obowiązują
`whisper-authored-memory-command.local.v1` i
`whisper-authored-memory-result.local.v1`. Obie operacje działają po
wygaśnięciu intencji P015, certyfikatu i potwierdzenia relaya. Właściciel
zapisu P015 nadal szereguje dostęp do partycji i utrwala dolną granicę czasu.

Strona bada do 16 prywatnych referencji w kolejności uchwytów sesji,
z wyłącznym, uwierzytelnionym kursorem. Przed zwrotem identyfikatora
sprawdzić zapamiętany termin, dokładny cykl życia wspólnego rekordu
i aktualność uprawnienia. Zwrócić uchwyt sesji, identyfikator
rekordu, pierwotny czas przyjęcia i wyłączny termin dostępu. Prywatne
`retention/notice` dołączyć tylko po automatycznym ograniczeniu wartości
domyślnej (`default-clamped`) lub skróceniu terminu przez P036
(`ceiling-reduced` z ustalonym `effective/at`). Powiadomienie przechowywać
z referencją do dalszego skrócenia terminu lub usunięcia. Odczyt i aktywacja
nie ujawniają identyfikatora polityki ani liczby wpisów. Podążać za kursorem także
przy pustej stronie. Strony nie tworzą wspólnej migawki. Uchwyt wskazuje
jedną zapieczętowaną wersję i nie nadaje uprawnień. Nieaktualny wybór
wymaga odświeżenia strony. Przed pokazaniem publicznego dokumentu osobno
zastosować zwykłe ograniczenia widza.

Dla akcji `visible` dodać lokalne uprawnienie
`whisper.participant.memory-visible`. W tej samej aktywnej sesji osobno
dopuścić odczyt strony P026 albo jej kontynuacji. Akcja nie przyjmuje
uczestnika, rekordu, uchwytu ani kursora. Najpierw ustalić zwykłą stronę
widza bez prywatnych danych. Dopiero po tym odczycie sprawdzić, które
z wyświetlanych identyfikatorów mają żywe referencje uczestnika. Sprawdzić
zapieczętowaną wersję, wyłączny termin i tę samą historię życia wspólnego
rekordu jak przy odczycie do zarządzania pamięcią. Pominąć kotwicę, rekord
zapowiadający następną stronę i rekordy ukryte przez P026. Brak referencji
nie dodaje wyniku. Niepełny dowód wstrzymuje wydanie wyniku.

W osobnej prywatnej odpowiedzi zwrócić tylko pasujące identyfikatory
w kolejności strony widza. Dalej używać zwykłego kursora widza, także
przy pustym przecięciu. Prywatny wybór nie zmienia bajtów publicznej
strony ani nie trafia do relaya. Przed wydaniem sprawdzić oba uprawnienia
i aktualność widoku. Akcja nie udostępnia uchwytów do zarządzania pamięcią,
nie przedłuża retencji i nie pozwala publikować. Zarządzanie pamięcią
i zapominanie pozostają dostępne bez otwierania widoku pogłosek.

W otwartym widoku zarządzania każdy wiersz znika z chwilą upływu
własnego terminu. Przegląd przedłużenia znika z chwilą upływu terminu
przeglądu, także gdy proponuje późniejszą datę. Zaufany lokalny widok
własnych wypowiedzi może użyć jednego terminu wyświetlania dla całej
niepustej listy. Obowiązuje najwcześniejszy z terminów dopasowanych
powiązań i końca dzierżawy Vaulta. Po przygotowaniu widoku ponownie
sprawdzić wybór i termin. Termin wyświetlania pozostaje poza odpowiedzią
`visible`, zwykłymi stronami i pustymi wynikami. Wygaśnięcie nie wywołuje
żądania. Kolejny odczyt ponownie podlega wszystkim kontrolom.

Zapomnienie na podstawie uchwytu działa bez dostępu do archiwum. Znacznik
zapomnienia zachować tylko do końca pierwotnego okna uzgadniania. Po tym
terminie usunąć powiązanie bez tworzenia znacznika. Utrata potwierdzenia
wymaga ponownego odczytu. Żadna operacja nie może przeszukiwać publicznych
rekordów w poszukiwaniu autora.

Jeśli właściciel w odpowiedzi na „Zapomnij” zgłosi oczekujące usuwanie
w partycji, przekierować do chronionego odczytu listy. Gdy usuwanie
nadal czeka, pokazać tylko prywatny komunikat z prośbą o odświeżenie.
Nie pokazywać wierszy, uchwytów, liczników, formularzy ani informacji
o pustej liście. Oczekujące usuwanie mogło rozpocząć się wcześniej.
Nie potwierdzać usunięcia wybranego powiązania. Właściciel wznawia
zapisaną dyspozycję przed udostępnieniem listy. Odświeżenie i restart
nie powtarzają polecenia zapomnienia. Inne odmowy pozostają odmowami.

Nośniki ogólne muszą odrzucać rozpoznane prywatne dokumenty pamięci
z kodem `private-custody-carrier-required` przed obserwacją lub wywołaniem
modelu, rejestracją zdarzenia, dostawą i eksportem kopii aplikacyjnej.
Sprawdzać zagnieżdżony JSON oraz kompletne dokumenty JSON w polach tekstowych.
Rozpoznawać prywatne polecenie, wynik lub referencję w `schema` lub
`content/schema`, otwartą referencję w `entry/kind` oraz połączenie
`memarium-retention-decision.v1` z `record/kind = whisper-authored-reference`.
Samo ustawienie retencji ani publiczna pogłoska nie świadczą o prywatnym
powiązaniu. Za dane bez oznaczeń, swobodny tekst i nieprzezroczyste kopie
nadal odpowiadają producenci.

Wykluczyć referencje i ich liczbę z eksploratora, diagnostyki, eksportów,
zdarzeń, śladów i wejść modeli. Wyjaśnić, że publiczne rekordy i lokalne
potwierdzenia pozostają. Na węźle jednej osoby potwierdzenie może
sugerować autorstwo. Ślady P015 mogą przetrwać około ośmiu dni, indeks
źródeł do końca epoki, a kopie i migawki zgodnie z ich polityką.
Sprzątanie aktywnego magazynu nie gwarantuje sanitacji nośnika.

### Profil ekspozycji ocen {#assessment-exposure-profile}

**Częściowa kontynuacja lokalna, 2026-10-24; osobna względem istniejącej
kwalifikacji M4.** [Lokalny checkpoint P026](026-resource-opinions-and-discussion-surfaces.pl.md#local-pilot-evidence-checkpoint-2026-10-24)
zapisuje ograniczoną implementację wspólnego widoku oraz jej rzeczywistą akceptację
lokalnego hosta/przeglądarki. Fixture runtime'u zachowuje pola wiarygodności/odrzucenia
pogłoski przy ogólnej otwartej referencji zasobu. Nie kwalifikuje nowego samodzielnego
schematu overlayu pogłoski ani pełnego workflowu kuracji i propagacji Whisper.
Oceny wiarygodności/odrzucenia pogłoski już korzystają z `resource-opinion.v1`
z polami właściwymi dla pogłoski. Wybierają więc wspólny
[kontrakt ekspozycji P026](026-resource-opinions-and-discussion-surfaces.pl.md#6-assessment-exposure-and-sealed-rounds),
a nie drugi silnik głosowania lub prywatności Whisper. Istniejący klucz podmiotu
pogłoski i `opinion/subject-kind = rumor` identyfikują wiązanie; kanoniczna walidacja
kind/id oraz dopuszczony overlay pogłoski muszą być zgodne z kontraktem ciała opinii.

Profil lokalny wstrzymuje oceny wiarygodności, uzasadnienia, liczniki i kolejność
popularności innych osób na granicy odczytu hosta do czasu przyjętej oceny widza,
jawnego pominięcia lub upływu lokalnego okna kontaktu. UI kuracji, Agent,
wyszukiwanie, powiadomienia i SSE konsumują projekcję związaną z widzem;
przybycie zwykłej pogłoski i przybycie oceny innej osoby są odrębnymi zdarzeniami.
Skrzynka może liczyć dopuszczalne pogłoski, ale nie może maskować ukrytej aktywności
ocen jako nowej aktywności pogłosek. Surowy dostęp do publicznego relaya pozostaje
poza tą lokalną gwarancją.

Progi rozprzestrzeniania Whisper, tłumienie spamu, budżety i reguły różnorodności
źródeł nadal działają niezależnie. Ukrycie ocen nie opóźnia pilnej ochrony ani
nie zamienia braku ocen w zerową wiarygodność. Powiadomienia ochronne korzystają
z dopuszczonych kontraktów wyjątków, nigdy z samodzielnie nadanej przez nadawcę
flagi bezpieczeństwa. Opcjonalna zamknięta runda ocen używa podpisanej bariery
i wyników P026; nie wstrzymuje transmisji pogłoski w oczekiwaniu na kworum ani
nie poświadcza społecznej niezależności.

### Kuracja pogłosek za pośrednictwem operatora {#operator-mediated-rumor-curation}

Węzeł subskrybujący publiczne pogłoski (Agora) lub przyjmujący prywatne pogłoski
(bezpośrednio między węzłami) gromadzi odebrane pogłoski w Memarium w normalnej
ścieżce ingestu. Z perspektywy koperty Memarium jest append-only – odebrana
koperta pogłoski nigdy nie jest wstecznie zmieniana ani usuwana – lecz lokalny
stan kuracji tej koperty **jest** mutowalną projekcją, przechowywaną jako osobne
fakty Memarium pod kluczem identyfikatora odebranego rekordu.

Węzeł pokazuje zgromadzone pogłoski operatorowi w lokalnym widoku skrzynki
(np. "masz 5 nowych pogłosek"). Operator może zastosować do każdej pogłoski
jeden z werdyktów kuracji:

Rozróżnienie skrzynki i powiadomienia jest współdzielone z Proposalem 057
(`057-user-and-operator-notifications.md`): pogłoski tworzą lokalne elementy
uwagi, a skrzynka jest tylko ich projekcją.

- **ocena wiarygodności** w skali 1..5,
- **oznaczenie jako spam**,
- **oznaczenie jako naruszające politykę** (np. obraźliwe, bezprawne lub poza
  tematyką przyjętą przez federację węzła).

Każdy werdykt jest wyrażony jako `resource-opinion.v1` (proposal 026), którego
koperta `record/about` wskazuje `record/id` pogłoski – tę samą tożsamość, pod którą
pogłoska jest adresowalna w Agorze i Memarium. Kuracja pogłosek pozostaje dzięki
temu w tym samym mechanizmie opinii, którego podłoże używa już dla zasobów, proposali,
i tożsamości; nie wprowadza się osobnego schematu "przeglądu pogłoski".

Celem kuracji jest rekord pogłoski, nie osoba ani inny zasób wspomniany w niej.
Przestrzenie nazw zasobów o zakresie krajowym i zwarte referencje zasobów
powiązanych podlegają [P026 §1.1–1.2](026-resource-opinions-and-discussion-surfaces.pl.md#11-country-scoped-identifier-namespaces);
nie zmieniają klasy epistemicznej pogłoski ani polityki ujawnienia.

Konkretne mapowanie (według `rumor-opinion.overlay.v1` z proposala 026 §2.4):

- **ocena wiarygodności** → `opinion/subject-kind: "rumor"` oraz
  całkowite `rumor/credibility` w `1..5`. Bazowe pole `opinion/rating`
  pozostaje niewykorzystane przy kuracji pogłoski; wiarygodność jest wymiarem
  właściwym dla rodzaju, niezależnym od ogólnej skali ocen podłoża.
- **oznaczenie jako spam** → `opinion/subject-kind: "rumor"` oraz
  `rumor/rejection-reason: "spam"`.
- **oznaczenie jako naruszające politykę** → `opinion/subject-kind: "rumor"`
  oraz `rumor/rejection-reason: "policy-violation"` (lub jedna z dokładniejszych
  wartości enuma: `abusive`, `off-topic`, `duplicate`, `fabricated`, gdy operator
  wybiera węższy powód).

Jedna opinia kuracyjna MOŻE łączyć ocenę wiarygodności i powód odrzucenia oraz
MOŻE dodatkowo zawierać `opinion/text`, gdy operator chce uzasadnić werdykt.

Domyślny wpływ werdyktu na propagację, stosowany przez własną politykę wyjścia
węzła (nie przez protokół):

- **oceniona**: bez zmiany propagacji; ocena jest pełnoprawną opinią, którą inne
  węzły mogą konsumować lub pomijać przez temat opinii Agory dla tego rekordu,
- **spam**: koperta pozostaje lokalnie do audytu, ale **nie** jest rozgłaszana,
  przekazywana przez redystrybucję wspomaganą przez posiadacza (§Redystrybucja
  wspomagana przez posiadacza) i jest wyłączona ze zliczania progu na tym węźle,
- **naruszająca politykę**: takie samo tłumienie wyjścia jak dla spamu,
  a dodatkowo opinia kuracyjna węzła jest publikowana, aby peery polegające
  na jego osądzie mogły obniżyć wagę pogłoski.

Opinia kuracyjna sama jest zwykłym rekordem Agory i podlega regułom ujawniania
oraz podpisu proposala 026; **nie** dziedziczy `disclosure/scope` oryginalnej
pogłoski. Operator oceniający pogłoskę `private-correlation` nadal może opublikować
publiczną opinię "to spam" o jej identyfikatorze rekordu bez ujawnienia ciała
pogłoski, ponieważ opinia wskazuje identyfikator, nie treść.

Nie jest wymagane usunięcie oryginalnej pogłoski na poziomie protokołu.
Tłumienie jest lokalną decyzją propagacji; weryfikowalna koperta i jej werdykty
kuracji współistnieją w Memarium jako odrębne fakty na tej samej osi czasu.

### Pogłoski w przyszłym kliencie perspektyw zasobów {#resource-perspectives-client}

Przyszły profil projektu, 2026-11-04; kontrakt klienta należy do
[P026](026-resource-opinions-and-discussion-surfaces.pl.md#resource-perspectives-client).
Whisper wnosi dostępne relacje oraz ich kurację, odpowiedzi i korekty do widoku
skupionego na zasobie. Może to wspierać społeczną funkcję plotki jako rozproszonej,
korygowalnej pamięci, bez zamieniania agregacji pogłosek w werdykt o osobie.
P013-AE-003 jest odłożone i nie blokuje bieżącej alfy ani slice'a retencji webowej.

[Przykład pamięci obywatelskiej i wymagania osi czasu P026](026-resource-opinions-and-discussion-surfaces.pl.md#resource-perspectives-client)
łączą tę pamięć z odpowiedzialnością mimo zmian stanowiska lub instytucji.
Pogłoski i opinie zachowują odrębny status obok odpowiedzi, korekt i naprawy;
Whisper dostarcza rekordy do wspólnej projekcji, a nie osobną chronologię ani
automatyczny werdykt o tym, komu ufać.

Wykorzystaj `record/about` koperty publicznej pogłoski i `gossip/see-also`, opinie
o zasobach kierowane do pogłoski oraz istniejące ścieżki odpowiedzi/rewizji Agory.
Zachowaj rozróżnienie między pogłoską o działaniu w roli, opinią o wiarygodności
tej pogłoski i opinią o bazowym zasobie. Żadna nie przechodzi automatycznie
w osąd osoby, innej roli, reputacji ani sankcji. Same odwołania do powiązanych
zasobów nie oznaczają ani oskarżenia, ani potwierdzenia.

To wiązanie publicznej pogłoski nie rozszerza zamkniętego ciała `whisper-signal.v2`
ani nie uogólnia planowanego kontraktu `signal/related-to`. Dostęp do chronionego
sygnału nie uprawnia do publicznego powiązania zasobu ani ujawnienia istnienia
sygnału przez indeks, licznik lub link. Wykorzystaj istniejące bramki
ujawnienia/publikacji i ekspozycję związaną z widzem; prywatne korelacje wymagają
własnego dopuszczonego zakresu odczytu, bez publicznego fallbacku. Pilna ochrona
zachowuje istniejącą ścieżkę.

Zachowuj w tym zakresie widoczność sprzecznych relacji, odpowiedzi, korekt,
kontekstu czasowego i dostępnego pochodzenia/rodowodu; nieznane pochodzenie
pozostaje nieznane. Spełnienie progu, podpis lub wiele kopii nie ustanawia prawdy
ani niezależnego potwierdzenia. Klient raportuje ograniczone pokrycie, nie pełny
konsensus sieci. P013-AE-003 kwalifikuje wiązanie fixture'ami offline dopuszczonych
rekordów obejmującymi sporne działanie, odpowiedź/korektę, przedruki, niedostępną
referencję i materiał wstrzymany/chroniony. Potwierdź brak werdyktu o całej osobie,
niejawnej publikacji i wycieku prywatnych referencji; wspólny dowód UI klienta
należy do P026-013, bez drugiego renderera ani harnessu akceptacyjnego.

## Scenariusz akceptacyjny M4 {#m4-acceptance-scenario}

Agora M4 używa Story-005 jako pierwszego pełnego testu smoke publicznej/federacyjnej ścieżki Whisper:

```text
node A user -> sanitized public/federated whisper signal -> node C Agora relay
node B user -> similar sanitized public/federated whisper signal -> node C Agora relay
node C relay -> replay-fed Whisper projection -> threshold -> association-room proposal
```

Smoke dowodzi tylko bezpiecznej pod względem ujawnienia ścieżki publicznej/federacyjnej.
Pogłoska `private-correlation` podana na publiczną ścieżkę relaya musi zostać
odrzucona lub zatrzymana poza Agorą, ponieważ prywatne pogłoski należą do wymiany
bezpośredniej, INAC lub innej ograniczonej ścieżki prywatnego transportu z lokalną
pieczą Memarium. Matrix może później działać jako opcjonalny adapter prywatnego
transportu, ale pokoje Matrix nie są częścią modelu domenowego Whisper ani INAC.
Wynik progu może utworzyć `association-room-proposal`, lecz nie może automatycznie
dołączać ludzi. Nie wolno też traktować go jako `public-gossip.v1`; jest wyłącznie
rekordem koordynacji, dopóki nie istnieje osobna decyzja publikacji. Publiczna
pogłoska nadal może być publikowana niezależnie na publicznej ścieżce słabych
sygnałów; cykl życia propozycji nie jest obowiązkowym warunkiem wstępnym.

## Poufne zgłoszenie i autorstwo publicznej pogłoski {#protected-reporting}

Zgodnie z [P112 N15](112-nymosium.md#alpha-gate) można poprosić o pomoc
i poufnie zgłosić nadużycie bez dokumentu tożsamości, telefonu, poręczenia
ani certyfikatu Nymosium. Podmiot przyjmujący zgłoszenia zapewnia niezależną
drogę, gdy sprawa dotyczy operatora. Zgłoszenie pozostaje poza publikacją
Whisper, zliczaniem źródeł i depozytem do ustalenia autorstwa. Przy ryzyku
odwetu wymagaj anonimowości także przy odpowiedziach i ponowieniach.
[S010](../60-solutions/010-anon/010-anon.md#privacy-integration-tracker)
musi odmówić niebezpiecznej wysyłki. Pomoc lokalna pozostaje dostępna.

Zgłaszający może osobno upoważnić wskazanego opiekuna do opublikowania
konkretnej treści po redakcji w określonym kręgu odbiorców jako własnego
sygnału opiekuna. Sprawdź tę zgodę ponownie tuż przed publikacją.
Wykorzystaj kontrolę zgody w Whisper, nym opiekuna klasy `accountable-nym`
i reguły zliczania źródeł z P015. Pomiń odsyłacze do sprawy oraz szczegóły
identyfikujące zgłaszającego. Zgłoszenie ani jego przekazanie dalej nie dają
niezależnego potwierdzenia. Sam spór o fakty lub skarga osoby, której dotyczy
zgłoszenie, nie uzasadnia identyfikacji zgłaszającego. Próby jego
zdemaskowania kieruj do niezależnego rozpatrzenia.

| ID | Zadanie | Status | Zależności | Kryteria akceptacji |
|---|---|---|---|---|
| P013-REPORT-001 | Oddzielić poufne zgłoszenie od publikacji | todo | Kontrakt przyjęcia z P112 N15, S010-002-REPORT, P015 | Przy braku zgody albo zmianie treści lub odbiorców nie powstaje publiczny sygnał, ślad ani źródło. Po uzyskaniu nowej zgody opublikować jako opiekun i powtórzyć przez dwa przekaźniki. Zliczyć najwyżej jedno źródło bez ujawniania związku ze zgłoszeniem. |

## Granica transportu z capabilities prywatności wyjścia {#transport-boundary-with-outbound-privacy-capabilities}

`Whisper` nie powinien być właścicielem routingu onion ani topologii relayów.

Zamiast tego `whisper-signal` może przenosić intencję routingu, taką jak:

- żądana anonimowość,
- wymagana anonimowość,
- maksymalna liczba przeskoków,
- dopuszczalne klasy relayów.

Node realizuje tę intencję przez dostępne capability prywatności wyjścia.
`Orbiplex Anon` jest jednym z możliwych dostawców takiego capability, lecz
Whisper nie powinien potrzebować znajomości nazwy tego modułu.

Zachowanie v1 powinno obsługiwać co najmniej:

- `soft-fail`: preferowany routing anonimowy, lecz transport nieanonimowy może
  być użyty, jeśli polityka na to pozwala,
- `hard-fail`: wymagany routing anonimowy; nie wolno wysłać pogłoski, jeśli nie
  można spełnić żądanego poziomu ochrony.

Oddziela to znaczenie protokołu od realizacji transportu.

Planowanym miejscem integracji jest wybór transportu AD, nie nadawca należący
do Whisper. [S010 Anon](../60-solutions/010-anon/010-anon.md#ad-privacy-integration-planned-direction)
jest właścicielem zaleceń implementacyjnych i trackera `S010-001`–`S010-003`
dotyczących wymagań prywatności, limitów metadanych, odmowy trasy i akceptacji.
Istniejące dostarczanie Whisper przez AD/INAC nie dowodzi dostarczania anonimowego.
Wymagana anonimowość musi pozostać bramką przed wysłaniem przy ponowieniach
i fallbacku, także gdy żądany dostawca jest niedostępny.

Przy wydawaniu certyfikatu z rozliczalnością
[kandydat DOK-03](../60-solutions/010-anon/whisper-accountable-routes.md#purposes)
wymaga ochrony realizacji biletu, odpowiedzi i odnowienia, nawet
jeśli sama pogłoska dopuszcza słabszą ochronę transportu. Czytelnicy
korzystają ze wspólnego widoku kohorty. Brak statusu nie może wywołać
zapytania o pojedynczą sprawę.
Sprawdź, co pierwszy pośrednik może wywnioskować z czasu wymiany
oraz publicznych certyfikatów i wpisów, nawet przy jednym odnowieniu.
Pobieraj publiczne dowody dostępności tras razem ze statusem według
wspólnego harmonogramu dla całej kohorty czytelników. Przed zapisem
wyjaśnij to ryzyko oraz to, że obaj pośrednicy widzą węzeł
czytelnika. DOK-03 wymaga dwóch niezależnych tras publicznych
w każdej rundzie. W WR08 sprawdź, co ujawnia wybiórcze
opóźnienie dostawy. Użyj jednej trasy jako próby kontrolnej.
Oceń widoki obu pośredników wspólnie z P112. W porównaniu
i w informacji przed zapisem uwzględnij też dostawcę łącza
czytelnika. Nawet przy niezależnych operatorach może on widzieć
i przerwać oba połączenia biegnące tym samym łączem.

Ostre osobiste zagrożenia wykryte przez lokalne Sensorium nadal powinny preferować
lokalny tryb pomocy lub ścieżkę pomocy ratunkowej. Whisper służy rozproszonym
wzorcom wartym korelacji, nie domyślnej pierwszej reakcji na prawdopodobne
zatrzymanie krążenia lub podobną zapaść.

Uzupełnienie doradcze: Proposal 077 (Swarm Broadcast Assistance) definiuje ścieżkę
pomocy, którą Whisper celowo nie jest – ograniczone, inicjowane przez użytkownika
rozgłoszenie prośby o pomoc – oraz, wraz z `doc/project/20-memos/whisper-corpus-composition.md`, sposób, w jaki pokój zrzeszenia
powstały dzięki Whisper może później zamówić zbiorową ekspertyzę.

## Kandydackie artefakty {#candidate-artifacts}

Prawdopodobna pierwsza rodzina kontraktów:

1. `whisper-signal.v1`
2. `whisper-trace.v1`
3. `whisper-interest.v1`
4. `whisper-threshold-reached.v1`
5. `association-room-proposal.v1`

`whisper-signal.v1` jest **schematem ciała treści** koperty rekordu Agory
(proposal 035) i tej samej koperty używanej w bezpośredniej wymianie między
węzłami (zob. "Dystrybucja i lokalne przechowywanie"). Ciało treści niesie
wyłącznie semantykę na poziomie pogłoski:

- `signal/polarity` (`problem` | `idea`),
- `epistemic/class`, `signal/text`, `topic/class`, `context/facets`,
- opcjonalne `signal/similarity-key` do deterministycznego smoke progu i jawnego
  dopasowania zdefiniowanego polityką,
- `confidence`, `disclosure/scope`, `signal/grade`, przypisanie źródła,
- intencję routingu (`routing/profile`, `routing/failure-mode`,
  `forwarding/max-hops`, ...).

Tożsamość i autoryzacja, które szkic sprzed uzgodnienia umieszczał wewnątrz ciała,
przechodzą do otaczającej koperty:

- `rumor/nym` → koperta `author/participant-id` jako `nym:did:key:...`,
- dołączony `nym-certificate` → koperta `author/nym-proof`, preferująca materiał
  certyfikatu inline, z opcjonalnymi referencjami do dłuższego rodowodu, audytu
  lub historii reputacji,
- podpis nymu nad ciałem → koperta `signature` nad pełnymi kanonicznymi bajtami
  koperty (Ed25519 kluczem nymu).

Dzięki temu `whisper-signal.v1` pozostaje małym przenośnym kształtem niezależnym
od tego, czy pogłoska podróżuje przez Agorę, czy bezpośrednio między węzłami;
domena podpisu nie zostaje rozdzielona między dwa artefakty.

`whisper-trace.v1` stosuje ten sam podział koperty. Ciało treści zawiera rodzaj
śladu, deklarowany przez autora czas zajścia, deskryptor artefaktu, tryb ujawnienia,
referencję zgody przy bajtach inline, opcjonalne referencje przyczynowe/dowodowe
oraz wymagania routingu. Tożsamość koperty, podpis, czas publikacji i routing tematu
pozostają poza ciałem. Ślady publiczne/federacyjne używają
`record/kind = "whisper-trace"`, `content/schema = "whisper-trace.v1"` i konwencjonalnego
prefiksu tematu `ai.orbiplex.whisper-traces/<trace-kind>`; ślady prywatne/bezpośrednie
korzystają z Artifact Delivery i INAC zamiast publicznego tematu Agory. Osobny
rodzaj rekordu jest celowy: projekcje Agory mogą wyłączyć oświadczenia śladu
z podobieństwa i progowania sygnałów społecznych bez analizy ciała treści.

`whisper-interest.v1` nie powinien powielać tego wzorca. Pozostaje deklaracją
lokalnego zainteresowania o zakresie węzła:

- zliczaną i ocenianą per uczestniczący węzeł,
- z `interested/node-id`, a nie autorem-uczestnikiem lub nymem,
- odpowiednią do koordynacji progu bez przekształcania lokalnej gotowości
  w pseudonimową tożsamość widoczną w transporcie.

Późniejsze dodatki mogą obejmować:

- `whisper-topic-interest.v1`
- `whisper-holder-availability.v1`
- `whisper-disclosure-request.v1`
- `whisper-disclosure-decision.v1`
- `whisper-forward.v1`

Przynajmniej jeden z wczesnych kontraktów powinien też zachowywać informację,
czy sygnał napisał bezpośrednio użytkownik, zaobserwował operator, czy przygotował
lokalny pomocnik taki jak `Monus`, aby dalsza polityka odróżniała pogłoski
użytkowników od pochodzących z monitoringu. Jeżeli Sensorium istotnie wpłynęło
na szkic przez `Monus`, to również powinno pozostać widoczne.

## Korzyści i koszty {#trade-offs}

1. Whisper zamiast ogólnej komunikacji:
   - Korzyść: czytelniejsza semantyka i bezpieczniejsza obsługa pogłosek.
   - Koszt: dodatkowa rodzina protokołów i cykl życia do utrzymania.
2. Lokalna redakcja i zgoda zamiast bezpośredniej publikacji:
   - Korzyść: silniejsza prywatność i mniejszy wyciek idiolektu.
   - Koszt: większy wysiłek przed publikacją.
3. Budżetowe kontrole antysybilowe zamiast semantycznej deduplikacji:
   - Korzyść: możliwe do wdrożenia teraz, łatwiejsze rozumowanie.
   - Koszt: przepuszczają część niemal identycznych pogłosek.
4. Osobny moduł `Anon` zamiast wbudowanego routingu onion:
   - Korzyść: czytelniejsze warstwy i szerszy re-use.
   - Koszt: polityka routingu staje się kontraktem między modułami.
5. Deterministyczna inicjacja zamiast centralnego koordynatora:
   - Korzyść: większa federacyjność i mniejsza monopolizacja.
   - Koszt: większa staranność przy projektowaniu progów i kworum.
6. Oświadczenia śladu zamiast receipts:
   - Korzyść: węzły tanio ujawniają pochodzenie adresowane treścią bez ujawniania
     treści ani wymagania pełnego receiptu workflowu.
   - Koszt: konsumenci muszą odróżniać podpisane twierdzenie od niezależnie
     zweryfikowanego dowodu.

## Rozstrzygnięte pytania {#resolved-questions}

1. Sygnały `idea` używają w v1 tej samej funkcji progowej co sygnały `problem`.
   Zapewnia to deterministyczny kontrakt progu i unika drugiej powierzchni polityki,
   zanim dowody produkcyjne wykażą potrzebę różnicowania.
2. Reguła progu M4 pozostaje bazą produkcyjną v1: dwa różne uprawnione węzły
   o tym samym `topic/class` i `signal/similarity-key` w ograniczonym oknie czasu.
   Ważenie poziomami zaufania i ograniczenia różnorodności źródeł są późniejszymi
   overlayami, nie wymaganiami v1.
3. Nymy pogłosek i pochodne nymy przekazywania są deterministyczne w kontekście
   pogłoski. Daje to stabilną korelację w obrębie jednego kontekstu bez globalnego
   wiązania między kontekstami.
4. `whisper-threshold-reached` zawiera tylko statystyki zagregowane. Ograniczone
   referencje świadków są pomijane w publicznym artefakcie progu dla minimalizacji
   ryzyka korelacji i ujawnienia.
5. Wrażliwe klasy pogłosek odmawiają rozgłaszania w trybie fail-closed, jeśli
   brak odpowiedniego capability prywatności wyjścia. Sama klasyfikacja i redakcja
   nie wystarczają tym klasom.
6. Whisper emituje artefakty progu i propozycji zrzeszenia. Cykl życia pokoju
   zrzeszenia, dołączanie, moderacja, zarządzanie transkrypcją/sprawą i późniejszy
   runtime pokoju należą do wyspecjalizowanej warstwy zrzeszeń/pokojów.
7. Werdykty kuracji wyraża `resource-opinion.v1` z `opinion/subject-kind: "rumor"`
   i polami `rumor-opinion.overlay.v1` (`rumor/credibility` w `1..5`;
   `rumor/rejection-reason` jako zamknięty enum). Nie wprowadza się nowego podtypu
   opinii. Domyślna polityka propagacji v1 tłumi po K niezależnych werdyktach spamu
   od zaufanych peerów; K i zakres zaufanych peerów są lokalnymi parametrami polityki.
8. Ślady artefaktów mają osobny kontrakt treści `whisper-trace.v1`, a nie trzecią
   `signal/polarity`. Są wyłączone z projekcji progów i zrzeszeń. Domyślny jest
   sam digest; treść inline wymaga walidacji `consent/ref` na hoście nadawcy,
   twardego limitu bajtów i sprawdzenia digestu/rozmiaru.

## Otwarte pytania {#open-questions}

Brak dla slice'a hard-MVP v1/M4. Przyszłe wdrożenia produkcyjne mogą ponownie
otworzyć ważenie progów, różnorodność źródeł, ujawnienie referencji świadków
oraz bogatszą politykę cyklu życia pokoju zrzeszenia jako pytania po MVP.

## Tracker ekspozycji ocen {#assessment-exposure-tracker}

| ID | Zadanie | Status | Zależności | Bramka ukończenia |
|---|---|---|---|---|
| P013-AE-001 | Powiązać kurację pogłosek ze wspólną lokalną bramką | partial | P026-005/006/007; P057-014 | Wykorzystać klucz podmiotu opinii, walidację overlayu i projekcję hosta dla kuracji, Agenta, wyszukiwania i ścieżek uwagi. Zachować fixture'y dowodzące braku wycieku ocen/liczników/kolejności innych osób przy działającym zwykłym dostarczaniu pogłosek, tłumieniu propagacji i pilnej ochronie. Bez nowego magazynu przeglądu pogłosek ani ukrywania tylko w kliencie; wspólne dowody trafiają do P026-008. Lokalny checkpoint P026 z 2026-10-24 dowodzi wstrzymywania i późniejszego renderowania pól rozszerzeń pogłosek we wspólnym widoku. Samodzielna admisja overlayu i pełna rzeczywista macierz kuracji/Agenta/uwagi/propagacji Whisper pozostają poza kwalifikacją; dowody M4 bez zmian. Przegląd run 01 ponownie kwalifikuje ograniczone pola pogłosek przez wspólny widok; zakres pełnego workflowu Whisper bez zmian. |
| P013-AE-002 | Opcjonalny profil zamkniętej rundy ocen pogłosek | todo | P026-010/011 | Wybrać dopuszczoną politykę rundy/otwierającego i wykorzystać cztery rodzaje Agory; przetestować brak ujawnienia, duplikaty, niepełną historię i niezależną propagację. Osobne od ukończenia lokalnej bramki i bez zależności alfy. |
| P013-AE-003 | Powiązać pogłoski z przyszłym klientem perspektyw zasobów | deferred | Istniejące kontrakty public-gossip/referencji i kuracji; P013-AE-001 dla wybranej powierzchni widza | Zaimplementować [wiązanie pogłoski](#resource-perspectives-client) względem kontraktu klienta P026; zachować rozróżnienia pogłoska/kuracja/zasób i osoba/rola/działanie, odpowiedzi, rewizje, pochodzenie i niepewność. Wykorzystać admisję/ekspozycję i istniejące API odczytu; fixture'y offline dowodzą braku wycieku chronionych referencji, niejawnego ujawnienia, podwójnego potwierdzenia i werdyktu o całej osobie. Dostarcza wejście P026-013 bez zależności od ukończenia jego UI; bez nowej zależności alfy. |

## Tracker publikacji pochodzenia webowego {#web-origin-publication-tracker}

P084 jest właścicielem pieczy nad oryginałem i jej bramki offline; P078 – przekazania
przeglądu/szkicu; P013 – publicznego kontraktu pochodzenia i zachowania go w publikacji.
Istniejące ukończone bazy pozostają ograniczone do swoich historycznych dowodów.

| ID | Zadanie | Status | Zależności | Bramka akceptacji |
|---|---|---|---|---|
| P013-WEB-001 | Zamrozić wspólne podsumowanie pochodzenia i granicę publikacji/pieczy | todo | Istniejące kontrakty publikacji P013, ustalenia/przeglądu P078 i snapshotu P084 | Zamrozić ograniczone wspólne słowniki, wersjonowanie/migrację zamkniętych schematów, niezmienioną tożsamość źródła P015, pola lokalne/prywatne wobec publikowalnych i dokładne wiązania podpisu/przeglądu. Objąć przypadki unknown, mixed i media-monitoring; bez automatycznej wagi wiarygodności, publicznego surowego digestu ani twierdzenia, że podpis dowodzi pochodzenia. Schematy kanoniczne, lustra Node i konsumenci zmieniają się dopiero podczas implementacji. |
| P013-WEB-002 | Zachować przejrzane pochodzenie przez podpisaną publikację i widoki odbiorców | todo | P013-WEB-001; P078-015/016; P084-015 | Wykorzystać przygotowaną publikację, Schema Gate, signer, istniejące nośniki Agora/INAC i projekcje UI. Akceptacja offline ścieżki właściciela dowodzi zachowania szkic→sygnał→public-gossip, odmowy po zmianie pochodzenia lub wygaśnięciu/braku pieczy przed admisją, wyświetlania unknown dla starszych danych, odtworzenia zacommitowanej publikacji po wygaśnięciu bez przepisania, braku wycieków surowych danych/URL-i/digestów i niejawnego pobierania. Kopie/streszczenia nie uzyskują twierdzenia o niezależnym potwierdzeniu; pilna ochrona pozostaje operacyjna. Przy zamknięciu zaktualizować solutions właścicieli, ledger Node i zachowany zakres akceptacji. |

## Następne działania {#next-actions}

1. Utrzymywać synchronizację schematów v1 `whisper-signal`, `whisper-interest`,
   `whisper-threshold-reached` i `association-room-proposal` z bramką schematów implementacji.
2. Dodać jeden komponent solution skierowany do implementacji `Whisper`.
3. Dodać jeden komponent solution dla dostawcy prywatności wyjścia, takiego jak `Anon`.
4. Zdefiniować lokalny kontrakt usługi Node dla redakcji wspieranej przez
   Inquirium/model i workflowów zgody użytkownika.
5. Wrócić do produkcyjnej polityki progów i reguł nymów pochodnych po wykazaniu
   przez M4 deterministycznej reguły smoke dwóch węzłów.
6. Rozstrzygnąć, czy przyszły lokalny moduł taki jak `Orbiplex Monus` powinien
   móc przygotowywać półautomatyczne lub automatyczne szkice Whisper na podstawie
   lokalnych sygnałów ważonych dobrostanem.
7. Zachować `whisper-signal.v1.schema.json` jako schemat wyłącznie ciała treści
   (z `signal/id`, `created-at`, `rumor/nym`, `auth/nym-signature`
   i `author/nym-proof` w otaczającej kopercie `agora-record.v1`, zgodnie z sekcją
   dystrybucji), analogicznie do kształtu samego ciała zastosowanego już do
   `resource-opinion.v1.schema.json` w proposalu 026.
8. Zarejestrować `whisper` jako rozpoznawany `record/kind` i `whisper-signal.v1`
   jako rozpoznawany `content/schema` w referencyjnym relayu Agory;
   zarejestrować `ai.orbiplex.whispers/<topic-class>` jako konwencjonalny prefiks
   klucza tematu publicznego/federacyjnego, a `private/<name>` zarezerwować dla
   artefaktów wyłącznie bezpośrednich INAC poza Agorą.
9. W [P013-PEX-001](#private-exchange-tracker) użyć istniejącego AD/INAC
   z zadeklarowaną prywatnością wyjścia i admisją odbiorcy/roli. Memarium jest
   jedynym trwałym magazynem chronionych rekordów Whisper po obu stronach.
   Typowane wymiany spraw są utrwalane u właścicieli domenowych (autorytet LLR-008
   i workflow S026), z zachowaniem dokładnych przygotowanych bajtów wraz z decyzją.
   PEX nie ma trwałego magazynu; AD odpowiada za pieczę transportową i ponowienia.
   Zob. [kontrakt uporządkowania spraw](013-whisper-social-signal-exchange/case-authority.md).
10. Podłączyć kurację pogłosek za pośrednictwem operatora (§Kuracja pogłosek za
    pośrednictwem operatora) do skrzynki Whisper w Node UI: działania per pogłoska
    dla `rumor/credibility` (1..5), `rumor/rejection-reason: spam`
    i `rumor/rejection-reason: policy-violation`; każde emituje
    `resource-opinion.v1` z `opinion/subject-kind: "rumor"` kierowane do
    `record/id` pogłoski, utrwalane jako fakt Memarium i kierowane zwykłą ścieżką
    publikacji opinii węzła. Polityka propagacji wyjściowej konsumuje lokalne
    werdykty jako wejścia tłumienia (dowolne obecne `rumor/rejection-reason` →
    brak rozgłaszania, brak redystrybucji przez posiadacza, wyłączenie ze zliczania progu).
11. Opublikować `rumor-opinion.overlay.v1.schema.json` jako samodzielny overlay
    walidujący przestrzeń `rumor/*` (`rumor/credibility`, `rumor/rejection-reason`)
    i dodać parę przykładów w `doc/schemas/examples/`: werdykt samej wiarygodności
    (bez tekstu, `rumor/credibility: 2`) oraz werdykt spamu
    (`rumor/rejection-reason: "spam"` z krótkim uzasadnieniem w `opinion/text`).
12. Dodać ograniczoną ścieżkę tworzenia `whisper-trace.v1`, która waliduje zgodę
    przed `digest-and-content`, sprawdza dokładne bajty inline względem digestu
    i rozmiaru, podpisuje zwykłą kopertę i kieruje ją przez Agorę lub AD/INAC
    zgodnie z zakresem ujawnienia. Wykluczyć ślady z progowania sygnałów społecznych.
    Kolejność implementacji: czysta walidacja dekodowania/digestu/rozmiaru;
    rozwiązywanie zgody na hoście nadawcy; admisja kind/schema i ujawnienia Agory;
    prywatna akceptacja AD/INAC; tworzenie i inspekcja operatora/użytkownika;
    testy smoke nośników. Żadna faza nie wprowadza transportu swoistego dla śladu.

    **Ukończono 2026-07-13.** Referencyjny runtime implementuje czyste reguły
    integralności/prywatności, dokładne wiązanie zgody hosta nadawcy dla ujawnienia
    inline, ścisłe wejście Agory i projekcję wyłącznie metadanych, prywatną akceptację
    AD/INAC, ograniczone UI tworzenia/inspekcji oraz smoke nośników Story-005
    obejmujący ślady publiczne i prywatne. Runtime nie przechowuje treści inline
    śladów w modelach odczytu śladów Whisper ani Agory. Atomowo rezerwuje również
    klucze idempotencji, odrzuca współbieżne duplikaty skutków ubocznych, ogranicza
    pełny JSON śladu i rozszerzenia niezależnie od limitu 32 KiB artefaktu inline,
    domyślnie przycina lokalny model odczytu metadanych po 30 dniach i w smoke
    potwierdza użycie zadeklarowanych nośników Agora i INAC przez ślady publiczne
    i prywatne bez wycieku prywatnej projekcji.

## Zalecenia implementacyjne: współdzielone mechanizmy {#implementation-reuse}

Doprecyzowanie projektu, 2026-10-28. Reguły abstrakcji danych do ponownego użycia
oraz retrospektywnej konwergencji z `node:DEV-GUIDELINES.md` dotyczą łącznie
kontynuacji kontekstowej, DFR, ADC, CIM i LLR. Poniższe decyzje wykorzystują
sprawdzone prymitywy Node lub konsolidują dwóch nazwanych konsumentów projektu.
Nie twierdzą, że kontynuacje są zaimplementowane, ani nie otwierają ponownie
historycznych dowodów M4.

Celem jest mały słownik z wieloma operacjami. Czyste reguły Whisper pozostają
w `whisper-core`, weryfikacja nymów w `nym-core`, a efekty w istniejącym hostowanym
komponencie/adapterach. Wspólna funkcja lub mały moduł wewnętrzny jest lepszy niż
nowy crate albo uniwersalna hierarchia rekordów. Kierunek zależności musi być
poprawny; czysty właściciel nie może importować usługi wystawcy, bazy, transportu
ani UI tylko po to, by uzyskać helper.

### Rozstrzygnięcia re-use {#reuse-dispositions}

| Wspólny mechanizm i dowód | Abstrakcja odbiorcza i zachowana granica | Konsumenci i właściciel ukończenia |
|---|---|---|
| `node:canonical-json/src/lib.rs`, `node:crypto/src/lib.rs` i istniejące funkcje podpisu per użycie w `node:nym-core/src/lib.rs` | Kanoniczne bajty i ścisła weryfikacja podpisu, z zamkniętym wrapperem preimage/użycia podpisu per artefakt. Zachować dokładną domenę, pomijane pola podpisu, rolę klucza i limity bajtów; poprawność kryptograficzna nie dodaje uprawnień. | P015-004/005 i ADC-001/004: wykorzystać prymitywy i wspólny zestaw fixture'ów praw bajtowych; zachować admisję właściwą celowi. |
| `nym-core::PublicationTimeVerifier`, `PublicationAnchor` i `SignalBinding`; czysty ewaluator admisji P035 | Port czasu pozostaje wąskim wiązaniem rekord/bajty autora/czas. Projektuje się do niego zweryfikowany pełny token admisji; sam dowód czasu Matrix daje `insufficient-claim` dla LLR-002. P035 jest właścicielem osobnych tokenów pełnych i odłączonych, niezależnego lokalnego zaufania i historii względem snapshotu. | P035-019 i pierwszy konsument LLR-002: inspekcja Agory tylko do odczytu. ADC-004 i Memarium zachowują własne bramki runtime'u. Nigdy nie fabrykować wiązania pełnego sygnału z publicznego manifestu. |
| Międzyartefaktowy kontrakt weryfikacji P032; istniejący konsumenci dowodów inline i kwalifikowany nośnik P076 jako przykłady | Ograniczone dokładne dowody, niezależne lokalne zaufanie, osobne wyniki historyczne/bieżące i akceptacja bez pobierania. Wspólne operacje są poniżej adapterów rodzin; autorytet i świeżość sprawy pozostają własnością Whisper. | [Macierz profili Whisper](#portable-verification-profiles) dotyczy sygnałów, embarga i artefaktów sprawy. LLR-009 składa P015-004, P035-019 i LLR-008; ADC-005 jest drugim konsumentem pakietu dowodowego. Bez ujawnienia prywatnego ciała i rozszerzenia zakresu P076-038. |
| Kwalifikowalność kontekstowa P015 i dwóch konsumentów liczników źródeł P013 | Jeden ograniczony widok wkładów per kontekst/epoka, a potem osobne decyzje koordynacji i ujawnienia. Zachować tożsamość i dowody źródła; zredukować powtarzane kopie do jednego uprawnionego źródła. Redukcja nie daje twierdzenia o prawdzie, tożsamości między epokami ani zgody. | P015 Gate B i ADC-004: jeden ewaluator wkładów, osobny zatrzask emisji i polityka commitu uwolnienia; [szczegóły zliczania](013-whisper-social-signal-exchange/author-disclosure-conditions.md#implementation-recommendations). W H [P013-COORD-001](#private-coordination) i P013-ADC-012 wykorzystują wspólne prywatne obliczenie przy osobnych pytaniach i momentach zatwierdzenia. |
| Porównanie zakresu/rewizji/digestu w `node:nym-core/src/status.rs` (`StatusCursor::advance`) i reguła najwyższego statusu sprawy LLR | Małe czyste porównanie uwierzytelnionego czoła, używane przez dwa kursory domenowe. Zachować prawa zakresu, równości, cofnięcia i ekwiwokacji; skumulowane odwołania, ciągłość łańcucha, świeżość i skutki terminalne pozostawić właścicielom. | LLR-008 wydziela tylko to porównanie, dodając drugiego konsumenta i zachowując wektory regresji P015; [szczegóły sprawy](013-whisper-social-signal-exchange/long-lived-rumors.md#implementation-recommendations). |
| Sukcesja/kontrola sprawy LLR oraz poprawki, potwierdzenia i commity uwolnienia ADC | Jeden nagłówek żądania sprawy, rekord przyjęcia, fold i transakcyjny właściciel przyjęcia. Typowane ciała operacji zachowują różnych podpisujących i warunki wstępne. Wspólna rewizja porządkuje efekty, nie uprawnia do nich. | LLR-008 odpowiada za kolejność i replay; ADC-005 wnosi przejście uwolnienia do tego właściciela, nie drugi magazyn stanu. |
| Plany potrzeb/wabików DFR i zaakceptowane żądania osłony CIM | Jedna lokalna abstrakcja wpisu planu i jeden wykonywalny kształt zadania bucketu. Lokalne przyczyny wspierają planowanie, lecz są odrzucane na granicy sieci; pozostaje tylko zgrubny temat/okno. | DFR-002 jest właścicielem wykonawcy; CIM-001/003 dodają przez niego wejścia i harmonogram; [szczegóły planu](013-whisper-social-signal-exchange/cooperative-interest-masking.md#implementation-recommendations). |
| `node:nym-issuer-service/src/prepared_exchange.rs` (`PreparedPhase`, `prepare`) oraz `InboundArtifactAcceptor` AD | Bezpośrednio wykorzystać acceptor/runtime AD. Użyć prawa przygotowanego wyjścia: dokładna tożsamość wejścia wiąże jedną zachowaną sekwencję bajtów przed przekazaniem. Sam `PreparedPhase` jest właściwy rodzinie wystawiania, nie jest ogólnym nośnikiem Whisper. | PEX-001 i ADC-005 wykorzystują prawo i fixture'y recovery. Rozważyć wydzielenie wyłącznie mechaniki magazynu, gdy istnieją oba konkretne adaptery; bez kopiowania polityki pieczy kluczy wystawcy i drugiego właściciela ponowień. |

PEX-001 zaczyna też od `artifact_delivery_envelope_for_private_record`
i `admit_private_agora_record` w `node:whisper-intake/src/lib.rs` oraz istniejącego
wywołania acceptora AD przez hosta. To konkretne szwy obecnych rodzin prywatnych
sygnałów/śladów, nie admisja payloadów embarga v2, spraw ani osłony. Rozszerzaj
adaptery rodzin i fixture'y odmów za tą granicą; zachowaj zachowanie starszych
rodzin i nie kieruj dowolnych nowych komunikatów przez liberalny parser starego sygnału.

Ostatni wiersz celowo zachowuje odrębne rekordy domenowe. Checkpoint wydzielenia
to implementacja PEX-001/ADC-005: albo współdzielić z oboma adapterami prymityw
pożyczający transakcję, albo zapisać konkretny kontrakt/koszt uzasadniający separację.
`RevisionStore` wystawcy wiąże też dziennik SQL z niezależnym fencingiem dostawcy
kluczy; to precedens recovery, nie gotowa baza spraw. Rewizja bazy, podpisana
rewizja statusu źródła i rewizja sprawy są różnymi licznikami.

### Profile przenośnej weryfikacji {#portable-verification-profiles}

Właścicielem ogólnej reguły jest
[wspólny kontrakt weryfikacji P032](032-key-delegation-passports.md#shared-verification-operations),
przywoływany też przez S014 i `node:DEV-GUIDELINES.md`. Whisper stosuje go do każdej
podpisanej rodziny, nie tylko sukcesji. Słownikiem pozostają istniejące klucze
publiczne, certyfikaty nymów, dowody delegacji i receipts. Preferuj adapter rodziny
zamiast nowego wrappera dla każdego artefaktu; wykorzystuj obejmujący dopuszczony
pakiet, jeśli już przenosi dokładnie wymagane dowody w tym samym audytorium.

| Rodzina / właściciel ukończenia | Minimalny przenośny materiał weryfikacyjny | Odrębne twierdzenie |
|---|---|---|
| Sygnały kontekstowe i powiadomienia korelacyjne (P015-001/005, P013-ADC-007) | Istniejący materiał autorstwa/certyfikatu nymu z dozwoloną krotką użycia publikacji; materiał weryfikacyjny rady pod lokalną admisją. Przy twierdzeniu o historycznej ważności dołączyć istniejący dowód admisji P035. | Poprawna publikacja nymu nie czyni treści prawdziwą ani nie liczy jej jako bieżącego odrębnego źródła. Prywatnego sygnału nie wolno dołączać do publicznego notice. |
| Manifesty embarga i uwolnione rekordy (P013-ADC-001/004/005, P035-019) | Manifest podpisany nymem i dowód certyfikatu/użycia, podpisane wiązanie admisji, zatwierdzony payload uwolnienia, poświadczenie licznika i przyjęty commit uwolnienia; publiczne dowody podpisującego/delegacji wyłącznie w zakresie profilu artefaktu. | Dopuszczony licznik poświadcza ukryte wejścia; odbiorca nie weryfikuje samodzielnie prywatnego ciała. Historyczna ważność commitu jest odrębna od dzisiejszego statusu sprawy i dostarczenia AD. |
| Żądania kontroli sprawy i przyjęte zdarzenia (P013-LLR-006/008) | Publiczny klucz ciągłości ze zweryfikowanym wiązaniem pierwotnej kotwicy; własne podpisane bajty każdego żądania. Przyjęte zdarzenia niosą dodatkowo dokładne przyjęcie autorytetu związane z żądaniem oraz dozwolone publiczne dowody podpisującego. | Poprawny podpis polecenia nie jest uporządkowanym przyjęciem. Właściciel sprawy nadal sprawdza stan bieżący i warunki właściwe operacji; przenośny dowód nigdy nie commituje przejścia. |
| Sukcesja sprawy (P013-LLR-007/009, P015-004) | Ograniczona [prezentacja sukcesji](013-whisper-social-signal-exchange/long-lived-rumors.md#portable-case-succession-verification): wiązanie kotwicy, oba podpisy, certyfikat/dowód źródła następcy, dokładne przyjęcie i świeży status sprawy. | Historyczne autorstwo, autentyczna sukcesja i bieżący autorytet sprawy to niezależne wyniki. Nie wynika z nich scalenie tożsamości źródła ani transfer reputacji. |
| Współpracujące żądania osłony (P013-CIM-001) | Istniejące dowody uwierzytelnionej prywatnej wymiany/sesji; żądanie pozostaje niepodpisane w warstwie aplikacji/nymu. | Ogólna preferencja przenośnych podpisów nie wymaga dodawania publicznego podpisu ani trwałego powiązania tożsamości do żądania celowo uwierzytelnianego sesją. |

Zamroź limity bajtów/elementów/głębokości/pracy, obsługiwane postacie dowodów,
regułę ujawnienia i typowane wyniki braku/nieświeżości każdej nowej rodziny
w zadaniu właściciela kontraktu. Bajty sieciowe i kwalifikacje M4 pozostają bez
zmian. Te same czyste operacje mogą obsługiwać różne reprezentacje: dokładne
lokalne rozwiązywanie, rozliczanie budżetu, kanoniczne sprawdzanie podpisu
i porównanie zweryfikowanych wiązań. Przed powieleniem ich w ADC i LLR użyj
checkpointu konwergencji P032 i zachowaj wspólne fixture'y praw. Bieżący autorytet,
zliczanie, polityka świeżości, zachowana wiedza negatywna i uprawnienie ujawnienia
pozostają decyzjami domenowymi.

`ScopedClaimSuiteVerifier` P081 jest właściwy, gdy wywołujący rzeczywiście żąda
jego predykatów związanych z żądaniem/nonce. Nie jest ogólnym weryfikatorem dowolnych
zapisanych podpisów; sukcesja nie staje się niejawnie nowym scoped claim.
Testy P076 są użytecznym precedensem braku pobierania, podobnie jak weryfikatory
nymów inline i delegacji Agory. Żaden nie wymaga zależności od Messagingu.

### Małe operacje, jawne dowody {#small-operations-explicit-evidence}

Sugerowane operacje wewnętrzne to `verify_publication_evidence`,
`evaluate_epoch_sources`, `evaluate_disclosure_condition`, `fold_case_event`
i `compile_pull_jobs`. Są to nazwy projektowe, nie deklaracje istniejącego API.
Używaj zwykłych funkcji nad zwalidowanymi wartościami/iteratorami; wprowadzaj trait
wyłącznie tam, gdzie rzeczywiste reprezentacje potrzebują tych samych operacji,
jak przy dowodach czasu publikacji. Nadaj identyfikatorom odrębne typy tam, gdzie
pomylenie sprawy, warunku, audytorium, żądania lub dostarczenia narusza kontrakt.
Nie modeluj wszystkich artefaktów jedną mapą z opcjonalnymi polami autorytetu.

Schema Gate pozostaje na granicach sieciowych/middleware. Czyste operacje otrzymują
jawny czas ewaluacji, dopuszczoną politykę i zweryfikowane dowody; nie pobierają
brakujących dowodów ani nie czytają zegara. Wyniki wiążą ocenione wejścia
i rozróżniają odmowę, niedostateczny dowód oraz spełniony predykat. Spełniony
predykat nie jest autoryzowanym efektem zewnętrznym. Właściciele ponownie sprawdzają
czas i właściwe rewizje w określonym punkcie commitu efektu.

Nie konsoliduj tych pozornych podobieństw:

- `WhisperContributor.node_id` M4 i kontekstowe `source/ref`: różne jednostki
  zliczania. Wykorzystuj operacje na kolekcjach, nigdy nie podstawiaj jednej
  tożsamości za drugą ani nie reinterpretuj zachowanych identyfikatorów progów.
- Pełny prywatny dowód publikacji i odłączony publiczny receipt: drugi ufa
  dopuszczonemu autorytetowi co do ukrytej treści. Nie może deklarować niezależnej
  weryfikacji podpisu tej treści.
- Ważność certyfikatu, epoka zliczania, retencja, termin zgody i termin przekazania
  AD: współdziel arytmetykę czasu, zachowaj osobne pola polityki.
- Status nymu/źródła, status sprawy i status dostarczenia AD: niezależne domeny
  autorytetu i recovery. Nowszy status lub receipt dostarczenia nie jest zgodą.
- Zamknięte wystawianie P015 i żądania osłony CIM: pierwsze używa podpisanych
  prywatnych wymian, drugie celowo unika przenoszalnego podpisu aplikacyjnego.
  Re-use AD nie może niejawnie dodać takiego podpisu ani rozszerzyć domeny kryptograficznej wystawiania.

### Bramka konwergencji kamienia milowego {#milestone-convergence-gate}

Przed zamknięciem P015-004, DFR-000, ADC-000, CIM-000 lub LLR-000 porównaj
wdrożone funkcje i abstrakcje danych z tą tabelą i istniejącymi odpowiednikami.
Zapisz konsolidację, celową różnicę lub odłożone wydzielenie z właścicielem
w dowodach kamienia milowego. Uruchom wspólne fixture'y praw dla każdego adaptera,
w tym zły zakres/cel, zmienione bajty pod jednym id, replay po restarcie i brak
materiału. Fixture'y odmów domenowych pozostają obowiązkowe. To kontrola zamknięcia
implementacji, nie dodatkowa usługa runtime'u ani zależność alfy od kontynuacji po MVP.

## Tracker prywatnej wymiany {#private-exchange-tracker}

Proponowana integracja nośnika; bez nowego transportu. Zadanie czyni wykonalnym
punkt 9 następnych działań. Profile aplikacyjne odpowiadają za payload/pieczę/autorytet;
wykorzystaj S023 AD, S017 INAC, Schema Gate i szyfrowaną wymianę P015 związaną
z odbiorcą. Sukces transportu nigdy nie oznacza przyjęcia sprawy, admisji źródła
ani zgody na ujawnienie.

Dla kolejnej oferty PEX zastosuj [projekt DOK-02](015-nym-certificates-and-renewal-baseline/private-exchange-families.md#families).
Zachowaj jedno miejsce dla trójki odbiorca, nadawca i wymiana
we wszystkich rewizjach. Dla nowych wymian wybierz jeden format
dla danej kohorty, celu i rundy. Wcześniejszy wybór pozostaje ważny
wyłącznie przy dozwolonej kontynuacji wymiany. Sama oferta nie
uprawnia do przekazania przez AD. W WB09 powtórz próby dołączania
i cztery warianty ujawnienia wraz ze zwykłym wydaniem certyfikatu.

| ID | Zadanie | Status | Zależności | Bramka ukończenia |
|---|---|---|---|---|
| P013-PEX-001 | Prywatna wymiana Whisper związana z odbiorcą | done | Kontrakty admisji S023/S017; wiązanie prywatnej wymiany P015 | Dowody AD/INAC z dwóch węzłów dla chronionych sygnałów i ograniczonych profili żądanie/odpowiedź, nazwanej admisji odbiorcy/roli, replay, restartu, utraconej odpowiedzi i wygaśnięcia. Użyć jednej ścieżki nośnika/acceptora; szyfrować przed pieczą AD. Odmowa przy złym odbiorcy lub zakresie; logi, powiadomienia, zapytania relaya i fallbacki nie ujawniają chronionego tekstu ani trasy autora. Bez publicznego fallbacku, nowego listenera i drugiego właściciela ponowień. Użyć istniejącego szwu wywołania AD Whisper Intake z zamkniętymi adapterami rodzin; zachować testy odmów starszych prywatnych sygnałów/śladów i związać zapisane bajty z dokładną tożsamością żądania przed przekazaniem. |
| P013-PEX-002 | Żywotność AD przy współbieżnej obserwacji statusu | todo | P013-PEX-001 | Odtworzyć zachowany odłączony timeout przy rytmie obserwatora 40 ms i aktywnym oczekiwaniu 15 ms, obok kwalifikowanego rytmu 200 ms. Instrumentować admisję kolejki, każdy skok AD/INAC, pieczę/ponowienie i odbiór domenowy ograniczonymi etykietami faz/czasu, bez principals ani identyfikatorów spraw. Rozdzielić hipotezy harmonogramu CPU, oczekiwania na blokadę właściciela i SQLite/WAL; raportować pomiary zamiast wybierać przyczynę z samego czasu. Zadeklarować skończony budżet żywotności end-to-end przy odczytach współbieżnych, sprawdzić timeout/anulowanie i zachować odmowne runy. Przegląd zamknięcia odtworzył też przekroczenie terminu wyniku przy odpytywaniu co 200 ms po trwałym zamknięciu rewizji 3: bezczynne odczyty WSS utrzymywały timeout połączenia i opóźniały pracę wyjściową. Poprawiony budżet odczytu workera i regresja skupiona nie ustalają same przyczyny wcześniejszej odmowy 40 ms ani nie zamykają tej bramki obciążenia. Kontynuacja nie rozszerza niejawnie istniejącej lokalnej kwalifikacji transportu. |

## Kontekstowe autorstwo źródła-uczestnika (2026-10-25) {#contextual-participant-source-authorship-2026-10-25}

Przyjęty [profil kontekstowy P015](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)
wprowadza sygnały v2 oraz zagregowane artefakty progu/propozycji. Liczy dopuszczone
przez radę źródła-uczestników w jednym kontekście pogłoski i epoce, bez fallbacku
do węzła źródłowego, ciągu autora ani record/about. To nowa kwalifikacja;
historyczne wyniki M4 liczące węzły pozostają bez zmian. Dnia 2026-11-04 ograniczone
Gate A fazy 1 (certyfikacja) i Gate B (zwykły host oraz autorstwo UI na
SQLite/dopuszczonym Synapse) przechodzą A30/30, B31/31 i sześć osobnych zobowiązań
zgodności C, z identycznymi odczytami loose/extracted/fresh z dwóch magazynów.
Kompozycję właściwą źródłu i pieczę wyłącznie operatora zapisano w `node:docs/evidence/matrix-opaque-envelope/2026-11-04-whisper-authorship/README.md`.
Opcjonalne stay-ready, LLR/ADC, Anon, pełny Whisper i gotowość wydania są osobne.

## Rezonans uśpionych faktów (2026-10-27) {#dormant-fact-resonance-2026-10-27}

Status: proponowana funkcja po MVP; bez deklaracji runtime'u. Ta sekcja jest
właścicielem funkcji i zadania zbiorczego `P013-DFR-000`. Zadania mechanizmów
pozostają w dokumentach ich właścicieli. Scenariuszem akceptacyjnym jest
[Story 014](../30-stories/story-014-dormant-contest-entry.md).

### Podsumowanie {#summary}

Ludzie zapisują zwykłe fakty bez napięcia społecznego, np. "wysłałem wiersz na
konkurs". Taki fakt nie jest pogłoską ani opinią. Może później nabrać znaczenia
społecznego, gdy inni opublikują pogłoskę, którą on potwierdza. Rezonans uśpionych
faktów pozwala węzłowi odkryć powiązanie bez publikowania faktu ani zapytania
wyprowadzonego z jego szczegółów:

1. fakt pozostaje neutralnym osobistym rekordem w Memarium;
2. lokalne zadanie uogólnia go do terminów zamkniętego słownika dekorelacji;
3. raz na epokę węzeł pobiera kompletne zgrubne buckety tematyczne z relayów pogłosek;
4. węzeł lokalnie ocenia pobrane pogłoski względem pełnego prywatnego faktu;
5. uczestnik rozstrzyga, czy pogłoska dotyczy faktu, a wszelkie ujawnienie używa
   istniejących ścieżek Whisper.

Zasada przewodnia: przynoś wspólne pytania do prywatnej pamięci, zamiast wysyłać
prywatną pamięć jako pytania.

### Kontekst i problem {#context-and-problem}

- **Fakt.** Memarium już może przechowywać takie rekordy, ale fakty osobiste nie
  mają horyzontu czasowego per fakt
  ([P036](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27)),
  a nic nie wiąże późniejszej pogłoski z wcześniejszym rekordem.
- **Wniosek.** Publikowanie każdego faktu jako pogłoski dodaje szum i ujawnia
  osobistą historię. Dostarczanie push wymaga, by sieć wiedziała, kto jest
  zainteresowany. Zapytania z dowolnych słów kluczowych rzadkiego faktu są
  fingerprintami, a digesty pól o małej entropii, takich jak instytucja i data,
  można odwrócić słownikowo, co S022 odnotowuje już dla danych pochodnych.
- **Tło, niezweryfikowane w tym repozytorium.** Wzorzec przypomina information
  escrow (Ayres i Unkovic, 2012) oraz dopasowanie w stylu Callisto,
  w którym prywatnie przechowywane zgłoszenie nabiera znaczenia, gdy pasuje do
  niego niezależne zgłoszenie. Pobieranie kluczy powiadomień o ekspozycji oraz
  filtry bloków po stronie klienta z BIP157/158 ilustrują, że najbezpieczniejszym
  zapytaniem jest pobranie publicznych danych i dopasowanie ich lokalnie.

### Model {#model}

| Warstwa | Właściciel | Rozdzielczość | Treść | Co opuszcza węzeł |
|---|---|---|---|---|
| 0. Rekord osobisty | Memarium ([P036-007](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27)) | pełna | rodzaj, kontrahent, czasy, tytuł, załączniki, horyzont retencji | nic przez tę funkcję |
| 1. Profil zainteresowań | Harvester ([P078-011](078-weak-signal-harvester.md#memarium-dormant-fact-profile-2026-10-27)) | zgrubna | identyfikatory terminów słownika wyprowadzone z bieżących rekordów | nic |
| 2. Plan pobierania | Whisper (`P013-DFR-002`) | koszyk | rzeczywiste terminy, atrapy, okna i budżet bajtów na epokę | identyfikatory terminów, okien i kursory |
| 3. Lokalne dopasowanie | Harvester ([P078-012](078-weak-signal-harvester.md#memarium-dormant-fact-profile-2026-10-27)) | pełna | wyniki punktowe, wyjaśnienia, ustalenia kandydujące do powiązania | nic |
| 4. Decyzja | Memarium i powiadomienia ([P036-008](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27), [P057-015](057-user-and-operator-notifications.md#tracking)) | pełna | potwierdzone, odrzucone albo odroczone powiązanie | nic |
| 5. Ujawnienie | Whisper ze Story 005, P015 i P070 | wybrana przez uczestnika | powiązana pogłoska, zainteresowanie, udział w pokoju | tylko po jawnym działaniu |

#### Słownik dekorelacji {#decorrelation-vocabulary}

Whisper jest właścicielem semantyki `topic/class`; słownik ujawnia jej zgrubny,
współdzielony podzbiór. `whisper-decorrelation-vocabulary.v1`
(`P013-DFR-001`) jest dokumentem JSON walidowanym przez JSON Schema,
wersjonowanym i opatrywanym digestem postaci JCS. JSON odpowiada plikom
konfiguracji P091, bramce schematów i istniejącym kanonicznym digestom. Jest to
[ustawienie P091](091-file-backed-configuration-and-explainable-composition.md#p013-decorrelation-vocabulary-consumer)
o zakresie węzła:

- **Źródło fabryczne.** Dystrybucja Node dostarcza wersjonowany słownik jako
  fabryczne źródło ustawienia. Aktualizacja zastępuje to źródło, nigdy warstwy
  lokalne.
- **Warstwy lokalne.** Operatorzy i zaawansowani użytkownicy przeciążają je
  przez zwykłe warstwy P091. Słownik jest identyfikowaną kolekcją indeksowaną
  identyfikatorem terminu, składaną według kluczy. Warstwa może dodawać terminy,
  zmieniać etykiety, aliasy lub rodziców oraz wycofać termin przez jawne
  `term/status` równe `retired`, ponieważ `null` niczego nie usuwa. Może też
  zadeklarować pustą bazę, by zbudować całkowicie własny słownik. Każda warstwa
  wskazuje wersję fabryczną, względem której ją napisano. Po aktualizacji
  przeciążenia terminów, które zniknęły, dają typowaną diagnostykę zamiast
  cichego pominięcia.
- **Stabilne powiązania.** Warstwa lokalna nie może zmienić klucza tematu
  istniejącego identyfikatora terminu; następuje odmowa i trzeba użyć nowego
  identyfikatora. Lokalne identyfikatory mają prefiks lokalnej przestrzeni nazw,
  np. `local.`, aby późniejszy termin fabryczny nie mógł z nimi kolidować.
- **Zastosowanie.** Zmienione rozstrzygnięcie konfiguracji stosuje się od
  następnej granicy epoki, a plan pobierania zapisuje użyte `resolution/id`.
  Niedostępność rozstrzygnięcia zatrzymuje planowanie zamiast powodować powrót
  do nieaktualnej kopii.

Każdy termin ma identyfikator, etykiety, aliasy, opcjonalnego rodzica, klucz tematu
Agory pod prefiksem `ai.orbiplex.whispers/` (P046) oraz pochodzenie (`factory`
lub `local`; warstwa dostarczana przez federację może pojawić się później).
Terminy fabryczne niosą też zgrubną wskazówkę o liczebności populacji i flagę
spełnienia minimum liczebności dla planów pobierania.

Dostosowywanie ma konsekwencje dla prywatności, które kontrakt wyraża jawnie:

- Rozstrzygnięty słownik, jego wersja i digest pozostają lokalne. Nigdy nie
  trafiają do żądań pobierania ani rekordów pogłosek, ponieważ digest
  dostosowanego słownika byłby fingerprintem. Pogłoski niosą tylko identyfikator
  terminu w `topic/class`.
- Terminy lokalne nie mają zaufanej wskazówki o populacji, więc są nieocenione.
  Plany pobierania wykluczają je, chyba że operator jawnie je dopuści po
  ostrzeżeniu, że takie pobrania mogą identyfikować węzeł. W trybie pobierania
  wszystkiego ograniczenie nie ma znaczenia.
- Atrapy losuje się wyłącznie spośród ocenionych terminów.
- Przy autorstwie z użyciem lokalnego terminu pojawia się ostrzeżenie, że
  czytelnicy korzystający ze słownika fabrycznego nie pobiorą tego koszyka.

To samo rozstrzygnięcie służy obu stronom:

- Autorzy oznaczają `topic/class` pogłoski jednym terminem, a szczegóły
  pozostawiają w `signal/text`, `context/facets` i `signal/similarity-key`.
  Ciężar szczegółowości spoczywa na pogłosce, nie na jej czytelnikach.
- Czytelnicy wybierają wyłącznie identyfikatory terminów. Lokalny model może
  pomóc je wybrać, ale nigdy nie emituje zapytań tekstowych. Termin poniżej
  minimum zastępuje się jego rodzicem.

#### Plan pobierania i koszyki {#pull-plan-and-buckets}

Plan pobierania (`P013-DFR-002`) jest przeliczany na granicach epok, nie podczas
zapisu faktu. Zawiera ograniczoną liczbę rzeczywistych terminów i atrap
próbkowanych ze wskazówek o populacji, aby każdy plan miał ten sam kształt.
Węzeł pobiera kompletne wycinki `(term, window)` przez [migawkę Agory](035-agora-topic-addressed-record-relay.md#bounded-public-snapshots).
Zbyt duży koszyk dzieli się według okna czasu albo potomka w słowniku, nigdy
według prywatnego aspektu. Gdy cały prefiks Whisper mieści się w budżecie,
węzeł pobiera wszystko i w ogóle nie wyraża zainteresowania (P035-017).

**Rewizja z 2026-12-26.** Pierwszy ręczny odczyt DFR-002a używa jednego
wykonawcy z S011 i przypiętego słownika epoki. Przed spisem rezerwuje koszt
żądania i odpowiedzi. Lokalny test progu F1 dopuszcza uwierzytelniony rdzeń.
Odczyt przenośny F2 wymaga podpisanego manifestu P035-016a, niezależnej
polityki zaufania i weryfikacji P035-016b. Przy pełnym pokryciu i koszcie
mieszczącym się w pozostałym budżecie (także przy równości) pobiera wszystkie
strony prefiksu. Wynik pusty wymaga wiarygodnego zera. Nadmiar kończy próbę.
Nie ma automatycznego zawężenia zapytania. Po pełnej weryfikacji i ponownej
kontroli dostępu odbiorca udostępnia wynik lokalnie. Oznaczenie ukończenia
dotyczy tylko migawki. Okno `may-grow` może przy następnym odczycie zawierać
kolejne rekordy. Przed oceną nowości i sprawdzeniem pojemności odbiorca
odrzuca wygasłe obserwacje, także te, które wygasły podczas pobierania.
Jeśli ten sam ID występuje w kilku zweryfikowanych wycinkach o nakładających
się terminach, odbiorca pamięta go do ostatniego z nich. Odtworzenie
wyniku nie przedłuża terminu. Harmonogram, atrapy i maskowanie pozostają
w DFR-002.

[Kwalifikacja lokalna P035](035-agora-topic-addressed-record-relay.md#local-qualification-2026-12-26) obejmuje F1.
F2 przeszło próbę roboczą z kluczem testowym. Domknięcie DFR-002a wymaga
produkcyjnego signera P104-013 i nowej kampanii całej ścieżki.

#### Koniunkcje w transmisji {#conjunctions-on-the-wire}

Story 014 pyta, czy terminy można łączyć operatorem AND. Domyślna reguła v1 to
suma pojedynczych terminów, z koniunkcjami stosowanymi lokalnie po pobraniu:

- przy pobieraniu koszyków AND oszczędza pasmo tylko wtedy, gdy relay filtruje
  wewnątrz koszyków, co wymaga przesłania koniunkcji;
- koniunkcja oznacza mniejszą populację niż każdy z jej terminów, a powtarzanie
  tej samej koniunkcji w kolejnych epokach ułatwia ataki przez przecięcie zbiorów;
- złożony termin słownika oznaczający przecięcie jest zwykłym terminem
  z własnym minimum liczebności, więc ta możliwość pozostaje dostępna.

`P013-DFR-005` porównuje wariant wyłącznie OR ze złożonymi terminami
koniunkcyjnymi na korpusie fixture’ów i zapisuje decyzję tutaj.

#### Decyzje i ujawnienie {#decisions-and-disclosure}

Dopasowanie jest hipotezą istotności, zapisywaną jako kandydat
`weak-signal-finding.v1`. Nie jest dowodem i nigdy nie wlicza się do progu.
Uczestnik potwierdza je, odrzuca dla tej pogłoski albo całego kontekstu pogłosek
bądź odracza. Memarium zapisuje decyzję raz, a widok rekordu i widok pogłoski
ją projektują. Potwierdzone powiązanie pojawia się w lokalnym widoku „Moje
pogłoski” (`P013-DFR-003`) obok własnych pogłosek uczestnika.

Dla [wybranej pogłoski](036-memarium.md#rumor-side-projection-through-the-supervised-viewer)
osobno dopuścić odczyt szczegółów i powiązań. W [obu widokach stronicowanych](036-memarium.md#personal-projections-over-an-ordinary-viewer-page)
publiczny widok wyznacza stronę i kursor niezależnie od prywatnych powiązań.
Przeglądanie trwa także po stronie bez dopasowań. Node `313531c9e`
i `86d868439` sprawdzają te odczyty z dwojgiem uczestników i działającą
Agorą. Test dostarcza dopasowanie i zakres tematów dopuszczonych dla uczestników.
Node `215db6996` sprawdza też osobne uprawnienie do odczytu pamięci
autorstwa na tej samej stronie publicznej dla dwóch uczestników. Po
zapomnieniu wcześniej zlecony odczyt pomija prywatne oznaczenie i zachowuje
rekord publiczny. Test dostarcza reguły widoczności i aktywację retencji.
Integracja produkcyjna i złożony widok uczestnika pozostają otwarte.

Każdy dalszy krok jest zwykłym ujawnieniem: powiązaną pogłoską utworzoną przez
przepływ redakcji Story 005 w profilu kontekstowym P015 (`P013-DFR-004`),
rejestracją zainteresowania albo dołączeniem do pokoju zrzeszenia
i udostępnieniem tam materiałów (`P013-DFR-006`). Powiązana pogłoska dziedziczy
`topic/class` i `signal/similarity-key` z widocznego sygnału albo opcjonalnego
publicznego powiadomienia. Relacja wiąże record/id tego rekordu i rodzaj celu,
nigdy ukryty sygnał za powiadomieniem. Dołącza do kontekstu i wnosi najwyżej
jedno zakwalifikowane źródło; sama relacja nie zwiększa licznika.

### Inwarianty {#invariants}

1. Podczas odkrywania żaden tekst faktu, szczegółowy aspekt, załącznik, ścieżka
   ani digest pól faktu nie opuszcza węzła.
2. Wyrażanie zainteresowania jest związane z epoką i niezależne od czasu
   zapisania faktu.
3. Odkrywanie pobiera kompletne wycinki. Nigdy nie żąda pojedynczych rekordów
   wybranych przez lokalne dopasowanie.
4. Uśpione fakty nigdy nie wyprowadzają rekordów zainteresowania tematami Agory
   (zob. „Odkrywanie zainteresowań i ograniczone prywatne rozpowszechnianie”);
   takie rekordy są publicznymi oświadczeniami o kwalifikowalności.
5. Dopasowania są ustaleniami do przeglądu, nigdy wejściem do zliczania progu.
6. Artefakty pochodne (terminy, plany, wyniki, kandydaci do powiązania) wygasają
   nie później niż rekord źródłowy.
7. Każde ujawnienie jest osobnym, jawnym działaniem przez istniejącą ścieżkę
   z własną kontrolą autorstwa, klasyfikacji i zgody.

### Kompromisy {#trade-offs_1}

- Zgrubne terminy zwiększają prywatność i pełność wyszukiwania, ale kosztują
  pasmo oraz lokalną pracę; budżety i próg pobierania wszystkiego ujawniają koszt.
- Rytm epok opóźnia odkrywanie o godziny lub dni. Pasuje to do słabych sygnałów;
  nie jest to ścieżka alarmowa.
- Słownik staje się punktem koordynacji. Słaby słownik fragmentuje korelację,
  lokalne dostosowanie może rozdzielić czytelników i autorów, a błędnie oznaczone
  pogłoski trafiają do koszyków, których czytelnicy mogą nie pobrać.
- Relaye nadal poznają zgrubne zainteresowania i ich rozkład w czasie; atrapy
  zużywają pasmo, by je rozmyć.
- Autorstwo powiązanej pogłoski ujawnia wystawcy autorstwa kontekstowego
  przynależność uczestnika do tego kontekstu pogłosek, zgodnie z P015.

### Tryby awarii i środki zaradcze {#failure-modes-and-mitigations}

| Awaria | Skutek | Środek zaradczy |
|---|---|---|
| Rzadki lub lokalny termin identyfikuje uczestnika | Relay wiąże węzeł z niszowym tematem | Minimum liczebności, fallback do rodzica, domyślne wykluczenie nieocenionych lokalnych terminów, pobieranie wszystkiego |
| Stabilny zestaw terminów w kolejnych epokach | Fingerprint przez przecięcie zbiorów | Ograniczony rozmiar planu, atrapy, powolna zmiana planu |
| Rozróżnialne atrapy | Ujawnienie rzeczywistych zainteresowań | Atrapy próbkowane z ocenionych wskazówek o populacji, z identycznym zachowaniem pobierania |
| Digest słownika wysłany w transmisji | Dostosowane węzły stają się unikatowe | Wersja i digest pozostają lokalne; rekordy niosą tylko identyfikatory terminów |
| Zmęczenie alertami | Uczestnik ignoruje lub wyłącza funkcję | Próg wyniku, grupowane powiadomienia, limit na epokę, wyciszenie po odrzuceniu |
| Pozorne powiązanie wspomagane modelem | Fałszywy alarm | Ustalenia są doradcze, wyjaśnienia widoczne, potwierdzenie wymagane |
| Spreparowana pogłoska-przynęta | Prowokuje ujawnienia | Dopasowanie niczego nie wysyła; redakcja Story 005; widoczne etykiety relaya i źródła |
| Dopasowanie do wygasłego rekordu | Naruszenie retencji | Artefakty pochodne wygasają ze źródłem; matcher czyta tylko bieżące rekordy |
| Asystent potajemnie zapisuje fakty | Ukryta pamięć | Przechwycenie jest bezczynną propozycją wykonywaną przez hosta po akceptacji (P066-DFR-003) |

### Otwarte pytania {#open-questions_1}

1. Wskazówki o populacji: jak słowniki fabryczne, a później federacyjne mają
   je szacować bez obserwowania czytelników i jak często je aktualizować.
2. Wartości minimum liczebności, domyślna długość epoki i próg pobierania
   wszystkiego.
3. Reguła koniunkcji, do rozstrzygnięcia przez `P013-DFR-005`.
4. Czy źródła dołączające przez jawną relację powinny mieć w progach
   produkcyjnych inną wagę niż te odkryte niezależnie.

### Tracker rezonansu uśpionych faktów {#dormant-fact-resonance-tracker}

Wiersze dotyczą zakresu po MVP. Status każdego zadania podaje tabela. Wiersze mechanizmów zamyka się
na podstawie ich własnych dowodów w dokumentach właścicieli; wiersz grupujący
zamyka się dopiero po złożonym przebiegu Story 014.

| ID | Zadanie | Status | Zależy od | Bramka ukończenia |
|---|---|---|---|---|
| P013-DFR-000 | Grupowana akceptacja Story 014 | todo | P013-DFR-001–006; [P036-004–008](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27); [P078-010–013](078-weak-signal-harvester.md#implementation-tracker); [P035-016–017](035-agora-topic-addressed-record-relay.md#decorrelated-bucket-pull-2026-10-27); [P057-015–016](057-user-and-operator-notifications.md#tracking); [P066-DFR-001–004](066-inquirium-assistant-channel.md#dormant-fact-capture-and-rumor-suggestions-2026-10-27); [Bramki A i B P015](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#acceptance-contract) | Jeden zachowany przebieg [Story 014](../30-stories/story-014-dormant-contest-entry.md) na jego profilu fixture’ów, przez relay SQLite i mirror, dowodzi S014-A1 do S014-A11. Obejmuje skanowanie canary każdej powierzchni wyjścia i trwałej kopii AD oraz warianty: brak powiązania, wygaśnięcie, poniżej minimum, błędna etykieta, termin lokalny i pobranie wszystkiego. |
| P013-DFR-001 | Zamrożenie słownika dekorelacji | done | P091; P046 | JSON Schema `whisper-decorrelation-vocabulary.v1` i fabryczny JSON dostarczany z dystrybucją Node. Deskryptor P091 zapewnia składanie według kluczy, jawne wycofanie, zastąpienie pustą bazą i niezmienne powiązania id z kluczem tematu; lokalne id mają przestrzeń nazw. Po aktualizacjach fabrycznych powstaje typowana diagnostyka, rozstrzygnięcia stosuje się na granicach epok, a wersja ani digest słownika nie trafia do transmisji. Autorstwo i pobieranie walidują względem tego samego rozstrzygnięcia; golden fixtures obejmują każdą regułę. Bramka A z 29 listopada 2026 r. potwierdza zachowanie rozstrzygnięcia po restarcie i na granicy epoki. Planowe pobieranie należy do DFR-002. `node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md`. |
| P013-DFR-002a | Ręczny odczyt publicznego prefiksu | todo | P013-DFR-001, P035-016b, P035-017 | C/E/F1/F2/G. Podpisany spis, pełny odbiór i odtworzenie bez sieci, limit kosztu po restarcie i ponowny odczyt okna may-grow. Po trwałym zapisie ponownie sprawdzić dostęp także wtedy, gdy czytelnik rezygnuje z pobrania stron. Próbę tej odmowy wykonano na kluczu testowym. Formalna kwalifikacja wymaga P104-013. Odseparować właściciela, dokładne okno, trasę, politykę i epokę dopuszczenia, także dla różnych linii federacji z tym samym węzłem. W kontekście federacji wymagać aktualnego statusu lokalnego i zachować wycofania po restarcie. Bezpośrednie dopuszczenie nie wystarcza do żądania oficjalnej usługi. Bez odkrywania usług, przekazywania tokenu ani automatycznej zmiany trasy. |
| P013-DFR-002 | Plan epoki i zaplanowane pobieranie koszyków | todo | P013-DFR-001; P078-011; P035-016–017; S020 | `whisper-pull-plan.local.v1` na epokę, jedna abstrakcja wpisu z lokalnym `origin` równym `need`, `decoy` albo `cover` ([P013-CIM-001](013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking)): ograniczona liczba rzeczywistych terminów, atrapy z ocenionych terminów, budżet bajtów i pobieranie wszystkiego, gdy kwalifikująca się objętość mieści się w budżecie. Zadanie S020 pobiera kompletne wycinki ze skonfigurowanych relayów i mirrorów do lokalnego magazynu pogłosek. Testy dowodzą niezależności od czasu zapisu faktu i nierozróżnialności pobrań atrap. Skompilować scalone zadania raz na epokę; zachować lokalne przyczyny poza wykonawcą, utrwalać wylosowane przesunięcia i objąć fixture’y mieszanych źródeł pochodzenia, restartu i niekompletnego wycinka ze wspólnych zaleceń implementacyjnych. |
| P013-DFR-003 | Widok „Moje pogłoski” i projekcja powiązań od strony pogłoski | partial | P036-008; P013-PA-003; P095-012 | Lokalny widok wymienia własne pogłoski i pogłoski potwierdzone jako dotyczące rekordów uczestnika, wraz ze stanem progu, propozycji, pokoju i kuracji. Widok kuracji otrzymanych pogłosek pokazuje decyzje o powiązaniach według `record/id`. Dane powiązań nigdy nie trafiają do propagacji wychodzącej. Związać listę, szczegóły i decyzje ze zweryfikowanym uczestnikiem; bez domniemanego autorstwa, odwrotnego indeksu między nymami ani referencji między uczestnikami. Wykorzystać kontrakty chronionych widoków P095. Dostarcza wejście P098-006; ten konsument nie jest warunkiem wstępnym. Projektować opcjonalne stany pokoju/ADC/LLR wyłącznie od ich właścicieli; rozróżniać nie dotyczy, jeszcze niedostępne i nieznane. Widok nie tworzy tych workflowów ani nie kwalifikuje ich kontroli operacyjnych; wybrane profile, które ich wymagają, zachowują osobne warunki wstępne. [Usuwalna referencja](#private-authorship-memory). Node `f0d69fc08` sprawdza tę samą stronę P026 i decyzje P036 przed renderowaniem listy potwierdzonych powiązań i po nim. W próbie z nadzorowaną usługą i syntetycznym znaleziskiem pusta strona zachowała kursor. Zmiana decyzji lub wymiana któregokolwiek uprawnienia zablokowała wydanie wyniku. Próba dotyczy tylko granicy właściciela. Próba w Chromium w Node `d6594fcd4` objęła zachowaną wypowiedź v2 i syntetyczne znalezisko. P widział potwierdzone powiązanie przed restartem i po nim. Q widział wypowiedź tylko w widoku „Przeglądaj”. Otwarte pozostają wytwarzanie znalezisk, decyzje w przeglądarce i polityka instalacji. Node `75acc605b` wstrzymuje wydanie strony, gdy P zapomni powiązanie w trakcie renderowania. W osobnej próbie w Chromium `d26285b5c` P otworzył zapamiętaną wypowiedź v2, a Q widział pustą listę prywatną. Po usunięciu powiązania w osobnej sesji P widział pustą listę, Q nadal mógł przeczytać wypowiedź w widoku „Przeglądaj”, a publiczne potwierdzenie i członkostwo pozostały bez zmian. Zakres obejmuje tylko lokalny odczyt pod nadzorem. Node `8631746d7` sprawdza te same warunki przedłużenia przed renderowaniem i po nim. Próba w Chromium na `93915de53` obejmuje przegląd bez zapisu, osobne potwierdzenie przy krótkim limicie i izolację uczestników po restarcie. Publiczne potwierdzenie i członkostwo w kolekcji pozostają bez zmian. Na Node `cb717c986` nadzorowana próba w przeglądarce zaczyna się po wygaśnięciu dziennika P015. S020 zachowuje prywatną referencję w chwili upływu poprzedniego terminu i usuwa ją z upływem przedłużonego terminu. Potwierdzenie relaya i członkostwo we wspólnej kolekcji pozostają bez zmian. Test właściciela sprawdza też wcześniejsze i równoczesne wygaśnięcie referencji. Na Node `b06767514` sprawdzono powrót do tej samej wypowiedzi po wygaśnięciu bufora P015. P może ją ponownie otworzyć w „Moich wypowiedziach” tylko po zapisaniu prywatnego powiązania w terminie. Po spóźnionej archiwizacji lub jawnym zapomnieniu lista jest pusta. Q nadal może przeczytać wypowiedź w zwykłym widoku P026. Są to lokalne próby pod nadzorem. W próbie z Node `5c9b5e4b0` po upływie prywatnego terminu z otwartych kart Chromium zniknęły przegląd przedłużenia i lista własnych wypowiedzi. Przeglądarka nie wysłała żądania. Właściciel odmówił spóźnionego zatwierdzenia. Po ponownym odczycie obie listy były puste. W Node `acf2d1c69` nadzorowany widok powiązań i obie listy zapisanych decyzji respektują najwcześniejszy skończony termin wybranych rekordów osobistych z [P036](036-memarium.md#link-decision-owner-for-p036-008). W Node `d46a12479` także pierwszy przegląd sugestii wygasa wraz z wybranym rekordem osobistym, nawet jeśli inny rekord z tej samej partii wygasa wcześniej. W Node `345fbc86b` czas wyświetlania danych prywatnych ogranicza też termin dostępu do Vaulta. W Chromium symulowany powrót w chwili upływu terminu usunął panel bez zapytania i bez zapisania wyboru. |
| P013-DFR-004 | Autorstwo powiązanej pogłoski | done | P015 Gate B; Story 005 | Podpisany sygnał v4 wskazuje lokalnie przyjęty publiczny sygnał w tym samym profilu i kontekście. [Kontrakt dołączenia](013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#b-public-relation-and-private-proposal) określa granicę epoki i ponowienie po zmianie dowodu. Bramka B zakwalifikowała SQLite i jeden niezmodyfikowany Synapse w obrębie jednego okna publikacji. `node:docs/evidence/whisper-contextual-grouping/2026-11-30-gate-b/README.md`. |
| P013-DFR-004-RELAY | Wynik publikacji dla autora na każdym relayu | done | P013-DFR-004 | Kampania A1a z 2026-12-02 zaliczyła 17 scenariuszy SQLite z dokładnym odtworzeniem offline i 51 testów komponentowych. Objęła utratę celu po preflighcie, ograniczone ponowienie tych samych bajtów przez AD przed D, podpisany brak commitu na zamkniętej rewizji, utracone odpowiedzi i niezależną admisję przy niedostępności jednego z relayów. Dwa relaye działały na jednym hoście. Trwałe przejęcie należy do P035-019-DEFER. `node:docs/evidence/agora-publication-delivery/2026-12-02-named-sqlite/README.md`. |
| P013-DFR-004-REVISE | Sprostowanie i odwołanie poparcia dla publicznego sygnału kontekstowego | done | P013-DFR-004-RELAY; P035-019-DEFER; profil źródła P015 v6; P013-ADC-005-V6 | Zwykłe autorstwo sygnału v5 na profilu v6 z SQLite i Synapse. Sprawdź odmowę referencji po private reset, ciągłość ochrony trasy, odroczoną korektę, trwałość zatrzasku, zmianę podstawy ADC przy tym samym N, odwołanie przed albo po dotarciu celu oraz lokalny odczyt historii. Kwalifikacja z 2026-12-10 obejmuje osiem zwykłych przebiegów na dwóch autorytetach SQLite i dwóch relayach Matrix korzystających z jednego serwera Synapse. Prawo trasy i retencję sprawdzają nazwane testy komponentów. Federacja między serwerami i niezależna próba operatorska mają osobny zakres. Dowód: `node:docs/evidence/whisper-publication-revisions/2026-12-10-contextual-revision/README.md`. Po przeglądzie 2026-12-11 ponownie zakwalifikowano te same osiem przypadków. `node:docs/evidence/whisper-publication-revisions/2026-12-11-contextual-revision/README.md`. |
| P013-DFR-004-OPERATOR | Przebieg na dwóch węzłach i samodzielność operatorów | partial | P013-DFR-004-RELAY; P013-DFR-004-REVISE; P026-003-REVISE | Przypięta regresja SQLite przeszła 2026-12-11 w dwóch izolowanych sesjach przeglądarki. Zakres obejmuje wyniki obu relayów, lokalną historię i odwołanie poparcia, powiązaną odpowiedź i cofnięcie zgody przed oczekującym ponowieniem. Dotychczasowe obserwacje operatorskie są częściowe. Próbę samodzielności wznowić, gdy interfejs prowadzi do właściwego podglądu, wskazuje źródło wymaganych wartości i pozwala odnaleźć zapisaną operację po utracie sesji. `node:docs/audits/WHISPER-OPERATOR-EXERCISE-2026-12-10.md`. Sterownik czeka na zapis wyniku AD przed odczytem admisji z relaya. `node:docs/evidence/whisper-publication-revisions/2026-12-11-contextual-revision/README.md`. |
| P013-DFR-004-RETURN | Powrót do zachowanej operacji w zwykłym UI | done | P013-DFR-004-REVISE; [P015-011-LOOKUP](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#retained-operation-lookup); [P035](035-agora-topic-addressed-record-relay.md#operation-stop-and-observation) | U2 w dwóch sesjach przeglądarki. Po utracie sesji odnaleźć właściwą odpowiedź wśród podobnych prac, odczytać wyniki miejsc i zatrzymać wysyłki bez przepisywania identyfikatorów. W A01–A15 wykazać brak dodatkowego podpisu, emisji po zatrzymaniu i zdalnej obserwacji po indywidualnym cofnięciu. Osobno ocenić samodzielność ludzi. Automatyczna próba w przeglądarce i 36 kontroli komponentowych spełniły predykat offline na Node `981a9abd6` i Orbidocs `2d451df8` (`20261227-01`). 28 grudnia 2026 potwierdzono retencję operator-only i świeże odtworzenie z ORB oraz BIGBOY, w tym odtworzenie z BIGBOY w izolacji. Raport w Node znajduje się w `docs/evidence/whisper-publication-revisions/2026-12-27-operator-return/`. Zamknięcie obejmuje tylko automatyczną próbę operatora. |
| P013-DFR-004-NOTICE | Autorstwo z ogłoszenia | todo | P013-DFR-004; P013-ADC-007 | S014-A21: dopuszczenie rodzaju celu, autorstwo przy widocznym wyłącznie ogłoszeniu, odmowa błędnych krotek i ochrona identyfikatora ukrytego sygnału. |
| P013-DFR-005 | Decyzja o koniunkcji w transmisji | todo | P013-DFR-001; P078-011–012 | Porównanie wyłącznie OR ze złożonymi terminami koniunkcyjnymi na korpusie fixture’ów raportuje pełność i precyzję lokalnych dopasowań, bajty na epokę oraz szacowaną liczebność zbioru anonimowości na zapytanie. Decyzję zapisuje się w tej sekcji; do tego czasu domyślne pozostaje wyłącznie OR. |
| P013-DFR-006 | Przekazanie do pokoju zrzeszenia z udostępnianiem prac | todo | P070; S018; P036-007 | Po opt-in przekazanie do Room oferuje wklejony tekst, powiązany wątek wiadomości i linki zewnętrzne. Udostępnienie załącznika Memarium wymaga jawnego obniżenia klasyfikacji dla każdego udostępnienia i pokazuje audytorium Room; linki zewnętrzne niosą ostrzeżenie o wyjściu poza gwarancje. Dołączenie do pokoju niczego nie udostępnia automatycznie. |

### Prywatny szkic uczestnika v1 {#participant-intake-v1}

P013-PA-001 ustala kontrakt właściciela, P013-PA-002 odpowiada za wykonanie.
[P024](024-capability-passports-and-network-ledger-delegation.md#represented-participant-admission-v1)
dostarcza uczestnika, generację i dokładne uprawnienie. Odbiorca hosta
`whisper-intake` przyjmuje jedno [żądanie](../../schemas/whisper-intake-command.local.v1.schema.json)
i zwraca jeden [wynik](../../schemas/whisper-intake-result.local.v1.schema.json).
Wymagamy odblokowanego klucza i ważnej dzierżawy uczestnika. Przed rezerwacją
wiążemy wejście, czynność i rodzinę odpowiedzi. Limit każdego dokumentu
wynosi 128 KiB w JCS. Odrzucamy duplikaty, obce pola i nieobsługiwane wersje.

| Czynność | Dokładna operacja P072 | Cel | Skutek |
|---|---|---|---|
| `list` | `whisper.participant.intake-list` | `list-own-drafts` | Strona dopuszczonych opisów. |
| `detail` | `whisper.participant.intake-detail` | `read-own-stage` | Tylko bieżący etap wskazanej rewizji. |
| `result` | `whisper.participant.intake-result` | `recover-own-write` | Tylko pierwotne potwierdzenie. |
| `create` | `whisper.participant.intake-create` | `create-own-draft` | Tekst ręczny → raw-private. |
| `receive` | `whisper.participant.intake-receive` | `accept-reviewed-source` | Dopuszczone źródło → raw-private. |
| `redact` | `whisper.participant.intake-redact` | `edit-own-redaction` | Surowy tekst lub redakcja → redaction-draft. |
| `candidate` | `whisper.participant.intake-candidate` | `edit-own-candidate` | Redakcja lub kandydat → candidate-ready. |
| `quarantine` | `whisper.participant.intake-quarantine` | `quarantine-own-draft` | Edytowalny etap → quarantined. |
| `discard` | `whisper.participant.intake-discard` | `discard-own-draft` | Edytowalny etap → discarded. |

Każdy dokładny cel `host/<operacja>` wymaga prywatnej trasy lokalnej,
rejestracji i aktywnego uprawnienia. Wykluczamy publiczny dostęp,
delegowanie, federację, alias operatora, wieloznaczniki i dziedziczenie
ogólnego grantu `whisper.intake`. P080-049 osobno sprawdza restart i ponowną
admisję. Nadzorowana projekcja może korzystać wyłącznie z `list` przez
odrębnie zarejestrowane odwzorowanie P080-048 ze świeżym kontekstem rodzica
i zawężonym kontekstem potomnym. Kontrakt nie instaluje trasy modułu.
Bajty etapów pozostają w zaufanej granicy redakcji. Przeglądanie niczego
nie tworzy, nie odblokowuje klucza, nie certyfikuje i nie publikuje.

#### Piecza i kontynuacje {#custody-and-continuations}

Obowiązuje dotychczasowy słownik stanów. Kwarantanna i porzucenie są
ostateczne. Każdy tekst prywatny mieści się w 16 384 bajtach UTF-8 i zawiera
coś poza białymi znakami. Tworzenie nadaje losową 32-bajtową referencję
w base64url bez dopełnienia oraz rewizję 1. Udana edycja porównuje i zwiększa
rewizję szkicu. Przy zatwierdzeniu i wydaniu ponownie sprawdzamy uczestnika,
dzierżawę, uprawnienie, czas życia i rewizję. Na liście i w szczegółach dostępne
czynności wynikają z etapu, aktualnych uprawnień i limitu rewizji.
Ostatnia rewizja służy wyłącznie do kwarantanny lub porzucenia szkicu.
Odczyt i przegląd kandydata nie zużywają rewizji. Przy zapisie właściciel
ponownie sprawdza numer wynikowej rewizji.
Utworzenie szkicu wymaga aktualnego uprawnienia, wolnego miejsca i limitu
rewizji pozwalającego także na późniejsze zakończenie pracy. Do chwili
potwierdzenia usunięcia członkostwa szkic nadal zajmuje miejsce. Sprawdzamy
je przy wydaniu listy i w transakcji zapisu. Sama zmiana uprawnienia do
tworzenia szkiców nie unieważnia kursora.
Przegląd wymaga kandydata.
[Oba przeglądy](#participant-review-of-a-contribution) używają bieżącej
rewizji, jej pochodzenia oraz dokładnego tematu i treści. Certyfikacja,
przegląd, podpis, zgłoszenie i ujawnienie mają osobne wyniki. Zapisany
podpis odczytujemy przez P015, admisję przez P035.

Migracja SQLite dodaje kolumnę właściciela dopuszczającą NULL. Takie
wiersze pozostają wyłącznie u operatora. Przypisanie wymaga odrębnej
zgody migracyjnej i wykazanego pochodzenia. Po wycofaniu wersji stary
czytnik musi odmówić otwarcia magazynu uczestnika. Materiał, limity, klucze
operacji, synchronizacja i sprzątanie są odrębne dla każdego uczestnika.
Pieczętujemy wszystkie etapy. Od utworzenia obowiązuje decyzja P036-004
ograniczona pieczą. Sprawdzamy ją przy każdym użyciu. Edycja i ponowienie
nie odnawiają terminu. Dokładne rewizje etapów synchronizujemy przez
[P036-014](036-memarium.md#participant-resource-selection-v1) w przestrzeni
Personal wyłącznie dla właściciela. Żaden etap nie trafia do ogólnego
widoku. Zastąpienie, wygaśnięcie lub porzucenie natychmiast zamyka dostęp
do poprzednich bajtów, także przez wcześniejsze wyniki. Uzgadniamy zaległe
wycofania. Prywatne potwierdzenie ma własny termin. Awaria synchronizacji
nie zmienia właściciela ani nie uprawnia do obejścia tej drogi.

Dla klasy Personal / `whisper-intake-draft` obowiązuje [para ustawień przyjęta przez instalację](091-file-backed-configuration-and-explainable-composition.md#p036-memarium-retention-horizon-consumer).
Domyślny czas musi być skończony i mieścić się w limicie. Właściciel
wiąże instalację, generację aktywacji, rozstrzygnięcie i limity partycji.
Przeglądarka nie może podać tego wiązania. Pod blokadą sesji sprawdzamy
je przed otwarciem dziennika oraz po przygotowaniu widoku. Powrót do
dawnych wartości nie przywraca wcześniejszego wyboru. Zmieniony czas
domyślny dotyczy tylko nowych szkiców. Odczyt, ponowienie i edycja
zachowują pierwotny termin. Nadzorca nadal musi mieć ważne uprawnienie.

Stronicowanie stosuje [prawo P036](036-memarium.md#participant-resource-selection-v1)
na indeksie uczestnika według niezmiennego czasu utworzenia i referencji
szkicu, malejąco. Ustalamy granicę wstawień. Filtr i aktualne uprawnienia
poprzedzają limit 1–64 widocznych opisów. Kontynuacja wiąże widok, aktora,
odbiorcę, politykę, filtr i dzierżawę na najwyżej dziesięć minut.
Zmiana wiązania wymaga odświeżenia. Etapy mogą się zmienić między stronami.
Pomijamy wygasłe szkice. Nie ujawniamy liczby ani ostatniego ukrytego elementu.

Przed wysłaniem właściciel rezerwuje prywatną losową 32-bajtową referencję
zmiany na najwyżej dziesięć minut w granicach bieżącej dzierżawy.
Wywołujący nie nadaje nowych kluczy. Zużyte referencje nie wracają do puli.
Właściciel wiąże ją z dokładnym JCS żądania i tożsamością producenta,
jeśli występuje. Zmiana, źródło, retencja, intencja synchronizacji i trwałe
potwierdzenie powstają atomowo. Zapis i odczyt wyniku zwracają
`action=result` z pierwotnym etapem, rewizją i czasem. Odczyt ograniczamy
pierwotnym terminem szkicu i pieczy, również po porzuceniu. Do tego czasu
zachowujemy nieprzezroczysty znacznik użytego klucza. Dokładne ponowienie
po świeżej admisji zwraca wyłącznie potwierdzenie. Zmienione wejście powoduje
konflikt. Po utracie odpowiedzi najpierw sprawdzamy wynik. Brak lub
wygaśnięcie potwierdzenia daje `result-unknown`. Nie orzekamy braku skutku
i nie ponawiamy automatycznie. Nowy skutek wymaga żywej rezerwacji.
Upływ jej okna wyklucza ponowne otwarcie starej operacji.

#### Granica sprawdzonego producenta {#reviewed-producer-boundary}

Dla `receive` rozwiązujemy referencję już dopuszczonego prywatnego
przekazania. Używamy [szkicu P078](../../schemas/weak-signal-whisper-draft.local.v2.schema.json)
i sprawdzamy skróty znaleziska i przeglądu w ich oryginalnych kodowaniach.
Wejściem `handoff/digest` jest JCS poniższej uporządkowanej krotki.
Stosujemy SHA-256 z prefiksem `sha256:` i base64url bez dopełnienia.

```text
["orbiplex.whisper-intake-handoff.v1", producerId, producerContract,
 "whisper-intake", receiverContract, subjectRef, handoffRef,
 draftV2, reviewedIntentDigest, claims, custodyUntil]
```

Właściciel dostarcza uczestnika i zweryfikowaną jawną intencję przyjęcia.
Skrót intencji obejmuje JCS krotki
`["orbiplex.whisper-intake-consent.v1", subjectRef, handoffRef, producerId, producerContract, "whisper-intake", receiverContract, draftId, reviewDigest, "accept-reviewed-source"]`.
W obu krotkach zapisujemy terminy pieczy w UTC z dziewięcioma cyframi po kropce i końcowym `Z`. Wewnątrz draftV2 zachowujemy pierwotne znaczniki czasu.
Używamy `draft/id` i `source/review-digest` z draftV2.
W kolejności ze szkicu wiążemy każde roszczenie z niezmiennym oryginałem
lub reprezentacją, migawką, klasyfikacją, generacją, skrótem i wyłącznym
terminem. Wymagamy co najmniej jednego oryginału. Każdy element `claims`
ma postać `[claimFromDraft, contentDigest, until]`. Dokładne bajty materiału
skracamy tym samym algorytmem. Obowiązuje najwcześniejszy termin.
Przed pierwszym zapisem sprawdzamy producenta, odbiorcę, docelowego
uczestnika, przegląd, klasyfikację i wszystkie terminy. Jedynym wejściem
tekstowym jest dopuszczone zredagowane streszczenie z chronionym
pochodzeniem. Odzyskanie potwierdzenia nie wymaga odczytu u producenta.
Referencja nie upoważnia do pobierania, używania kluczy ani publikacji.
Szkic P078 nadal wymaga przeglądu publikacji v3. Edycje zachowują to
pochodzenie. W tej gałęzi nie udostępniamy czynności tworzenia kandydata
v2. Integrację producenta prowadzą P078-017/018.

Wadliwy dokument daje `invalid-request`. Brak uprawnienia lub dzierżawy
rozstrzygamy przed wyszukaniem. Obcy, historyczny i nieobecny cel daje to
samo `not-available`. Nieaktualna uprawniona rewizja daje `refresh-required`,
podmiana klucza `operation-conflict`, zmiana przeglądu `review-changed`,
koniec pieczy `custody-expired`. Odróżniamy `source-unavailable` od
`owner-unavailable`. Odczyty można wznowić po odzyskaniu zależności.
Przekroczenie budżetu oznacza `limit-exceeded`, bez obcinania wyniku.
Sprawdzamy odmowy bez skutków przy zmianie uczestnika, wersji,
producenta, kolejności roszczeń, przeglądu i po terminie.

P013-PA-001 zamyka kontrakt i testy zgodności. W Node sprawdzamy kształt dokumentów w
`schema-gate/tests/participant_intake.rs` (b2a6f95de), przekazanie materiału w
`whisper-intake/src/reviewed_source/tests.rs` (dde8b6b94) i powiązanie podglądu w
`whisper-authorship/tests/retained_preview.rs` (20b52799b).
P072 rejestruje dziewięć prywatnych operacji (c564cc068). Integracja i kwalifikacja pozostają w P013-PA-002/003 i P078-017/018.

### Przegląd wkładu przez uczestnika {#participant-review-of-a-contribution}

P013-PA-001/003 zapisuje dwie jawne decyzje dopuszczonego uczestnika.
Redaktor lub model może zaproponować kandydata. Oba przeglądy zatwierdza
wyłącznie bieżący uczestnik. Obie podstawy pozostają w jego prywatnej
partycji. API zwraca dane złożone przez właściciela. Odesłanie skrótu
nie uwierzytelnia aktora ani nie dostarcza podstawy.

1. Przed certyfikacją [przegląd kandydata](../../schemas/whisper-candidate-review.local.v1.schema.json)
   wiąże nieprzezroczyste referencje uczestnika i szkicu, rewizję szkicu,
   kandydata, pochodzenie, odbiorców, warunki, zakres ujawnienia i wyłączny
   termin przeglądu. Pokaż rzeczywiste wartości. Nym jest zbędny. Powtórzenie
   tego kroku usuwa drugą decyzję nawet dla identycznego kandydata.
2. Po certyfikacji [przegląd dokumentu](../../schemas/whisper-contribution-review.local.v1.schema.json)
   wiąże tego samego uczestnika i zweryfikowany pierwszy skrót z referencją
   certyfikacji, skrótem certyfikatu, profilem, kontekstem, epoką i skrótem
   dokładnego podglądu P015 tej operacji. Pokaż wybrany nym, dokładną treść,
   publiczne pola, odbiorców i warunki. Wyłączny termin wyznacza najwcześniejszy
   z terminów pierwszego przeglądu, certyfikatu i podglądu. Pierwszy termin
   uwzględnia wcześniejsze ograniczenia szkicu i polityki.

Z każdej podstawy usuń tylko jej własne `review/digest`. Po prefiksie
`sha256:` zapisz bez dopełnienia base64url wyniku SHA-256 z JCS tablicy
`["orbiplex." + schema, basis]`. Pierwszy element to połączony napis domeny
z pełną nazwą schematu i wersją. Cztery wejściowe skróty wskazują dokładne
kanoniczne wartości kandydata, pochodzenia, odbiorców i warunków u właściciela.
Zachowaj istniejący skrót podglądu P015 i dokładne napisy czasu UTC.
Przed ostatecznym przeglądem i ponownie przed nowym podpisem odtwórz pierwszą
podstawę z bieżącego, autoryzowanego szkicu i sprawdź zgodność z dokumentem P015.

Zmiana pierwszej podstawy wymaga powtórzenia obu przeglądów. Zmiana
ograniczona do drugiej wymaga ponownego zatwierdzenia dokumentu. Na granicy
skutku sprawdź aktualność uprawnienia i oba terminy. Po sukcesie nie wolno
podpisać ponownie. Za odzyskanie wyniku odpowiada P015. Podpis nie uprawnia
do wyboru trasy, publikacji ani zapamiętania autorstwa.

#### Prywatne decyzje o kandydacie {#private-candidate-decisions}

P013 odpowiada za [polecenia](../../schemas/whisper-candidate-command.local.v1.schema.json)
i [wyniki](../../schemas/whisper-candidate-result.local.v1.schema.json).
Właściciel `whisper-intake` wymaga osobnych lokalnych uprawnień P024.
Żadne z nich nie pozwala edytować szkicu, wystawiać certyfikatu,
zatwierdzać dokumentu ani go podpisywać.

| Akcja | Dokładna operacja | Cel | Skutek |
|---|---|---|---|
| `review` | `whisper.participant.intake-review` | `review-own-candidate` | Odczyt aktualnego kandydata, podstawy i referencji bieżącej decyzji lub null przed zatwierdzeniem. |
| `approve-candidate` | `whisper.participant.intake-approve` | `approve-own-candidate` | Porównanie okazanej podstawy i poprzedniej decyzji. Zapis świeżej decyzji i zwrot tylko jej identyfikatorów. |

Wymagaj dopuszczonego uczestnika, aktywnej dzierżawy, zgodnego
członkostwa Personal i aktualnego kandydata utworzonego ręcznie.
Podstawę ogranicza termin szkicu. Sprawdzaj uprawnienie, politykę,
pieczę i czas ponownie przy zatwierdzeniu zapisu i przed wydaniem
wyniku. Właściciel rezerwuje losową referencję operacji jak dla zapisu
szkicu. Staje się ona nową `approval/ref`. Wymagaj jawnej
`previous/approval` z null wyłącznie przy pierwszej decyzji dla tej
rewizji. Przy zapisie porównuj dokładny etap i poprzednią decyzję.
Rozbieżność wymaga nowego przeglądu. Kolejne zatwierdzenie zastępuje
poprzednią generację również przy identycznej treści.

Zachowuj najwyżej jedną chronioną decyzję obok zapieczętowanego etapu
i do tego samego terminu. Zachowaj rewizję szkicu, materiał,
członkostwo i potwierdzenia etapów. Edycja unieważnia decyzję w tej
samej transakcji. Po upływie terminu odmów dostępu i usuń decyzję
razem ze szkicem przy sprzątaniu. Po utracie odpowiedzi wykonaj
`review` z nowym uprawnieniem i porównaj zwróconą referencję z rezerwacją.
Dokładne ponowienie aktualnej decyzji może zwrócić jej potwierdzenie.
Nie przywracaj zastąpionego zatwierdzenia ani nie wyprowadzaj go ze
skrótu. Brak decyzji nie daje uprawnień. P015 wymaga aktualnej generacji
aż do wykonania skutku. Kontrakt pozostaje lokalny.

Po zatwierdzeniu pokaż możliwość sprawdzenia [lokalnych opcji certyfikacji](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#applicant-selection-and-recovery)
tylko z osobnym uprawnieniem P015. Powiąż odczyt z tą samą sesją, rewizją
szkicu, skrótem przeglądu i referencją zatwierdzenia. Przed wydaniem strony
sprawdź ponownie oba uprawnienia oraz wcześniejsze opcje. Nowa decyzja
unieważnia wynik nawet przy identycznej treści. Pusta lista zachowuje
zatwierdzenie. Referencje wyboru i rezerwacji pozostają poza przeglądarką.

#### Zgodność kandydata z lokalną publikacją {#candidate-correspondence-for-local-publication}

Dla uczestnika obowiązuje istniejący
[szkic lokalny](../../schemas/whisper-signal-draft.local.v1.schema.json).
P015 uzupełnia go do sygnału v2 na profilu v4 z jawnym wyborem użycia.
Walidator kompletnych sygnałów v1 nadal obsługuje ścieżkę operatora.
Sprawdzamy limit tematu Agory oraz NFC. Odrzucamy pola hosta,
rozszerzenia sprawy i zakres `private-correlation`.

Dla każdej podstawy liczymy SHA-256 z JCS i zapisujemy w base64url bez
dopełnienia z prefiksem `sha256:`. Nazwy i domenę wiąże przegląd.

| Podstawa | Dokładne wejście skrótu |
|---|---|
| Kandydat | Cała dopuszczona treść szkicu z zachowaniem obecności lub braku pola schematu. |
| Pochodzenie | Niepusty, dopuszczony obiekt pochodzenia tej rewizji. Dla ręcznego wpisu `{"origin":"manual"}`. Dowody producenta pozostają prywatne. |
| Odbiorcy | `[topic/key, disclosure/scope]` |
| Warunki | `[routing/profile, routing/failure-mode, forwarding/max-hops, relay/acceptable-classes, forwarding/budget]`. Brak opcjonalnego pola kodujemy jako JSON null. |

Przy każdym przeglądzie ostatecznym i przed podpisem odtwarzamy podgląd
z pierwotnego czasu i nonce’u, bieżącego dopuszczonego szkicu
i zweryfikowanego certyfikatu. Wymagamy zgodności skrótu całego dokumentu
P015 wraz z dowodem. Z tego samego dokumentu i certyfikatu wyprowadzamy
pola drugiego przeglądu. Osobno sprawdzamy aktualnego właściciela,
rewizję, obie decyzje, status i terminy. Zgodność skrótów nie nadaje uprawnień.

### Tracker dostępu uczestnika – 2026-11-06 {#participant-access-tracker-2026-11-06}

Te proponowane zadania implementują domenowe warunki wstępne
[P098 §8](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper).
P013 jest właścicielem pieczy nad intake i przejrzanego kandydata, P015/S026
odpowiadają za zachowane operacje kryptograficzne aktora, a P026 za projekcję
widza. Uzgodnienie kontraktów poprzedza obie ścieżki runtime. P098 pozostaje
integracją UI na dalszym etapie; żadne zadanie właściciela nie wymaga jego
ukończenia. P013-DFR-003 używa wynikowych lokalnych referencji dla „Moich
pogłosek”, zamiast wprowadzać kolejny magazyn autorstwa. Poniższe wektory granicy
odbiorcy i przekazania zewnętrznego używają fixture’ów dopuszczonych przez
właściciela; nie czekają na adapter Web/Harvester. P078-018 odpowiada za faktyczną
integrację producenta i odbiorcy. P013-PA-002 obejmuje autoryzowane podsumowanie
szkicu i odczyt wyniku, zanim dostępne staną się certyfikacja lub publikacja.

| ID | Pozycja | Status | Zależności | Rezultat i bramka | Konsumenci (nie warunki wstępne) |
|---|---|---|---|---|---|
| P013-PA-001 | Zamrożenie intake uczestnika i przekazania kandydata | done | P024-009; P036-012; P036-004 | [API](#participant-intake-v1). Zamrozić własność uczestnika, powiązania producenta/widoku oraz retencję/pieczę nad surowym wejściem, szkicami, rewizjami kandydatów, lokalnym SQLite i synchronizacją Memarium. Zdefiniować wykluczenie/migrację legacy, ograniczone API list/szczegółów/mutacji i dokładne przekazanie kandydata/proweniencji/audytorium/digestu przeglądu do P015. Aktor pochodzi z dopuszczonego kontekstu; ID nie są grantami. Zamrozić mapowania schematów/tras/rejestru i negatywne fixture’y. Publiczne przeglądanie nie tworzy intake, nie wydaje nymu ani nie odblokowuje klucza. Uwzględnić ograniczoną aktywność/status uczestnika i referencje do odzyskiwalnych szkiców z rewizją właściciela, retencją, dozwoloną kontynuacją i semantyką nieznanego wyniku; są to domenowe projekcje odczytu, nie magazyn historii UI. Uwzględnić przekazanie od zewnętrznego, przejrzanego producenta: dokładne digesty źródła/reprezentacji i przeglądu, klasyfikację, skończoną pieczę/wygaśnięcie, zamierzonego uczestnika-właściciela i wersje kontraktów producenta/odbiorcy. Przyjmować tylko referencje dopuszczone przez właściciela; ustalenie, intencja szkicu ani receipt źródła nie przenoszą władzy podpisania/publikacji. Zamrozić osobne wyniki szkicu/przeglądu/podpisu/przedłożenia/ujawnienia i autorytatywne wyszukiwanie po utracie odpowiedzi; niezgodne wersje lub wygasła piecza odmawiają bez ponownego pobrania lub odtwarzania skutku. [Usuwalna referencja](#private-authorship-memory). | P013-PA-002; P015-009; P098-010c |
| P013-PA-002 | Izolacja intake uczestnika i zachowanych etapów | todo | P013-PA-001; P024-010; P036-014; P080-049 | Wdrożyć intake związany z uczestnikiem, zabezpieczenia odczytu/edycji oraz synchronizację/czyszczenie etapów pod władzą modułu i uczestnika. Dowieść izolacji O/P/Q w SQLite i Memarium, jawnej atrybucji legacy, restartu/replayu, retencji i odmowy przy niedostępności właściciela. Etapy surowe/szkicowe pozostają wewnątrz dopuszczonej prywatnej granicy redakcji i poza ogólnym odkrywaniem pamięci. Użyć fixture’ów kandydatów; zadanie nie wymaga certyfikacji/podpisywania ani ukończonego UI. Dodać jawną, nullable kolumnę właściciela-uczestnika do SQLite intake: istniejące wiersze NULL pozostają wyłącznie legacy/operatorskie i nigdy nie są przypisywane na podstawie bieżącego logowania. Ścieżki uczestnika wymagają właściciela nie-NULL. Podzielić klucze operacji/idempotencji i czyszczenie etapów według właściciela; przejrzeć migrację i rollback bez ujawniania uczestnika przez cudzą przestrzeń nazw. Dostarczyć ograniczoną projekcję aktywności/statusu/wznowienia z tego samego magazynu właściciela, z niezależnym zachowaniem kontynuacji i wygasłego szkicu. Retencja intake nadal jest tu wymagana; oddzielenie powiązań producenta od odczytów eksploratora nie odracza czyszczenia. Ponownie walidować powiązania podmiotu, źródła i pieczy producenta/odbiorcy przed przyjęciem zewnętrznego szkicu; ograniczyć klucz operacji i wyszukiwanie wyniku do uczestnika. Zachować dokładne wcześniejsze wyniki po utracie odpowiedzi i oddzielić awarie źródła/właściciela od braku szkicu. Node `98f86ecb0` sprawdza ręczny szkic w pamięci, redakcję, przegląd kandydata i wybór certyfikacji. W testach materiał P078 wymaga osobnego przeglądu v3 także po kolejnych edycjach. Node `b67b31235` aktualizuje bazę operatora bez przypisywania dawnych wpisów. W `b567e46af` rejestracja wiąże osobny plik z losowym identyfikatorem każdej partycji. Zamiana lub utrata pliku powoduje odmowę. Binarium v3 odmówiło otwarcia wypełnionej bazy testowej uczestnika i pozostawiło jej bajty bez zmian. W `5c6a6a3f9` testy prywatnego portu hosta obejmują zapieczętowany szkic, restart, odczyt potwierdzenia po edycji, odmowę po zmianie uprawnień i wycofanie transakcji po zmianie polityki. W `3c49ee77c` i `f31a0eab6` testy właściciela i prywatnego portu hosta obejmują strony szkiców, stałą granicę wstawień, równoległe zmiany oraz odrzucenie cudzego lub nieaktualnego kursora po zmianie uczestnika i restarcie. W `c6fe9e7ab` i `7ed73aaf3` testy obejmują synchronizację z kolekcją Personal po commicie i osobno autoryzowaną naprawę przy aktywnej dzierżawie. W `c60bce102` i `0ebc5afd0` obejmują wygaszanie, sprzątanie przy zablokowanym kluczu, wycofanie po restarcie i konkurencję dwóch partycji. W `a3c220710` uruchomiony demon obsługuje dwóch uczestników z niezależnym limitem po jednym szkicu. Po restarcie właściciel odzyskuje dokładne potwierdzenie i zgodę na kandydata. Dla drugiego uczestnika wynik jest nieznany, a szczegóły niedostępne. W `c3a12d095` zarejestrowane zadanie S020 usuwa oba zatwierdzone szkice w chwili wygaśnięcia przy zablokowanych Vaultach. Po restarcie odblokowanie Q pozwala rozliczyć tylko wycofanie Q. Dla P przegląd i potwierdzenie pozostają niedostępne, a lista jest pusta. Po odblokowaniu P następny przebieg rozlicza wycofanie P dokładnie raz. Test dostarcza politykę, uprawnienia, fazę pracy demona i zegar sesji. Węzeł `29d38c7bc` sprawdza po restarcie P/Q osobne uprawnienia do listy, szczegółów i przeglądu kandydata. Zmiana etapu, dzierżawy, uprawnienia lub polityki wstrzymuje wydanie prywatnego wyniku. Widok tylko do odczytu w `e50432395` pozwala wybrać wyłącznie pozycje udostępnione przez właściciela. W `748497b68` osobny proces menedżera po restarcie odzyskuje utracone potwierdzenie Q z pierwotnego zapytania. Dla P wynik pozostaje nieznany. W kolejnych sesjach Chromium otwiera kandydata P, surowy szkic Q i ponownie kandydata P. Ta wersja podstawiała politykę retencji. W `f3f9412ec` menedżer stosuje oba ustawienia po zatwierdzeniu w instalacji testowej. Chromium ponawia próbę P/Q/P po restartach. W osobnej próbie nadzorowanej w `c25fbe574` uczestnik P zapisuje z Chromium oryginał. Po restarcie menedżera wraca do szkicu bez pobrania pierwszego potwierdzenia, redaguje tekst i przygotowuje ręcznie kandydata. Każda edycja prowadzi do osobnego odczytu potwierdzenia. Pierwsza akceptacja dotyczy pokazanej rewizji. Zmiana grona odbiorców unieważnia decyzję. Nowa sesja P tylko do odczytu widzi ponowną akceptację. Q nie widzi szkicu. W próbie na `26f463da2` Q tworzy i edytuje szkic w Chromium, gdy jedyne miejsce P jest zajęte. Po utracie przekierowań Q odzyskuje obie wersje. Po odrzuceniu szkicu przez osobne polecenie właściciela Q widzi w nowej sesji tylko wpis końcowy. P nadal widzi zaakceptowanego kandydata. W `52342a511` prywatny host przez najwyżej 120 sekund od otrzymania wskaźnika może sprawdzić to samo potwierdzenie po utracie przekierowania i odpowiedzi na pierwszy odczyt. Odświeżenie usuwa uchwyty formularzy i ponawia autoryzację odczytu. Nowa sesja zaczyna od listy właściciela. W `729cdf55b` po restarcie podpisany moduł listy P015 wymaga nowych uprawnień, a prywatna decyzja pozostaje u hosta. Kolejna akceptacja tej samej treści unieważnia poprzedni wskaźnik. W instalacji testowej B11 w Node `9575f2e96` aktywna sesja traci dostęp do potwierdzenia akceptacji po upływie terminu, jeszcze przed sprzątaniem. Po sprzątaniu S020 przy zablokowanych kluczach i restartach żaden z uczestników nie odzyskuje dawnego wyniku ani nie widzi treści szkicu w Chromium. W tej instalacji Node `d4c41e058` sprawdza automatyczne sprzątanie przy starcie i w następnym cyklu. Próba w Chromium przy `f4a49244b` potwierdza, że po zmianie tekstu oraz po zmianie zachowania przy awarii trasy trzeba ponownie zaakceptować kandydata, również po restarcie. Lista i szczegóły zachowują ostatnią rewizję na kwarantannę lub porzucenie (`53df01b48`). W Node `d7ca64a0e` po utracie odpowiedzi na utworzenie szkicu i restarcie usługi uczestnik może edytować zapisany szkic w Chromium. W pełnej partycji formularz tworzenia pozostaje niedostępny. Obsługa we wdrożeniu, integracja producenta i kwalifikacja pozostają otwarte. | P013-PA-003; P098-006; P098-014 |
| P013-ARCHIVE-001 | [Wspólne archiwum publicznych pogłosek](#shared-public-archive) | todo | P007-LP-002 (nadzór); P035; P036-012; P036-014; S020 | Jeden konsument P013 w hoście czyta wszystkie dopuszczone publiczne pogłoski z lokalnej Agory bez danych o autorstwie. B24 wymaga odbioru z innego węzła, wykrycia tematów i odtworzenia pełnego członkostwa bez przypisania do uczestnika. Node `1f3c2ec53` i `fd156345c` sprawdzają wykrywanie tematów z limitem i ciągłość stron SQLite. Testy odczytują dokładne bajty lokalnej publikacji v2 i wznawiają odczyt od przyjętego sygnału v5 po wskazanym punkcie kontrolnym. Syntetyczna zależność ma niepełny dowód, więc odczyt od początku kończy się odmową. Node `e654c2b7b` sprawdza u właściciela P036 trwałość członkostwa we wspólnej kolekcji wraz z dokładnymi bajtami. Node `b45457e3f` łączy konsumenta P013 z magazynem przy testowych uprawnieniach. Na obu lokalnych ścieżkach B07 konsument po przerwaniu procesu między zapisem P036 a przesunięciem kursora odzyskuje jeden wspólny wpis v2. Po włączeniu pokrycia Node `6f78594b6` rezerwuje każdą nową pozycję w transakcji przyjęcia. Node `686c5a3f8` zwalnia tylko ciąg pozycji potwierdzony trwałym zapisem kursora. Oba warianty B07 sprawdzają jedno zwolnienie po restarcie przy testowym uprawnieniu i po zatrzymaniu usługi. Node `8660a3961` sprawdza też zwolnienie pozycji w działającej, nadzorowanej usłudze SQLite z testowymi uprawnieniami. Po odmowie potwierdzenia konsument wznawia pracę od zapisanego kursora bez ponownego dopisania rekordu. Node `2b6be31ad` wiąże osobny klucz zarządcy z jedną publiczną kolekcją. Node `1f27d4351` dodaje jawną rejestrację w S020 przed startem. Próba z nadzorowanym relayem SQLite sprawdza odmowę uprawnienia i obsługę dwóch tematów przez zadanie harmonogramu. Node `a00608d6f` sprawdza dokładny przydział S027 przy uruchamianiu daemona. Próba z testową decyzją zarządcy obejmuje okresowy przebieg S020 i późniejszą odmowę po cofnięciu uprawnienia. Node `a4bc0f90d` odróżnia pokrycie 64 z 65 pozycji od pełnego pokrycia. W teście z nadzorowanym relayem SQLite po restarcie luka pozostaje widoczna, nowy temat jest obsłużony, a po odzyskaniu brakujących bajtów autora wszystkie 66 pozycji jest zwolnionych. Osobna próba z zainstalowaną usługą sprawdza widok zadania S020. Node `5d7700ab7` porównuje całą historię P036 po ponownym otwarciu dla jednego podpisanego dokumentu v2 w sześciu lokalnych wariantach. Próba obejmuje obie kolejności duplikatów, odmowę późniejszego przypisania autorstwa, rezygnację z pamiętania i zapomnienie. Porównanie zachowuje związki między świeżymi losowymi referencjami. Node `8433c1064` powtarza też sześć przypadków z identycznymi referencjami metadanych i porównuje wiersze po ponownym otwarciu oraz dokładne bajty przekazane do pieczętowania. Po wyczerpaniu referencji przed pierwszym zapisem można ponowić pierwotną operację. Kontrola ujemna wykrywa wycofane powiązanie z uczestnikiem. W `6315067bc` relay po włączeniu pokrycia odmawia przyjęcia 1025. tematu. Przy zbyt dużym wykazie konsument zachowuje kursor i po naprawie wznawia pracę od oczekującego rekordu. W `c3cad8546` przed dodaniem zadania do harmonogramu host odmawia przy niepełnym podłączeniu, braku bazy postępu lub znacznika członkostwa albo zmianie rezerwacji miejsc. Test startu potwierdza zachowanie zaległych pozycji. W `eb62dd3f6` zarządca osadzający daemon może przygotować zatrzymane, zarejestrowane źródło lub wznowić przerwane podłączenie (P035 `ebd437ed9`). Test z zainstalowaną usługą osobno uruchamia relay i sprawdza odmowę po utracie rezerwacji. W `013700996` podczas lokalnej próby przeglądarkowej osobny proces zarządcy P007 sprawdza generację zatrzymanego źródła (P035 `776d6318c`) przed pierwszym podłączeniem. Zgoda pochodzi ze środowiska testowego. W `c6a202ea4` próba w Chromium łączy lokalne potwierdzenie v2 z publikacją, sprostowaniem i odwołaniem v5 dostarczonymi przez osobny proces AD do tej samej bazy SQLite. Przy testowych poświadczeniach i syntetycznej zgodzie sprawdza cztery wspólne wpisy oraz aktywne pliki prywatne po zapomnieniu i restarcie. Próby nadzorowanej instalacji obejmują poprzedniego zarządcę po restarcie, zwolnienie każdego z uchwytów osobno oraz zamknięcie daemona z zachowaniem obu. Otwarty widok i następny przebieg harmonogramu tracą uprawnienie. Node `f5a3bc22d` sprawdza dwa nadzorowane restarty przy zablokowanym potwierdzeniu pierwszego tematu. W nowym temacie kursor mija oba sygnały v1. Do wspólnej kolekcji trafia tylko koperta widoczna indywidualnie. Po wznowieniu starsza pozycja zostaje rozliczona bez zmiany członkostwa. W `55e21e817` oba zainstalowane odbiorniki wykrywają nowy temat z 65 pozycjami bez sesji autora. Awarie przy zapisie kursora i zwolnieniu pozycji oraz brak koperty nie zmieniają wcześniejszej historii. Do trzech lub czterech wpisów dołączają tylko dwa publiczne. W `b9704571a` mieszana próba przeglądarkowa objęła instalację z jednym uczestnikiem i osobno instalację z dwojgiem uczestników. Po zapomnieniu prywatnego powiązania lista własnych wypowiedzi była pusta. Zwykły widok i wspólna historia pozostały dostępne. Dodatkowy temat korzysta z testowych rekordów v1, a nadawca AD z testowych poświadczeń. W `1efe3073d` mieszana próba przeglądarkowa odtwarza wybór obu instalacji z prywatnego rejestru zarządcy na podstawie przechowywanego osobno skrótu. Po zmianie kolekcji ponowne uruchomienie kończy się odmową. W próbie deweloperskiej z 28 grudnia 2026 r. odbiorca bez własnej publikacji otrzymał trzy dokumenty nadawcy ze świeżo wydanym certyfikatem. Po restarcie potwierdzono oryginał, sprostowanie i odwołanie poparcia na obu relayach SQLite. Konsument odzyskał trzy wpisy po przerwaniu procesu między zapisem a potwierdzeniem postępu. Próba wywoływała konsumenta bezpośrednio. Pozostają konfiguracja samodzielnego zarządcy oraz wspólna próba obu instalacji z nowym tematem i świeżą certyfikacją nadawcy. | P013-PA-003 |
| P013-PA-003 | Złożenie przeglądania i wkładu uczestnika | todo | P013-PA-002; P015-010; P026-015; P013-ARCHIVE-001; P036-004; P036-006 | Zintegrować dopuszczone przeglądanie pogłosek i prywatny intake przez dokładny przegląd/certyfikację/podpis/publikację/odczyt wyniku v2. Zachować osobne skutki, wersje źródła/śladu i zgodę; nigdy nie wracać do autora local-primary ani widza operatorskiego. Dowieść rzeczywistego workflowu właściciela/modułu z O/P/Q, zmienionym przeglądem, zablokowanym kluczem, utratą odpowiedzi, referencjami operacji innych uczestników i ukrytymi polami kuracji. Zachować lokalne referencje własnych wyników dla DFR-003. Przekazać odpowiednie dowody ekspozycji do P013-AE-001/P026-008; szersze macierze pozostają otwarte. Whisper odpowiada za orkiestrację wkładu i autoryzowaną projekcję wyniku; konsumuje wyniki kryptograficzne P015 bez ich dublowania. Rozróżniać stany podpisany, przedłożony, potwierdzony transportowo i ujawniony, włącznie z niepewnością. [Usuwalna referencja](#private-authorship-memory). [Dwa przeglądy](#participant-review-of-a-contribution). Node `434193c0e` zapisuje pierwszą decyzję razem z zapieczętowanym szkicem. Test sesji w `c8198671d` odczytuje ją ponownie przy wyborze i przygotowaniu certyfikacji P015. W `c84bd7265` test sesji otwiera ponownie dokładny podgląd i zapisuje ostateczną zgodę dla testowego certyfikatu. W `122ae907f` sesja uczestnika podpisuje dokument przez S026 i po restarcie odzyskuje dokładny wynik po pierwotnej referencji. Test dostarcza świadków wydania i aktualności kopii odtworzeniowej. W `49d1e8cbb` test dwóch procesów prowadzi od prywatnego szkicu do lokalnej admisji SQLite. Po zatrzymaniu wysyłek i restarcie odczytuje pierwotne potwierdzenie. Autor podpisuje raz. W `6a93c968b` B07 uruchamia wystawcę v4 w procesie testu. Po wydaniu certyfikatu ponownie otwiera magazyn uczestnika, odzyskuje zgodę na ten sam szkic i sprawdza opublikowany status przy ostatecznym przeglądzie i jedynym podpisie sygnału v2. Test zapewnia transport między węzłami, powiadomienie i zużycie zaproszenia INAC oraz uprawnienia nadzorcy. W `a3c220710` osobny test nadzorcy instalacji dochodzi do przygotowania wniosku. Przyjęcie profilu v4 przy restarcie umożliwia niedostępny wcześniej wybór wydania certyfikatu. Ponowne użycie tego wyboru nie tworzy drugiego wniosku. W `02929377d` nadzorowany klient B07 przechodzi od szkicu P przez wydanie certyfikatu i podpis do lokalnej publikacji w osobnym procesie testowym Agory z SQLite. Po utracie pierwszego żądania, jawnym ponowieniu i jednokrotnym odświeżeniu poświadczenia relay zatwierdza te same bajty, a odpowiedź ginie. P ponownie otwiera operację, zatrzymuje wysyłki i dwukrotnie odczytuje pierwotne potwierdzenie przy jednym podpisie. Test zapewnia nadzór i przenosi koperty wystawcy wewnątrz procesu. Wywołanie przez zainstalowany moduł i kwalifikacja całej ścieżki pozostają otwarte. Node `603f474f6` sprawdza aktualne uprawnienie do odczytu stanu jednej pogłoski w lokalnym archiwum. Testy z nadzorowaną usługą obejmują brak wpisu przed archiwizacją, utratę uprawnienia i zachowanie cyklu życia po zatrzymaniu relaya. W Node `ded9544c6` test właściciela z rzeczywistym lokalnym potwierdzeniem i nadzorowanym archiwum przechodzi od oczekiwania na zapis do jednej zapieczętowanej decyzji z terminem od pierwszego przyjęcia. `7f70b1146` sprawdza odzyskanie po przerwaniu między prywatnym zapisem a rozliczeniem P015. Uprawnienia i zegar pochodzą z testu. W Node `1d8aa0402` testy obejmują usunięcie prywatnej referencji w oknie odczytu P015, symulację końca zgodnego cyklu życia, restart i usunięcie znacznika przez S020 przy zablokowanym Vaulcie według utrwalonego zegara P015. W Node `43a92e951` testy dziennika P036 kończą członkostwo przed zapisem prywatnej referencji i po nim. Po restarcie import tych samych bajtów do nowej kolekcji nie odtwarza powiązania. W tej próbie tylko moduł testowy może zakończyć członkostwo. W Node `9413d0bec` sprawdzono 38 wspólnych scenariuszy retencji z modelem Lean `29bc65408`. Właściciel P015 stosuje regułę obserwacji od `2860e378e`. Od `6ffadfe8a` w Node sprzątanie po oknie uzgadniania działa bez sesji. Na syntetycznym magazynie z zajętymi wszystkimi miejscami sprawdzono wycofanie transakcji przy aktywnym czytelniku. Od `613c91e85` Node rezerwuje miejsce przed zapisem pierwszej próby lokalnej. Po odmowie z powodu pełnej partycji uczestnik może jawnie zrezygnować z pamiętania. W teście dwóch uczestników na `efbd22647` (B16/B21) Q zapisuje i odczytuje ostatnią referencję przy pełnej i zablokowanej przez zapis partycji P. Z końcem okresu przejściowego S020 usuwa wygasłe referencje Q bez sesji Vaulta. Po zwolnieniu blokady i restarcie hosta usuwa wygasłe referencje P. Test dostarcza stan archiwum i politykę. Od `6fd18f1e6` właściciel sesji uczestnika udostępnia listę i zapomnienie prywatnej referencji po wygaśnięciu dziennika P015. Test z restartem i testowym podpisem potwierdza zachowanie wspólnego wpisu. W `a35af46e9` i `39ea33650` trzeci lokalny klient B07 z osobnym uprawnieniem uczestnika uzgadnia zapisane potwierdzenie przed przebiegiem archiwizacji i po nim. Po powrocie zapomniana referencja nie powstaje ponownie. Próba korzysta z testowej polityki i testowego uprawnienia archiwum. W Node `305e96395` testy lokalnego właściciela B20 sprawdzają wygaśnięcie powiadomienia, sprzątanie bez sesji i potwierdzenie po powrocie. Node `8359c5432` sprawdza regułę obniżenia limitu B21 na dziewięciu wspólnych wektorach Lean i Rust. Node `4bc33b1b6` utrwala przekazane obniżenie limitu i prywatne powiadomienie w każdej partycji. Testy obejmują obsługę przy zablokowanym kluczu, odtworzenie starszego terminu i przerwanie przebiegu między dwoma uczestnikami. Node `0e72a34d7` sprawdza każdą zapisaną decyzję według jej pierwotnej polityki. Node `597c765ff` rozdziela przegląd i potwierdzenie przedłużenia. Node `8ebd281ab` sprawdza przedłużenie po wygaśnięciu P015 z obiema mapami klas odczytanymi z plików P091. Obniżenie limitu unieważnia wcześniejszy przegląd. Node `9ece4b69c` po restarcie odtwarza przyjęte warstwy retencji bez sięgania do zmienionych plików. Node `cd5e471b5` zapisuje i odtwarza poprzednią parę ustawień w prywatnej historii instalacji. Od Node `635f53878` właściciel partycji odtwarza dawne ustawienia na podstawie zapieczętowanych decyzji przed przeglądem i ponownie przed potwierdzeniem. Node `edf10952e` wznawia przerwaną aktywację polityki na dwóch partycjach uczestników. Node `73a9d0d75` sprawdza aktywną generację w próbie dwóch klientów. Niepotwierdzone zwiększenie limitu blokuje listę, uzgadnianie i przedłużanie. Uczestnik nadal może zapomnieć powiązanie. Node `b4bda57a8` sprawdza usuwanie przy otwartym odczycie, trzy przerwania procesu i dwanaście wspólnych przypadków Lean i SQLite. Właściciel wznawia zatwierdzoną czynność przed udostępnieniem partycji. Node `763d8c039` sprawdza w nadzorowanej sesji Chromium opcję pierwszego wydania oraz pustą listę P015 po zmianie i zatwierdzeniu odbiorców. Test właściciela w `cb7da52fb` obejmuje opcję wydania na profilu v4, osobne uprawnienia odczytu i zastąpienie zatwierdzenia tego samego kandydata w trakcie renderowania. Node `4309ab568` sprawdza po restarcie podgląd P015 na podstawie istniejącej certyfikacji i osobnego uprawnienia. Wynik można odczytać po utracie aktualności warunków przygotowania. Cofnięcie uprawnienia do odczytu podczas renderowania wstrzymuje wydanie strony. Node `1a3799e21` osobno sprawdza prywatne formularze. W Node `310b160cf` nadzorowana sesja Chromium po restarcie wybiera istniejący certyfikat dla nowszego zatwierdzonego szkicu. Po utracie przekierowania dwa odczyty zwracają ten sam niepodpisany dokument i skrót bez ponownego przygotowania ani połączenia z usługą statusu. Przeglądarka nie ma uprawnień do wnioskowania o certyfikat ani podpisywania. Node `f826a0436` sprawdza po restarcie powiadomienie o przekroczeniu terminu zapamiętania pogłoski na podstawie podpisanego potwierdzenia lokalnego relaya. W `7690ac997` cztery nowe nadzorowane sesje Chromium zaczynają od potwierdzonej rezerwacji po terminie. Powiadomienie widzi tylko uczestnik, którego ono dotyczy. Zamknięcie wymaga osobnego uprawnienia i zachowuje skutek po restarcie. Node `48590c009` sprawdza pięć kolejności zdarzeń B20 z nadzorowanym relayem, wspólnym konsumentem i wygaszaniem rezerwacji przy sterowanym zegarze. Pozostaje tylko prywatne powiązanie zapisane w terminie. Po spóźnionym powrocie uczestnik widzi czasowe powiadomienie, nawet gdy zapis w archiwum nastąpił na czas. Podpisany checkpoint i uprawnienia pochodzą z danych testowych. Node `9010aa9d2` sprawdza prywatną listę metadanych z zainstalowanym archiwum. Zmiana uprawnienia do listy lub cofnięcie dostępu do archiwum podczas renderowania blokuje wydanie strony. Osobne uprawnienie pozwala zapomnieć wybrane powiązanie także po utracie dostępu do archiwum. Node `97bc8cede` sprawdza stronicowanie i potwierdzenie w interfejsie. Node `26e2a13de` sprawdza listę w czterech świeżych sesjach Chromium na tej samej instalacji. Q widzi pustą listę. P usuwa własną referencję i po powrocie widzi pustą listę. Potwierdzenie relaya i członkostwo we wspólnej kolekcji pozostają bez zmian. Node `3f3af8757` sprawdza B19 osobno przez port poleceń uczestnika z syntetycznymi uprawnieniami. Po wylogowaniu S020 usuwa znacznik dokładnie w terminie. Po restarcie właściciel odrzuca zarówno pierwotne, jak i aktualne żądanie. Prywatne powiązanie nie wraca, a wspólny wpis pozostaje dostępny. Test przeglądarkowy nie obejmuje tego późnego ponowienia. Otwarte pozostają wdrożenie, obsługa aktywacji przez operatora, migracja, doręczenie powiadomień, prezentacja treści według P026, komunikat o wznowieniu sprzątania i kwalifikacja. Node `f0510da25` sprawdza dokładną rewizję szkicu i uprawnienie do odczytu szczegółów. W próbie na `bef54c3bb` Chromium wznawia wybrany szkic po odświeżeniu i odrzuca nieaktualne formularze. Po każdym restarcie procesu uczestnik wraca do świeżej listy właściciela. Node `1a539257a` i `ba853db45` oddzielają zatwierdzenie ostatecznego dokumentu przez uczestnika od podglądu. Po utracie odpowiedzi uczestnik w Chromium otworzył ten sam przegląd i odczytał decyzję bez podpisywania i wysyłania. Próba korzysta z nadzorowanej sesji i istniejącego certyfikatu. Podpis i publikacja wymagają osobnych uprawnień. Node `aa13c76dd` i `37c47f192` sprawdzają osobne uprawnienie do podpisu związane z bieżącym Vaultem i przejrzanym dokumentem. Po utracie odpowiedzi przeglądarka dwukrotnie odzyskała ten sam identyfikator rekordu. Test właściciela zliczył jeden podpis. Sesja z samym prawem zatwierdzenia nie oferuje podpisu. W Node `42fe66c09` i `8b0c97476` uczestnik korzysta z osobno uprawnionych sesji nadzorowanych. Podpisuje przejrzany dokument, wybiera publikację lokalną i zapamiętanie, odzyskuje pierwsze potwierdzenie SQLite i po restarcie znajduje jedną prywatną referencję. Okres 30 dni biegnie od pierwszego przyjęcia. Instalacja testowa dostarcza istniejący certyfikat. 28 grudnia 2026 r. odtworzenie nadzorowanej próby P013-PA-003 przeszło kwalifikację w Node `60424c5a5` i Orbidocs `1930a4c6`. W 31 scenariuszach pracowały m.in. Chromium, lokalna usługa SQLite i osobny nadawca AD. Wśród 79 nazwanych testów właścicieli B01–B27 jest wymiana certyfikatu. W archiwum potwierdzono po cztery dokładne przyjęcia w instalacji z jednym uczestnikiem i w instalacji P/Q oraz trzy w instalacji tylko odbierającej. Otwarte pozostają wdrożenie i wydanie nowego certyfikatu w tym przebiegu. | P013-DFR-003; P098-006; P098-014 |

**P013-PA-003 · DOK-11 r1.** Zgodnie z [P015-018 r1](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#decision)
korzystaj z P015-010 przy wydawaniu uczestnikowi nowego certyfikatu.
Gdy brakuje mandatu lub prośba wygasła, zachowaj zatwierdzony szkic
do końca dotychczasowego okresu retencji.
Ani zatwierdzenie szkicu, ani przyjęcie mandatu nie uprawnia do odbioru
odpowiedzi, podpisania wkładu czy publikacji. Przy integracji interfejsu
powtórz BM06 i BM07. Praca nad szkicem pozostaje niezależna.

## Warunki ujawnienia określane przez autora {#author-disclosure-conditions}

**DOK-01 · Zamrożona rewizja 1 projektu.** [P015-012](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#consumers)
zachowuje znaczenie kryterium grupowania. Nowa relacja wymaga celu
z tej samej epoki. W trwającej sprawie w granicach podpisanego
okna można korzystać z jednego aktualnego inwentarza naraz.
[P013-ADC-015](013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting)
wymaga w nowej rodzinie dowodu, że jeden uprawniony ma najwyżej
jedno skuteczne źródło. Licz wszystkie różne skuteczne źródła.
W każdej epoce, także w epoce oryginału, potrzeba łącznie
N + 1 źródeł. Co najmniej N z nich pochodzi więc od innych
uprawnionych. Gdy żaden wkład autora nie wchodzi do tego zbioru,
potrzeba N + 1 źródeł od innych uprawnionych. Przed uzyskaniem
zgody wyjaśnij, że może to opóźnić ujawnienie.
Oddziel grono, którego zgłoszenia liczymy, od odbiorców ujawnienia.
Zachowaj dawne reguły i wskaż ograniczenia wyłączenia tylko
pierwotnego źródła po resecie.

**DOK-09 · Kandydat dla P013-PA-003.** Na [ścieżce uczestnika](015-nym-certificates-and-renewal-baseline/participant-publication.md#acts)
z rozliczalnym nymem jeden certyfikat obejmuje publikację,
sprostowanie i odwołanie w jednym ściśle określonym zakresie.
Każda czynność wymaga osobnego uprawnienia, przeglądu, zgody
i podpisu, także po odnowieniu. Przy odwołaniu host wymaga
dowodu własnej wypowiedzi. Przekaźnik po przyjęciu ważnego odwołania
wyłącza w danym zakresie źródło podpisującego, także gdy brakuje
kotwicy albo wskazuje ona cudzy wpis. Odwołanie nie wyłącza
cudzego źródła ani nie blokuje odnowienia u wystawcy.
W PP03 zapieczętuj w prywatnym indeksie autora [dowód otwarcia zakresu](015-nym-certificates-and-renewal-baseline/participant-publication.md#ownership)
razem z wynikiem pierwszego wydania, jeszcze przed publikacją.
Przy podpisie wymagaj ciągłości indeksu. W PP04 odmów odwołania
poparcia podczas zakazu publikacji i sprawdź osobne wycofanie
źródła u wystawcy w trakcie tego samego zakazu. Sprawdź PP05–06
z częściowym przekazaniem. Samo zdalne przyjęcie nie tworzy
lokalnego odsyłacza do archiwum. Zachowaj starsze profile.

**DOK-05 · Kandydat.** Według [P015-019](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#standing)
odrzucone odwołanie poparcia pozostaje poza inwentarzem.
Utrata wiązania przyjętego wpisu wstrzymuje zależne liczenie
do czasu naprawy. Odróżnij niedostępność wyniku od zera.
Sprawdź obie ścieżki w SC04 i granice dowodu historii w SC06.
Brak końcowego dowodu nie wskazuje przyczyny. W nowej epoce
sprawdź trwające ograniczenia niezależnie od zamknięcia starej.

W [propozycji V5](112-nymosium/alpha-baseline.md#r4-closure)
porównaj spóźniony dowód końcowy z utratą przesyłki. Obie sytuacje
mogą być wskazówką dla obserwatora rzadkiego tematu. Nie
wnioskuj o sankcji z ciszy ani nie żądaj prywatnych wyjaśnień,
żeby dokończyć liczenie.

**Profil H, [P112-025 r2](112-nymosium/hidden-use-counting-experiment.md#actions).**
W [P013-ADC-013](013-whisper-social-signal-exchange/author-disclosure-conditions.md#review-reminder)
autor może dostać prywatne przypomnienie, aby wrócić do szkicu.
Uwzględnienie każdego zgłoszenia wymaga osobnej, domyślnie
wyłączonej zgody. Polityka ustala N przed naborem. Stosujemy
N + 1 bez wykluczeń, o ile P015 gwarantuje najwyżej jedno
źródło na uczestnika. Jedno losowanie rozstrzyga o wszystkich
ważnych prośbach. Liczba proszących nie wpływa na szanse autora.
Przed naborem sprawdzamy, czy K miejsc wystarczy dla wszystkich
uprawnionych do tego audytorium, także osób bez szkiców.
Obsługujemy wszystkie K miejsc nawet przy braku próśb.
Publikacja wymaga nowej decyzji autora.
W [P013-ADC-014](013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release)
warunkiem ujawnienia zatwierdzonego materiału może być samo
ukazanie się określonego biuletynu, niezależnie od jego treści.
Harmonogram i zakres publikacji muszą być publicznie znane przed
otwarciem sprawy. Domyślnie wymagamy potwierdzenia. Autor może
też z góry wyraźnie upoważnić wykonawcę do publikacji. Obie
propozycje pozostawiają dotychczasowe warunki poufności w mocy.

Przy ujawnieniu na podstawie niezależnego zdarzenia
[organ sprawy](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order)
ustala kolejność decyzji bez odwoływania się do licznika.
Autor wskazuje wydanie biuletynu. Wykonawca później wiąże
z publikacją zweryfikowaną rewizję dowodu. Przed porównaniem
modeli stosujemy [zamrożoną rewizję 1](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-decision)
obu planów przeglądu
[uprawnień](015-nym-certificates-and-renewal-baseline/independent-release-authority.md)
i [publikacji](035-agora-topic-addressed-record-relay/independent-release-verification.md).
Konkretną implementację oceniamy osobno.

Proponowana kontynuacja po MVP; bez twierdzenia o działaniu runtime.
[Projekt właścicielski i tracker](013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions)
znajdują się obecnie w pliku towarzyszącym.
[P013-ADC-012](013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
dodaje przegląd dowodów osiągnięcia progu na potrzeby P112 po alfie.
Po stronie P013 pozostają określenie warunku, sprawdzenie kompletności
zbioru zgłoszeń i zgody autora oraz zatwierdzenie ujawnienia.
Samo osiągnięcie progu nie upoważnia do ujawnienia treści.
Propozycję pokoju obejmuje [osobne zadanie P013-COORD-001](#private-coordination).

Opcjonalny [poufny przegląd powiązań](013-whisper-social-signal-exchange/author-disclosure-conditions.md#confidential-affiliation-review)
może wspierać decyzję autora o ujawnieniu. P015 odpowiada za zgodę, powiązanie
tożsamości i ograniczone poświadczenie; P013-ADC-010 za jego prywatną
prezentację. Powiązanie nie jest dowodem przynęty ani podstawą dyskredytowania
sygnalisty. Ten profil post-MVP nie zmienia zliczania źródeł i nie blokuje
istniejącej ścieżki ujawnienia.

Prace weryfikacyjne prowadzą od [pilotażu Lean S027-009-06](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#lean-delivery-pilot)
do [P013-ADC-011](013-whisper-social-signal-exchange/author-disclosure-conditions.md#lean-release-model),
a następnie do nowej logiki ADC-005/LLR-011 w Rust. Bramka modelu obejmuje porządek
ujawnienia, zgodę i odzyskiwanie; zgodność implementacji oraz kwalifikacja runtime
pozostają osobne. Dotychczasowe kwalifikacje LLR i zakres alfy nie zmieniają się.

<!-- Kotwice zgodności dla dawnej sekcji w tym pliku i jej podsekcji. -->
<a id="author-disclosure-conditions-2026-10-27"></a>
<a id="summary_1"></a>
<a id="context-and-problem_1"></a>
<a id="roles-and-payloads"></a>
<a id="same-matter-descriptor-grouping-rule-and-key"></a>
<a id="ambiguous-reports-proposals-not-merges"></a>
<a id="counting-rule"></a>
<a id="attestation-and-verification"></a>
<a id="release"></a>
<a id="amendments-and-withdrawal"></a>
<a id="custody-obligations"></a>
<a id="coordination-independence"></a>
<a id="optional-public-notice"></a>
<a id="confidentiality-from-correlators"></a>
<a id="condition-states"></a>
<a id="condition-proposal-and-execution-states"></a>
<a id="invariants_1"></a>
<a id="trade-offs_2"></a>
<a id="failure-modes-and-mitigations_1"></a>
<a id="open-questions_2"></a>
<a id="author-disclosure-condition-tracker"></a>

[Przejdź do pełnej sekcji](013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions).

## Wspólne maskowanie zainteresowań {#cooperative-interest-masking}

Proponowana kontynuacja po MVP; bez twierdzenia o działaniu runtime.
[Projekt właścicielski i tracker](013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking)
znajdują się obecnie w pliku towarzyszącym. Domena, decyzje i identyfikatory zadań
pozostają bez zmian.

<!-- Kotwice zgodności dla dawnej sekcji w tym pliku i jej podsekcji. -->
<a id="cooperative-interest-masking-2026-10-27"></a>
<a id="summary_2"></a>
<a id="context-and-problem_2"></a>
<a id="one-plan-three-origins"></a>
<a id="cover-requests"></a>
<a id="delivery-through-artifact-delivery"></a>
<a id="shared-timing"></a>
<a id="multi-epoch-cover"></a>
<a id="participation-and-budgets"></a>
<a id="not-memory-not-support"></a>
<a id="effect-recovery-classes"></a>
<a id="effectiveness-must-be-measured"></a>
<a id="invariants_2"></a>
<a id="trade-offs_3"></a>
<a id="failure-modes-and-mitigations_2"></a>
<a id="open-questions_3"></a>
<a id="cooperative-interest-masking-tracker"></a>

[Przejdź do pełnej sekcji](013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking).

## Długowieczne pogłoski i historyczne autorstwo {#long-lived-rumors-and-historical-authorship}

Proponowana kontynuacja po MVP; bez twierdzenia o działaniu runtime.
[Projekt właścicielski i tracker](013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship)
znajdują się obecnie w pliku towarzyszącym. Domena, decyzje i identyfikatory zadań
pozostają bez zmian.

<!-- Kotwice zgodności dla dawnej sekcji w tym pliku i jej podsekcji. -->
<a id="long-lived-rumors-and-historical-authorship-2026-10-27"></a>
<a id="summary_3"></a>
<a id="context-and-problem_3"></a>
<a id="four-periods"></a>
<a id="historical-admission-evidence"></a>
<a id="meeting-a-twin-after-a-year"></a>
<a id="case-continuity-key-and-case-bound-succession"></a>
<a id="case-state-and-currency"></a>
<a id="signature-uses-and-certificate-scope"></a>
<a id="invariants_3"></a>
<a id="trade-offs_4"></a>
<a id="failure-modes-and-mitigations_3"></a>
<a id="open-questions_4"></a>
<a id="long-lived-rumor-tracker"></a>

[Przejdź do pełnej sekcji](013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship).


### Migracja schematu przed wydaniem: przenośna piecza nad sprawą (2026-11-02) {#pre-release-schema-migration-portable-case-custody-2026-11-02}

Krotka sprawy w whisper-signal.v2 występuje w całości albo wcale i jest
niezależna od ADC. Embargo wymaga pełnej krotki; wartości manifestu i sygnału
muszą się zgadzać. Rozszerza to v2 w miejscu zgodnie z polityką przedwydaniową.
Starszy walidator odmawia sprawie bez ADC; dokładny poprzedni schemat jest
przypięty w wektorze migracji Node. Zamrożone manifesty źródeł i historyczne
dowody zachowują pierwotne digesty schematów.

Ten etap usunął również line/succession osadzone w nym-certificate.v1, zabronił
succession w nym-renew-request.v1 (zastępując je osobnym dowodem kontroli
związanym z domeną) i zastąpił aktywne nym-succession.v1 wersją v2. Przed
pierwszym wydaniem rozszerzenie wymaga jawnej noty i wektorów; zawężenie wymaga
ponadto, by żaden dopuszczony artefakt/dowód nie używał usuwanej postaci. Po
wydaniu należy użyć nowej wersji albo jawnego profilu, nigdy semantycznej zmiany
w miejscu.


### Kwalifikacja nośnika PEX-001 w określonym zakresie, 2026-11-07 {#pex-001-scoped-carrier-qualification-2026-11-07}

Dopuszczony profil S010 z jednym relayem przeszedł kwalifikację niezależnie od
semantyki sprawy: rzeczywiste fixture’y WSS/AD/INAC obejmują oba kierunki, brak
relaya, wycofanie polityki przy ponowieniu, wygaśnięcie, złą rolę/odbiorcę,
restart i utratę odpowiedzi. Zwykli natywni aktorzy źródła/autorytetu/audytorium
dowodzą rzeczywistego odbioru domenowego i dokładnego odtworzenia zapisanego
szyfrogramu. Przeszły także regresje odmowy starszego chronionego sygnału/śladu.
Tylko AD ponawia próby; nie ma obniżenia do bezpośredniej trasy/onion. Wyjątek
wyłącznie loopback jest jawny i nie stanowi dowodu z fizycznych hostów ani
wobec globalnego obserwatora. Skany odbiorcy obejmują canary trasy źródłowej;
relay zgodnie z uprawnieniami zna sąsiadujące źródło. Ograniczone skany
raw/JSON/base64/SQLite nie badają zaszyfrowanych ani forensic nośników.
Przypięcia źródeł i ograniczenia podano w `node:docs/evidence/portable-admission/2026-11-07-case-continuity-qualified` i `node:docs/audits/ACCEPTANCE-LLR007-LLR008-PEX001-2026-11-07.md`.
P015-011 śledzi istniejącą wcześniej lukę retencji replayu autorstwa; Memarium
pozostaje przyjętym projektem wyłącznej pieczy nad chronionymi rekordami, a nie
twierdzeniem, że bramka transportu PEX usunęła tę lukę.


### Bezpośrednia bramka wymiany PEX-001 — 2026-11-08

Dodatkowy [profil ciągłości sprawy](013-whisper-social-signal-exchange/private-case-continuity.md)
przeszedł niezależną bramkę A: rzeczywiste dwa endpointy AD/INAC, oferty P037,
chroniona piecza Memarium, skrzynka żądań i osobno dopuszczone przetwarzanie S020,
odmowy, utrata ACK/odpowiedzi, restart oraz ograniczone kontrole prywatności.
Kwalifikacja luźna, po ekstrakcji i świeżym odczycie z obu magazynów jest identyczna.
Dowód: `node:docs/evidence/private-case-continuity/2026-11-08-direct-gate-a/README.md`.
PEX-001 jest ukończone dla tego zakresu. Zwykła ścieżka v1 SQLite/Synapse bramki B,
S023-002 i PEX-002 pozostają otwarte; wcześniejsze dowody zachowują swój zakres.
