---
template: emergat-faq.html
lang: cs
description: >-
  Dvacet otázek pro ty, kdo dostali pozvání podílet se na vzniku Emergatu.
  Od společného zkoumání řeky přes podpisy a hlasování až po soukromí.
---

# Proč zakládat vlastní federaci?

**Orbiplex a Emergat · Otázky a odpovědi**

Přichází ti pozvání ke spolupráci na vzniku Emergatu. Možná ti někdo chce
svěřit do péče jeden ze zakladatelských klíčů. A možná spoléhá na to, že se
v pravou chvíli ozveš a řekneš „Moment, někoho jsme ještě nevyslechli.“

Abychom si dokázali představit, co bychom vlastně měli společně vytvořit,
sejdeme se o kousek dál na břehu pomyslné řeky, která protéká velkou částí
země.

[U řeky](#czesc-1) · [Federace](#czesc-2) · [Rozhodování](#czesc-3) ·
[Soukromí](#czesc-4) · [Společná práce](#czesc-5) ·
[Na první setkání](#spotkanie)

**Jak daleko jsme?** *(Stav k 29. 12. 2026)*

Emergat je první veřejná federace, kterou plánujeme spustit na
infrastruktuře Orbiplexu. Stejně říkáme i společenství, které ji vytváří.
Emergat už přijal takzvanou kořenovou listinu. Výběr prvních strážců klíčů a
spuštění federace nás teprve čekají.

Už dnes si můžeš spustit takzvaný uzel a vyzkoušet některé služby.
Průvodce zakládajícím obřadem, společné hlasování i postup při zneužití
sítě, který popisujeme níže, zatím připravujeme. Příběh, ukázky obrazovek
i výsledky hlasování slouží jako příklady.

## I. Od rozhovoru ke společným poznatkům {#czesc-1}

### 1. Co je vlastně Orbiplex? {#p01}

Orbiplex je [svobodný software](https://cs.wikipedia.org/wiki/Svobodn%C3%BD_software)
a soubor pravidel, díky nimž si lidé mohou na síti vytvářet vlastní místa
a vzájemně je propojovat. Mohou si tam povídat, uchovávat to, na čem se
dohodli, a zvát další lidi ke spolupráci.

Díky internetu přestalo při výměně informací záležet na zeměpisné
vzdálenosti. Poslat zprávu na druhý konec republiky nám jde docela dobře. O
něco hůř se nám daří zjistit, komu vlastně stojí za to ji poslat.
Společenská vzdálenost mezi lidmi je pořád značná.

Jak najít lidi, kteří řeší podobný problém, vyměnit si názory a společně
něco podniknout? Právě k tomu má sloužit bezpečná infrastruktura Orbiplexu
odolná vůči výpadkům. Pokud budeme chtít, může nám s hledáním řešení a s
organizací práce pomoci i umělá inteligence. Může nám také pomoci, aby
rozdíly v názorech při rozhovoru nezastínily to podstatné.

Představme si síť propojených nástěnek. Každá má své správce.
Kdo pamatuje někdejší BBS a diskusní skupiny na Usenetu, nejspíš v tom
pozná něco důvěrně známého.

Vraťme se tedy k řece.

Několik přátel se snaží zjistit, proč v řece, která protéká jejich
městy, ubývá ryb. Ola má otcovy rybářské deníky, Janek uchovává výsledky
měření teploty vody z několika stanic a Maja zná lidi, kteří pamatují
řeku ještě před stavbou jezu. **Jak dát dohromady to, co vědí, když
každý z nich může sdílet něco jiného a za jiných podmínek?**

### 2. Máme přece chaty, diskusní fóra a sdílené disky. Co nám chybí? {#p02}

Požádej někoho, kdo se dnes přidal, ať v pětileté konverzaci najde
odpověď na otázku „Kdy jsme si té změny poprvé všimli?“ Pak se ho
zeptej, odkud to víme a jestli smíme citovat člověka, který nám o ní
řekl, až s tím budeme chtít vyjít na veřejnost.

V téhle jediné otázce se potkávají tři
[problémy](https://docs.orbiplex.ai/cs/doc/normative/20-vision/VISION/#reverse-adaptation-technika-ktera-potichu-formuje-vztahy)
dnešního internetu:

- **Kdo o tom místě rozhoduje?** Co skupině zůstane, když provozovatel
  fóra nebo sociální sítě službu ukončí či změní její podmínky?
  Chceme mít možnost provozovat vlastní uzly a vybírat si, čí služby
  využijeme.

- **Paměť.** Nejčastěji opakovaná zpráva snadno zastíní původní zdroj.
  Chceme si uchovat pozorování spolu s datem, údajem o původu i případnou
  pozdější opravou.

- **Meze souhlasu.** Otec dovolil Ole porovnat jeho zápisky s Jankovým
  měřením. Jestli smí zveřejnit celý deník, na to se ho musí zeptat zvlášť.

### 3. Co to znamená mít vlastní uzel? {#p03}

Na svém počítači spustíš program. Když otevřeš jeho ovládací panel,
uvidíš, na čem pracuješ, své zprávy a dostupné služby. Na pozadí běží
služba, která ukládá data, ověřuje oprávnění a dorozumívá se s dalšími
podobnými službami. To je tvůj **uzel** (anglicky *node*).

Když takové uzly spolupracují, mluvíme o **roji** (anglicky *swarm*).

Jeden uzel může sloužit několika lidem, třeba čtenářům knihovny, která
ho provozuje. Pak stojí za to se zeptat, kdo počítač spravuje, co si
může přečíst a jak se ke svým materiálům dostaneš, až knihovna přestane
uzel provozovat.

<figure class="emergat-screen">
  <figcaption>Panel Oly · podklady k řece <small>Maketa</small></figcaption>
  <dl>
    <dt>Tátův deník, sken</dt><dd>Jen pro mě</dd>
    <dt>Tabulka bez jmen</dt><dd>Ke kontrole</dd>
    <dt>Zpráva Jankovi</dt><dd>Koncept</dd>
  </dl>
</figure>

### 4. Jaké „orgány“ má uzel? {#p04}

Co vlastně děláme, když se snažíme něco zjistit? Mimo jiné si všímáme,
pamatujeme si a klademe otázky. Podívejme se, jak nám při každé z těchto
činností může pomoci uzel.

Představ si ráno u řeky.

- **Sensorium** nám pomáhá něčeho si všimnout.  
  Čtečka načte z webu meteorologické stanice naměřenou teplotu vody a ukáže,
  odkud a kdy údaj získala.

- **Memarium** nám pomáhá něco si uchovat.  
  Ola si uloží vybraný údaj spolu s informací o zdroji, místě a čase měření.

- **Inquirium** nám umožňuje položit otázku modelu umělé inteligence.  
  Ola ho požádá, aby ve dvou velkých tabulkách našel nesrovnalosti.

<figure class="emergat-flow">
  <figcaption>Jedno pozorování · tři činnosti</figcaption>
  <ol>
    <li><b>Sensorium</b> Údaj ze stanice</li>
    <li><b>Memarium</b> Uložení se zdrojem</li>
    <li><b>Inquirium</b> Otázka pro model</li>
  </ol>
</figure>

Každá šipka ukazuje jeden z možných dalších kroků. Klidně můžeš skončit
u odečtu teploty. K rozhovoru s Jankem umělou inteligenci nepotřebuješ.

A co kdybychom k Sensoriu připojili i chytré hodinky, které nosí Ola? S
jejím souhlasem by mohly předat zprávu, že se jí při prohlížení výsledků
měření zrychlil tep. Něco ji znepokojilo? Nadchlo? Nebo právě vyběhla po
schodech? Na to se musíme zeptat Oly. Ona nám může říct, co ji zaujalo a k
čemu stojí za to se vrátit. Tak chápeme [emoce a významy jako
telemetrii](https://docs.orbiplex.ai/cs/doc/normative/30-core-values/CORE-VALUES/#emoce-a-vyznamy-jako-telemetrie).

### 5. Jak může něčí objev přežít rozhovor? {#p05}

1. Janek souhlasil s tím, že mu Ola může posílat zprávy. Ola si ho
   vybere ze seznamu kontaktů a zeptá se, proč jeho graf v květnu končí.
   Janek se podívá do poznámek a zjistí, že tehdy stanici přemístili
   na druhý břeh.

2. Oba se shodnou, že by o tom měla vědět celá skupina. Janek do
   diskusního vlákna doplní datum přesunu a odkaz na oznámení stanice.

3. **Agora**, společná nástěnka pro výměnu poznatků, přijme podepsaný
   příspěvek. Kdo má k vláknu přístup, může si ho přečíst tak dlouho,
   dokud ho služba uchovává.

4. O rok později nová výzkumnice vidí, že údaje z doby před květnem
   a po něm pocházejí ze dvou různých míst. Může to vzít v úvahu,
   i když soukromý rozhovor Oly s Jankem nikdy nečetla.

<figure class="emergat-flow">
  <figcaption>Soukromý rozhovor</figcaption>
  <ol>
    <li><b>Uzel Oly</b> Odesílatelka</li>
    <li><b>Soukromá zpráva</b> Pro Janka</li>
    <li><b>Jankův uzel</b> Příjemce</li>
  </ol>
</figure>

<figure class="emergat-flow">
  <figcaption>Samostatné rozhodnutí o sdílení</figcaption>
  <ol>
    <li><b>Jankův uzel</b> Autor příspěvku</li>
    <li><b>Vlákno v Agoře</b> Pro skupinu</li>
    <li><b>Uzel výzkumnice</b> Čtení po roce</li>
  </ol>
</figure>

Janek mohl dvakrát napsat „V květnu stanici přemístili.“ Slovo od slova
totéž. Poprvé odpověděl Ole. Podruhé informoval celou skupinu.
**Stejná slova, dva různé [řečové akty](#akty-mowy).** Dohodnutá pravidla
pro výměnu informací, kterým říkáme **protokoly**, umožňují programům
tento rozdíl zachovat. Kdyby chtěla Jankovu soukromou odpověď zveřejnit
sama Ola, potřebovala by k tomu jeho samostatný souhlas.

Časem se přidávají další skupiny. Teď potřebujeme vědět, podle čeho každá z
nich pozná tu správnou „nástěnku s oznámeními“.

## II. Vlastní federace {#czesc-2}

### 6. Co znamená, že Emergat má být federací? {#p06}

**Federace je okruh uzlů, které podle společných pravidel ověřují, čí
rozhodnutí a v jakých věcech mají uznat.** Když někdo vydává vlastní server
za oficiální službu federace, tvůj uzel ověří, kdo se za něj zaručil a zda k
tomu měl oprávnění.

Chceme-li řeku zkoumat společně s lidmi, kterým záleží na jejím osudu, možná
nám stačí připojit se k existující federaci. Proč tedy zakládat vlastní?
Abychom sami rozhodli, komu svěříme jednotlivá rozhodnutí a jak je budeme
moci zpochybnit. Bereme tím na sebe i péči o služby a odpovědnost za to, že
zasáhneme, když se něco pokazí. Třeba když někdo začne rozesílat spam nebo
záměrně uvádět ostatní v omyl.

Federace může spojovat lidi s velmi různými zájmy a názory, pokud jim
vyhovují dohodnutá pravidla komunikace, respektování soukromí a vzájemného
poskytování služeb. Systém umožňuje poskytovat služby jak v rámci
hospodářské směny, tak i darem.

**Orbiplex** je název pro nástroje a pravidla spolupráce vymezená smlouvami.

**Emergat** je jméno první plánované veřejné federace a jejího společenství.
V nastavení uzlu ji najdeš pod označením `orbiplex-main`.

Rybáři, přírodovědci, konstruktéři raketových modulů, zaměstnanci
supermarketů i programátoři mohou využívat tutéž federaci. Každé
společenství si přitom zachová vlastní způsob samosprávy. Společný projekt
může přesáhnout i do jiné federace, pokud se obě strany dohodnou na
podmínkách spolupráce.

Každé z těchto společenství si může napsat vlastní ústavu. Může se také
inspirovat návrhem Ústavy Orbiplexu nebo výslovně přijmout určitou verzi
jako celek či jen vybraná ustanovení. Samotné spuštění uzlu ani vstup
do federace takový souhlas neznamenají.

### 7. K čemu mě vlastně zvete? {#p07}

Pro začátek k rozhovoru o tom, **jakou odpovědnost jsme ochotni převzít
jeden za druhého**. U společného stolu potřebujeme různé otázky:

- Kdo se postará o to, abychom po výpadku pořád dokázali najít ostatní uzly?

- Kdo přijme stížnost, když se bude týkat zrovna člověka, který
  provozuje jeden ze serverů?

- Kdo si přečte pravidla očima člověka, který u jejich vzniku nebyl?

Můžeš pomoci sepsat pravidla, uspořádat zkoušku nanečisto, provozovat
službu nebo se ujmout péče o klíč. Na každé z těchto rolí se domlouváme
zvlášť. Přijetím pozvání k rozhovoru se zatím k ničemu nezavazuješ.

### 8. Jak vzniká federace a co je kořenový balíček? {#p08}

Nejdřív se lidé dohodnou, k čemu má federace sloužit, kdo dostane jaká
oprávnění, kdy o ně přijde a ke komu se lze odvolat. Do **kořenové
listiny** sepíšou, kdo může jménem federace podepisovat změny, jak
takového člověka nahradit a co dělat při ztrátě kryptografického klíče.
Vyberou také strážce klíčů, tedy lidi oprávněné podepisovat kořenový
balíček. A domluví se, kdo spustí první služby.

<figure class="emergat-flow">
  <figcaption>Jak se naše dohody dostanou k uzlům</figcaption>
  <ol>
    <li><b>Dohodnete pravidla</b> Kořenová listina</li>
    <li><b>Vyberete lidi</b> Strážci klíčů</li>
    <li><b>Podepíšete soubor</b> Kořenový balíček</li>
    <li><b>Uzly ho ověří</b> Začíná spolupráce</li>
  </ol>
</figure>

**Kořenový balíček** (anglicky *root pack*) je podepsaný soubor,
ze kterého se uzly dozvědí, jak tato oprávnění ověřovat. Takhle by
mohlo vypadat jeho shrnutí na obrazovce.

<figure class="emergat-screen">
  <figcaption>Kořenový balíček · příklad <small>Maketa</small></figcaption>
  <dl>
    <dt>Federace</dt><dd>Emergat</dd>
    <dt>Vydání</dt><dd>První</dd>
    <dt>Klíče strážců</dt><dd>Ola · Maja · Janek</dd>
    <dt>Příští řádné vydání</dt><dd>2 ze 3 klíčů</dd>
    <dt>První spojení</dt><dd>Výchozí adresáře</dd>
    <dt>Dokument k ověření</dt><dd>Kořenová listina</dd>
  </dl>
</figure>

Soubor obsahuje mimo jiné veřejné části klíčů strážců, pravidla ověřování
podpisů, seznam těch, kdo smějí ručit za služby, a první síťové adresy,
na které se uzel může připojit. Listina a případná ústava v něm mají
své **digitální otisky**, krátké řetězce znaků vypočtené z obsahu.
Dokument můžeš dostat od kohokoli. Podle otisku si ověříš, zda čteš
přesně tu verzi, na kterou podepsaní odkazují.

## III. Od prvního podpisu k mezím moci {#czesc-3}

### 9. Co na sebe beru jako strážce klíče? {#p09}

**Strážci klíčů** (anglicky *Key Guardians*), zkráceně strážci, mají na
starosti úschovu a používání klíčů k podepisování kořenového balíčku.
Této role se mohou ujmout i zakladatelé federace. Každého z nich je
do ní třeba zvlášť vybrat. Přečteš si návrh a rozhodneš se, jestli se
pod něj můžeš podepsat. Tvůj podpis platí právě pro tuto verzi. Samotný
klíč ti nedává právo rozhodovat spory ani číst cizí korespondenci.

Kořenová listina Emergatu vyžaduje nejméně tři klíče. Jsou-li tři,
je třeba běžnou změnu podepsat alespoň dvěma z nich. Nikdo nesmí mít
pod kontrolou tolik klíčů, aby sám dosáhl požadovaného počtu podpisů.
To platí pro jednotlivce i organizace.

V praxi potřebuješ čas na čtení návrhů změn, bezpečné místo pro samostatný
klíč i jeho zálohu a možnost rychle upozornit ostatní, pokud máš podezření,
že už klíč nemáš plně pod kontrolou.

Než roli přijmeš, domluv se s ostatními, **jak často bude potřeba
reagovat, kdo pomůže při poruše a jak předat roli nástupci**. Při
plánované změně složení kruhu schvalují přechod dosavadní i noví strážci.
Nástupce používá vlastní klíč.

**Musejí všichni strážci znát mé příjmení?**{#krag-zaufania}

K ověření tvého podpisu na balíčku stačí tvůj veřejný klíč. Příjmení
k tomu nikdo nepotřebuje. Návrh obřadu nepočítá s tím, že by se do
balíčku zapisovaly údaje z občanského průkazu. V [současném popisu kruhu](https://docs.orbiplex.ai/doc/project/40-proposals/107-guardian-powers/#assurance)
ale předpokládáme, že se strážci navzájem znají.

Ve větší federaci bychom ti rádi dali na výběr. Představ si patnáct
strážců. Vybereš si mezi nimi dva nebo tři lidi, kterým důvěřuješ.
Těm řekneš, kdo jsi, a zůstaneš s nimi v přímém kontaktu. Ostatní tě
znají jako „Vrbu“. Když všem přijde návrh změny, přečteš si ho a podle
vlastního uvážení se rozhodneš, jestli ho podepíšeš. Podpis Vrby si
může ověřit každý. Nikdo z tvých důvěrníků nedostane tvůj soukromý klíč
ani právo hlasovat tvým jménem.

Můžu ti důvěřovat a přitom mít značné pochybnosti o tom, za jakých
okolností budeš jednou muset mé tajemství chránit. Musím ti ho vůbec
svěřovat?

Kdo by tě chtěl donutit k podpisu změny pravidel, mohl by začít tím,
že se ostatních strážců vyptá, kdo je Vrba. Většina z nich to sama neví.
Někdo z úzkého kruhu lidí, kterým důvěřuješ, by ale tvé jméno prozradit
mohl.

Zatím je to **námět k úvaze**. Než ho využijeme, musíme umět ověřit,
že na každém místě v kruhu sedí jiný člověk a že nikdo sám neovládá
tolik klíčů, aby mohl ostatním vnutit rozhodnutí. Musíme také vědět,
jak se s tebou spojit, když jeden z kontaktů selže.

### 10. Jak bude zakládající obřad vypadat na mém počítači? {#p10}

Vraťme se k trojici od řeky. V našem příkladu se všichni znají osobně.
Připravovaný průvodce **Swarm Genesis** je provede dvěma koly. U stolu
sedí Ola, Maja a Janek. Každý má svůj počítač. Na chvíli se vžij do role
Maji. Setkání koordinuje Emilia. Od ostatních sbírá jen podklady určené
k výměně.

**První kolo · Kdo podepisuje**

1. Každý si ověří pozvánku a připraví samostatný profil strážce. Na
   vlastním počítači si vytvoří klíč. Soukromá část, kterou podepisuje,
   zůstává v jeho péči. Veřejná část umožní ostatním ověřovat podpisy.

2. Emilia dostane podepsané přihlášky s veřejnými částmi klíčů. S každým
   z vás si ještě jinou cestou ověří otisk jeho klíče. Sestaví jediný
   návrh a všem pošle totožný soubor.

**Druhé kolo · Pod co se podepisujeme**

<ol start="3">
  <li>Otevřeš si shrnutí. Zkontroluješ složení kruhu, vlastní klíč,
      dokumenty, požadované počty podpisů a rozsah pravomocí. Také otisk
      návrhu si ověříš ještě jinou cestou, třeba po telefonu.</li>
</ol>

<figure class="emergat-screen">
  <figcaption>Kontrola návrhu · před podpisem <small>Maketa</small></figcaption>
  <dl>
    <dt>Na čem jsme se dohodli</dt><dd>Dva výchozí adresáře</dd>
    <dt>Co vidím v návrhu</dt><dd>Tři výchozí adresáře</dd>
    <dt>Rozhodnutí Maji</dt><dd>S podpisem počkám</dd>
  </dl>
</figure>

Zeptáš se, kdo provozuje třetí adresář. Emilia si všimne, že v návrhu
zůstala položka ze zkoušky nanečisto. Návrh stáhne, položku odstraní
a rozešle opravenou verzi. Všichni se vrátíte ke kontrole. Dřívější
podpisy už novému obsahu neodpovídají.

<ol start="4">
  <li>Když po opravě všechno souhlasí, podepíšeš návrh na svém počítači.
      První balíček vyžaduje podpisy <strong>všech vybraných strážců</strong>.
      Pravidlo dvou ze tří platí v našem příkladu až pro příští řádné vydání.
      Pokud máš také jménem organizace podepisovat záruky za služby, průvodce
      tě požádá o zvláštní souhlas s touto rolí.</li>
  <li>Vyměníte si podpisy a každý si u sebe sestaví výsledný soubor.
      Nahlas si přečtete a porovnáte otisk <strong>celého podepsaného
      balíčku</strong>. Pokud se byť jediný otisk liší, přerušíte obřad.
      Když všechny souhlasí, nainstalujete balíček a ověříte zálohy
      na dvou nosičích.</li>
</ol>

I tak vypadá úspěšný obřad. Někdo řekl „ne“ a po opravě společné dohody
se pokračovalo.

### 11. Jak můj uzel pozná, že jde opravdu o Emergat a jeho služby? {#p11}

Prvnímu balíčku říkáme kořen, protože u něj uzel začíná s ověřováním
všech dalších změn. Na začátku potřebuješ jeho důvěryhodný otisk. Pokud
soubor i otisk pocházejí z téže náhodně vybrané stránky, její majitel mohl
podvrhnout obojí. Proto stojí za to ověřit si otisk nezávisle, třeba
rozhovorem s lidmi, kteří byli u obřadu.

1. Uzel porovná otisk a ověří podpisy. U pozdějších vydání ověří také,
   zda předchozí pravidla dovolovala každou následující změnu.

2. Z balíčku se dozví, kde hledat první kontakty. **Výchozí adresář**
   mu pomůže najít službu.

3. Provozovatel předloží **pas služby**, který popisuje, co nabízí.
   Uzel ověří i samostatnou **záruku** federace. Pokud nedokáže ověřit,
   že oba dokumenty stále platí, službu neuzná za oficiální, i když
   ji v adresáři našel.

Podle přijaté listiny Emergatu ručí za služby strážci společně. Záruku
může odvolat i jediný strážce. Kdybychom chtěli ručením za služby Agory
pověřit samostatný spolek, museli bychom nejdřív změnit listinu a pověření
zapsat do kořenového balíčku.

Strážci se nám mohou zaručit za to, že je to naše Agora. Kde ale v květnu
stála měřicí stanice, na to bych se zeptal Janka.

### 12. Kdo hlasuje a kdy hlasování něco změní? {#p12}

Záleží na tom, o čem se rozhoduje. Federace předem stanoví, kdo bude
hlasovat, kolik lidí se musí zúčastnit, kolik hlasů pro je potřeba
a kdy padne rozhodnutí. Někdy je navíc nutný souhlas společenství.

**Electum** je návrh společného nástroje pro hlasování. Sbírá hlasy,
uzavírá hlasování a k výsledku přikládá údaje, podle nichž lze ověřit,
že hlasy byly sečteny podle vyhlášených pravidel.

Představme si, že se krátce po spuštění federace objeví podezřelá
aktualizace softwaru uzlu. Máme podezření, že někdo nepovolaný umístil na
distribuční server verzi napadenou virem. V našem příkladu může jeden
strážce aktualizaci ihned na krátkou dobu pozastavit. Aby blokace v
počátečním období zůstala v platnosti, musejí hlasovat nejméně dva ze tří
strážců a návrh musí podpořit více než polovina hlasujících. Kdo se zdrží,
hlasování se účastní, ale návrh nepodpoří. Na rozhodnutí jsou tři dny. Bez
potvrzení dočasná blokace vyprší.

<figure class="emergat-screen">
  <figcaption>Hlasování · zachování blokace <small>Maketa</small></figcaption>
  <div class="emergat-scroll" role="region" aria-label="Hlasy a výsledky" tabindex="0">
    <table class="emergat-tally" aria-label="Příklady z počátečního období">
      <thead>
        <tr><th>Ola</th><th>Maja</th><th>Janek</th><th>Výsledek</th></tr>
      </thead>
      <tbody>
        <tr><td>Pro</td><td>Nehlasuje</td><td>Nehlasuje</td><td>Chybí kvórum</td></tr>
        <tr><td>Pro</td><td>Proti</td><td>Nehlasuje</td><td>Chybí většina</td></tr>
        <tr><td>Pro</td><td>Pro</td><td>Nehlasuje</td><td>Přijato</td></tr>
      </tbody>
    </table>
  </div>
</figure>

Kvórum říká, zda se zúčastnilo dost lidí. Hranice pro přijetí návrhu
říká, zda ho dost lidí podpořilo. Hlasování o blokaci se týká té jediné
aktualizace. Podpis nového balíčku je samostatný úkon.

Teď si představ federaci, která pověřila ručením za služby jeden spolek.
V navrhovaném systému může patnáct členů hlasovat o podpoře nové Agory.
Po přijetí návrhu podepíší dva ze tří pověřených lidí záruku jménem
spolku. Samotné oprávnění ručit za služby jim nedává právo podepisovat
další kořenové balíčky.

### 13. K čemu je strážcům Odysseův pakt? {#p13}

Bájný Odysseus chtěl slyšet zpěv Sirén. Požádal proto posádku, aby ho
přivázala ke stěžni a nepouštěla ho, i kdyby ji o to později sám žádal.

Kterého Odyssea má vlastně posádka poslechnout? Toho, který ji požádal,
aby ho přivázala ke stěžni, nebo toho, který se teď dožaduje, aby ho
pustila? Představme si, že oběma jsme my.

Vraťme se k blokaci aktualizace programu. Dohodněme se, že po 90 dnech
bude k jejímu zachování potřeba souhlas všech strážců. Lhůtu i potřebný
počet hlasů si volíme sami. **Pakt nám svazuje ruce pro případ, že
bychom si 89. den chtěli připsat dalších 90 dní.**

<figure class="emergat-screen">
  <figcaption>Odysseův pakt · zapnutý <small>Maketa</small></figcaption>
  <p>Zachování blokace aktualizace</p>
  <dl>
    <dt>Prvních 90 dní</dt><dd>Stačí 2 hlasy pro</dd>
    <dt>Od 91. dne</dt><dd>Musejí souhlasit všichni tři</dd>
    <dt>Prodloužení počátečního období</dt><dd>Nepřípustné</dd>
  </dl>
</figure>

Pokud se pro pakt rozhodnete, před podpisem balíčku uvidíš na obrazovce
samostatný oddíl s jeho podmínkami. Týkají se toho, co smějí strážci dělat
mezi jednotlivými vydáními balíčku. Pravomoci zahrnuté do paktu pak smějí
už jen zachovat nebo zúžit. Uzel má odmítnout pokus o vypnutí paktu
či rozšíření těchto pravomocí, i kdyby se pod něj podepsali všichni
strážci. Pakt zavazuje i jejich nástupce. Počáteční období lze zkrátit.

Od 91. dne stačí, aby Janek chyběl, a Ola s Majou už blokaci samy
neudrží. Právě proto je potřeba před podpisem vidět všechny pravomoci,
na které se pakt vztahuje, pohromadě a zvážit důsledky každého omezení.

<section class="emergat-vote" aria-label="Porovnání pravidel hlasování"
         data-passed="Přijato" data-no-quorum="Chybí kvórum"
         data-no-majority="Chybí většina" data-not-unanimous="Chybí jednomyslnost"
         data-early="Účast: {present} ze 3. Pro návrh: {yes}."
         data-late="Pro návrh: {yes} ze 3.">
  <h4 id="glosowanie">Co změní jeden hlas?</h4>
  <p>Na začátku hlasují Ola a Maja pro zachování blokace. Janek nehlasuje.
  Porovnej výsledky téhož hlasování ve dvou různých dnech.</p>
  <p hidden>Změň Jankův hlas z „Nehlasuje“ na „Pro“ a pak zkus i jiné
  kombinace. Toto cvičení nikam nic neodesílá.</p>
  <div class="ballots" hidden>
    <label>Ola
      <select aria-label="Hlas – Ola">
        <option value="yes" selected>Pro</option>
        <option value="no">Proti</option>
        <option value="abstain">Zdržuji se</option>
        <option value="absent">Nehlasuje</option>
      </select>
    </label>
    <label>Maja
      <select aria-label="Hlas – Maja">
        <option value="yes" selected>Pro</option>
        <option value="no">Proti</option>
        <option value="abstain">Zdržuji se</option>
        <option value="absent">Nehlasuje</option>
      </select>
    </label>
    <label>Janek
      <select aria-label="Hlas – Janek">
        <option value="yes">Pro</option>
        <option value="no">Proti</option>
        <option value="abstain">Zdržuji se</option>
        <option value="absent" selected>Nehlasuje</option>
      </select>
    </label>
  </div>
  <div class="results" role="status" aria-live="polite" aria-atomic="true">
    <div data-accepted="true">
      30. den
      <strong>Přijato</strong>
      <span>Účast: 2 ze 3. Pro návrh: 2.</span>
      Musejí hlasovat nejméně 2 lidé a návrh musí podpořit více než polovina hlasujících.
    </div>
    <div data-accepted="false">
      91. den
      <strong>Chybí jednomyslnost</strong>
      <span>Pro návrh: 2 ze 3.</span>
      Musejí souhlasit všichni tři.
    </div>
  </div>
  <button type="button" hidden>Obnovit příklad</button>
</section>

## IV. Soukromí a odpovědnost {#czesc-4}

### 14. Jak můžu nést odpovědnost za svá slova, když píšu pod pseudonymem? {#p14}

Čtenáři tě mohou znát jen jako „Ledňáčka“. Pseudonymu s vlastním klíčem
říkáme **nym** (z anglického *pseudonym*). Vytvoří ho tvůj uzel.

Podívejme se, jak by podle návrhu služby **Nymosium** probíhalo zveřejnění
zprávy o tom, co se děje u řeky.

1. Úřad, který ve tvé federaci ověřuje oprávnění, tě zná jako účastníka.
   Zkontroluje, jestli smíš v dané věci publikovat, a vydá ti jednorázovou
   poukázku.

2. Tvůj uzel předloží poukázku nezávislému vydavateli osvědčení. Tím je
   služba Nymosium, za kterou se zaručila federace. Poukázka neobsahuje
   tvé jméno ani stálý identifikátor účastníka. Nymosium ověří poukázku
   i důkaz, že máš v držení klíč Ledňáčka. Vydá ti krátkodobé osvědčení,
   že v této věci smíš daný nym použít.

3. Při zveřejnění uzly osvědčení ověří. Čtenář si může příspěvek přečíst,
   aniž se dozví tvé jméno. Pět pseudonymů jednoho člověka by se v téže
   věci a ve stejném období nemělo počítat jako pět nezávislých zdrojů.

**Zaručí mi to anonymitu?** Samotný pseudonym ji nezaručí. Úřad ověřující
oprávnění ví, v jaké věci žádáš o poukázku. Když se na jeden malý přítok
ptáš jen ty a vzápětí se objeví příspěvek, úřad si může obě události spojit
a autora uhodnout. Kdyby úřad a vydavatel dali své údaje dohromady, také by
tě mohli poznat. Než se přidáš, stojí za to vědět, kdo má obě instituce
skutečně pod kontrolou.

**Můžu si vyzvednout poukázky do zásoby?**

V návrhu pro alfa verzi je u každé poukázky třeba uvést konkrétní věc. Pokud
už víš, že tě zajímá měření u jezu a stav přítoku, mohl by ti uzel s tvým
souhlasem připravit předem pro každou z těchto věcí jeden nym s osvědčením.
Je to volitelné usnadnění. Úřad by se o obou věcech dozvěděl ještě před
zveřejněním příspěvků.

Chceme také zjistit, zda by šlo získat osvědčení předem, aniž by se
kterákoli z obou institucí dozvěděla, co tě zajímá. Nym by tvůj uzel
spojil s vybranou věcí až při zveřejnění. To je zatím **předmětem výzkumu**.

Názory a komentáře v Agoře podepisuješ jako účastník. Než něco zveřejníš,
ověř si, pod jakou identitou tě ostatní uvidí.

### 15. Kdo posoudí stížnost a jak se můžu odvolat? {#p15}

Představ si, že někdo zveřejní adresu bydliště člověka, který upozornil
na problém u řeky. Musíme ho umět ochránit hned. Můžeme třeba příspěvek
dočasně skrýt. V samostatném řízení je třeba zjistit, jestli někdo porušil
pravidla a jaká reakce bude přiměřená.

<figure class="emergat-flow">
  <figcaption>Jak se vyřizuje stížnost · zjednodušeně</figcaption>
  <ol>
    <li><b>Oznámení</b> Ochrana člověka</li>
    <li><b>Posouzení příspěvku</b> Rozhodnutí a důvody</li>
    <li><b>Vyrozumění</b> Právo na odvolání</li>
    <li><b>Po odvolání</b> Nové posouzení</li>
  </ol>
</figure>

Podle navrhovaného postupu projedná stížnost skupina lidí, kteří nejsou
ve střetu zájmů. Říkáme jí panel. Posuzuje konkrétní čin. Samotná
stížnost, spor o pravdivost příspěvku ani stovky záporných hodnocení
k uložení sankce nestačí.

Při vydání poukázky vzniká zapečetěný doklad o oprávnění autora. K jeho
použití je třeba zvláštní pověření vztahující se na jediný příspěvek
a součinnost několika nezávislých lidí. Služba, která rozhodnutí vykonává,
si interně ověří, kterého účastníka se omezení týká. Panel nedostane
jeho jméno ani seznam dalších pseudonymů.

Úřad ověřující oprávnění ví, že pro tebe platí omezení a na co se
vztahuje. Obsah příspěvku nedostane. V malé skupině ale může uhodnout,
o který příspěvek jde. Také lidé, kteří opatrují zapečetěný doklad, by
ve spolupráci s provozovatelem služby vykonávající rozhodnutí mohli
spojit pseudonym s účastníkem.

V jednom z navrhovaných scénářů trvá omezení publikování k danému tématu
24 hodin. Během 30 dnů musí být u téhož tématu samostatně potvrzena
alespoň tři porušení pravidel. Záleží také na pořadí událostí.

Představ si, že se v pondělí objevily tři takové příspěvky. V úterý
autorovo zařízení přijalo varování kvůli prvnímu z nich. I kdyby panel
posoudil třetí příspěvek až ve středu, tyto tři příspěvky k omezení
nestačí. Podmínku může splnit teprve další čin, k němuž došlo
**po varování**.

**Jak se odvolat?** V soukromém vyrozumění najdeš odůvodnění i postup
pro podání odvolání. Lhůta běží od chvíle, kdy potvrdíš přijetí.
Můžeš zpochybnit jednotlivé zjištění nebo přísnost omezení. Před odesláním
si ověříš, co uvidí nový, nezávislý panel. O tom, zda mu ukážeš i své
další případy, rozhoduješ ty.

Pokud některé ze zjištění, bez něhož by omezení nemohlo platit, při
přezkumu neobstojí, omezení se zruší. Pouhá změna pseudonymu ho nezruší.

### 16. Co když mi po odhalení totožnosti hrozí odveta? {#p16}

To je jiná situace než účast ve veřejné diskusi. **Samotný pseudonym
nestačí.** I taková drobnost, jako je čas služby, může prozradit
konkrétního člověka. Spolehlivá technická ochrana proti tomu neexistuje.

Počítáme se zvláštní cestou, jak požádat o pomoc a důvěrně oznámit
zneužití sítě, a to i mimo dosah provozovatele, jehož se stížnost týká.
U důvěrného oznámení se příjemce může dozvědět, kdo ho poslal. Když je
nutné podat oznámení anonymně, musí aplikace nejdřív ověřit, zda dokáže
poskytnout požadovanou ochranu.

<figure class="emergat-screen">
  <figcaption>Oznámení · před odesláním <small>Maketa</small></figcaption>
  <dl>
    <dt>Požadovaná ochrana</dt><dd>Anonymita</dd>
    <dt>Výsledek kontroly</dt><dd>Chybí ověřená cesta</dd>
    <dt>Co se odeslalo?</dt><dd>Nic. Koncept zůstal u tebe.</dd>
  </dl>
</figure>

V alfa verzi ještě s funkčním anonymním kanálem nepočítáme. V takové
situaci má aplikace odeslání odmítnout a ukázat ti, kde se dá mimo ni
vyhledat nezávislá pomoc. I kdyby chtěl člověk, který oznámení přijal,
později zveřejnit upravený popis případu bez citlivých údajů, potřebuje
k tomu tvůj zvláštní souhlas.

## V. Zpátky u řeky {#czesc-5}

### 17. Jak může zvěst podnítit společné pátrání? {#p17}

„Už potřetí vidím po dešti u starého jezu mrtvé ryby. Všiml si někdo
proti proudu něčeho podobného?“

Takové zprávě bychom v běžné řeči možná řekli drb. V Orbiplexu mluvíme
o **zvěsti**, abychom nechali prostor pro nejistotu. **Whisper** pomáhá
upozornit na něco, co stojí za prozkoumání, ještě než to dokážeme
vysvětlit. Věříme, že i neúplné poznatky bývá lepší sdílet než mlčet,
zvlášť když se někomu děje příkoří.

1. Ola oddělí to, co viděla, od toho, co si domýšlí. Vybere si, kolik
   toho komu sdělí.

2. Další lidé dají vědět, že pozorovali něco podobného. Po dosažení
   dohodnutého počtu nezávislých zdrojů může přijít návrh, aby si o tom
   společně promluvili. Každý se sám rozhodne, jestli se připojí.

3. Účastníci porovnají data a fotografie. O zveřejnění společné zprávy
   v Agoře je potřeba rozhodnout zvlášť. Můžeš se také rovnou rozhodnout,
   že zveřejníš vlastní zvěst.

Co jsme vlastně zjistili? O příčině úhynu ryb možná víme přesně tolik,
kolik jsme věděli včera. Už ale víme, s kým ji můžeme hledat.

### 18. Kdy vyjádřit názor a kdy napsat komentář? {#p18}

Janek sdílí první verzi mapy s výsledky měření. Můžeš **ohodnotit mapu**
nebo **se zapojit do diskuse o ní**.

<figure class="emergat-screen">
  <figcaption>Agora · mapa měření · vydání 1 <small>Maketa</small></figcaption>
  <dl>
    <dt>Názor</dt><dd>4 z 5</dd>
    <dt>Komentář</dt><dd>Janku, počítal jsi s tím, že se stanice přestěhovala?</dd>
    <dt>Jankova odpověď</dt><dd>Už mám datum. Přidám na mapu druhý bod.</dd>
  </dl>
</figure>

Názor se týká konkrétního materiálu. Můžeš ho vyjádřit slovy, hodnocením na
stupnici od 1 do 5 nebo obojím.

Komentář je příspěvek do diskusního vlákna, kde ti na něj někdo může
odpovědět. Hodnocení mapy nezvyšuje ani nesnižuje Jankovu reputaci.

**Co mají zvěst, názor a komentář společného?**{#akty-mowy}

Když Ola mluví o uhynulých rybách, upozorňuje ostatní na něco, co se jí
dotklo. Může z toho vzniknout **zvěst**, která se stane silným signálem,
pokud se bude týkat více lidí.

Když zvolíš „4 z 5“, hodnotíš mapu, tedy zdroj, který někdo zpřístupnil
ostatním. Je to **názor**, který nemá žádného ústředního správce.

Když se Janka ptáš na meteorologickou stanici, žádáš ho o vysvětlení. Je to
**komentář** v diskusi.

Když se záznam tvé otázky dostane na stovku serverů, kolikrát vlastně
zazněla tvá otázka na Janka ohledně stanice? Jednou. A právě tomu, co se v
tu chvíli odehrálo, říkáme **řečový akt**. Řečovými akty jsou i zvěst,
kterou sdílela Ola, a tvé hodnocení mapy. Podobu konkrétních artefaktů s
vlastním umístěním, provozovatelem a vlastníkem získávají teprve tam, kde je
to potřeba, v softwaru uzlu na tvém počítači.

Představ si, že svůj názor zveřejníš na fóru. Majitel serveru, na kterém
fórum běží, by tvé hodnocení rád vylepšil na „5 z 5“. Má přístup k disku.
Stačí to k tomu, aby tvým jménem přidal mapě jednu hvězdičku? V Orbiplexu
je to prakticky nemožné, protože jeho architektura nenechává prostor pro
takový zásah. Říkáme tomu strukturální morálka.

**Tím, že provozovatel platformy uchovává záznam tvé výpovědi, se
nestává vlastníkem tvého hlasu.** Podle pravidel své služby může příspěvek
skrýt nebo přestat provozovat server. Pokud si podepsaný záznam ponecháš,
dá se i nadále ověřit, co zaznělo.

Tato zásada prostupuje celou architekturou. Už ve vlastním uzlu si vybíráš,
co a komu chceš říct. Podepisuješ konkrétní sdělení, někdy pod pseudonymem.
Služby přenášejí a uchovávají jeho záznam a uzel příjemce může podpis sám
ověřit. Kdyby provozovatel změnil čtyřku na pětku, podpis by přestal
odpovídat. Pokud po opravě mapy změníš názor, nové hodnocení podepíšeš ty.

### 19. Můžu požádat o pomoc umělou inteligenci a nechat si podklady u sebe? {#p19}

Ano. Ve čtvrtek si Ola v Inquiriu vybere režim, ve kterém má veškerá
práce proběhnout na jejím počítači. K rozhovoru s AI asistentem připojí
jen dva úryvky z tabulek a zkontroluje znění dotazu. Pokud místní model
není dostupný, má se asistent zastavit. K předání podkladů mimo uzel je
potřeba samostatný souhlas.

<figure class="emergat-screen">
  <figcaption>Asistent · místní model <small>Maketa</small></figcaption>
  <dl>
    <dt>Ola</dt><dd>Co by mohlo zkreslit srovnání těchto měření?</dd>
    <dt>Asistent</dt><dd>V květnu se změnila i hodina měření. Ověř ji v deníku stanice.</dd>
  </dl>
</figure>

K čemu je Ole asistent, když se stejně musí podívat do deníku stanice?
Třeba k tomu, aby ji vůbec napadlo ověřit i hodinu měření.

Asistent se mohl splést. Ola si jeho postřeh ověří v deníku a sama
vybere, co předá skupině. V tomto režimu asistent neposílá zprávy
ostatním lidem.

**Jak poznám, kde výpočet proběhl?**

Volbou režimu dáváš najevo, s čím souhlasíš. Návrh počítá také se zprávou
po zpracování dotazu. Pokud se nepodaří ověřit, kde zpracování proběhlo,
má to ovládací panel říct přímo.

### 20. Jak se sejdeme a k čemu nám bude Matrix? {#p20}

**Pátek · V místnosti.** Janek pozve skupinu do pracovní místnosti
v Orbiplexu, aby společně vybrali místa, kde měření na řece zopakují.
Ola pozvání přijme. Někdo jiný se raději připojí až v terénu.

Matrix je otevřený standard pro výměnu zpráv. V našem příkladu ho uzly
využívají, aby si účastníci mohli povídat v reálném čase. O tom, kdo smí
vstoupit a promluvit, rozhodují pravidla dané místnosti v Orbiplexu.
Samotný účet v síti Matrix takové právo nedává. Místnost může fungovat
i bez tohoto standardu.

<figure class="emergat-screen">
  <figcaption>Místnost · sobotní měření <small>Maketa</small></figcaption>
  <dl>
    <dt>Ola</dt><dd>Ověřila jsem časy. Zopakujme měření.</dd>
    <dt>Maja</dt><dd>V osm můžu být nad jezem.</dd>
    <dt>Janek</dt><dd>Ve stejnou dobu budu pod ním.</dd>
  </dl>
</figure>

**Sobota · U řeky.** Maja a Janek měří ve stejnou hodinu teplotu vody
nad jezem a pod ním. Do společného archivu uloží dohodnutou tabulku
a popis metody. Kvůli tomu nemusí archivovat celý rozhovor.

Za rok se k téže řece vydá někdo, koho dnes ještě neznáme. Možná začne
tím, že opraví naši chybu. Bylo by dobré mu to usnadnit.

---

## Na první setkání {#spotkanie}

Přines jeden problém, na který ti vlastní síly nestačily. Zkus dokončit
tři věty.

- Chci, abychom společně…
- Chci převzít odpovědnost za…
- Ani lidem, kterým důvěřuji, nechci dát právo…

Tím můžeme začít, až budeme dávat dohromady pravidla Emergatu.

## Pro zvídavé {#dalej}

Pokud máš chuť ještě chvíli pobýt ve světě, kde už roj funguje, podívej
se na cyklus [Představuji si, že…](https://orbiplex.ai/seq/i-imagine-that/)
(v angličtině).

- [Roj má své názory](https://orbiplex.ai/seq/i-imagine-that/03-swarm-has-opinions/).
  Co zbude z deseti let tvých příspěvků, když přijdeš o účet?
- [Roj si šeptá](https://orbiplex.ai/seq/i-imagine-that/01-the-swarm-gossips/).
  Čtyřem lidem v různých městech je po jídle špatně. Jak mohou zjistit,
  že jejich příběhy mají něco společného?
- [Časopis se vydává sám](https://orbiplex.ai/seq/i-imagine-that/02-the-magazine-publishes-itself/).
  Jak si může redakce spolupracující s umělou inteligencí pamatovat,
  odkud co ví a proč se rozhodla právě tak?

Další čtení v dokumentaci Orbiplexu. Vize je v češtině, ostatní
odkazy vedou na anglické texty.

- [Vize Orbiplexu](https://docs.orbiplex.ai/cs/doc/normative/20-vision/VISION/)
- [Kořenová listina a povinnosti strážců](https://docs.orbiplex.ai/doc/normative/50-constitutional-ops/ORBIPLEX-MAIN-ROOT-CHARTER/)
- [Jak uzel pozná federaci a její služby](https://docs.orbiplex.ai/doc/ops/faq/federation-bootstrap-and-trust-faq/)
- [Průběh obřadu Swarm Genesis](https://docs.orbiplex.ai/doc/project/40-proposals/105-swarm-genesis-founding-ceremony/)
- [Hlasování v Electu](https://docs.orbiplex.ai/doc/project/40-proposals/103-electum-decision-and-voting-substrate/)
- [Pravomoci strážců a Odysseův pakt](https://docs.orbiplex.ai/doc/project/40-proposals/107-guardian-powers/)
- [Nymosium a meze důvěrnosti](https://docs.orbiplex.ai/doc/project/40-proposals/112-nymosium/)
- [Pravidla odpovědnosti a odvolání](https://docs.orbiplex.ai/doc/project/40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority/)
- [Zvěsti ve Whisperu](https://docs.orbiplex.ai/doc/project/60-solutions/011-whisper/011-whisper/)
- [Názory a diskuse](https://docs.orbiplex.ai/doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces/)
- [Místní asistent](https://docs.orbiplex.ai/doc/project/60-solutions/045-inquirium-assistant-channel/045-inquirium-assistant-channel/)
- [Místnosti a propojení se sítí Matrix](https://docs.orbiplex.ai/doc/project/60-solutions/036-room/036-room/)
