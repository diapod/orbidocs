# Orbiplex Whisper

`Orbiplex Whisper` jest komponentem warstwy rozwiązań związanym z Node, służącym
wymianie sygnałów społecznych z jawnymi granicami prywatności oraz niewielkich
oświadczeń o pochodzeniu. Przygotowuje sygnały o charakterze pogłoski do publikacji,
zachowuje ich słabszy status epistemiczny, koordynuje inicjowanie zrzeszeń po
przekroczeniu progu i może przenosić ograniczone twierdzenia `whisper-trace.v1`,
bez niejawnego awansowania sygnałów ani śladów do rangi dowodów.

`Whisper` nie jest właścicielem anonimowości transportu. Deklaruje jedynie intencję
routingu i prywatności w wychodzących artefaktach, a jej realizację powierza
warstwie wyjścia Node, korzystającej z dostępnego capability prywatności wyjścia.

Dla sygnałów publicznych lub o zakresie federacyjnym `Whisper` może używać
`Orbiplex Agora` jako trwałego podłoża rekordów publicznych/federacyjnych. Agora
przenosi przyjęte koperty `agora-record.v1` i zasila projekcje; Whisper pozostaje
właścicielem semantyki sygnałów społecznych, cyklu życia progów i granicy zgody.

Kwalifikacja transportu z 2026-10-19 należy do P035-007/009/010, nie do Whisper:
34 przypadki Matrix i pięć SQLite na czystych rewizjach Node `1bc523a6` / Orbidocs
`5993f7d0` kwalifikują pogłoski o pewności 0,5 i dopuszczone rodziny
`whisper-signal.v1`, `whisper-trace.v1` oraz `whisper-threshold-reached.v1`,
dokładne bajty autora, niezależną historię pokoju, admisję według czasu lokalnego,
restart i replay nośnika. Bramki pełnego PDU przechodzą zarówno dla Node, jak
i niezmodyfikowanego Synapse; świeże pobranie z przyjętego lokalnego magazynu
zachowanych danych daje identyczną rekwalifikację. Dowody:
`node:docs/evidence/matrix-opaque-envelope/2026-10-19-room-recovery-full/README.md`.
Nie kwalifikuje to wszystkich przepływów Whisper/wystawiania, nie podnosi statusu
epistemicznego sygnałów, nie dowodzi federacji homeserverów ani nie oznacza
niezależnych kopii zapasowych czy gotowości produkcyjnej.

## Certyfikowane autorstwo kontekstowe {#certified-contextual-authorship}

Przyjęty profil fazy 1 P015 ma osobno zakwalifikowaną ścieżkę z 2026-11-04:
lokalny nym w Vault, certyfikację przez AD/INAC szyfrowaną dla odbiorcy, chroniony
przegląd/podpis po stronie hosta, UI bez JS oraz sygnały/progi kontekstowe na
SQLite i dopuszczonym Synapse. Zlicza źródła uczestników dopuszczonych przez radę,
a nie nymy ani węzły źródłowe. Zwykła publikacja confidence0.5, status/wygaśnięcie/
reset, zaufany późny czas, prywatność, restart/replay i akceptacja pełnego PDU są
objęte A30/B31 oraz sześcioma osobnymi zobowiązaniami zgodności. Dokładne wyniki
kwalifikacji luźnych/wypakowanych materiałów oraz świeżego źródła pierwotnego/
wtórnego są zgodne. Dowody: `node:docs/evidence/matrix-opaque-envelope/2026-11-04-whisper-authorship/README.md`.

To ograniczona kompozycja właściwa źródłu, z payloadem dostępnym wyłącznie
operatorowi; nie odnawia historycznego zakresu M4 zliczającego węzły. Host/Vault
odpowiada za klucze i podpisy, opcjonalny wystawca za politykę, AD za dostarczanie
szyfrogramów, Agora za niezmienne fakty admisji, a ewaluator kontekstowy za bieżącą
kwalifikowalność i zatrzask pierwszej emisji. Czas Matrix opiera się na zaufaniu do
uwierzytelnionego, dopuszczonego homeservera; podpisy, hashe i rozmiar PDU są
sprawdzane w acceptance. Opcjonalny runtime stay-ready, inni konsumenci P015/P081,
pokoje/opt-in, Anon, LLR/ADC, federacja oraz gotowość globalna/wydania pozostają
poza tą kwalifikacją. Status komponentu pozostaje częściowy.

Artefakty progu i zrzeszenia są publicznymi metasygnałami, nie publicznymi
pogłoskami. `whisper-threshold-reached.v1` stwierdza, że wystawca lub projekcja
zaobserwowali korelację określoną polityką. `association-room-proposal.v1`
stwierdza istnienie zredagowanej propozycji koordynacji służącej wyłącznie jej
zainicjowaniu. Żaden z tych artefaktów nie jest publiczną opowieścią społeczną;
awans do `public-gossip.v1` wymaga późniejszej, jawnej decyzji o publikacji.

`public-gossip.v1` jest jawnym aktem publikacji, nie automatycznym produktem
projekcji. Może być publikowany niezależnie na publicznej ścieżce słabych sygnałów
albo po decyzji dobrowolnego pokoju zrzeszenia o wydaniu publicznego oświadczenia.
`association-room-proposal.v1` może więc poprzedzać publiczną pogłoskę, ale nie
jest jej warunkiem wstępnym.

### Mandat transportowy uczestnika (DOK-11 r1) {#participant-mandate}

