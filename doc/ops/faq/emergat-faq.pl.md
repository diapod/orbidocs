---
template: emergat-faq.html
lang: pl
description: >-
  Dwadzieścia pytań dla osób zaproszonych do współtworzenia Emergatu.
  Od wspólnego badania rzeki po podpisy, głosowania i prywatność.
---

# Po co nam federacja?

**Orbiplex i Emergat · Pytania i odpowiedzi**

Ktoś zaprasza cię do współtworzenia Emergatu. Może chce ci powierzyć pieczę nad
jednym z kluczy założycielskich, a może liczy na to, że w odpowiedniej chwili
zabierzesz głos i powiesz "Moment, kogoś jeszcze nie wysłuchaliśmy".

Żeby zobaczyć, co właściwie mielibyśmy razem tworzyć, w dalszej części spotkamy się
nad wyobrażoną rzeką, która płynie przez sporą część kraju.

[Nad rzeką](#czesc-1) · [Federacja](#czesc-2) · [Decyzje](#czesc-3) ·
[Prywatność](#czesc-4) · [Wspólna praca](#czesc-5) ·
[Na pierwsze spotkanie](#spotkanie)

**Na jakim jesteśmy etapie?** *(Stan na 2026-12-29)*

Emergat to pierwsza planowana publiczna federacja korzystająca z infrastruktury
Orbipleksu. Tak nazywamy też społeczność, która ją tworzy. Emergat ma już przyjętą
tzw. kartę korzenia. Wybór pierwszych strażników kluczy i uruchomienie federacji są
jeszcze przed nami.

Można już uruchomić tzw. węzeł i wypróbować część usług. Kreator ceremonii
założycielskiej, wspólne głosowania i opisany dalej sposób rozliczania nadużyć
są nadal w przygotowaniu. Historia, ekrany i wyniki głosowań są przykładami.

## I. Od rozmowy do wspólnej wiedzy {#czesc-1}

### 1. Czym właściwie jest Orbiplex? {#p01}

Orbiplex to [wolne
oprogramowanie](https://pl.wikipedia.org/wiki/Wolne_oprogramowanie) i zbiór reguł,
dzięki którym ludzie mogą tworzyć własne miejsca w sieci i łączyć je ze sobą. Można
tam rozmawiać, zachowywać wspólne ustalenia i zapraszać innych do
współpracy.

Internet unieważnił geograficzny dystans w obrocie informacją. Z przesłaniem
wiadomości na drugi koniec kraju radzimy sobie całkiem nieźle. Trochę gorzej
z ustaleniem, komu właściwie warto ją przesłać. Odległość społeczna wciąż pozostaje
spora.

Jak odnaleźć ludzi, którzy mierzą się z podobnym problemem, wymienić poglądy i razem
coś zdziałać? Temu ma służyć bezpieczna, odporna na zakłócenia infrastruktura
Orbipleksu. Jeżeli zechcemy, w szukaniu rozwiązań i organizowaniu pracy może nam
dodatkowo pomóc asysta sztucznej inteligencji. Jej zadaniem jest nie tylko pomoc
organizacyjna, lecz również wspieranie w tym, aby różnice w poglądach nie dominowały
w rozmowach nad tym, co istotne.

Wyobraźmy sobie zbiór połączonych tablic ogłoszeń, z których każda ma własnych
gospodarzy. Kto pamięta dawne BBS-y i grupy na Usenecie, rozpozna w tym pomyśle coś
znajomego.

Wróćmy więc do rzeczonego przykładu z rzeką.

Kilkoro przyjaciół próbuje ustalić, dlaczego w płynącej przez ich miasta rzece ubywa
ryb. Ola ma dzienniki wędkarskie ojca, Janek przechowuje wyniki pomiarów temperatury
wody z kilku stacji, a Maja zna ludzi, którzy pamiętają rzekę jeszcze sprzed budowy
jazu. **Jak zestawić to, co wiedzą, skoro każde z nich może udostępnić coś innego
i na innych warunkach?**

### 2. Mamy już komunikatory, fora i wspólne dyski. Czego nam brakuje? {#p02}

Poproś kogoś, kto dołączył dziś, żeby odnalazł w pięcioletniej rozmowie odpowiedź na
pytanie "Kiedy po raz pierwszy zauważyliśmy zmianę?". Potem poproś o wskazanie, skąd
to wiemy i czy wolno zacytować rozmówcę, gdy sprawa ma stać się bardziej publiczna.

W tej jednej kwestii spotykają się trzy
[kłopoty](https://docs.orbiplex.ai/pl/doc/normative/20-vision/VISION/#reverse-adaptation-technika-ktora-po-cichu-ksztatuje-relacje)
dzisiejszego Internetu:

- **Władza nad miejscem.** Co zostaje grupie, gdy operator (np. forum czy serwisu
  społecznościowego) zamknie usługę albo zmieni jej warunki? Chcemy móc prowadzić
  własne węzły i wybierać, z czyich usług korzystamy.

- **Pamięć.** Najczęściej powtarzana wiadomość łatwo przesłania pierwotne
  źródło. Chcemy zachować obserwację razem z datą, pochodzeniem i późniejszym
  sprostowaniem.

- **Granice zgody.** Ola ma zgodę ojca na porównanie jego zapisków z pomiarami
  Janka. O publikację całego dziennika trzeba go zapytać osobno.

### 3. Co to znaczy, że mam własny węzeł? {#p03}

Na własnym komputerze uruchamiasz program. Gdy otwierasz jego panel, widzisz swoje
sprawy, wiadomości i dostępne serwisy. Działająca w tle usługa przechowuje dane,
sprawdza uprawnienia i porozumiewa się z innymi takimi usługami. To twój **węzeł**
(ang. *node*).

Gdy podobne węzły współpracują ze sobą, mówimy o **roju** (ang. *swarm*).

Jeden węzeł może służyć kilku osobom, na przykład czytelnikom biblioteki, która go
prowadzi. Wtedy warto zapytać, kto administruje komputerem, co może odczytać i jak
odzyskasz własne materiały, jeżeli biblioteka zakończy obsługę węzła.

<figure class="emergat-screen">
  <figcaption>Panel Oli · materiały nad rzeką <small>Makieta</small></figcaption>
  <dl>
    <dt>Dziennik ojca, skan</dt><dd>Tylko dla mnie</dd>
    <dt>Tabela bez nazwisk</dt><dd>Do sprawdzenia</dd>
    <dt>Wiadomość do Janka</dt><dd>Szkic</dd>
  </dl>
</figure>

### 4. Jakie "organy" ma węzeł? {#p04}

Co właściwie robimy, gdy próbujemy się czegoś dowiedzieć? Między innymi zauważamy,
zapamiętujemy i zadajemy pytania. Przyjrzyjmy się, jak w każdej z tych czynności może
nam pomóc węzeł.

Wyobraź sobie poranek nad rzeką.

- **Sensorium** pozwala coś zauważyć.  
  Czytnik pobiera ze strony stacji pogodowej pomiar
  temperatury wody i pokazuje, skąd i kiedy go uzyskał.

- **Memarium** pozwala coś zachować.  
  Ola odkłada wybrany odczyt razem z informacją o źródle, miejscu i czasie pomiaru.

- **Inquirium** pozwala zadać pytanie modelowi AI.  
  Ola prosi o znalezienie rozbieżności między dwiema dużymi tabelami.

<figure class="emergat-flow">
  <figcaption>Jedna obserwacja · trzy czynności</figcaption>
  <ol>
    <li><b>Sensorium</b> Odczyt ze stacji</li>
    <li><b>Memarium</b> Zapis ze źródłem</li>
    <li><b>Inquirium</b> Pytanie do modelu</li>
  </ol>
</figure>

Każda strzałka oznacza możliwy kolejny krok. Możesz poprzestać na odczycie. Do
rozmowy z Jankiem nie potrzebujesz sztucznej inteligencji.

A co, gdyby do Sensorium podłączyć również inteligentny zegarek Oli? Za jej zgodą
mógłby przekazać informację, że przy przeglądaniu pomiarów przyspieszyło jej tętno.
Czy coś ją zaniepokoiło, czy podekscytowało, a może właśnie wbiegła po schodach? O to
trzeba zapytać Olę. To ona może powiedzieć, co zwróciło jej uwagę i do czego warto
wrócić. Tak rozumiemy [emocje i znaczenia jako
telemetrię](https://docs.orbiplex.ai/pl/doc/normative/30-core-values/CORE-VALUES/#emocje-i-znaczenia-jako-telemetria).

### 5. Jak czyjeś odkrycie przetrwa dłużej niż rozmowa? {#p05}

1. Janek zgodził się przyjmować wiadomości od Oli. Ola wybiera go z listy
   kontaktów. Pyta, dlaczego jego wykres urywa się w maju. Janek sprawdza
   notatki i widzi, że wtedy przeniesiono stację na drugi brzeg.

2. Oboje uzgadniają, że tę informację warto przekazać całej grupie. Janek dodaje do
   wątku datę przenosin i odnośnik do komunikatu stacji.

3. Podsystem **Agora**, czyli wspólna tablica wymiany wiedzy, przyjmuje podpisany
   wpis. Osoby mające dostęp do wątku mogą go odczytać, dopóki usługa go przechowuje.

4. Rok później nowa badaczka widzi, że pomiary sprzed maja i po maju wykonano w dwóch
   różnych miejscach. Może to uwzględnić, choć nigdy nie czytała prywatnej
   rozmowy Oli z Jankiem.

<figure class="emergat-flow">
  <figcaption>Prywatna rozmowa</figcaption>
  <ol>
    <li><b>Węzeł Oli</b> Nadawczyni</li>
    <li><b>Wiadomość prywatna</b> Do Janka</li>
    <li><b>Węzeł Janka</b> Odbiorca</li>
  </ol>
</figure>

<figure class="emergat-flow">
  <figcaption>Osobna decyzja o udostępnieniu</figcaption>
  <ol>
    <li><b>Węzeł Janka</b> Autor wpisu</li>
    <li><b>Wątek na Agorze</b> Dla grupy</li>
    <li><b>Węzeł badaczki</b> Odczyt po roku</li>
  </ol>
</figure>

Janek mógł napisać "W maju przeniesiono stację" dwa razy, słowo w słowo.
Za pierwszym razem odpowiedział Oli. Za drugim powiadomił całą grupę.
**Te same słowa, a dwa różne [akty mowy](#akty-mowy).** Uzgodnione reguły
wymiany informacji, zwane **protokołami**, pozwalają programom zachować tę
różnicę. Gdyby to Ola chciała ogłosić wszystkim prywatną odpowiedź Janka,
potrzebowałaby jego osobnej zgody.

Z czasem dołączają inne grupy. Teraz trzeba ustalić, po czym każda z nich
rozpozna właściwą "tablicę wymiany ogłoszeń".

## II. Własna federacja {#czesc-2}

### 6. Co to znaczy, że Emergat ma być federacją? {#p06}

**Federacja to krąg węzłów, które według wspólnych zasad sprawdzają,
czyje decyzje uznać i w jakich sprawach.** Gdy ktoś przedstawia własny serwer
jako oficjalną usługę federacji, twój węzeł sprawdza, kto za niego poręczył
i czy miał do tego prawo.

Do wspólnego badania rzeki w grupie zainteresowanych jej losem osób może nam
wystarczyć dołączenie do istniejącej federacji. Po co więc tworzyć własną? Żeby
samodzielnie ustalić, komu powierzymy poszczególne decyzje i jak będziemy mogli je
kwestionować. Bierzemy wtedy na siebie utrzymanie usług i reagowanie, kiedy coś
pójdzie źle – na przykład ktoś zacznie spamować bądź dezinformować innych.

Federacja może łączyć ludzi o bardzo różnych zainteresowaniach i poglądach, jeżeli
odpowiadają im przyjęte zasady komunikacji, poszanowania prywatności i wzajemnego
udostępniania usług (w trybie ekonomicznej wymiany bądź daru – system obsługuje oba
te porządki).

**Orbiplex** to nazwa narzędzi i określonych kontraktami reguł
współpracy.

**Emergat** to nazwa pierwszej planowanej federacji publicznej i jej
społeczności. W ustawieniach węzła jej identyfikatorem jest `orbiplex-main`.

Wędkarze, przyrodnicy, budowniczy modułów rakietowych, pracownicy supermarketów
i programiści mogą korzystać z tej samej federacji, a każda zachowuje własny
ustrój. Wspólny projekt może sięgać także do innej federacji, jeżeli obie strony
uzgodnią warunki współpracy.

Każda z tych społeczności może napisać własną konstytucję. Może też
zainspirować się projektem Konstytucji Orbipleksu albo jawnie przyjąć
określoną wersję w całości lub w wybranym zakresie. Samo uruchomienie węzła
ani przystąpienie do federacji nie oznacza takiej zgody.

### 7. Do czego właściwie mnie zapraszacie? {#p07}

Na początek do rozmowy o tym, **jaką odpowiedzialność jesteśmy gotowi wziąć za siebie
nawzajem**. Przy wspólnym stole potrzebne są różne pytania:

- Kto zadba o to, żeby po awarii nadal można było odnaleźć pozostałe węzły?

- Kto przyjmie skargę, jeżeli będzie dotyczyła właśnie osoby prowadzącej jeden
  z serwerów?

- Kto przeczyta zasady oczami człowieka, którego zabrakło przy ich układaniu?

Możesz pomóc opisać zasady, zorganizować próbę, prowadzić usługę albo podjąć się
pieczy nad kluczem. Każda z tych ról wymaga osobnego uzgodnienia. Przyjęcie
zaproszenia na rozmowę niczego jeszcze nie przesądza.

### 8. Jak powstaje federacja i czym jest pakiet korzenia? {#p08}

Najpierw ludzie ustalają, czemu ma służyć federacja, kto otrzyma konkretne
uprawnienia, kiedy je utraci i do kogo można się odwołać. W tak zwanej **karcie
korzenia** spisują, kto może podpisywać zmiany w imieniu federacji, jak zastąpić taką
osobę i co zrobić w razie utraty kryptograficznego klucza. Wybierają też strażników
kluczy, czyli osoby upoważnione do podpisywania pakietu korzenia. Ustalają również,
kto uruchomi pierwsze usługi.

<figure class="emergat-flow">
  <figcaption>Jak ustalenia docierają do węzłów</figcaption>
  <ol>
    <li><b>Ustalacie zasady</b> Karta korzenia</li>
    <li><b>Wybieracie osoby</b> Strażnicy kluczy</li>
    <li><b>Podpisujecie plik</b> Pakiet korzenia</li>
    <li><b>Węzły sprawdzają</b> Początek współpracy</li>
  </ol>
</figure>

**Pakiet korzenia** (ang. *root pack*) to specjalny podpisany plik, z którego węzły
dowiadują się, jak sprawdzać te uprawnienia. Tak mógłby wyglądać jego skrót na
ekranie.

<figure class="emergat-screen">
  <figcaption>Pakiet korzenia · przykład <small>Makieta</small></figcaption>
  <dl>
    <dt>Federacja</dt><dd>Emergat</dd>
    <dt>Wydanie</dt><dd>Pierwsze</dd>
    <dt>Klucze strażników</dt><dd>Ola · Maja · Janek</dd>
    <dt>Kolejne zwykłe wydanie</dt><dd>2 z 3 kluczy</dd>
    <dt>Pierwsze połączenie</dt><dd>Katalogi startowe</dd>
    <dt>Dokument do sprawdzenia</dt><dd>Karta korzenia</dd>
  </dl>
</figure>

W pliku znajdują się m.in. publiczne części kluczy strażników, reguły sprawdzania
podpisów, wykaz uprawnionych do poręczania usług i pierwsze adresy sieciowe,
z którymi węzeł może się połączyć. Karta i ewentualna konstytucja mają w nim swoje
**cyfrowe odciski**, czyli krótkie ciągi znaków wyliczone z treści. Dokument możesz
dostać od kogokolwiek. Zgodność odcisku pozwala sprawdzić, czy czytasz dokładnie tę
wersję, którą wskazali podpisujący.

## III. Od pierwszego podpisu do granic władzy {#czesc-3}

### 9. Co biorę na siebie jako strażnik klucza? {#p09}

**Strażnicy kluczy** (ang. *Key Guardians*), zwani też klucznikami,
odpowiadają za przechowywanie i używanie kluczy do podpisywania pakietu
korzenia. Założyciele federacji mogą podjąć się tej roli. Każdą osobę trzeba
do niej osobno wybrać. Po przeczytaniu projektu decydujesz, czy możesz się
pod nim podpisać. Twój podpis dotyczy dokładnie tej wersji. Sam klucz nie daje
prawa rozstrzygania sporów ani czytania cudzej korespondencji.

Karta korzenia Emergatu przewiduje co najmniej trzy klucze. Jeśli są trzy,
zwykła zmiana wymaga podpisów złożonych co najmniej dwoma z nich. Jedna osoba
lub organizacja nie może kontrolować tylu kluczy, żeby samodzielnie osiągnąć
wymagany próg.

W praktyce potrzebujesz czasu na czytanie zmian, bezpiecznego miejsca na osobny
klucz i jego kopię oraz sposobu szybkiego powiadomienia pozostałych, gdy
podejrzewasz utratę kontroli nad kluczem.

Zanim przyjmiesz rolę, ustal z grupą, **jak często trzeba będzie reagować, kto
pomoże w razie awarii i jak przekazać rolę następcy**. Przy planowej zmianie
składu dotychczasowi i nowi strażnicy zatwierdzają przejście. Następca korzysta
z własnego klucza.

**Czy wszyscy strażnicy muszą znać moje nazwisko?**{#krag-zaufania}

Twój podpis pod pakietem można sprawdzić za pomocą twojego klucza publicznego.
Nazwisko jest do tego zbędne. Projekt ceremonii nie przewiduje wpisywania
do pakietu danych z dowodu osobistego. W [obecnym opisie kręgu](https://docs.orbiplex.ai/pl/doc/project/40-proposals/107-guardian-powers/#assurance)
zakładamy jednak, że strażnicy znają się nawzajem.

W większej federacji chcielibyśmy dać ci wybór. Wyobraź sobie piętnaścioro
strażników. Spośród nich wybierasz dwie lub trzy zaufane osoby, którym
ujawniasz swoją tożsamość i z którymi utrzymujesz bezpośredni kontakt.
Pozostali znają cię jako "Wierzbę". Kiedy do wszystkich trafia projekt
zmiany, czytasz go i samodzielnie decydujesz, czy go podpisać. Każdy może
sprawdzić podpis Wierzby. Żadna z zaufanych osób nie dostaje twojego klucza
prywatnego ani prawa do głosowania w twoim imieniu.

Mogę ci ufać i mieć sporo wątpliwości co do tego, w jakich okolicznościach
przyjdzie ci kiedyś dochować mojej tajemnicy. Czy muszę ci ją w ogóle
powierzać?

Ktoś, kto chciałby wymusić na tobie podpis pod zmianą zasad, mógłby zacząć
od wypytywania pozostałych strażników, kim jest Wierzba. Większość z nich
sama tego nie wie. Ktoś z twojego zaufanego grona nadal mógłby jednak
wyjawić twoje nazwisko.

To **propozycja do rozważenia**. Zanim z niej skorzystamy, musimy umieć
sprawdzić, czy każde miejsce w kręgu zajmuje inna osoba i czy nikt nie
kontroluje samodzielnie tylu kluczy, by narzucić decyzję. Potrzebny jest
też sposób dotarcia do ciebie, gdy jeden z kontaktów zawiedzie.

### 10. Jak wygląda ceremonia założycielska na moim komputerze? {#p10}

Wróćmy do trójki znad rzeki. W tym przykładzie wszyscy znają się osobiście.
Projektowany kreator **Swarm Genesis** prowadzi przez dwie rundy. Przy stole
siedzą Ola, Maja i Janek. Każde z nich ma swój komputer. Na
czas tej opowieści zajmij miejsce Mai. Koordynująca spotkanie Emilia zbiera od
nich wyłącznie materiały przeznaczone do wymiany.

**Pierwsza runda · Kto podpisuje**

1. Każdy sprawdza zaproszenie i przygotowuje osobny profil strażnika. Na swoim
   komputerze tworzy klucz. Część prywatna, która pozwala podpisywać, pozostaje
   pod jego pieczą. Część publiczna pozwoli innym sprawdzać podpisy.

2. Do Emilii trafiają podpisane zgłoszenia z publicznymi częściami kluczy.
   Emilia potwierdza z każdym z was odcisk jego klucza drugim kanałem.
   Składa jeden projekt i każdemu przesyła identyczny plik.

**Druga runda · Pod czym się podpisujemy**

<ol start="3">
  <li>Otwierasz podsumowanie. Sprawdzasz skład, własny klucz, dokumenty, progi
      i zakres władzy. Porównujesz odcisk projektu również drugim kanałem, na
      przykład przez telefon.</li>
</ol>

<figure class="emergat-screen">
  <figcaption>Przegląd projektu · przed podpisem <small>Makieta</small></figcaption>
  <dl>
    <dt>Uzgodniliśmy</dt><dd>Dwa katalogi startowe</dd>
    <dt>Widzę w projekcie</dt><dd>Trzy katalogi startowe</dd>
    <dt>Decyzja Mai</dt><dd>Wstrzymuję podpis</dd>
  </dl>
</figure>

Pytasz, kto prowadzi trzeci katalog. Emilia zauważa, że wpis pozostał
po próbie. Wycofuje więc projekt, usuwa wpis i rozsyła
poprawioną wersję. Wszyscy wracacie do przeglądu. Wcześniejsze podpisy nie pasują do
nowej treści.

<ol start="4">
  <li>Kiedy po poprawce wszystko się zgadza, podpisujesz projekt u siebie. Przy
      pierwszym pakiecie potrzeba podpisów <strong>wszystkich wyznaczonych
      strażników</strong>. Próg dwóch z trzech w naszym przykładzie dotyczy
      dopiero kolejnego zwykłego wydania. Jeżeli masz też podpisywać poręczenia
      w imieniu organizacji, kreator poprosi cię o osobną zgodę na tę rolę.</li>
  <li>Wymieniacie podpisy i każde z was składa u siebie gotowy plik.
      Odczytujecie na głos i porównujecie odcisk <strong>całego podpisanego
      pakietu</strong>. Jeżeli choć jeden odcisk się różni, przerywacie. Gdy
      wszystkie są zgodne, instalujecie pakiet i sprawdzacie kopie zapasowe
      na dwóch nośnikach.</li>
</ol>

Tak wygląda udana ceremonia, podczas której ktoś powiedział "nie" i wznowiono ją
z poprawioną wersją ustaleń.

### 11. Jak mój węzeł rozpozna prawdziwy Emergat i jego usługi? {#p11}

Pierwszy pakiet nazywamy korzeniem, bo to od niego węzeł zaczyna sprawdzanie
kolejnych zmian. Na początek potrzebujesz jego wiarygodnego odcisku. Jeżeli plik
i odcisk pochodzą z tej samej przypadkowej strony, jej właściciel mógł podmienić
oba. Dlatego warto potwierdzić odcisk niezależnie, choćby w rozmowie z osobami
obecnymi przy ceremonii.

1. Węzeł porównuje odcisk i sprawdza podpisy. Przy późniejszych wydaniach sprawdza
   też, czy poprzednie zasady pozwalały na każdą kolejną zmianę.

2. Z pakietu dowiaduje się, gdzie szukać pierwszych kontaktów. **Katalog startowy**
   pomaga odnaleźć usługę.

3. Operator przedstawia tzw. **paszport usługi**, który opisuje, co oferuje. Węzeł
   sprawdza też osobne **poręczenie** federacji. Jeśli nie potrafi potwierdzić, że
   oba dokumenty nadal są ważne, nie uznaje usługi za oficjalną, nawet gdy odnalazł
   ją w katalogu.

W Emergacie przyjęta karta powierza poręczanie usług strażnikom działającym
wspólnie. Pojedynczy strażnik może wycofać poręczenie. Gdybyśmy chcieli powierzyć
poręczanie Agor odrębnemu stowarzyszeniu, trzeba byłoby najpierw zmienić kartę
i zapisać ten mandat w pakiecie korzenia.

Strażnicy mogą nam zaręczyć, że to nasza Agora. O to, gdzie w maju stała
stacja pomiarowa, zapytałbym jednak Janka.

### 12. Kto głosuje i kiedy głosowanie coś zmienia? {#p12}

To zależy od sprawy. Federacja określa z góry, kto głosuje, ile osób musi wziąć
udział, ile głosów "za" potrzeba i kiedy zapada decyzja. Czasem potrzebna jest
jeszcze zgoda społeczności.

**Electum** to projekt wspólnego narzędzia do głosowań. Zbiera głosy, zamyka
głosowanie i dołącza do wyniku dane pozwalające sprawdzić, czy głosy policzono według
ogłoszonych reguł.

Załóżmy, że zaraz po uruchomieniu federacji pojawiła się podejrzana aktualizacja
programu węzła i podejrzewamy, że ktoś niepowołany umieścił zainfekowaną wirusem
wersję na serwerze dystrybucyjnym. W naszym przykładzie jeden klucznik może ją
momentalnie na krótko wstrzymać. Żeby utrzymać blokadę w okresie rozruchu federacji,
głos musi oddać co najmniej dwoje z trojga strażników, a wniosek musi poprzeć ponad
połowa głosujących. Kto się wstrzymuje, bierze udział, ale nie popiera wniosku. Na
decyzję są trzy dni. Gdy zabraknie potwierdzenia, doraźna blokada wygaśnie.

<figure class="emergat-screen">
  <figcaption>Głosowanie · utrzymanie blokady <small>Makieta</small></figcaption>
  <div class="emergat-scroll" role="region" aria-label="Głosy i wyniki" tabindex="0">
    <table class="emergat-tally" aria-label="Przykłady z okresu rozruchu">
      <thead>
        <tr><th>Ola</th><th>Maja</th><th>Janek</th><th>Wynik</th></tr>
      </thead>
      <tbody>
        <tr><td>Za</td><td>Brak</td><td>Brak</td><td>Brak kworum</td></tr>
        <tr><td>Za</td><td>Przeciw</td><td>Brak</td><td>Brak większości</td></tr>
        <tr><td>Za</td><td>Za</td><td>Brak</td><td>Przyjęto</td></tr>
      </tbody>
    </table>
  </div>
</figure>

Kworum mówi, czy wystarczająco wiele osób zabrało głos. Próg przyjęcia mówi, czy
wystarczająco wiele poparło wniosek. Głos nad blokadą dotyczy tej jednej
aktualizacji. Podpisanie nowego pakietu to odrębna czynność.

Wyobraź sobie teraz federację, która upoważniła stowarzyszenie do poręczania
usług. W projektowanym systemie piętnaścioro członków może głosować nad poparciem
nowej Agory. Po przyjęciu wniosku dwie z trzech upoważnionych osób podpisują
poręczenie w imieniu stowarzyszenia. Samo prawo do poręczania usług nie daje im prawa
do podpisywania kolejnych pakietów korzenia.

### 13. Po co strażnikom Pakt Odyseusza? {#p13}

Mitologiczny Odyseusz chciał usłyszeć śpiew syren. Poprosił więc załogę statku, żeby
przywiązała go do masztu i nie uwalniała, choćby później sam tego żądał.

Którego właściwie Odyseusza powinna posłuchać załoga? Tego, który prosił,
żeby go przywiązać do masztu, czy tego, który właśnie domaga się, żeby go
uwolnić? Załóżmy teraz, że obydwoma jesteśmy my.

Wróćmy do wspomnianej wcześniej blokady aktualizacji oprogramowania. Ustalmy, że po
90 dniach do jej utrzymania potrzeba będzie zgody wszystkich strażników. Termin
i próg wybieramy sami. **Pakt wiąże nam ręce na wypadek, gdybyśmy w 89. dniu chcieli
dopisać sobie kolejne 90 dni.**

<figure class="emergat-screen">
  <figcaption>Pakt Odyseusza · włączony <small>Makieta</small></figcaption>
  <p>Utrzymanie blokady aktualizacji</p>
  <dl>
    <dt>Przez pierwsze 90 dni</dt><dd>Wystarczą 2 głosy za</dd>
    <dt>Od dnia 91</dt><dd>Wymagana zgoda całej trójki</dd>
    <dt>Przedłużenie rozruchu</dt><dd>Niedozwolone</dd>
  </dl>
</figure>

Jeżeli wybierzecie pakt, przed podpisaniem pakietu zobaczysz na ekranie osobną sekcję
z jego warunkami. Dotyczą one tego, co strażnicy mogą zrobić między wydaniami
pakietu. Później mogą już tylko zachować lub zawęzić objęte paktem uprawnienia. Węzeł
ma odrzucić próbę wyłączenia paktu lub rozszerzenia tych uprawnień, choćby podpisali
ją wszyscy strażnicy. Wiąże to także ich następców. Okres wstępny wolno skrócić.

Od 91. dnia wystarczy nieobecność Janka, żeby Ola i Maja nie mogły utrzymać
blokady. Właśnie dlatego przed podpisaniem trzeba zobaczyć wszystkie objęte paktem
uprawnienia razem i rozważyć skutki każdego ograniczenia.

<section class="emergat-vote" aria-label="Porównanie progów głosowania"
         data-passed="Przyjęto" data-no-quorum="Brak kworum"
         data-no-majority="Brak większości" data-not-unanimous="Brak jednomyślności"
         data-early="Oddano {present} z 3 głosów. Za wnioskiem {yes}."
         data-late="Za wnioskiem {yes} z 3.">
  <h4 id="glosowanie">Co zmieni jeden głos?</h4>
  <p>Na początku Ola i Maja głosują za utrzymaniem blokady. Janek nie oddaje
  głosu. Porównaj wyniki dla tych samych głosów w dwóch różnych terminach.</p>
  <p hidden>Zmień głos Janka z "Brak głosu" na "Za", a potem spróbuj innych
  kombinacji. To ćwiczenie niczego nie wysyła.</p>
  <div class="ballots" hidden>
    <label>Ola
      <select aria-label="Głos – Ola">
        <option value="yes" selected>Za</option>
        <option value="no">Przeciw</option>
        <option value="abstain">Wstrzymuję się</option>
        <option value="absent">Brak głosu</option>
      </select>
    </label>
    <label>Maja
      <select aria-label="Głos – Maja">
        <option value="yes" selected>Za</option>
        <option value="no">Przeciw</option>
        <option value="abstain">Wstrzymuję się</option>
        <option value="absent">Brak głosu</option>
      </select>
    </label>
    <label>Janek
      <select aria-label="Głos – Janek">
        <option value="yes">Za</option>
        <option value="no">Przeciw</option>
        <option value="abstain">Wstrzymuję się</option>
        <option value="absent" selected>Brak głosu</option>
      </select>
    </label>
  </div>
  <div class="results" role="status" aria-live="polite" aria-atomic="true">
    <div data-accepted="true">
      Dzień 30
      <strong>Przyjęto</strong>
      <span>Oddano 2 z 3 głosów. Za wnioskiem 2.</span>
      Potrzeba udziału co najmniej 2 osób i poparcia ponad połowy głosujących.
    </div>
    <div data-accepted="false">
      Dzień 91
      <strong>Brak jednomyślności</strong>
      <span>Za wnioskiem 2 z 3.</span>
      Potrzeba zgody całej trójki.
    </div>
  </div>
  <button type="button" hidden>Przywróć przykład</button>
</section>

## IV. Prywatność i odpowiedzialność {#czesc-4}

### 14. Jak mogę odpowiadać za swoje słowa, pisząc pod pseudonimem? {#p14}

Czytelnicy mogą znać cię tylko jako "Zimorodka". Taki pseudonim, za którym stoi
osobny klucz, nazywamy **nymem** (z ang. *pseudonym*). Generuje go twój węzeł.

Zobaczmy, jak według projektu **Nymosium** ma wyglądać publikacja sygnału
o rzece.

1. Urząd dopuszczający twojej federacji zna cię jako uczestnika. Sprawdza,
   czy wolno ci publikować w tej sprawie, i wydaje jednorazowy bilet.

2. Twój węzeł przedstawia bilet niezależnemu wystawcy, czyli poświadczonej przez
   federację usłudze Nymosium. Bilet nie zawiera twojego nazwiska ani stałego
   identyfikatora uczestnika. Nymosium sprawdza bilet i dowód posiadania klucza
   Zimorodka. Wystawia krótkoterminowe poświadczenie, że wolno ci użyć tego nymu
   w tej sprawie.

3. Przy publikacji węzły sprawdzają poświadczenie. Czytelnik może zobaczyć wpis
   bez poznania twojego nazwiska. Pięć pseudonimów tej samej osoby nie powinno
   dać pięciu niezależnych źródeł w tej samej sprawie i tym samym okresie.

**Czy to daje anonimowość?** Sam pseudonim jej nie gwarantuje. Urząd dopuszczający
wie, w jakiej sprawie prosisz o bilet. Jeżeli tylko ty pytasz o jeden mały dopływ,
a chwilę później ukazuje się wpis, urząd może skojarzyć oba zdarzenia i odgadnąć
autora. Gdyby urząd i wystawca połączyli posiadane dane, również mogliby cię
rozpoznać. Przed przystąpieniem warto wiedzieć, kto faktycznie kontroluje obie
instytucje.

**Czy mogę pobrać bilety na zapas?**

W projekcie wydania alfa przy każdym bilecie trzeba wskazać konkretną sprawę. Jeżeli
wiesz już, że interesują cię pomiary przy jazie i stan dopływu, węzeł mógłby za twoją
zgodą przygotować zawczasu poświadczony nym dla każdej z tych spraw. To opcjonalne
ułatwienie. Urząd poznałby obie sprawy jeszcze przed publikacją.

Chcemy też zbadać, czy można uzyskać poświadczenie na zapas bez ujawniania
urzędom, co cię interesuje. Dopiero przy publikacji twój węzeł powiązałby nym
z wybraną sprawą. To **kierunek badań**.

Pod opinią i komentarzem w Agorze podpisujesz się jako uczestnik. Zanim coś
opublikujesz, sprawdź, pod jaką tożsamością zobaczą cię inni.

### 15. Kto rozpatrzy skargę i jak mogę się odwołać? {#p15}

Załóżmy, że ktoś publikuje prywatny adres osoby, która zgłosiła problem nad
rzeką. Trzeba móc ją ochronić od razu. Można na przykład czasowo ukryć
wpis. W osobnym postępowaniu należy ustalić, czy doszło do naruszenia i jaka reakcja
będzie proporcjonalna.

<figure class="emergat-flow">
  <figcaption>Droga skargi · w uproszczeniu</figcaption>
  <ol>
    <li><b>Zgłoszenie</b> Ochrona osoby</li>
    <li><b>Ocena wpisu</b> Decyzja i powody</li>
    <li><b>Powiadomienie</b> Prawo do odwołania</li>
    <li><b>Po odwołaniu</b> Ponowna ocena</li>
  </ol>
</figure>

W proponowanej procedurze skargę rozpatruje zespół osób bez konfliktu interesów,
czyli panel. Ocenia konkretny czyn. Sama skarga, spór o prawdziwość wpisu czy nawet
setki negatywnych ocen nie wystarczą do zastosowania sankcji.

Przy wydawaniu biletu powstaje zapieczętowany dowód uprawnienia autora.
Żeby go użyć, potrzeba osobnego upoważnienia dotyczącego tego jednego wpisu
i współdziałania niezależnych osób. Usługa wykonująca decyzję sprawdza
wewnętrznie, którego uczestnika dotyczy ograniczenie. Panel nie dostaje jego
nazwiska ani listy innych pseudonimów.

Urząd dopuszczający wie, że masz aktywne ograniczenie i czego ono dotyczy.
Nie dostaje treści wpisu. W małej grupie może jednak domyślić się, o który
wpis chodzi. Także osoby przechowujące dowód mogłyby wspólnie z operatorem
usługi wykonującej decyzję powiązać pseudonim z uczestnikiem.

W jednym z projektowanych scenariuszy ograniczenie publikacji w danym temacie
trwa 24 godziny. W ciągu 30 dni trzeba osobno potwierdzić co najmniej trzy
naruszenia w takim temacie. Ważna jest też kolejność zdarzeń.

Wyobraź sobie, że w poniedziałek ukazały się trzy takie wpisy. Urządzenie autora
przyjęło ostrzeżenie za pierwszy z nich we wtorek. Nawet jeżeli panel oceni trzeci
wpis w środę, te trzy wpisy nie wystarczą do ograniczenia. Dopiero kolejny czyn,
popełniony **po ostrzeżeniu**, może spełnić ten warunek.

**Jak się odwołać?** W prywatnym zawiadomieniu znajdziesz uzasadnienie i ścieżkę
odwołania. Termin biegnie od potwierdzonego przez ciebie odbioru. Możesz
zakwestionować pojedyncze ustalenie albo surowość ograniczenia. Przed wysłaniem
sprawdzisz, co zobaczy nowy, niezależny panel. To ty decydujesz, czy pokazać mu też
inne swoje sprawy.

Uchylenie niezbędnego ustalenia usuwa oparte na nim ograniczenie. Zmiana
pseudonimu sama w sobie go nie usuwa.

### 16. A jeżeli ujawnienie mojej tożsamości grozi odwetem? {#p16}

To inna sytuacja niż udział w publicznej dyskusji. **Sama ochrona pseudonimem nie
wystarczy.** Nawet drobny szczegół w stylu godziny dyżuru może wskazać konkretną
osobę i nie istnieje tu pewne zabezpieczenie techniczne.

Przewidujemy osobną drogę proszenia o pomoc i poufnego zgłaszania nadużyć, także poza
kontrolą operatora, którego dotyczy skarga. W trybie poufnym odbiorca może poznać
nadawcę. Gdy wymagane jest zgłoszenie anonimowe, aplikacja ma najpierw sprawdzić, czy
potrafi zapewnić wymaganą ochronę.

<figure class="emergat-screen">
  <figcaption>Zgłoszenie · przed wysłaniem <small>Makieta</small></figcaption>
  <dl>
    <dt>Wymagana ochrona</dt><dd>Anonimowość</dd>
    <dt>Wynik sprawdzenia</dt><dd>Brak sprawdzonej drogi</dd>
    <dt>Co wysłano</dt><dd>Nic. Szkic pozostał u ciebie.</dd>
  </dl>
</figure>

W alfie nie przewidujemy jeszcze działającego kanału anonimowego. W takiej
sytuacji aplikacja ma odmówić wysłania i wskazać, gdzie poza nią można
szukać niezależnej pomocy. Nawet późniejsze opublikowanie zredagowanego
opisu przez opiekuna zgłoszeń wymaga twojej osobnej zgody.

## V. Co zrobimy z tym nad rzeką {#czesc-5}

### 17. Jak z pogłoski może się zacząć wspólne badanie? {#p17}

"Już trzeci raz po deszczu widzę przy starym jazie martwe ryby. Czy ktoś w górze
rzeki zauważył coś podobnego?"

Taką wiadomość potocznie moglibyśmy nazwać plotką. W Orbipleksie mówimy
o **pogłosce**, żeby zostawić miejsce na niepewność. **Whisper** pomaga nadać sygnał
o sprawie, którą warto zbadać, zanim potrafimy ją wyjaśnić. Wierzymy, że
podzielenie się nawet niepełną wiedzą bywa lepsze od milczenia – szczególnie
tam, gdzie komuś dzieje się krzywda.

1. Ola oddziela to, co widziała, od tego, czego się domyśla. Wybiera zakres
   ujawnienia.

2. Inne osoby sygnalizują podobne obserwacje. Po osiągnięciu ustalonego progu
   może powstać propozycja wspólnej rozmowy. Każdy sam decyduje, czy do niej
   dołączyć.

3. Uczestnicy porównują daty i zdjęcia. Publikacja wspólnego komunikatu w Agorze
   wymaga osobnej decyzji. Można też od razu świadomie opublikować własną pogłoskę.

Co właściwie udało nam się ustalić? O przyczynie śnięcia ryb możemy wiedzieć
dokładnie tyle, ile wiedzieliśmy wczoraj. Wiemy już jednak, że mamy z kim
jej szukać.

### 18. Kiedy wyrazić opinię, a kiedy napisać komentarz? {#p18}

Janek udostępnia pierwszą wersję mapy pomiarów. Możesz **ocenić mapę** albo **włączyć
się do rozmowy o niej**.

<figure class="emergat-screen">
  <figcaption>Agora · mapa pomiarów · wydanie 1 <small>Makieta</small></figcaption>
  <dl>
    <dt>Opinia</dt><dd>4 z 5</dd>
    <dt>Komentarz</dt><dd>Janku, czy uwzględniłeś przeniesienie stacji?</dd>
    <dt>Odpowiedź Janka</dt><dd>Mam już datę. Dodam drugi punkt na mapie.</dd>
  </dl>
</figure>

Opinia dotyczy konkretnego materiału. Możesz ją wyrazić słowami, oceną w skali
od 1 do 5 albo na oba sposoby.

Komentarz wnosi wypowiedź do wątku, w którym można na nią odpowiedzieć. Ocena mapy
nie obniża ani nie podwyższa reputacji Janka.

**Co mają ze sobą wspólnego pogłoska, opinia i komentarz?**{#akty-mowy}

Mówiąc o śniętych rybach, Ola zwraca uwagę innych na coś, co ją poruszyło i co może
być materiałem na **pogłoskę**, która stanie się silnym sygnałem, gdy będzie
dotyczyła większej liczby osób.

Wybierając "4 z 5", oceniasz mapę (udostępniony zasób). To **opinia** pozbawiona
centralnego zarządcy.

Pytając Janka o stację pogodową, prosisz go o wyjaśnienie. To **komentarz**
w dyskusji.

Gdy zapis twojego pytania trafia na sto serwerów, to ile razy właściwie zdarzyło ci
się zapytać Janka o stację? Raz. I ten jeden raz nazywamy tu **aktem mowy**. Aktami
mowy są też pogłoska Oli i twoja ocena mapy. Urzeczowionymi artefaktami (z określonym
miejscem, operatorem i właścicielem) stają się dopiero tam, gdzie to potrzebne
– w oprogramowaniu węzłowym twojego komputera.

Wyobraź sobie, że właściciel serwera forum, na którym ukazała się twoja opinia,
chciałby poprawić ocenę na "5 z 5". Ma dostęp do dysku. Czy to wystarczy, żeby
w twoim imieniu dodać mapie jedną gwiazdkę? W Orbipleksie jest to praktycznie
niemożliwe, ponieważ przyjęta architektura nie ma miejsca na tego rodzaju
oddziaływanie. Nazywamy to moralnością strukturalną.

**To, że właściciel platformy przechowuje zapis twojej wypowiedzi, nie czyni
go właścicielem twojego głosu.** Może zgodnie z zasadami swojej usługi
ukryć wpis albo przestać prowadzić serwer. Jeśli zachowasz podpisany zapis,
nadal można sprawdzić, co zostało powiedziane.

Ta zasada przenika całą architekturę. Już w twoim węźle wybierasz, co i komu chcesz
powiedzieć. Podpisujesz konkretną wypowiedź, czasem pod pseudonimem. Usługi przenoszą
i przechowują jej zapis, a węzeł odbiorcy może sam sprawdzić podpis. Gdyby gospodarz
zmienił czwórkę na piątkę, podpis przestałby pasować. Jeżeli po poprawieniu mapy
zmienisz zdanie, to ty podpiszesz nową ocenę.

### 19. Czy mogę poprosić o pomoc AI, zachowując materiały u siebie? {#p19}

Tak. W czwartek Ola wybiera tryb Inquirium, w którym całość pracy ma się odbyć na jej
komputerze. Do rozmowy z asystentem AI dołącza tylko dwa fragmenty tabel i sprawdza
treść zapytania. Jeżeli lokalny model jest niedostępny, asystent ma się
zatrzymać. Przekazanie materiałów poza węzeł wymaga osobnej zgody.

<figure class="emergat-screen">
  <figcaption>Asystent · model lokalny <small>Makieta</small></figcaption>
  <dl>
    <dt>Ola</dt><dd>Co może zniekształcać porównanie tych pomiarów?</dd>
    <dt>Asystent</dt><dd>W maju zmieniła się też godzina pomiaru. Sprawdź ją w dzienniku stacji.</dd>
  </dl>
</figure>

Po co Oli asystent, skoro i tak musi zajrzeć do dziennika stacji? Choćby po to,
żeby przyszło jej do głowy sprawdzić również godzinę pomiaru.

Asystent mógł się pomylić. Ola sprawdza jego podpowiedź w dzienniku i sama
wybiera, co przekaże grupie. W tym trybie asystent nie wysyła wiadomości do
innych osób.

**Skąd wiadomo, gdzie wykonano obliczenia?**

Wybór trybu mówi, na co się zgadzasz. Projekt przewiduje też informację po wykonaniu
zapytania. Jeżeli miejsca przetwarzania nie uda się potwierdzić, panel ma to
powiedzieć wprost.

### 20. Jak się spotkamy i do czego przyda się Matrix? {#p20}

**Piątek · W pokoju.** Janek zaprasza grupę do pokoju roboczego Orbipleksu, żeby
wybrać miejsca powtórnych pomiarów rzeki. Ola przyjmuje zaproszenie. Ktoś inny woli
włączyć się dopiero przy pracy w terenie.

Matrix to otwarty standard wymiany wiadomości. W naszym przykładzie węzły
korzystają z niego, żeby uczestnicy mogli rozmawiać na żywo. O tym, kto
może wejść i zabrać głos, decydują zasady danego pokoju w Orbipleksie.
Samo konto Matrix nie daje takiego prawa. Pokój może też działać bez
korzystania z tego standardu.

<figure class="emergat-screen">
  <figcaption>Pokój · sobotnie pomiary <small>Makieta</small></figcaption>
  <dl>
    <dt>Ola</dt><dd>Sprawdziłam godziny. Powtórzmy pomiar.</dd>
    <dt>Maja</dt><dd>Mogę być o ósmej powyżej jazu.</dd>
    <dt>Janek</dt><dd>O tej samej porze będę poniżej.</dd>
  </dl>
</figure>

**Sobota · Nad rzeką.** Maja i Janek mierzą temperaturę wody po obu stronach jazu
o tej samej godzinie. Do wspólnego archiwum odkładają uzgodnioną tabelę i opis
metody. Nie trzeba w tym celu archiwizować całej rozmowy.

Za rok ktoś, kogo dziś jeszcze nie znamy, zejdzie nad tę samą rzekę. Być może
zacznie od poprawienia naszego błędu. Dobrze byłoby mu to ułatwić.

---

## Na pierwsze spotkanie {#spotkanie}

Przynieś jedną sprawę, której nie udało ci się rozwiązać w pojedynkę. Spróbuj
dokończyć trzy zdania.

- Chcę, abyśmy razem…
- Chcę wziąć odpowiedzialność za…
- Nawet osobom, którym ufam, nie chcę dawać prawa do…

Od tego możemy zacząć układanie zasad Emergatu.

## Dla dociekliwych {#dalej}

Jeżeli masz ochotę jeszcze chwilę pobyć w świecie, w którym rój już działa,
zajrzyj do cyklu [Wyobrażam sobie, że…](https://orbiplex.ai/pl/seq/wyobrazam-sobie-ze/).

- [Rój ma opinie](https://orbiplex.ai/pl/seq/wyobrazam-sobie-ze/03-roj-ma-opinie/).
  Co zostaje z dziesięciu lat twoich wypowiedzi, kiedy tracisz konto w serwisie?
- [Rój plotkuje](https://orbiplex.ai/pl/seq/wyobrazam-sobie-ze/01-roj-plotkuje/).
  Czworo ludzi w różnych miastach źle się czuje po jedzeniu. Jak mogą się
  dowiedzieć, że ich historie mają ze sobą coś wspólnego?
- [Magazyn wydaje się sam](https://orbiplex.ai/pl/seq/wyobrazam-sobie-ze/02-magazyn-wydaje-sie-sam/).
  Jak redakcja współpracująca z AI może pamiętać, skąd coś wie i dlaczego
  podjęła taką, a nie inną decyzję?

Dalsza lektura w dokumentacji Orbipleksu. Część materiałów technicznych jest po
angielsku.

- [Wizja Orbipleksu](https://docs.orbiplex.ai/pl/doc/normative/20-vision/VISION/)
- [Karta korzenia i zakres pieczy](https://docs.orbiplex.ai/pl/doc/normative/50-constitutional-ops/ORBIPLEX-MAIN-ROOT-CHARTER/)
- [Jak węzeł rozpoznaje federację i usługi](https://docs.orbiplex.ai/pl/doc/ops/faq/federation-bootstrap-and-trust-faq/)
- [Przebieg ceremonii Swarm Genesis](https://docs.orbiplex.ai/pl/doc/project/40-proposals/105-swarm-genesis-founding-ceremony/)
- [Głosowania w Electum](https://docs.orbiplex.ai/pl/doc/project/40-proposals/103-electum-decision-and-voting-substrate/)
- [Uprawnienia strażników i Pakt Odyseusza](https://docs.orbiplex.ai/pl/doc/project/40-proposals/107-guardian-powers/)
- [Nymosium i granice poufności](https://docs.orbiplex.ai/pl/doc/project/40-proposals/112-nymosium/)
- [Zasady odpowiedzialności i odwołań](https://docs.orbiplex.ai/pl/doc/project/40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority/)
- [Pogłoski w Whisper](https://docs.orbiplex.ai/pl/doc/project/60-solutions/011-whisper/011-whisper/)
- [Opinie i dyskusje](https://docs.orbiplex.ai/pl/doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces/)
- [Lokalny asystent](https://docs.orbiplex.ai/pl/doc/project/60-solutions/045-inquirium-assistant-channel/045-inquirium-assistant-channel/)
- [Pokoje i połączenie z Matrixem](https://docs.orbiplex.ai/pl/doc/project/60-solutions/036-room/036-room/)