W zwykłym profilu v4 [P015-018 r1](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#selection)
pozwala zarejestrowanemu uczestnikowi zainstalować mandat
transportowy v3 i zachować pieczę nad kluczem. Oferta klucza i decyzja
o wydaniu certyfikatu wymagają osobnych zgód. Uczestnik może wycofać
jedno zaproszenie do odpowiedzi i zachować mandat. Zachowaj stan sprawy
po zablokowaniu sesji lub utracie odpowiedzi. Podpis wycofania obejmuje
skrót konkretnego mandatu. Po wykazaniu końca uprawnień i ważności
obserwacji można zakończyć ponowienia. Nadal pokaż brak potwierdzenia
wycofania. Na rzeczywistej ścieżce przed eksportem i rejestracją
wymagaj sprawdzonej obsługi P076-053. Sprawdź oddzielnie obie prywatne
odpowiedzi i certyfikat.
Ta ścieżka pozostaje niezakwalifikowana.

### Proponowana granica ochrony zgłoszeń w alfie {#protected-reporting}

Zastosuj [P013-REPORT-001](../../40-proposals/013-whisper-social-signal-exchange.pl.md#protected-reporting).
Za poufne zgłoszenia i pomoc odpowiada podmiot przyjmujący zgłoszenia.
Zapewnia też niezależną drogę w sprawie dotyczącej operatora. Zgłoszenie
nie tworzy artefaktu Whisper, depozytu nymu ani źródła. Przy ryzyku odwetu
[S010-002-REPORT](../010-anon/010-anon.md#privacy-integration-tracker)
wymaga anonimowego transportu i odrzuca obniżenie poziomu ochrony.

Na zwykłą ścieżkę publikacji P112 trafia dopiero własny publiczny akt
opiekuna, na który zgłaszający wyraził osobną zgodę. Zwiąż zgodę ze
sprawdzoną treścią po redakcji i kręgiem odbiorców. Przy publikacji sprawdź
ponownie uprawnienie opiekuna. Dopuszczone źródło zlicz tylko raz mimo
przekaźników i ponowień. Wygaśnięcie certyfikatu uniemożliwia jego ponowne
użycie. Do końca epoki korzystaj ze statusu P015, aby wycofane źródło
przestało się liczyć bez zmiany historycznych potwierdzeń.

### Proponowany stały nym autora po alfie

W [P112-018 NP09](../../40-proposals/112-nymosium/persona-proof-feasibility.md#inference)
sprawdź, czy urząd uprawnień potrafi przypisać stały klucz jedynemu
autorowi na podstawie własnych danych i publicznych wpisów. Jeżeli
tak, odrzuć tę konfigurację przed użyciem. Zachowaj warunek ujawnienia
i nie udostępniaj szkicu.

W [pierwszym projekcie profilu H opartym na r2 P112-017](../../40-proposals/112-nymosium/persona-privacy-baseline.md#h-profile)
porównaj osobno `H` z `r2` oraz `H+hold` z `r2+hold`. Powtórz
[NP09](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#vectors)
z tymi samymi publicznymi pogłoskami po zamianie osób wnioskujących
o granty. W obu próbach z ukrytym zakresem użycia urząd uprawnień
po kwalifikacji wniosku nie otrzymuje informacji o jego dalszych
losach. Przy nowym i przy ponownie używanym grancie sprawdź lokalnie
status z bieżącej pięciominutowej rundy. Odrocz operację, jeżeli
brakuje aktualnych danych.

W NP08 oba granty wygasają, gdy autor jest offline. W obu profilach
H przy I2 źródła w sprawach W1 i W2 nadal się liczą. Przy I3
[każdy mechanizm korzystający z ich wpływu](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers)
pomija je w prywatnym obliczeniu od wymaganej granicy rundy,
najpóźniej w ciągu 15 minut. Temat kontrolny Z pozostaje bez zmian.
Ani I3, ani korekta decyzji nie powodują publicznej zmiany statusu
poszczególnych źródeł. Osobno sprawdź blokadę nowych publikacji
u nadawcy i w Agorze.

P112-027 zachowuje [próby kontrolne r1](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#execution).
Dalsze próby dotyczą mechanizmów wykorzystywanych w r2.
Sprawdź oba wykluczenia wyłącznie w modelu na danych syntetycznych,
nawet gdy próg nadal jest osiągnięty. Przeprowadź niezależne
[próby graniczne](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#boundaries)
po 299, 300, 301, 899, 900 i 901 sekundach. Nie uprawniają one do przyjęcia
takiego harmonogramu w działającej sieci. Brak danych
z wymaganej rundy wstrzymuje nowe decyzje nawet przed upływem
terminu. U dwóch niezależnych czytelników zastosuj [P013-ADC-012](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting-tests)
do ujawnionych materiałów. Sprawdź, czy dowód obejmuje rundę
wymaganą w chwili zatwierdzenia ujawnienia. Materiał przekazany w terminie do
Artifact Delivery może dotrzeć później. Odbiór nie wymaga
ponownego liczenia. Sam brak publikacji nie dowodzi
wykluczenia źródła.
Czytelnik nie odpytuje o pojedyncze źródła ani nie oczekuje zmiany
ich publicznego statusu. U obu czytelników powtórz próbę z osobnym
dowodem dla [pary rekordów koordynacji](#private-coordination).
Jeśli decyzja sprzed I3 dotrze po upływie 900 sekund od I3,
sprawdź ją jako historyczną.
Czytelnik nie otrzymuje bieżącego wyniku ani listy wykluczonych
źródeł. Działanie profilu v1 pozostaje bez zmian.

W [P112-020](../../40-proposals/112-nymosium/nym-personas-and-operation-proofs.md#counting)
zachowaj zakres źródła wyznaczony przez zweryfikowaną sprawę
i epokę, nawet gdy autor świadomie ponownie używa publicznego
nymu. Sprawdź uprawnienia do każdego aktu, a przed liczeniem także
aktualny status źródła. NP03 i NP08 zachowują warunki ujawnienia
i odróżniają zakaz publikowania od wycofania bieżącego wpływu.
Sprawdź dwie różne persony w mało aktywnych sprawach z jednego
tematu. W próbie kontrolnej z publicznymi zmianami statusu porównaj
rundy przed wycofaniem wpływu, w chwili upływu terminu i po korekcie.
Odnotuj, jak czas zmian może zdradzić powiązanie obu historii,
nawet gdy zmiany ogłasza się grupowo.
Zachowaj termin wycofania wpływu. Dotychczasowy profil nadal wymaga
świeżego klucza.

## Cel {#purpose}

Komponent odpowiada za ścieżkę wykonania na poziomie rozwiązania obejmującą:
- przyjmowanie pogłosek i lokalne przygotowanie,
- redakcję, parafrazę i neutralizację idiolektu za zgodą użytkownika,
- publikację ograniczonych artefaktów `whisper-signal`,
- odbieranie sygnałów zainteresowania,
- rozpoznawanie progów,
- inicjowanie pokojów zrzeszeń z dobrowolnym uczestnictwem.

## Zakres {#scope}

Dokument definiuje odpowiedzialności komponentu Whisper na poziomie rozwiązania.

Nie definiuje:
- konkretnego układu modułów w repozytorium implementacyjnym,
- implementacji prywatności transportu ani przekaźników typu onion,
- docelowego zarządzania sprawami dowodowymi,
- automatycznego zapisywania ludzi do wspólnych pokojów,
- semantycznego wykrywania duplikatów pogłosek w v1.

## Rozszerzenia po MVP {#post-mvp-extensions}

### Oświadczenia o śladach artefaktów {#artifact-trace-statements}

Powiązany schemat:
- `whisper-trace.v1`

Oświadczenia o śladach Whisper pozwalają niskim kosztem ujawnić, że artefakt
został utworzony, przekazany transportowi, odebrany lub jest posiadany. Są to
podpisane twierdzenia autora koperty, a nie receipty, poświadczenia, dowody
posiadania czy dowody prawdziwości treści artefaktu.

Domyślna postać zawiera tylko SHA-256, długość w bajtach oraz opcjonalny typ
treści lub schemat. Ujawnienie samego digestu ogranicza transfer, ale nie jest
anonimowe: przewidywalną treść nadal można odgadnąć lub skorelować przez digest.
Pełne bajty inline są dozwolone wyłącznie w `digest-and-content`, z jawnym
`consent/ref` zwalidowanym przez host nadawcy, twardym limitem 32 KiB na łączu
oraz weryfikacją dokładnego digestu i długości. Cały JSON śladu ma limit 128 KiB,
a jawna przestrzeń nazw rozszerzeń – 8 KiB, przed podpisaniem lub admisją.
Przywołana decyzja musi wiązać digest, zakres, podmiot/autorytet i okno ważności;
sama referencja tekstowa nie nadaje uprawnień. Jest lokalnym powiązaniem audytowym
nadawcy, nie sieciowo widocznym dowodem zgody, i nie powinna ujawniać identyfikatora
uczestnika. Ślad może odsyłać przez `evidence/refs` do `execution-receipt.v1`, faktu
dostarczenia AD lub innego poświadczenia; to te artefakty pozostają źródłami
autorytetu dowodowego.

Tworzenie śladów korzysta ze zwykłej podpisanej koperty i istniejących nośników:

- ślady publiczne lub federacyjne używają `record/kind = "whisper-trace"`
  i `content/schema = "whisper-trace.v1"` pod
  `ai.orbiplex.whisper-traces/<trace-kind>`;
- ślady prywatne/bezpośrednie korzystają z Artifact Delivery i INAC;
- rekordy śladów są wyłączone z projekcji podobieństwa, progów i zrzeszeń Whisper.

Status: `implemented`. Zaimplementowano kanoniczne schematy i fixture'y, Schema
Gate Node, niezależną od transportu walidację integralności, dokładne rozstrzyganie
zgody przez host nadawcy, powierzchnie tworzenia i inspekcji, lokalny model odczytu
samych metadanych oraz testy smoke publicznego nośnika Agora i prywatnego AD/INAC.
Ponowienia publikacji śladów używają atomowej rezerwacji idempotencji: aktywne
żądanie zwraca konflikt, ukończone odtwarza wynik, a tylko nieudane może być
zarezerwowane ponownie. Lokalny model odczytu stosuje domyślną retencję 30 dni,
czyszcząc dane przy starcie i zapisach; nigdy nie zachowuje treści inline.

## Wymagana implementacja {#must-implement}

### Przyjmowanie i publikowanie pogłosek {#rumor-intake-and-publication}

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.pl.md`

Powiązane schematy:
- `whisper-signal.v1`

Odpowiedzialności:
- przyjmować wejście o charakterze pogłoski bez sprowadzania go do dowodu,
- wykonywać ograniczone lokalne workflowy redakcji i redukcji idiolektu,
- wymagać zatwierdzenia przez użytkownika przed publikacją,
- implementować ograniczoną ścieżkę przyjmowania/redakcji jako osobno nadzorowany
  pakiet middleware w Rust, z własną powierzchnią UI operatora, bez włączania
  surowych prywatnych danych wejściowych do Agory ani zaufanego rdzenia daemona,
- przechowywać surowe dane użytkownika i pośrednie szkice redakcyjne przed
  publikacją wyłącznie w lokalnym/prywatnym stanie Memarium, pod jawną polityką
  retencji i kwarantanny,
- utrwalać prywatne etapy przyjmowania jako zapieczętowane fakty Memarium w przestrzeni
  `personal` przez capabilities hosta, zamiast osadzać kryptografię w `whisper-intake`;
  stabilne rodzaje faktów/artefaktów to `whisper-intake.raw-private.v1`,
  `whisper-intake.redaction-draft.v1`, `whisper-intake.quarantine.v1`
  i `whisper-intake.candidate-ready.v1`, z kluczami idempotencji wyprowadzonymi
  z `intake_id + stage`,
- pozwalać dostarczać krok redakcji/sanityzacji przez inny skonfigurowany pakiet
  middleware, aby deterministyczne fixture'y, akcje JSON-e/Sensorium i przyszła
  redakcja wspomagana modelem przez Inquirium współdzieliły ten sam dalszy kontrakt,
- udostępniać redakcję wspomaganą modelem przez wąską granicę capability,
  najlepiej `whisper.redaction.prepare`, gdzie dostawca zwraca lokalny szkic
  redakcyjny i nigdy nie publikuje do Agory ani nie oznacza kandydata jako zatwierdzonego,
- umożliwiać implementację `whisper.redaction.prepare` przez JSON-e Flow oparty
  na ograniczonej akcji Sensorium OS, aby pierwsza implementacja mogła uruchamiać
  deterministyczny skrypt lub lokalne polecenie modelu, zachowując przyszłą ścieżkę
  do silniejszych dostawców Inquirium/model-runtime,
- emitować artefakty `whisper-signal` z jawną klasą epistemiczną, routingiem
  o zakresie węzła, pseudonimowym uczestnictwem z autorstwem nymu,
  `author/nym-proof` na poziomie koperty i intencją routingu/prywatności,
- dla Agory M4 publikować `whisper-signal.v1` bezpośrednio jako publiczny/federacyjny
  payload, z autorstwem koperty `nym:did:key:...` i dowodem nymu dołączonym na
  granicy koperty/polityki; preferować dowód inline, z opcjonalnymi referencjami
  dla dłuższej historii pochodzenia lub reputacji,
- nie umieszczać prywatnych pogłosek korelacyjnych ani pogłosek wyłącznie
  bezpośrednich w publicznych tematach Agory,
- publikować przez Agorę wyłącznie oczyszczone sygnały publiczne/federacyjne,
  gdy polityka ujawniania dopuszcza tę powierzchnię.

Status:
- `done` dla Agory M4. Wspólna granica implementacyjna `whisper-core` odpowiada
  teraz za niezależne od Agory parsowanie publicznego/prywatnego trybu ujawniania,
  odmowę ujawniania w publicznej Agorze sygnałów `private-correlation`
  i wyłącznie bezpośrednich oraz deterministyczne wyprowadzanie identyfikatorów
  progów/propozycji M4. Agora korzysta z tego rdzenia przy wejściu/podpisywaniu
  i w projekcjach zasilanych replayem. Workspace Node zawiera też pierwszy
  ograniczony, nadzorowany zalążek middleware Rust `whisper-intake`: odpowiada on
  za lokalne/prywatne przyjmowanie, szkice redakcyjne, metadane kwarantanny/retencji,
  powierzchnię UI należącą do serwera, opcjonalne egzekwowanie nadzorowanego tokenu
  uwierzytelniającego middleware na trasach innych niż health oraz strażnika
  kandydata do publikacji wykorzystującego `whisper-core`. Granica prywatnego
  utrwalania jest już domknięta na poziomie middleware: prywatne etapy są
  pieczętowane przez `sealer.seal` hosta, zapisywane jako fakty Memarium
  w przestrzeni `personal` przez `memarium.write`, śledzone lokalnym stanem/błędem
  synchronizacji i ponawiane akcją operatora. Workspace Node dostarcza także
  `whisper-intake` jako dołączony, nadzorowany pakiet middleware włączany przez
  opt-in, aby profile Story-005 mogły go używać bez ręcznego podłączania binarek.
  M4 celowo kończy się na granicy deterministycznego dostawcy lokalnego: JSON-e
  Flow może kierować `whisper.redaction.prepare` do Sensorium OS, a Sensorium OS
  uruchamiać lokalny fixture lub lokalnie skonfigurowane polecenie modelu. Slice
  przygotowania do użycia produktowego po M4 dodaje należący do hosta kształt
  polityki dostawców Inquirium/model-runtime oraz pozbawiony sekretów most
  akceptacyjny lokalnego symulatora Inquirium. Produkcyjne wdrożenia modeli
  zdalnych pozostają kwestią konfiguracji operatora i runtime'u.

Redakcja/parafraza wspomagana modelem ma już stabilną granicę capability hosta.
Pierwsza konkretna ścieżka dostawcy M4 jest celowo sterowana konfiguracją
i wyłącznie lokalna: JSON-e Flow wywołuje `sensorium.directive.invoke`, a Sensorium
OS uruchamia ograniczoną, deterministyczną akcję `whisper.redaction.prepare`, która
zwraca szkic do przeglądu przez człowieka. Docelowy kontrakt:

```text
whisper-intake
  -> host capability whisper.redaction.prepare
  -> configured provider
  -> redaction draft
  -> operator approval
  -> publishable candidate
```

Dostawcą może być JSON-e Flow wraz z `sensorium.directive.invoke`, gdzie
[Sensorium](../030-sensorium/030-sensorium.md) OS wywołuje skończony skrypt lub
lokalne polecenie modelu z limitem czasu. Wybór algorytmu redakcji pozostaje dzięki
temu poza daemonem i Agorą. `whisper-core` nadal waliduje końcowy tryb ujawniania
kandydata, więc dostawca nie może ominąć strażników `private-correlation` ani
trybu wyłącznie bezpośredniego.

Granica korzysta z `whisper-redaction-prepare-request.v1`
i `whisper-redaction-prepare-response.v1`. W implementacji M4 `whisper-intake`
przesyła surowy prywatny materiał przez wartość w wywołaniu capability hosta na
loopbacku, waliduje odpowiedź dostawcy, utrwala zwrócony szkic lokalnie i blokuje
publikację do jawnego zatwierdzenia przez operatora. `raw/private-material` celowo
przyjmuje dowolną wartość JSON, gdy kontrakt przygotowania redakcji wciąż się
stabilizuje między deterministycznymi fixture'ami, JSON-e Flow, akcjami Sensorium
OS i przyszłymi dostawcami wspomaganymi modelem przez Inquirium. Gdy stabilny
interfejs dostawcy zostanie sprawdzony, pole powinno zostać zawężone do
`object|string`; wartości skalarne, tablice i `null` stanowią margines zgodności,
nie zamierzony kształt długoterminowy.
Gdy przygotowanie wspomagane modelem jest jawnie włączone, brak obsługi
`whisper.redaction.prepare` powinien skutkować bezpieczną odmową przez stan
gotowości, zamiast pokazywać mylący przycisk przygotowania.

Przygotowanie do użycia produktowego po M4 jest śledzone w
`doc/project/60-solutions/011-whisper/011-whisper-impl.md`. Domknięty slice
zachowuje rozdział kontraktu domenowego Whisper od adapterów modeli: wywołujący
nadal żąda `whisper.redaction.prepare`, a polityka hosta wybiera dostawców lokalnych
deterministycznych, lokalnego modelu, nadzorowanego adaptera modelu HTTP lub
zewnętrznego adaptera modelu. Wywołania dostawców Inquirium/model-runtime są
autoryzowane przez należące do hosta `runtime/ref` lub politykę profilu i nie mogą
przyjmować surowej nazwy modelu od wywołującego jako nadpisania. Pozostały tracker
produktowy znajduje się w nocie implementacyjnej Whisper, nie w roboczym pliku
w katalogu głównym workspace'u.

### Koordynacja zainteresowania i progów {#interest-and-threshold-coordination}

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.pl.md`

Powiązane schematy:
- `whisper-interest.v1`
- `whisper-threshold-reached.v1`
- `association-room-proposal.v1`

Odpowiedzialności:
- rejestrować lokalną istotność bez przedwczesnego ujawniania,
- rozpoznawać przekroczenia progów zgodnie z polityką,
- implementować regułę smoke M4 jako dane: co najmniej dwa odrębne kwalifikowalne
  węzły, ta sama `topic/class`, ten sam deterministyczny `signal/similarity-key`
  i ograniczone okno czasowe,
- wyprowadzać deterministyczne zbiory inicjujące,
- publikować `association-room-proposal.v1` jako rekord Agory w publicznym/
  federacyjnym temacie propozycji, z treścią zredagowaną i służącą wyłącznie inicjowaniu,
- emitować deterministyczne pochodne rekordy Agory `whisper-threshold-reached.v1`
  i `association-room-proposal.v1` jako twierdzenia metasygnałowe podpisane przez
  autorytet projekcji, o zakresie wystawcy, gdy polityka dopuszcza automatyczną
  publikację pochodną o niewielkim wpływie,
- zapobiegać pętlom rekordów pochodnych przez deterministyczne identyfikatory
  pochodne, wykluczenie rodzajów rekordów źródłowych i referencje derywacji,
- zachowywać dobrowolny zapis i nigdy nie zapisywać ludzi automatycznie,
- udostępniać dość stanu projekcji dla trzywęzłowego testu smoke Story-005:
  węzły A i B publikują podobne sygnały, węzeł C uruchamia Agorę, a stan progu/
  propozycji jest odbudowywany z przyjętych publicznych rekordów,
- utrzymywać artefakty progu/propozycji semantycznie poniżej `public-gossip.v1`:
  mogą być odtwarzane, kwestionowane, moderowane, ważone reputacją lub ignorowane
  przez lokalną politykę, ale nie publikują leżącej u podstaw historii.

Status:
- `done` dla Agory M4. Magazyn projekcji Agory w Node potrafi projektować publiczne
  rekordy `whisper-signal.v1`, wyprowadzać deterministyczny stan progu dla dwóch
  odrębnych węzłów źródłowych w tej samej grupie `topic/class` +
  `signal/similarity-key`, tworzyć stan projekcji propozycji pokoju zrzeszenia
  i udostępniać pochodne szkice progu/propozycji do podpisu autorytetu projekcji.
  Usługa Agory może podpisywać i przyjmować te rekordy pochodne, gdy dostępny jest
  signer hosta. Pokrycie smoke Story-005 bezpośrednio i z hostowaniem przez daemona
  dowodzi tej samej ścieżki z rzeczywistym HostSignerem daemona.

#### Prywatna koordynacja w profilu H po alfie {#private-coordination}

**[P112-025 r2](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-review)
zamrożono na poziomie projektu 2026-12-31.**
S011 ma dostarczyć trzy niezależne modele odniesienia do
[próby P112-027](../../40-proposals/112-nymosium/hidden-use-finite-experiment.md#references).
Zaczynamy od przeglądu uprawnień i dowodów publikacji na
podstawie niezależnego zdarzenia w P015-017 i P035-023.
Oddzielamy wyniki modelu od [pomiarów P112-029](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#acceptance)
i od obserwacji dobrowolnych zachowań. Dnia 2027-01-01 zamrożono
na poziomie projektu rewizję 1 [planu próby](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#decision),
[planu przeglądu P104-033](../../40-proposals/104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#decision)
i wspólnego manifestu kandydata. Zgoda po przeglądzie wstępnym
obejmuje tylko wskazaną próbę na danych syntetycznych.
Żadna z tych funkcji nie wchodzi do alfy.

- [P013-COORD-003](../../40-proposals/013-whisper-social-signal-exchange.pl.md#h-invitation)
  pozwala zaprosić do rozmowy na znany już temat, nawet bez
  zgłoszeń. Pytamy o zgodę tylko na wcześniej wybrany cel.
  Decyzja zapada raz w danej sprawie. Zaproszeni dostają
  stały odnośnik do publicznej reguły z obiema wartościami
  prawdopodobieństwa. Pozostałe spotkania odbywają się zgodnie
  z kalendarzem. Nie dobieramy odbiorców na podstawie zgłoszeń
  ani nie ogłaszamy przekroczenia progu.
- [P013-ADC-013](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#review-reminder)
  pozwala prywatnie przypomnieć autorowi o szkicu. Uwzględnienie
  każdego zgłoszenia wymaga osobnej, domyślnie wyłączonej zgody.
  Pokazujemy próg N z polityki i próg N + 1 stosowany przy
  liczeniu. Przed naborem porównujemy pojemność K z liczbą
  wszystkich uprawnień do tego audytorium, także osób bez szkiców.
  P015 gwarantuje najwyżej jedno źródło na uczestnika. Wliczamy
  także źródło autora, jeśli wyraził zgodę. Jedno losowanie
  obejmuje wszystkie ważne prośby. Obsługujemy wszystkie K miejsc
  także po anulowaniu i przy ciszy. Przy każdej próbie odbioru
  sprawdzamy aktualne uprawnienie i kolejność anulowań.
  Pomijamy przedawnione przypomnienia. Autor sam inicjuje
  ewentualną publikację.
- [P013-ADC-014](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release)
  wymaga ukazania się biuletynu zgodnie z planem ogłoszonym przed
  otwarciem sprawy oraz potwierdzenia albo wyraźnego upoważnienia
  do ujawnienia określonej treści udzielonego z góry. Treść
  biuletynu, losowanie i liczba źródeł nie uruchamiają publikacji.
  [Organ sprawy](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order)
  ustala kolejność czynności bez liczenia źródeł. Osobno sprawdzamy
  [upoważnienie udzielone przez autora](../../40-proposals/015-nym-certificates-and-renewal-baseline/independent-release-authority.md#opening)
  i [późniejsze powiązanie dowodu z publikacją przez wykonawcę](../../40-proposals/035-agora-topic-addressed-record-relay/independent-release-verification.md#evidence).
  Po wygaśnięciu przygotowania nie można na jego podstawie wykonać
  nowej czynności. Przy zatwierdzeniu publikacji na podstawie
  zarejestrowanego warunku sprawdzamy aktualne uprawnienia
  i dostępność powierzonego materiału.

Zachowaj [podział prób między ścieżki](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-map).
Dla dwóch pierwszych ścieżek zastosuj [MS01–MS07](../../40-proposals/112-nymosium/private-threshold-counting.md#suggestion-tests).
MS02 i próby dotyczące próśb stosuj tylko do przypomnień.
Oddziel przyjęcie harmonogramu, wykonanie i doręczenie. Tak
samo rozlicz zatwierdzoną czynność i ciszę. Sprawdź odtworzenie
po skasowaniu danych, obie grupy oraz osobno opóźnienia i reakcje.
W [HA01–HA08](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-tests)
sprawdź zastosowanie I3 wewnątrz prywatnego obliczenia dla dwóch
pierwszych ścieżek. Ani wiadomość, ani cisza nie dowodzą, ile źródeł
spełniało warunki. U dwóch czytelników sprawdź niezależny dowód
przyjęty w chwili zatwierdzenia ujawnienia. Odrzuć automatyczny
wybór wydania na podstawie prywatnego sygnału, nawet gdy
biuletyn jest autentyczny. Odczyt i ponowienie nie otwierają
zakończonej decyzji.

Wpływ przywraca tylko korekta uwzględniona w cięciu.
Nawet jeśli nikt nie poprosił o przypomnienie, decyzja musi
zapaść, a paczka osłonowa musi zostać wysłana. Sprawdź widok
operatora bez dostępu do wiadomości i z prawem odbioru.
Po rozliczeniu sprawdź aktualność dowodu kolejności anulowań.
W próbie zablokuj doręczanie przypomnień od 1200 i zaproszeń
od 43500. Przy wyrównanej oczekiwanej liczbie doręczeń porównaj
liczbę użytecznych reakcji w przeliczeniu na grupę, uprawnionego
odbiorcę i doręczoną wiadomość.
Awaria świadka po rozliczeniu może zatrzymać wszystkie oczekujące
przypomnienia, choć paczki osłonowe nadal docierają. Straty
w doręczeniu policz osobno. Przy [ocenie użyteczności ujawnienia](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#release-utility)
porównaj wcześniejsze upoważnienie z domyślnym trybem potwierdzenia.
Sprawdź osobno nieobecność autora i potwierdzenie w terminie.

**Próba kontrolna r1.** Dla [P013-COORD-001](../../40-proposals/013-whisper-social-signal-exchange.pl.md#private-coordination)
sprawdź [scenariusz koordynacji P112-025](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#coordination-fixture)
wyłącznie w modelu syntetycznym. Model przewiduje zatwierdzenie pary
rekordów dopiero po uzyskaniu pozytywnego wyniku i sprawdzeniu
aktualności danych zgodnie z P015. Pokaż wynik historyczny, np.
„W chwili zgłoszenia propozycji pokoju próg był osiągnięty”.
Dołączenie wymaga osobnej zgody. Nie pokazuj liczby źródeł,
uwzględnionych wpisów, wskaźnika bieżącego poparcia ani listy osób
do zaproszenia. Z ukrytych źródeł nie wyłaniaj grupy inicjującej.

W [P013-COORD-002 r1](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
profil H bez ADC domyślnie rozdziela kontrolę nad sprawami
i projekcją. Przy ADC sprawę nadal prowadzi organ liczący.
Sprawdź, co organ lub czytelnik może wywnioskować z braku pary
po terminie doręczenia nawet bez dostępu do prywatnych wyników
projekcji. Dla każdej z tych ról uwzględnij najwyższą dopuszczalną
częstość jednoczesnego obowiązywania obu zgód.

Organ z zamkniętej listy ustala kolejność podpisanych zmian zgody
dla pierwotnego zgłoszenia poza statusem dostępnym odbiorcom.
W modelu odniesienia źródło może udzielić zgody dwa razy w danym
zakresie i epoce. Odmowa ponownego udzielenia tej samej zgody
i ponowienie tego samego polecenia nie zużywają limitu. Zarezerwuj
zasoby na wycofanie i ponowienia osobno dla każdego zgłoszenia.
Obciążaj tę rezerwę dopiero po sprawdzeniu podpisu i zakresu
polecenia. Wycofanie nie zużywa limitu ani nie wymaga wskazania
poprzedniej rewizji. Podpisane polecenie wycofania
wygasa we wcześniejszym z ustalonych terminów zakończenia
sprawy i epoki. Odświeżenie polityki bez zmiany warunków zachowuje
zgodę. Zmiana warunków wymaga zamknięcia fazy i nowej zgody
w kolejnej epoce.

Uwzględnij zgodę obowiązującą nieprzerwanie od cięcia do oceny.
Sprawdź wszystkie zmiany do zatwierdzenia pary. Utrata uwzględnionego
wpisu lub zgody na jego użycie wstrzymuje emisję. Wstrzymaj ją
także po każdym widocznym dla odbiorców wycofaniu zgłoszenia
w zakresie decyzji między oceną a zatwierdzeniem, nawet gdy wpis
nie został uwzględniony. Samo dodanie zgłoszenia ani oczekująca
zgoda nie zmieniają podstawy decyzji.
Późniejsze wycofanie nie zmienia historii. Ani udzielenie zgody,
ani jej wycofanie nie wymaga ponownego użycia nyma i nie zmienia
zgody na ujawnienie treści.

Sama para może ujawnić decyzję autora. [Zamrożona decyzja](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#design-review)
wyklucza każdy układ H, który dopuszcza ujawnienie treści lub
koordynację według r1. Obie funkcje pozostają wyłączone.

Przy odtwarzaniu stanu, częściowym doręczeniu i budowie osobnego
widoku lokalnego stosuj [zalecenia implementacyjne](011-whisper-impl.md#private-coordination).
Późniejsze I3 nie zmienia opublikowanej pary. Jeśli czynność wymaga
bieżącego poparcia, wstrzymaj ją do czasu uzyskania odrębnego,
aktualnego upoważnienia. To model kontrolny. Zakres dotychczasowej
kwalifikacji pozostaje bez zmian.

<a id="planned-assessment-exposure-in-curation"></a>

### Lokalna ekspozycja ocen w kuracji {#local-assessment-exposure-in-curation}

[Profil i tracker P013](../../40-proposals/013-whisper-social-signal-exchange.pl.md#assessment-exposure-profile)
wiążą oceny pogłosek ze [wspólną bramką P026](../../40-proposals/026-resource-opinions-and-discussion-surfaces.pl.md#6-assessment-exposure-and-sealed-rounds).
P013-AE-001 ma status `partial`; P013-AE-002 pozostaje planowane, osobno od
zaimplementowanego Whisper M4. [Lokalny checkpoint P026](../../40-proposals/026-resource-opinions-and-discussion-surfaces.pl.md#local-pilot-evidence-checkpoint-2026-10-24)
kwalifikuje wstrzymywanie i późniejsze renderowanie pól rozszerzeń wiarygodności/
odrzucenia o kształcie pogłoski przez wspólny widok na ogólnej otwartej referencji
zasobu. Dowody te nie wprowadzają osobnego schematu admisji overlayu pogłoski ani
nie kwalifikują pełnego rzeczywistego workflowu kuracji, propagacji i uwagi Whisper.
Należy ponownie użyć walidacji tożsamości/overlayu opinii oraz projekcji hosta Agory
dla widza; nie dodawać magazynu ślepych głosów właściwego Whisper ani nie ukrywać
ocen wyłącznie w UI. [Checkpoint przeglądu](../../40-proposals/026-resource-opinions-and-discussion-surfaces.pl.md#local-pilot-review-evidence-checkpoint-2026-10-24)
ponownie kwalifikuje wspólny lokalny widok, zachowując wyłączenie pełnego workflowu
Whisper. Wiarygodność według innych osób, uzasadnienia, liczniki i kolejność
popularności pozostają konsekwentnie ukryte na powierzchniach kuracji, Agenta,
wyszukiwania i uwagi S039.

Polityka prezentacji nigdy nie wyłącza kontroli propagacji, tłumienia spamu ani
pilnych dowodów ochronnych. Liczniki napływu pogłosek nie są licznikami ocen.
Opcjonalne rundy zamknięte wykorzystują podpisane zamknięcie/wyniki, lecz nie
opóźniają dostarczania pogłosek w oczekiwaniu na kworum. Lokalne ukrywanie niczego
nie twierdzi o innych relayach ani niezależności werdyktu kuracji. Należy użyć
wspólnej macierzy odmów/replayu i fixture'ów Story-005/Agora, zamiast nowego
transportu lub frameworka akceptacyjnego.

### Autorytet projekcji dla twierdzeń o progach i propozycjach {#projection-authority-for-threshold-and-proposal-claims}

Rekordy źródłowe Whisper mają autorstwo nymu lub innej dopuszczonej tożsamości
źródłowej. Rekordy progów i propozycji pokojów zrzeszeń są inne: to pochodne
metasygnały, które muszą być podpisane przez autorytet projekcji.

Dla M4 tym autorytetem może być lokalny węzeł projekcji lub krótkotrwały delegowany
klucz projekcji. Podpis oznacza: "ten autorytet zastosował tę deterministyczną regułę
projekcji Whisper do tych rekordów źródłowych"; nie oznacza, że społeczność przyjęła
leżącą u podstaw historię jako publiczną prawdę.

Ten sam kontrakt powinien dopuszczać przyszły silniejszy autorytet bez zmiany
schematów Whisper. Stały komitet lub komitet wyłoniony na podstawie reputacji może
dostarczać dowody wyboru i kworum obok rekordu pochodnego, a lokalna polityka może
rozstrzygać, czy dla danego skutku w UI lub moderacji wymagany jest pojedynczy
autorytet, kworum zaufane przez społeczność czy bardziej rygorystyczna klasa autorytetu.

## Proponowane kopie publicznych pogłosek {#proposed-public-rumor-copies}

[P013](../../40-proposals/013-whisper-social-signal-exchange.pl.md#f2f-whisper)
oddziela prywatne doręczenie wskazanemu odbiorcy od przekazywania kopii
publicznej pogłoski. W [F2F08](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance)
i F2F10 sprawdź zgodę autora na ujawnienie nowym odbiorcom jeszcze
przed wysłaniem oferty. Obciąż limit kontaktu przekazującego kopię.
Autor się nie zmienia. Przy liczeniu źródeł w danym kontekście kolejna
kopia nie zwiększa ich liczby ani nie przywraca wycofanego wpływu.

W F2F01 przed dodaniem celów INAC do planu Agory zastosuj
[klasyfikację wyjścia](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#plans).
Bez niej zatrzymaj próbę przed ofertą. Powtórz próbę z klasyfikacją
od uprawnionego producenta i zwykłą publiczną pogłoską dopuszczoną do
rozpowszechniania. W obu próbach zachowaj osobny dziennik dla celu
publikacji. W F2F10 odrzuć próbę przekazania `whisper-release` jako
zwykłej kopii z pominięciem ADC.

W F2F09 stosuj osobny [limit publicznych pogłosek](../../40-proposals/040-custodial-redelivery-and-tombstones.md#f2f-limits).
Rotacja kopii nie cofa wycofania wpływu, nie zeruje licznika źródeł
i nie zużywa limitu sygnałów prywatnych.

## Opcjonalna implementacja {#may-implement}

### Zbiorcze powiadomienia tematyczne {#aggregate-topic-notices}

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.pl.md`

Powiązane schematy:
- `whisper-threshold-reached.v1`

Odpowiedzialności:
- emitować zgrubne powiadomienia zbiorcze po przekroczeniu progu,
- utrzymywać te powiadomienia jako słabsze niż ujawnienie sprawy,
- oddzielać zbiorcze wskazówki odkrywania od wymiany surowych pogłosek.

Status:
- `optional`

### Rezonans uśpionych faktów {#dormant-fact-resonance}

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.pl.md`
- `doc/project/30-stories/story-014-dormant-contest-entry.md`

Odpowiedzialności:
- rozstrzygać wersjonowany słownik dekorelacji JSON (źródło fabryczne i lokalne
  warstwy P091) oraz walidować względem niego `topic/class`;
- wyprowadzać plan pobierania na epokę z atrapami i pobierać kompletne zgrubne koszyki;
- projektować decyzje o powiązaniu fakt–pogłoska oraz lokalny widok "Moje pogłoski";
- tworzyć powiązane pogłoski dołączające do istniejącego kontekstu pogłoski;
- przekazywać potwierdzone konteksty pokojom zrzeszeń z jawnymi kontrolami udostępniania.

Właściciel funkcji i zadanie grupowania znajdują się w
[rezonansie uśpionych faktów P013](../../40-proposals/013-whisper-social-signal-exchange.pl.md#dormant-fact-resonance-2026-10-27).

Bramka A zakwalifikowała słownik i deskryptor zatwierdzany przez autora
na niezależnych konfiguracjach, z weryfikacją u posiadacza i odtworzeniem
pinu epoki. Bramka B zakwalifikowała powiązane autorstwo w jednym oknie
publikacji i ręcznie pobierane prywatne propozycje na SQLite i jednym
niezmodyfikowanym Synapse. Planowe pobieranie i dołączenie na podstawie
ogłoszenia mają osobne bramki.
`node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md`
oraz `node:docs/evidence/whisper-contextual-grouping/2026-11-30-gate-b/README.md`.

Status:
- `partial`

### Warunki ujawnienia określane przez autora {#author-disclosure-conditions}

**DOK-01 · Zamrożona rewizja 1 projektu.** [P015-012](../../40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#consumers)
wymaga odrębnej kotwicy relacji w nowej epoce. W trwającej
sprawie zachowaj dowód oryginału i zgodę. Do liczenia użyj
jednego inwentarza i aktualnego statusu. Sprawdź uprawnienie
w chwili przyjęcia. Samo zatrzymanie nowych publikacji nie
odbiera wagi wcześniej przyjętym zgłoszeniom.
[P013-ADC-015](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting)
wymaga w nowej rodzinie dowodu, że jeden uprawniony ma najwyżej
jedno skuteczne źródło. Licz wszystkie różne skuteczne źródła.
W każdej epoce, także w epoce oryginału, potrzeba łącznie
N + 1 źródeł. Co najmniej N z nich pochodzi więc od innych
uprawnionych. Gdy żaden wkład autora nie wchodzi do tego zbioru,
potrzeba N + 1 źródeł od innych uprawnionych. Przed uzyskaniem
zgody wyjaśnij, że może to opóźnić ujawnienie.
Oddziel grono, którego zgłoszenia liczymy, od odbiorców ujawnienia.
Zachowaj dawne reguły i wskaż ograniczenia wyłączenia tylko
pierwotnego źródła po resecie. EC05–08 wymagają osobnego odbioru.

**DOK-09 · Kandydat.** W [P015-022](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-publication.md#ownership)
host sprawdza ten sam dowód własności przy wyborze, wyświetleniu
danych wnioskodawcy i odczycie pracy autora. Certyfikat obejmuje
publikację, sprostowanie i odwołanie w jednym zakresie. Dla każdej
czynności osobno sprawdź uprawnienie, przegląd, zgodę i podpis.
Host chroni pochodzenie operacji także przy przekazaniu do AD.
Pokaż przyjęcie osobno dla każdego przekaźnika. Bieżącą wagę
oceń niezależnie.
Starsze ścieżki lokalnego pokwitowania uczestnika i publikacji
operatora zachowują dotychczasowe uprawnienia.

**DOK-05 · Kandydat.** Według [P015-019](../../40-proposals/015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#standing)
odrzucone odwołanie poparcia pozostaje poza inwentarzem.
Utrata wiązania przyjętego wpisu wstrzymuje zależne liczenie
do czasu naprawy. Odróżnij niedostępność wyniku od zera.
Sprawdź obie ścieżki w SC04 i granice dowodu historii w SC06.
Mapa bez wyłączeń nie mówi czytelnikowi, czy posiadacz prosił
o wycofanie źródła. Sama utrata oczekującej prośby nie tłumaczy
braku końcowego dowodu. SC07 sprawdza, co można z tego
wywnioskować. Brak dowodu nie wskazuje przyczyny. W nowej epoce
sprawdź trwające ograniczenia niezależnie od zamknięcia starej.

Dla [kandydata r4](../../40-proposals/112-nymosium/alpha-baseline.md#r4-tests)
powtórz SC07 ze spóźnionym dowodem końcowym i lokalną awarią. Z żadnego
z tych zdarzeń nie wyprowadzaj liczby źródeł, podstawy decyzji
ani dostępnej kwoty. W IQ02 osoba zapisująca się w trakcie epoki
bez ciągłej sumy czeka co najmniej do otwarcia następnej epoki.
Dotyczy to pierwszego zapisu, powrotu po przerwie i ponownego
zapisu po utracie stanu. Zmiana bez przerwy zachowuje saldo
i licznik pracy. W NR11 urząd bez bieżącego cięcia grantu nie może wydawać
certyfikatów według poprzedniego profilu. W projekcie P076-048 r2
[epoka bez decyzji](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests)
może opóźnić wydanie nowych biletów także przy ciągłej pracy.
Oba urzędy czekają na bieżące cięcie obejmujące podpisaną decyzję
o pominięciu epoki i kolejny grant. Oba muszą też zweryfikować
[wybrany plik pakietu](../../40-proposals/105-swarm-genesis-founding-ceremony.md#nymosium-file).
Przed aktywacją oba urzędy, wszystkie punkty wydawania, organ
nadający granty i operator rejestru porównują skrót dokładnych
bajtów pliku. Skład wyznacza nowy plik. Każde miejsce podpisuje
potwierdzenie wszystkich swoich obowiązków jednym osobnym kluczem.
Może potwierdzić jeden plik przed pojednaniem i jeden po nim.
Przy pierwszym uruchomieniu i odtworzeniu węzeł sprawdza każdy
krok r2 po genezie, także bez lokalnej aktywacji. Zwykły węzeł
może to zrobić bez połączenia z siecią. Urzędy i wyznaczone
miejsca nadal potrzebują aktualnych dowodów. Po pojednaniu
na rzecz tego samego pliku wystarcza pierwszy pełny komplet.
Węzeł zgłasza pojedyncze sprzeczne podpisy. Komplet dla innego
pliku lub dowód jego przyjęcia zatrzymuje łańcuch.
Gdy jedno miejsce przepadnie przed podpisem, krąg Guardianów
poprzednika może zwykłym kworum dopełnić dowód ciągłości dla
tej pozycji. Wymaga to potwierdzeń pozostałych miejsc. Plik
pozostaje nieaktywny. Następca musi zastąpić utracone miejsce.
Utrata dwóch z czterech miejsc może trwale zatrzymać sukcesję.
Urząd kwalifikacji prowadzi rejestr osobnym kluczem, bez
kontroli nad podpisywaniem grantów. Gdy nie da się zachować
tego rozdziału, rejestr prowadzi niezależny operator. Wystawca
utrzymuje własną kopię i zgłasza każdą niezgodność.
Utrata odpowiedzi nie unieważnia grantu z niezależnie potwierdzonym
wpisem w okresie jego ważności. Późny sprzeczny podpis zawiesza
porządek nawet bez potwierdzenia. Nierozstrzygnięte żądanie
zatrzymania wstrzymuje cięcia także po zamknięciu nieudanego
polecenia. Podczas awarii rejestru nie można zatwierdzać nowych
decyzji. Świeże cięcie może objąć niezmieniony porządek tylko
przy dowodzie ciągłości wyłącznego zapisu, pełnej historii
i braku oczekujących poleceń lub żądań zatrzymania.
Jeśli podpisujący opuści cięcie, gdy ustala wynik
wcześniejszego polecenia, trzeba poczekać na kolejne aktualne
cięcie obejmujące wymagane decyzje. Zachowaj możliwość wycofania
źródła i dokonania chronionego zgłoszenia. Sprawdź
IQ03 i IQ07 osobno w obu urzędach. Licznik i czytelnicy nie
dostają prywatnych sum.

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.pl.md`
- `doc/project/30-stories/story-014-dormant-contest-entry.md`

Odpowiedzialności:
- weryfikować manifesty embarga podpisane nymem i ich powiązania z chronionym
  sygnałem/admisją; odbiorcy weryfikują publiczny pakiet bez chronionego tekstu;
- wyprowadzać klucze podobieństwa z zatwierdzonych przez autora deskryptorów
  korelacji według wersjonowanych reguł grupowania;
- utrzymywać chroniony materiał w zakresie korelacji, zgodnie z obowiązkami pieczy;
- zliczać odrębne źródła kontekstowe per epoka i poświadczać wynik;
- uwalniać uprzednio zredagowane payloady po commicie uwolnienia przyjętym przez
  autorytet sprawy i domyślnie po potwierdzeniu autora, najwyżej raz na konkretny
  deskryptor audytorium objęty zgodą, niezależnie od tras dostarczenia;
- oddzielać warunki ujawnienia od progów koordynacji.

Projekt i tracker znajdują się w
[warunkach ujawnienia autora P013](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions).

Status:
- `partial`

### Kooperacyjne maskowanie zainteresowania {#cooperative-interest-masking}

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.pl.md`
- `doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`

Odpowiedzialności:
- utrzymywać jeden plan pobierania oznaczony pochodzeniem, którego wpisy `need`,
  `decoy` i `cover` obsługuje jeden wykonawca według jednej reguły czasu;
- wysyłać i przyjmować ograniczone żądania osłony bez ujawniania motywu przez
  prywatne Artifact Delivery pod profilem minimalnego śladu;
- wykluczać osłonę z profili zainteresowania, pamięci osobistej i liczników źródeł;
- wspierać mierzone porównanie z niezależnymi atrapami.

Projekt i tracker znajdują się w
[kooperacyjnym maskowaniu zainteresowania P013](../../40-proposals/013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking).

Status:
- `future`

### Historyczne autorstwo długowiecznych pogłosek {#historical-authorship-of-long-lived-rumors}

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.pl.md`
- `doc/project/40-proposals/041-agora-ingest-attestation.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Odpowiedzialności:
- zachowywać ważność certyfikatu, retencję, horyzont zliczania i ważność zgody
  jako osobne okresy;
- przechowywać przenośne receipty admisji obok bajtów koperty i weryfikować
  historyczne autorstwo osobno od bieżącego statusu;
- ponownie kontaktować się z autorem starej pogłoski, która napotyka podobną,
  zamiast ponownie zliczać starą pogłoskę;
- utrzymywać jeden klucz ciągłości na sprawę, uporządkowane zdarzenia sprawy
  i świeży status sprawy oraz obsługiwać sukcesję późniejszego nymu związaną ze
  sprawą, dostarczaną wyłącznie wybranemu audytorium.

Projekt i tracker znajdują się w
[długowiecznych pogłoskach P013](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship).

Format przenośnego receiptu i uwierzytelnione twierdzenie o admisji należą do
[P035-019](../../40-proposals/035-agora-topic-addressed-record-relay.md#portable-admission-receipts-2026-10-27),
a nie do drugiej implementacji receiptów w Whisper. Niezmieniona reguła awansu
oparta wyłącznie na agregacie znajduje się w [warstwie implementacyjnej 7](011-whisper-impl.md#layer-7-threshold-detection-and-durable-promotion).

Bramka A z 2026-11-08 zachowuje osobny zakres. Niezależna kampania LLR-012
domyka bramkę B i LLR-008 dla prywatnego profilu `full-record` zwykłych
certyfikatów v1 na SQLite oraz jednym stockowym homeserverze Synapse.
Źródła, rzeczywiste wyniki obu backendów, świeże SSE, nazwane testy conformance
i retencję opisuje `node:docs/evidence/private-case-continuity/2026-11-15-independent-gate-b/README.md`.
Pierwotny podzbiór i korekta zakresu pozostają historyczne. Wynik nie zamyka
LLR-009/010/011, PEX-002, S023-002, federacji ani globalnej gotowości Whispera.

[P013-LLR-009](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#portable-case-succession-verification)
planuje ograniczoną przenośną weryfikację sukcesji przez tych właścicieli P015/P035.
Zachowuje rozdział historycznego dowodu kotwicy, autentycznej sukcesji i bieżącego
autorytetu sprawy, z akceptacją bez pobierania i bez ujawniania prywatnej kotwicy
jedynie w celu skompletowania pakietu. Stosuje międzyartefaktową regułę weryfikacji
P032; P076 jest przykładem zakwalifikowanego konsumenta, nie właścicielem profilu
Whisper. [Macierz rodzin](../../40-proposals/013-whisper-social-signal-exchange.pl.md#portable-verification-profiles)
obejmuje też sygnały, powiadomienia, dowody embarga i kontrolę sprawy, bez dodawania
podpisów do żądań osłony CIM celowo uwierzytelnianych sesyjnie.

Kampania z 2026-11-23 zakwalifikowała zgodę źródła i dokładny zakres
wydawania certyfikatu, liczenie i prywatny odczyt autora oraz wykonanie
ujawnienia na SQLite i jednym niezmodyfikowanym homeserverze Synapse.
Zakres i dowody opisuje `node:docs/evidence/private-case-continuity/2026-11-23-adc-release-closeout/README.md`.

Status:
- `future`

### Wspólne granice implementacyjne {#shared-implementation-boundaries}

Planowane kontynuacje współdzielą mechanizmy zgodnie z
[rozstrzygnięciami re-use P013](../../40-proposals/013-whisper-social-signal-exchange.pl.md#implementation-reuse):
jeden wykonawca pobierania na epokę, jeden ewaluator wkładów kontekstowych
z osobnymi politykami koordynacji/ujawniania, jeden właściciel porządku sprawy
oraz weryfikacja dowodów P015/P035. AD zachowuje odpowiedzialność za dostarczenie
i ponowienia. Zalecenia wskazują też małe granice ponownego użycia porównania czół
i przygotowanego wyjścia, bez scalania pieczy wystawcy, autorytetu sprawy ani
statusu transportu. Są to ograniczenia projektowe istniejących trackerów,
a nie dodatkowe zaimplementowane capabilities.

W projekcie DFR-002a odczyt ręczny i przyszły harmonogram korzystają z jednego
wykonawcy. DFR posiada rezerwacje prób, ograniczony bufor i atomowy znacznik
odbioru konkretnej migawki. Agora odpowiada za spis i pokrycie. Odczyt nie
odnawia retencji ani nie przenosi rekordu do Memarium.

[Kwalifikacja lokalna P035](../../40-proposals/035-agora-topic-addressed-record-relay.md#local-qualification-2026-12-26) obejmuje F1.
F2 przeszło próbę roboczą z kluczem testowym. Domknięcie DFR-002a wymaga
produkcyjnego signera P104-013 i nowej kampanii całej ścieżki.

## Poza zakresem {#out-of-scope}

- anonimowość warstwy transportowej i topologia przekaźników
- docelowe zarządzanie ustrojowe lub rozstrzyganie sporów
- automatyczne ujawnianie sobie tożsamości
- twarde semantyczne tłumienie duplikatów w v1
- używanie Agory do prywatnych/bezpośrednich treści pogłosek lub treści `private-correlation`

## Konsumuje {#consumes}

- `whisper-signal.v1`
- `whisper-interest.v1`

## Wytwarza {#produces}

- `whisper-signal.v1`
- `whisper-interest.v1`
- `whisper-threshold-reached.v1`
- `association-room-proposal.v1`

## Powiązane dane capabilities {#related-capability-data}

- [Ustrukturyzowany katalog capabilities](011-whisper-caps.edn)

## Uwagi {#notes}

Przyjmowanie/redakcja Whisper są zaimplementowane jako nadzorowana usługa middleware
`channel_json`, z osobno zarządzaną powierzchnią HTTP przyjmowania/śladów/operatora.
Wspólna semantyka niezależna od transportu należy do `whisper-core`; Agora pozostaje
podłożem rekordów publicznych/federacyjnych, a daemon – hostem/supervisorem
oraz granicą capabilities.

Granica prywatnego utrwalania:

```text
whisper-intake
  -> host capability sealer.seal
  -> host capability memarium.write(space = personal)
```

`whisper-intake` powinien uwierzytelniać się wobec API capabilities hosta tokenem
capability dostarczonym przez host i identyfikować się jako `whisper-intake`, aby
daemon mógł zastosować kontekst komponentu runtime. Brak grantów `sealer.seal`
lub `memarium-space-access` dla `memarium/write` na `personal` powinien być widoczny
w lokalnej bramce gotowości. Synchronizacja w runtime jest automatyczna i działa
w trybie best-effort, ale UI musi udostępniać operatorom ręczną akcję ponowienia.

Granica przygotowania redakcji:

```text
whisper-intake
  -> host capability whisper.redaction.prepare
  -> configured provider
  -> whisper-redaction-prepare-response.v1
  -> local redaction draft
```

Dostawca nie jest autorytetem publikacji. Może zwrócić `draft-ready`,
`needs-human-review`, `unsafe-output`, `policy-denied`, `model-unavailable`,
`retryable-timeout` lub `failed`; tylko pierwsze dwa statusy mogą przenosić szkic,
a nawet wtedy przejście zatwierdzenia przez operatora pozostaje osobne.

P090-006e dodaje opcjonalne przenoszenie `middleware-observed-result.v1` wokół tej
niezmienionej odpowiedzi. Należący do hosta sidecar wiąże dokładne bajty;
przyjmowanie atomowo zapisuje prywatny wynik i szkic oraz weryfikuje odczyt
z zachowanego zapisu. Brak pochodzenia pozostaje niewiadomą, także dla
deterministycznych przekształceń dowolnego wejścia Sensorium. Ten częściowy
checkpoint nie daje uprawnień do publikacji ani nie deklaruje domknięcia cyklu
życia. Prywatna synchronizacja pieczętuje teraz dokładny zachowany wrapper pod
osobnym kluczem idempotencji adresowanym deskryptorem; nie uruchamia ponownie
redakcji. Ręczne zapisy szkicu usuwają powiązanie ze źródłem, także przy identycznych
bajtach. Pełna kwalifikacja transportu/odzyskiwania Memarium oraz odzyskiwanie
odroczone/terminalne pozostają w trackerze P090.
Schemat żądania celowo pozostawia na razie szerokie `raw/private-material`, aby
pierwsi dostawcy mogli przenosić ustrukturyzowane koperty wejściowe, surowe ciągi
znaków lub wartości fixture'ów przez tę samą granicę wyłącznie loopbackową.
Docelowy stabilny kontrakt ma zawęzić to pole do `object|string` po uzgodnieniu
zachowania dostawców i testów.

Gdy obecny jest `Monus`, Whisper powinien traktować go jako wcześniejszy lokalny
moduł przygotowania szkiców, a nie równorzędny autorytet publikacji. Monus może
przygotowywać kandydackie szkice obaw, ale Whisper i host nadal odpowiadają za
ograniczoną ścieżkę publikacji wychodzącej.

`whisper-core` zawiera już prymitywy polityki o kształcie produkcyjnym dla klasy
źródła, trybu błędu routingu, dowodów przekaźnika, budżetu przekazywania, decyzji
obniżenia prywatności, wyjaśnień polityki korelacji, cyklu życia propozycji pokoju
zrzeszenia i awansu do publicznej pogłoski. Są to kontrakty danych i czyste funkcje
decyzyjne; konkretne możliwości UI i rzeczywiste wykonanie przekaźników należą do
późniejszych warstw runtime/produktowych, które konsumują te same dane zamiast
zmieniać semantykę rdzenia Whisper.
