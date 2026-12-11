# Ontologický základ

<address class="author"><a rel="author" href="https://orbiplex.ai/dna/pawe%C5%82-wilk/">Paweł Wilk</a></address>

<p align="center">
  <img src="styles/img/dia-logo-tr-sm.png" alt="DIA/Orbiplex Logo" width="240">
</p>

## Apofatický enaktivismus

Tento dokument popisuje filosofickou orientaci projektu Orbiplex a její vztahy
k [vizi](../../20-vision/cs/VISION.cs.md) a [základním
hodnotám](../../30-core-values/cs/CORE-VALUES.cs.md). Není
manifestem víry ani metafyzickým prohlášením, ale souborem postulátů, které
pomáhají porozumět tomu, **proč** má architektura roje právě tuto podobu a proč určité
hodnoty považujeme za infrastrukturní, nikoli za volitelné.

**Status dokumentu.** Postuláty jsou pracovními předpoklady filosofické orientace,
nikoli axiomy určujícími jedinou architekturu nebo společenský řád. Dokument popisuje
genealogii přijatých hodnot; přechod k návrhovým rozhodnutím navíc vyžaduje explicitní
hodnotové předpoklady, cíle, omezení a argumenty vlastní příslušné oblasti. Analogie
ukazují vybrané vztahy, nepřenášejí automaticky zdůvodnění.

V praxi Základ slouží především jako lupa, nikoli jako recept na vytváření
řešení. Nápad může vyrůstat z potřeby, zkušenosti nebo řemeslného experimentu;
prostřednictvím modelu pak zkoumáme, jaká rozlišení přijímá, zda zachovává jejich
hranice a jak reaguje na rozpoznaná rizika. Tento pohyb je obousměrný: výsledky
pokusů mohou vést ke korekci nápadu a také odhalit meze užitečnosti samotného
modelu. Soulad s ním nevybírá jediné řešení ani nenahrazuje hodnocení vzhledem
k přijatým hodnotám a důsledkům jednání.

Jako doplněk Základ neustavuje práva ani povinnosti a neslouží k posuzování
světonázoru, členství ani statusu osoby. Jeho místo vůči Ústavě, Hodnotám a Vizi
určuje [normativní hierarchie (anglicky)](../../50-constitutional-ops/en/NORMATIVE-HIERARCHY.en.md).

Tuto orientaci pracovně nazýváme **apofatický enaktivismus**.

Tento název spojuje dva pojmy:

- **apofatický** – základ zkušenosti není objekt, nelze jej popsat přímo
  a každý pokus o popis je interpretací, nikoli odhalením;

- **enaktivní** – poznání nespočívá v budování vnitřní reprezentace světa,
  ale v účasti na něm; nástroj (včetně AI) může spoluutvářet poznání, když je
  zapojen do praxe pozornosti a jednání subjektu.

Spojení těchto dvou gest vyjadřuje orientaci projektu: apofatická výhrada nám
brání ztotožnit základ s předmětem nebo popisem a enaktivní pojetí obrací pozornost
ke vztahům účasti. Spolu s přijatou hodnotou otevřenosti nás to vede k tomu,
abychom předem nevylučovali žádnou úroveň zkušenosti ani uvažování. V architektuře
přijímáme odpovídající kritérium průhlednosti: úroveň má být viditelná jako vrstva,
vztah, interpretace a možný bod korekce.

## Pět postulátů

### Apofatický základ a dvoufázové domnívání

Vědomí – první popsatelná vrstva našeho modelu, položená nejblíže hranici označované
jako „úroveň nula“ – je zdrojovější nejen než intelekt, ale i než již utvořená
zkušenost. „Zdrojovější“ zde znamená méně určenou pozici na genealogické ose,
nikoli dřívější okamžik ani samostatnou existenci před tím, co se
ukazuje. Vědomí leží hlouběji než vjem a pocit subjektivity, nelze je však popsat
přímo, protože každý popis využívá zkušenost podmíněnou smyslovými orgány a
interpretací.

Slovo „zkušenost“ v tomto kontextu znamená zkušenost již utvořenou, rozčleněnou
smysly, rozdělením na subjekt a objekt a interpretací. Vědomí je vůči ní
zdrojovější, což neznamená, že je nezávislé: vzniká spolu s tím, co se ukazuje.

Nulová úroveň je označením hranice modelu, nikoli názvem předmětu. Smluvený zápis
může pouze vymezit rozsah, za nímž model nevypovídá; nerozhodujeme, zda tato hranice
patří ke skutečnosti, k možnostem poznání, nebo k obojímu. Přibližujeme se k ní pouze
nepřímo – skrze zkušenosti, které připomínají obarvené sklo, nikoli přímý pohled.
Domnívání má dvě fáze: nejprve se objeví impuls méně pojmově utvořený než pojem
(rozpoznání, „pocit zdrojovosti“, „známost bez objektu“) a teprve poté jej inference
formalizuje do jazyka a modelu.

Epistemická hygiena vyžaduje zaznamenat, že oba kroky jsou podmíněné, zatímco jiné
způsoby poznávání než zakoušení a interpretování jsou mimo náš dosah. Vědomě tedy
přebýváme ve zkušenosti, vědomi si toho, že je zkušeností, a také v interpretaci,
vědomi si toho, že je interpretací.

Kromě toho má vědomí schopnost rozpoznat svou vlastní podmíněnou povahu – to, že není
samostatným základem a že podmínky jeho vznikání nejsou plně v dosahu smyslových
orgánů či mentálních schopností. Není to destrukce vědomí, ale jeho nejhlubší akt:
efemérní struktura může vidět vlastní efemérnost. Toto rozpoznání nevede k nihilismu
(protože sám akt rozpoznání je svědectvím fungování), ani k substancializaci zdroje
(protože podmiňování nepojímáme jako jediný přístupný objekt). Vede k radikálnímu
uvolnění potřeby najít konečný základ: ani takzvané „čisté vědomí“ pro nás není
místem, kde bychom se měli zastavit.

Podmiňování zde nemáme chápat jako sled událostí v čase. Nulová úroveň není vědomím,
něčím, co k němu přichází, ani okolím, spolu s nímž se utváří. Všechna tato
rozlišení již náležejí do popisované krajiny zkušenosti.

Nevypovídáme o tom, co leží mimo rozsah modelu. Popisujeme pouze funkci označení
nulové úrovně: ukazuje hranici vypovídání, nikoli příčinu jevů, vykonavatele nebo
zdroj, který lze dělit či spotřebovávat.

Je vhodné rozlišit dvě omezení. O tom, co leží za hranicí, model z definice
nevypovídá. Roli samotného označení však můžeme vysvětlit v metapopisu, nikoli ji
připisovat prvkům popisovaného světa. Takový přenos by směšoval úrovně a vedl
k „krádeži ontologie“, kterou probíráme níže.

Méně formálně lze říci, že vědomí je uskutečněním vnímavosti vůči jevení v přítomnosti
toho, co se ukazuje – s výhradou, že „vnímavost“ je zde pouze zkratkou pro
srozumitelnost, nikoli předem existující schopností, kterou lze spustit ve větší
nebo menší míře. Schopnost zakoušet nečeká připravena před obsahem, ale vzniká
spolu s tím, co je zakoušeno. Nepřítomnost zakoušení přitom nikdy
není zakoušena jako nepřítomnost, takže „mezera“ je vždy rekonstrukcí provedenou
zevnitř zakoušení, nikoli pozorováním zvenčí.

Pomocnou analogii uzávěru, která ilustruje konstitutivní roli kontextu, rozvíjíme
níže u modelu osoby. Neslouží k vysvětlení nulové úrovně ani ke ztotožnění vědomí
s výpočtem.

**Ukotvení ve známých tradicích:** apofatismus (latinsky *via negativa*, sanskrtské
*śūnyatā*), ale s explicitním epistemickým omezením a seberozpoznáním efemérnosti,
blízkým nágárdžunovské „prázdnotě prázdnoty“ (sanskrtské
*śūnyatā-śūnyatā*). Liší se například od analytického idealismu (který tvrdí, že
vědomí je poznatelné jako základ), od škol, které se zastavují u univerzálního vědomí
jako základu, i od eliminativismu (který tvrdí, že není co poznávat).

Apofatický enaktivismus rovněž nepřijímá panpsychistický závěr, že zkušenost
přísluší fundamentálním složkám skutečnosti. V našem modelu nelze přenášet
vlastnosti vědomí na označení nulové úrovně ani z genealogie pojmu věci odvozovat
její schopnost zakoušet (srov. tabulku aktů v postulátu 2). Podle apofatického
enaktivismu existuje riziko, že panpsychismus umisťuje to, co je nejméně podmíněné,
do toho, co je nejvíce konstruované. Nejde však o vyvrácení
panpsychismu samotným uspořádáním vrstev: hypotézy o povaze popisovaných složek
vyžadují samostatné argumenty a genealogie jejich popisu nerozhoduje o jejich
ontologii.

Dvoufázovost je blízká gendlinovskému *felt sense* → symbolizace, s tím rozdílem,
že je zde impuls méně pojmově utvořený než zkušenost již formovaná interpretací.
Roli *felt sense* při korigování pojetí a výhradu, že menší pojmová zřetelnost sama
neurčuje genealogickou pozici, rozvádíme u enaktivní anamnézy v postulátu 4.

**Význam pro DIA:** z této orientace vyrůstají projektem přijaté hodnoty
epistemické hygieny, stratifikace zdrojové pozice zkušeností a epistemické odvahy.
Systém navrhujeme tak, aby uchovával původ a rozsah tvrzení, zpřístupňoval
rozpoznanou nejistotu a umožňoval korekci. Jde o směr navrhování, nikoli
o připisování reflektivního sebepoznání systému. Rozsah vynucování těchto zásad
určují kontrakty a implementační důkazy.

### Stratifikace zkušenosti

Lidskou zkušenost popisujeme pomocí vrstvené architektury.

**Nulová úroveň (∅): označení hranice modelu, mimo uspořádání popisovaných vrstev.**

* vědomí
    * subjektivita
        * osoba
            * kultura
                * objektivita

Poznámka: Výše navržený model *ad hoc* má demonstrovat vztah abstrahování. Různé
praktické či analytické přístupy mohou jednotlivé vrstvy rozlišovat více či méně
podrobně. Například mezi vědomím a pocitem subjektivity můžeme vyčlenit perspektivu
přítomnosti ještě před rozdělením na subjekt a objekt atd. Zde toto členění
přijímáme, abychom ukázali samotný mechanismus bez vnuceného zpřesňování modelu.

Rozlišujeme přitom **popisnou stratifikaci**, tedy volbu jazyků a rozlišení,
**genealogickou stratifikaci**, tedy pracovní hypotézu konstituce zkušenosti
prostřednictvím aktů určení, a **implementační stratifikaci**, tedy stavbu systému
z vrstev s explicitními kontrakty. Genealogie zde neznamená chronologii. Užitečnost
popisu ani účinnost architektury programu nedokazují, že se zkušenost konstituuje
právě takto. Přechod mezi těmito pojetími vyžaduje samostatné zdůvodnění; podobnost
struktur je vodítkem pro zkoumání, nikoli důkazem společného mechanismu.

Prostorová označení používaná níže náleží ke dvěma souvisejícím, avšak netotožným
řádům. Na genealogické ose znamená „hlubší“ nebo „dřívější“ méně určené, nikdy však
dřívější v čase. Ve stohu abstrakcí poskytuje „nižší“ vrstva konkréta, z nichž
„vyšší“ vrstva vytváří vlastní abstrakce. „Konkrétum“ zde označuje roli vzhledem
k vrstvě: abstrakt vytvořený nižší vrstvou se může stát konkrétem pro vrstvu vyšší.
Žádný z těchto řádů neurčuje větší pravdivost ani hodnotu a konkrétum není
skutečnějším ani předmětnějším jsoucnem.

Nulová úroveň není ani hlubší vrstvou vědomí, ani vyšší abstrakcí nad ním, nýbrž
konvenčním označením hranice náležejícím k metařádu popisu. Proto zůstává mimo
vnoření: není společným předkem vrstev ani dalším článkem jejich genealogie.

V tomto modelu předpokládáme, že každá vrstva vyrůstá z hlubší jako její abstrakt
a konkréta nižších vrstev se stávají stavebním materiálem vrstev vyšších – analogicky ke *stratified design*
Abelsona a Sussmana ([„MIT AI Memo 986“](https://archive.org/details/bitsavers_mitaiaimAI_1190659)),
kde se implementace stávají abstrakcemi dalších úrovní.

Být **primitivem určitého jazyka neznamená být základem skutečnosti**. To, co
v jedné vrstvě nerozkládáme, může mít rozvinutí v jiné; samotná absence takového
rozvinutí nedokazuje ani jeho nemožnost, ani existenci. Platí to také pro vědomí,
hmotu, proces, vztah a prázdnotu. Ani použití označení nulové úrovně mu nepřiděluje
referent s fundamentálním statusem.

Tutéž osu lze číst několika komplementárními způsoby, což se stává viditelným,
když stratifikaci postavíme například vedle teorie komunikace a pozice subjektu
ve sdělení. Vedle genealogického rozkladu (jako vrstev zkušenosti: vědomí,
subjektivita, osoba, kultura, objektivita) může tentýž gradient nést také
epistemizační škálování, tedy postupné určování fenoménu až do podoby „věci“
(například fenomén → podoba → něco → znak → význam → pojem → předmět → objekt →
věc).

Takové osy mohou běžet paralelně, neměli bychom je však ztotožňovat: vrstva, z níž
se mluví, je něco jiného než perspektiva, v níž se mluví, a ještě něco jiného je
stupeň určení zkušenosti a to, zda byla reifikována. Na začátku genealogické
osy zaznamenáváme apofatickou hranici nulové úrovně; neprodlužuje osu o další úsek,
ale označuje hranici její použitelnosti.

Na základě původní genealogie lze také zkonstruovat třetí, duální čtení: pro
každý přechod epistemizace uvnitř modelu lze pojmenovat akt určení, který jej
zavádí:
jevení se → rozlišování → vydělení → odkazování → zvýznamnění → zobecnění →
instancování → objektivizace → zvěcnění. Stavy odpovídají na otázku „co?“,
zatímco akty na otázku „jak?“. V tomto pojetí „věc“ není předem daná, nýbrž je
stohem aktů – proto se při čtení zpět „rozpouští“ směrem k fenoménu a na hranici
modelu k tomu, co označujeme jako nulovou úroveň.

| přechod stavů | zaváděný artefakt/akt |
|---|---|
| ∅ \| fenomén | jevení se (hranice modelu, nikoli pozorovaný přechod) |
| fenomén → podoba | rozlišování (figura–pozadí) |
| podoba → něco | vydělení (toto–zde) |
| něco → znak | odkazování (za–něco) |
| znak → význam | zvýznamnění |
| význam → pojem | zobecnění |
| pojem → předmět | instancování |
| předmět → objekt | objektivizace |
| objekt → věc | zvěcnění |

#### Režimy zakoušení

Genealogickou osu lze pomocně číst také jako mapu vrstev a spolu s nimi dostupných
režimů zakoušení. Mapa tyto vrstvy nedefinuje ani jim nepřipisuje režimy výlučně:
s pozdějšími vrstvami zůstávají zachovány podmínky dřívějších režimů, přestože
přístup k nim nemusí být vědomý ani sdělitelný.

| vrstva | režim zakoušení dostupný spolu s ní |
|---|---|
| nulová úroveň | – (hranice metapopisu, nikoli režim zkušenosti) |
| vědomí | jevení se |
| subjektivita | prvoosobní cítění a valence |
| osoba | sebereference a sebeuvědomovací emoce |
| kultura | symbolické a jazykově artikulované porozumění |
| objektivita | soud nárokující si platnost nezávislou na pozici vypovídajícího |

Afekt a valence jsou v tomto modelu dostupné již se subjektivitou, zatímco emoce
jako stud nebo hrdost vyžadují sebereferenci, a tedy osobní vrstvu. Myšlení vyjádřené
ve veřejných pojmech a otevřené společné korekci se stává možným s kulturou; model
však nerozhoduje, zda musí mít každá forma konceptualizace jazykovou strukturu.
Objektivitě je vlastní užší režim soudu, který ve svém zdůvodnění abstrahuje od
jednotlivé pozice vypovídajícího.

Tato mapa ukazuje, které režimy se stávají dostupnými v navazujících vrstvách.
Ještě však nevysvětluje mechaniku přechodů – ani to, co se v nich ztrácí, ani to,
jak redukce a organizace otevírají uvedené možnosti.

#### Asymetrie překladu

V přijatém modelu nemá překlad mezi vrstvami kanonickou inverzi.
Pohyb k vyšším vrstvám působí dvojím způsobem: redukuje texturu nižší vrstvy tím,
že slučuje mnoho možných konkrét do jednoho abstraktu, a zároveň přidává určení
vlastní přijímající vrstvě. Redukce je zobrazení mnoho ku jedné, takže ze samotného
výsledku nelze rozpoznat, která konkréta byla sloučena. Ani přidaná určení nelze
odebrat bez znalosti toho, která z nich zavedla pozdější vrstva. V obou případech
chybí informace potřebná ke konstrukci inverze.

Pohyb k méně určeným vrstvám proto neobnovuje původní zkušenost. Je dekonstrukcí
a reenakcí (srov. enaktivní anamnézu v postulátu 4): uvolňuje návyk určovat
přítomnou zkušenost a umožňuje její nové utvoření, neodstraňuje však určení
z minulé zkušenosti ani neobnovuje její dřívější utvoření. Jak rozvíjíme níže
v modelu uzávěru zkušenosti, kdyby takový pohyb obnovoval originál, musel by
anonymní uzávěr uchovávat trvalou identitu nezávisle na tom, s čím se utváří.

Tuto asymetrii posiluje pozice subjektu ve sdělení. Soud formulovaný ve vrstvě
objektivity abstrahuje ve svém zdůvodnění od konkrétní pozice vypovídajícího a
nárokuje si platnost na ní nezávislou. Má-li prvoosobní svědectví zdůvodňovat takový
soud, vyžaduje výslovný popis podmínek, překladu a důvodů pro veřejné hodnocení.
To však neznamená, že každý výraz prožitku nebo odpověď druhé osobě musí mít
podobu takového soudu.

Veřejná kritéria užívání jazyka nevyžadují, aby byl každý prožitek veřejně
objektivizovatelný. Sdílená forma života umožňuje učit se výrazům, rozumět jim
a korigovat jejich užití při zachování asymetrie mezi vyjadřováním vlastního
utrpení, odpovídáním na utrpení druhého a jeho popisem z pozice pozorovatele.
Jde o propojená užití, nikoli vzájemně zaměnitelné překlady. Jejich smysl
nevyžaduje pokaždé převod na popis skrytého předmětu.

Tón hlasu, gesto, mlčení či slova „bolí mě to“ nemusí být pouhými popisy skrytého
stavu. Mohou patřit k samotnému způsobu, jímž se utrpení vyjadřuje ve vztahu a
setkává s odpovědí. Ne každá odpověď na zkušenost druhé osoby tedy musí začínat
jejím rozpoznáním jako předmětu. **Výraz může být součástí způsobu, jímž zkušenost
vstupuje do sdíleného prostoru.**

Podobnou mnohovrstevnatost odhaluje výraz "omlouvám se". Může vyjadřovat lítost,
uznávat význam prožitku druhého, být pokusem o nápravu vztahu nebo přijetím
odpovědnosti za určité jednání. Tyto funkce se mohou prolínat, ale automaticky se
nenahrazují. Vyjádření lítosti není totéž co rozhodnutí o vině a uznání perspektivy
druhé osoby nevyžaduje přijetí všech jejích tvrzení o průběhu událostí.

Během sporu může jedna osoba očekávat uznání bolestivého způsobu vedení rozhovoru,
zatímco druhá v očekávání omluvy slyší požadavek, aby se vzdala vlastního
stanoviska. Odpověď "neomluvím se, protože mám pravdu" pak může míjet to, čeho se
výzva týká. Rozlišení umožňuje odpovědět: "Tuto věc stále hodnotím jinak. Omlouvám
se, že jsem tě přerušoval a nedal ti prostor představit svou perspektivu."
Přijetí odpovědnosti za způsob rozhovoru nerozhoduje o jeho předmětu. **Lze mít
pravdu v předmětu sporu a přesto mít za co se omluvit ve způsobu jeho vedení.**

Chyba nespočívá ve zkoumání faktů, nýbrž v tom, že je toto zkoumání považováno
za jedinou přípustnou odpověď na prožitek. Stejně tak samotné vyjádření empatie
nerozhoduje o faktech ani nenahrazuje odpovědnost a nápravu. **Uznání prožitku
není kapitulací ve sporu; mít ve sporu pravdu nečiní prožitek neplatným.**

Vedlejším účinkem může být iluze, že genealogicky dřívější vrstvy jsou chudé. Bohatá
slovní zásoba se zpravidla týká jejich již vydělených a zpředmětněných protějšků,
nikoli samotné textury zkušenosti: máme přesná pojmenování barev jako vlastností věcí
a málo výrazů pro barvu tak, jak je zakoušena. Nesvědčí to o chudobě zkušenosti,
nýbrž o ceně jejího překladu do jazyka veřejně porovnatelných rozlišení.

#### Přirozený jazyk a škály zkušenosti

Slovní druhy a gramatické konstrukce přirozeného jazyka neodpovídají přímo vrstvám
zkušenosti. Jsou však stopami různých způsobů jejího určování: vydělování,
charakterizování, časového uchopování, ukazování a činění předmětem dalšího
poznávání.

Samotné užívání přirozeného jazyka jako společensky sdílené symbolické praxe
řadíme do kulturní vrstvy, v níž se objevuje jazyková abstrakce: vazby mezi
formami, významy a způsoby užití, které účastníci mohou udržovat, předávat
a korigovat. Jde o umístění prahu v našem modelu, nikoli o tvrzení, že řečový
akt se týká výhradně této vrstvy a probíhá pouze v ní. Mluvení zůstává vtělené
a zakoušené a soudy formulované ve sféře objektivity rovněž využívají kulturně
dostupný jazyk.

Je třeba zdůraznit, že **vrstva artikulace není totéž co vrstva, k níž výpověď
odkazuje**. Jazyk umožňuje popisovat osobní identitu, prvoosobové cítění,
kulturní vztahy a objektivizované výsledky měření; může také nepřímo ukazovat
k jevení se. Popis méně určené zkušenosti tím nepřestává být kulturní
artikulací. Nepřenáší hotový prožitek k příjemci, nýbrž mu poskytuje podmínky
pro utváření vlastního porozumění.

V analýze tedy rozlišujeme kulturní práh artikulace, vrstvu popisované
zkušenosti, perspektivu výpovědi a stupeň určení toho, co se popisuje.
**Stupeň určenosti popisu není stupněm určenosti popisované zkušenosti.**
Například souvětí může přesně popisovat absenci zřetelného rozdělení na subjekt
a objekt, zatímco jediné "to" užité v kontextu může ukazovat na velmi přesně
identifikovaný objekt. Složitost syntaxe neměří genealogickou hloubku a absence
vyjádřeného gramatického podmětu nedokazuje absenci zakoušejícího.

Nejužitečnějším východiskem je zde **epistemizační škálování** (dále stručně:
škála epistemizace), čtené spolu s odpovídajícími **akty určení**. Genealogie
určuje, kterého rozměru zkušenosti se výpověď týká, zatímco škála epistemizace
pomáhá rozpoznat, nakolik bylo její téma vyděleno, zvýznamněno, zobecněno či
objektivizováno. Slovní druhy a gramatické konstrukce vztahujeme k tomuto
druhému řádu funkčně, nikoli přiřazením jediného místa každé formě.

Samotné akty určení nemusí být jazykové. Výpověď se může podílet na jejich
vykonávání nebo je popisovat. Nepředpokládáme tedy, že rozlišení figury či
zakoušení subjektivity vyžaduje řeč. Jde o vztah mnoho-ku-mnoha: jedna
konstrukce může sloužit různým operacím a jednu operaci lze artikulovat
různými způsoby.

Následující tabulka je pracovním rozvinutím inspirovaným výzkumem verbalizace
zkušenosti a kognitivní gramatikou, nikoli výsledkem empirického potvrzení celé
škály. Řádky zdůrazňují operaci v daném užití, nikoli všechny operace přítomné
ve větě. Každý příklad je již smysluplnou kulturní výpovědí, i když popisuje
dřívější rozlišení na škále. Není záznamem fáze "před významem". Jde o pořadí
rozlišení v modelu, nikoli o chronologii prožívání či vzniku jazyků.

| Místo na škále epistemizace | Zdůrazněná funkce | Užitečné slovní druhy a konstrukce | Příklad užití |
|---|---|---|---|
| **Fenomén – jevení se** | Nepřímé navádění k tomu, jak se zkušenost jeví, bez rozvíjení identifikace věcí. | Pomocně neosobní kvalitativní výpovědi se sponou, zkrácené výpovědi a zvukomalebné výrazy; žádná forma není doslovným protějškem jevení se. | "Je světlo." nebo "Cink!" – jako vodítka v ustáleném kontextu, nikoli jako nezpracovaný záznam zkušenosti. |
| **Fenomén → podoba – rozlišování** | Rozlišení kontrastu či figury vůči pozadí. | Přídavná jména, stupňování, srovnávací a kontrastní konstrukce. | "Na světlém pozadí vystupuje tmavší skvrna." |
| **Podoba → něco – vydělení** | Vybrání něčeho jako tématu, třeba i bez určení jeho druhu; možnost charakterizování a sledování změn. | Ukazovací a neurčitá zájmena, přídavná jména, slovesa. | "Tohle je něco světlého a chvěje se to." |
| **Něco → znak – odkazování** | Ustavení či označení vztahu, v němž znak zastupuje něco jiného. | Pojmenování, symboly užité ve výpovědi, konstrukce pojmenovávání a označování. | "Toto krátké rozjasnění části zorného pole si v poznámce označím písmenem B." |
| **Znak → význam – zvýznamnění** | Spojení znaku se smyslem v daném kontextu. | Interpretační konstrukce se "znamená", "chápu jako", "čtu jako". | "B zde znamená rozjasnění dané části, nikoli jeho domnělou příčinu." |
| **Význam → pojem – zobecnění** | Uchopení různých případů pod společným označením. | Podstatná jména v obecném užití, klasifikující přídavná jména, definiční věty. | "Podobná krátká rozjasnění nazýváme záblesky." |
| **Pojem → předmět – instancování** | Uchopení jednotlivého případu jako případu daného pojmu. | Jmenné fráze s ukazovacími zájmeny, číslovkami či identifikátory. | "Ten druhý záblesk je jedním z takových případů." |
| **Předmět → objekt – objektivizace** | Stanovení veřejně použitelných kritérií identifikace, porovnávání či měření. | Operační termíny, kvantitativní fráze, relační slovesa, podmínkové věty. | "V tomto postupu považujeme za dobu trvání záblesku délku intervalu, v němž signál ze snímače zůstává nad stanoveným prahem." |
| **Objekt → věc – zvěcnění** | Ztráta povědomí o rozlišeních, redukcích a podmínkách, díky nimž jsme k danému pojetí dospěli. | Žádná forma není nutná ani dostačující; rozhoduje zacházení s popisem, nikoli slovní druh. | "Záblesk sám o sobě je přesně tím objektem, který definoval náš postup" – když se výsledek operace ztotožní s nezávislou podstatou jevu. |

Nulová úroveň zůstává mimo přiřazení. Ani určitý slovní druh, ani trojtečka,
ani mlčení neposkytují v modelu přístup za hranici vypovídání.

Propojení níže uvedených lingvistických a sémiotických přístupů se škálami
tohoto modelu je naší vlastní syntézou. Nepřipisujeme jim potvrzení celé
genealogie ani univerzální hierarchie slovních druhů. Nejde o úplný seznam
slovních druhů: tabulka vybírá formy užitečné pro znázornění operací. Příklady
v této verzi se týkají češtiny; v jiných jazykových verzích přizpůsobujeme formy
a příklady danému jazyku při zachování týchž rozlišení modelu, nikoli zdánlivé
shody kategorií.

Například polské "Jasno." a české "Je světlo." lze ve vhodném kontextu vyjádřit
anglickým "It's bright." nebo zkráceným "Bright!". Anglické "it" má v první
z těchto výpovědí funkci [formálního podmětu](https://dictionary.cambridge.org/us/grammar/british-grammar/it-as-empty-subject),
neoznačuje osobu ani vlastníka zkušenosti. [Anglické
determinátory](https://dictionary.cambridge.org/grammar/british-grammar/determiners-the-my-some-this), včetně členů "a/an" a "the", zase nemají
v polštině ani češtině protějšky jeden-ku-jednomu; ukazování a identifikace
v těchto jazycích mohou využívat mimo jiné zájmena a kontext. V polštině
a češtině může být nevyjádření podmětového zájmena také běžnou gramatickou
možností, nikoli popisem zániku subjektivity. V každém z těchto případů
porovnáváme funkci výpovědi v užití, nikoli jen označení slovních druhů.

#### Operace protínající škálu epistemizace

**Charakterizování, časové uchopování a nominalizace nejsou dalšími stupni
genealogie.** Mohou se vyskytovat v popisech různých vrstev a různých míst
škály epistemizace. Přídavné jméno může charakterizovat teprve rozlišovanou
figuru ("světlá skvrna"), ale také pojem ("jasné kritérium"). Sloveso může
popisovat pociťování ("chvěje se") i vztah v objektivizovaném modelu
("teplota roste"). Samotná volba slovního druhu neurčuje stupeň určení
zkušenosti.

Porovnejme "rozjasňuje se", "jasné" a "jasnost". První výraz zdůrazňuje
průběh změny, druhý charakteristiku a třetí umožňuje učinit ji tématem
dalšího vypovídání. Toto rozlišení je blízké Langackerovu **profilování**:
různé konstrukce staví do popředí různé aspekty evokované situace. Nevyplývá
z toho však, že každá změna gramatické formy znamená přechod do jiné vrstvy
zkušenosti.

Zde je třeba oddělit **nominalizaci** (jazykové uchopení kvality, činnosti či
vztahu pomocí jmenného vyjádření) od **reifikace**. "Jasnost" a "chvění"
umožňují porovnávání, tázání i měření, aniž bychom je museli považovat za
samostatně existující jsoucna. Příbuzný pohyb popisuje Peirce jako tzv.
hypostatickou abstrakci: to, co bylo vypovídáno o něčem, se stává předmětem
dalšího vypovídání; samo o sobě to ještě není chyba. V apofatickém enaktivismu
je problémem až **redukce spojená s amnézií** (srov. formuli reifikace
v postulátu 4), nikoli jmenné vyjádření jako takové.

Ani popisování, ukazování a názorné předvádění zkušenosti netvoří řadu od
"pozdějšího" k "dřívějšímu". Jsou různými způsoby komunikačního
účastenství, které mohou působit společně. "Cink!" může předvádět charakter
zvuku, "takhle" ukazovat způsob a rozvinutá věta vysvětlovat podmínky
interpretace. Žádný z těchto způsobů není z definice méně podmíněný. Krátká
výpověď může vyžadovat zvlášť bohatý sdílený kontext.

#### Označování vrstvy, perspektivy a rozsahu výpovědi

Když jazyková konstrukce popisuje zkušenost z jiné vrstvy, než jakou naznačuje
její obvyklé čtení, vyžaduje komunikace informace umožňující tento posun
rozpoznat. To platí i pro posuny na škále epistemizace: pojmenování může
navádět ke kvalitě zkušenosti, ale být čteno jako název samostatně existující
věci. Informace nemusí mít podobu technické značky; může vyplývat z úvodu,
příkladu, gesta nebo sdílené praxe. Měla by však být dostupná příjemci,
nikoli pouze implicitní pro mluvčího.

U výpovědí náchylných k takovým omylům by měl rámec rozlišovat **vrstvu
odkazu** – čeho se popis v modelu týká; **stupeň určení** – zda ukazujeme
ke kvalitě, vydělenému fenoménu, pojmu nebo objektu vymezenému postupem;
**perspektivu** – z čí pozice a za jakých podmínek je výpověď formulována;
a **status a rozsah** – zda jde o svědectví, vodítko, metaforu, hypotézu
nebo soud podrobovaný veřejnému posouzení. Není třeba deklarovat přesné místo
na škále, pokud je nedokážeme zdůvodnit. Stačí označit podstatná rozlišení
a přetrvávající nejistotu.

Například "jasnost" může označovat kvalitu vidění nebo veličinu vymezenou
měřicím postupem. Věta "Nemluvím o výsledku měření, nýbrž o tom, jak se jevilo
zorné pole" vymezuje jiný rozsah než "Jasností zde rozumím výsledek tohoto
postupu". Stejná jmenná forma nezaručuje totožnost obou významů ani právo
přenášet mezi nimi závěry přímo.

Podobně lze větu "Nejsem" číst jako popření existence osoby. Jiný rozsah
vymezuje doplnění:

> "Popisuji zkušenost, v níž se nevyděloval samostatný pozorovatel: barvy
> a zvuky byly přítomné, ale nechápal jsem je jako své. Nepopírám tím vlastní
> tělo, paměť ani závazky."

V modelu tento popis zaměřuje pozornost ke vztahu jevení se a subjektivity
a k oslabení určitého způsobu vydělování zakoušejícího. Stále však jde
o kulturně utvářené svědectví, nikoli o důkaz přístupu k nepodmíněnému
vědomí. Bez vymezení rozsahu vzniká zdánlivý paradox "kdo říká, že není?";
po jeho vymezení lze odděleně zkoumat smysl svědectví, přiléhavost
interpretace a to, jaké závěry z ní skutečně vyplývají.

**Označení kontextu nenahrazuje zdůvodnění**, ale umožňuje odlišit
nedorozumění od skutečného sporu, aniž by zaručovalo pravdivost tvrzení nebo
odstraňovalo skutečný rozpor. Přenos závěru do jiné vrstvy stále vyžaduje
níže popsaný kontrakt přechodu: explicitní určení toho, která rozlišení
zachováváme, která přidáváme a na jakém základě překládáme. V duchu enaktivní
účasti je odpovědnost za srozumitelnost rámce sdílená: mluvčí poskytuje
dostupná vodítka a příjemce se podílí na ustalování smyslu, může ověřovat
vlastní porozumění a v průběhu rozhovoru také zjišťovat, nakolik se blíží
tomu, co chtěl druhý vyjádřit.

Nehledáme tedy slovní druh "nejbližší zdroji", nýbrž rozpoznáváme,
**jaká určení výpověď zavádí, k čemu se snaží navést a co nás neopravňuje
tvrdit**.

#### Rozsah zdůvodnění a kontrakty přechodu

Vrstvy automaticky nedědí svá zdůvodnění. Pozorování, korelace nebo vysvětlení
formulované v jedné vrstvě může bezprostředně podporovat pouze tvrzení, které náleží
téže vrstvě, měřítku a zrnitosti. Přenesení závěru do jiné vrstvy vyžaduje explicitní
**kontrakt přechodu**. Takový kontrakt určuje vztah mezi vrstvami, účel a rozsah
přenosu, zrnitost a měřítko, hranici zkoumaného systému, zachovaná, ztracená a nově
přidaná rozlišení a podmínky, za nichž by měl být přechod zpochybněn. Nezaručuje
pravdivost závěru v cílové vrstvě, nýbrž odhaluje, proč mohou data z jedné gramatiky
podporovat tvrzení formulované v jiné.

Vysvětlení zkušenosti se nemusí samo stát prožitkem, který vysvětluje.
To, že popis nereprodukuje způsob účasti, z něhož vznikl, nestačí k prokázání
jeho neadekvátnosti. Nezbavuje ho to však požadavku zachovat rozlišení potřebná
k odpovědi na položenou otázku. Popis podmínek vidění červené nemusí u čtenáře
vyvolat prožitek červené; stále se můžeme ptát, zda vysvětluje její charakter,
nebo jen schopnost rozlišovat a hlásit barvy. **Popis se nemusí stát prožitkem;
musí odpovídat na otázku, kterou si položil.**

Také označení „implementační detail“ je relativní vůči otázce. Podmínka,
kterou lze při předpovídání odpovědi pominout, může být důležitá pro jiný
zkoumaný jev. Považovat ji za nepodstatnou vyžaduje zdůvodnění v rozsahu
daného kontraktu, nikoli pouhou nálepku.

Nemožnost zpřístupnit prožitek objektivnímu zkoumání nestačí k popření toho, že
nastal. Uznání prožitku však nečiní jeho rozpoznání, popis ani připsání neomylnými
– zůstávají otevřené korekci. **Gramatiky se mohou vzájemně korigovat, aniž by tím
získávaly automatickou nadřazenost.** Význam svědectví závisí na otázce a zdůvodnění
přechodu. To neznamená rovnocennost svědectví: pro určitou otázku mohou být
některá silnější než jiná.

Adekvátnost popisu je relativní vůči otázce a kontraktu, nikoli pouze vůči
vrstvě. Popis dostačující k rozlišení přítomnosti a nepřítomnosti zkušenosti
nemusí zachovávat rozdíl mezi zakoušenou červenou a zelenou. Pro pevně danou
množinu případů `X`, abstrakci `f: X → F` a přiřazení odpovědí `T: X → Q` zní
jednoduchý test takto: jestliže `f(a) = f(b)`, ale `T(a) ≠ T(b)`, neexistuje
funkce `g`, která pro všechny tyto případy obnoví `T` pouze z `f`. Z toho
rovněž plyne, že pro libovolné `h` platí `h(f(a)) = h(f(b))`: složení neobnoví
rozlišení, které `f` nezachovala. Přidávání dalších pojmů definovaných výhradně
v jazyce `f` tedy nemění rozsah dostupných odpovědí. Test se týká přesného,
deterministického přiřazení; sám nedokazuje správnost přijatého kódování ani
svědectví o rozdílu. Pravděpodobnostní model vyžaduje samostatný test
závislosti rozdělení a historický či relační popis zohlednění příslušného
kontextu.

V kontraktu přechodu je proto vhodné rozlišit tři diagnostické otázky:

- **Zachování rozlišení:** slučuje popis případy, které odpověď musí rozlišovat?
  Při zachování těchto případů a otázky další transformace pouze téhož výsledku
  ztrátu nenapraví. Je třeba rozlišující informace nebo změny abstrakce. Změna
  otázky je jiným, explicitním krokem.
- **Zdůvodnění interpretace:** podporují data a předpoklady navrhované přiřazení?
  Samotný nový název či definice v dosavadním jazyce nerozhoduje mezi
  interpretacemi, které zůstávaly slučitelné s týmiž předpoklady. Další svědectví
  nebo zdůvodněný předpoklad to mohou změnit; definice však mohou pomoci odhalit
  závislost, která již platí.
- **Druh vztahu:** tvrdíme korelaci umožňující předpověď, příčinnou závislost,
  realizaci organizace, konstituci, nebo identitu? Přesné přiřazení mezi nimi samo
  nevybírá. Samostatné zdůvodnění může být empirické, sémantické nebo založené
  na porovnání vysvětlení; nemusí jít o dedukci identity z korelace.

Tyto nedostatky nejsou zaměnitelné ani nepředstavují vyčerpávající teorii
vysvětlování. Jedno zjištění může odpovědět na několik z nich, ale náprava jednoho
nezaručuje nápravu ostatních. Nový vztah přinášející nezávislou informaci nebo
intervence měnící zkoumaný systém nejsou pouhým přejmenováním dosavadního popisu.

Kontrakt přechodu však nespojuje dvě hotové úrovně, které jako takové existovaly před
poznáním. Jeho koncové body, jejich měřítko i hranice zkoumaného systému byly už
dříve vyděleny z procesu akty rozlišování. Kontrakt tedy popisuje také podmínky, za
nichž pro danou otázku rozpoznáváme obě úrovně jako oddělené. Tyto hranice jsou
prvky modelu, nikoli vlastnostmi skutečnosti danými před poznáním. To neruší lokální
užitečnost vrstev, nýbrž brání tomu, abychom je pokládali za samostatně existující
části světa.

Také přiřazení výpovědi, neuronálního záznamu a chování ke stopám „téhož případu“
vyžaduje zdůvodnění: jak byly sladěny čas, hranice systému a kritérium korelace?
Společný index toto porovnání uspořádává, ale sám neustanovuje ontologickou
identitu toho, co je popsáno.

Absence takového kontraktu nezdůvodňuje opačné tvrzení. Plnohodnotným poznávacím
výsledkem může být zdržení se soudu. „Nevím“ pak neznamená absenci modelu, nýbrž
přesné rozpoznání bodu, v němž končí jeho schopnost zachovávat rozlišení potřebná
pro odpověď. Takto chápaný kontrakt přenáší rozlišení genealogie zkušenosti do praxe
poznávací poctivosti: zachovává lokální sílu tvrzení, aniž mu připisuje
dosah, který nedokážeme zdůvodnit. Následující model prahů konstituce rozvíjí
mechaniku takových přechodů.

Tato rozlišení se týkají rozsahu zdůvodnění; neřeší problém vědomí ani nedokazují
jeho vrstevnatou konstituci.

#### Prahy konstituce a gramatiky vrstev

Asymetrie překladu vysvětluje, proč z abstraktu nezískáváme kanonický originál.
Sama však neodpovídá na druhou otázku: jakou schopnost vrstva získává za cenu
utrpěné ztráty? K popisu tohoto aspektu zavádíme pracovní model **prahů
konstituce**. Jde o analytický protokol, nikoli o šestý postulát nebo univerzální
přírodní zákon:

**Lₙ** — *selektivní stabilizace pod omezením* → **Lₙ₊₁**

Na prahu současně probíhají tři operace:

- **redukce** – část možných rozlišení přestává být v nové vrstvě dostupná;
- **organizace** – zachované rozdíly se propojují a stabilizují vztahy či invarianty
  vlastní této vrstvě;
- **generativita** – uspořádané vztahy umožňují operace, které předchozí vrstva
  v této podobě neposkytovala.

„Selektivní stabilizace“ je obecné označení, které musí každý práh teprve
upřesnit: může jít o filtr pozornosti, učení, vývojovou stabilizaci, společenskou
konvenci nebo evoluční výběr. Neoznačuje vědomý cíl, jedinou účinnou příčinu ani
metafyzickou nutnost. Přechod může být postupný, rekurzivní a závislý na konstelaci
mnoha podmínek. Funkce získaná vrstvou proto sama o sobě nedokazuje mechanismus,
historickou příčinu jejího vzniku ani ostrý okamžik přechodu.

**Gramatikou vrstvy** nerozumíme nutně gramatiku jazyka znaků, nýbrž lokální
repertoár rozlišení, vztahů a operací: co lze v dané vrstvě vázat, transformovat
a skládat, co zůstává neplatné a jaká selhání v ní lze rozpoznat. Novou vrstvu má
smysl vyčlenit tehdy, když redukce stabilizuje nový invariant a relativně autonomní
rodinu operací a její výsledky se stávají funkčními konkréty pro další vrstvu.
Samotná změna úhlu pohledu, názvu nebo nosiče ještě nemusí konstituovat vrstvu.

Gramatiky implementačních vrstev jsou navrhovány, zatímco gramatiky vrstev
zkušenosti a kultury zůstávají převážně nalézané, nikoli ustavované:
rozpoznáváme již platná kritéria užívání, a nikoli je ustavujeme rozhodnutím.
Navíc ne každou gramatiku lze umístit do stohu – některé k sobě stojí ve vztahu
příbuznosti či překrývání, nikoli vnoření (srov. poznání z perspektivy druhé
osoby v modelu osoby). Uspořádání vrstev je tedy volbou osy pro danou otázku,
nikoli topologií všech dostupných gramatik.

Před popisem prahu je třeba uvést jeho **osu** – například
strukturálně-fenomenologickou, evoluční, vývojovou, sociálně-historickou nebo
epistemicko-metodologickou – a **epistemický status**: jádro modelu, inferenci,
regionální hypotézu, empirický výsledek nebo operační konvenci. Chrání to před
sloučením funkce, mechanismu, ontogeneze a historie do jednoho kauzálního příběhu.

Každý kandidátní práh pak můžeme popsat podle sedmipoložkového schématu:

1. **lokální omezení nebo podmínka stabilizace** – co rozlišuje průběhy, v jakém
   rozsahu a podle jakého mechanismu; případnou funkci zaznamenáváme odděleně od
   kauzálního vysvětlení;
2. **redukční operátor** – jaké vázání, filtr či komprese probíhá;
3. **ztracená rozlišení** – co nelze rekonstruovat ze samotného výsledku;
4. **nový invariant** – co se uspořádá a přetrvává navzdory proměnlivosti;
5. **gramatika** – jaké vztahy, kompozice a kritéria správnosti se stávají možnými;
6. **získaná schopnost jednat** – co nového vrstva umožňuje rozpoznat nebo udělat;
7. **způsob selhání v důsledku reifikace** – co se stane, když je lokální gramatika
   pokládána za ontologii celého stohu.

Toto schéma se **nevztahuje na nulovou úroveň**. Zápis `∅ | fenomén` v tabulce
aktů představuje apofatický řez a jevení se jako první popsatelný akt, nikoli
pozorovaný kauzální přechod. Otázka po mechanismu vedoucím od nulové úrovně
k vědomí by ze značky hranice učinila skrytý stav nebo substanci. Můžeme zkoumat
koreláty a podmínky rozlišování, udržování a reportování vědomé zkušenosti, uvnitř
tohoto modelu však nepředstavují odvození samotného faktu jevení se z popisu ve
třetí osobě.

„Subjektivita“ v následující tabulce označuje perspektivu centrovanou v organismu
a nesoucí valenci, nikoli samotný minimální prvoosobní charakter zkušenosti, který
některá fenomenologická pojetí pokládají za neoddělitelný od každé vědomé zkušenosti.

Následující tabulka je proto mapou pracovních hypotéz pro hlavní přechody genealogie,
nikoli přesnou chronologií vývoje ani tvrzením, že celý stoh vysvětluje jediný
mechanismus:

| analytický práh | co se redukuje | podmínka stabilizace / funkce | co se stabilizuje | nová gramatika a schopnost jednat |
|---|---|---|---|---|
| hranice nulové úrovně / vědomí | nevztahuje se – hranice není zdrojovou vrstvou | nevztahuje se | jevení se jako první popsatelná vrstva | „jeví se“; popisujeme pouze podmínky a koreláty uvnitř zkušenosti |
| vědomí → subjektivita | rozdíly, které v tomto modelu ještě nejsou spojeny s trvalou pozicí „pro mě“ | v organické realizaci: regulace vazby vzhledem k podmínkám životaschopnosti – regionální hypotéza | situovaná perspektiva, valence a asymetrie organismus–prostředí | zde/tam, k/od; volba a jednání z určité pozice |
| subjektivita → osoba | pomíjivost a množství možných vazeb perspektivy | koherence jednání v čase, paměť a sociální vazba | rekurzivně vyhodnocovaný osobní index, kontinuita a schopnost jednat | já/moje, udělal jsem/bylo mi uděláno, byl jsem/jsem/budu; plánování a odpovědnost |
| osoba → kultura | soukromá textura zkušenosti, kterou nelze přenést mezi osobami | koordinace, společné učení a mezigenerační přenos | sdílené znaky, konvence, významy a normy | my, symbol, dovoleno/zakázáno; rekonstrukce rozlišení v jiném účastníkovi |
| kultura → objektivita | závislost soudu na konkrétním mluvčím a situaci jeho výpovědi | spolehlivá korekce a porovnávání více perspektiv | opakovatelné postupy a invarianty zachovávané mezi pozorovateli | „X je...“; měření, kritika, reprodukovatelnost a zaměnitelnost pozic vypovídajících |

Šipky označují genealogickou závislost, nikoli jednosměrnou chronologii. Osoba
a kultura se zpětně spolukonstituují a objektivita je specializovanou větví
kulturních praktik, nikoli nutnou etapou každé kultury. Zápisy jako „já/moje“ jsou
zkratkami vztahů, nikoli požadavkem používat doslovná zájmena nebo gramatický čas.

#### Regionální hypotéza pro organické formy

Enaktivismus, autopoiesis a pojem adaptivity naznačují, že živá forma se nemůže
stejným způsobem vázat ke všem změnám
prostředí: udržování vlastní organizace zavádí rozdíl mezi tím, co přispívá k jejímu
dalšímu trvání, a tím, co je ohrožuje. Taková normativita životaschopnosti popisuje
funkční polarizaci, která může být předchůdcem nebo jednou z podmínek pozdější
valence a situované perspektivy; ještě však není důkazem jejich fenomenální podoby.
Hranice organismu funkčně předchází egu, ale sama nestačí k odvození vědomí,
subjektivity ani osoby.

Rozpoznání podmínek důležitých pro známé organické formy zkušenosti neustanovuje
jejich nutnost pro každou možnou realizaci. Obnovení opomenuté závislosti
obohacuje vysvětlení, ale nečiní je automaticky úplným. Slovo „život“ by nemělo
nahrazovat chybějící mechanismus o nic více než slovo „výpočet“.

V tomto regionálním pojetí není *Umwelt* ochuzenou kopií hotové reprezentace světa,
nýbrž polem relevantních rozdílů stabilizovaným ve vazbě schopností organismu
s prostředím. Vzduch může vzhledem ke stavbě konkrétního těla umožňovat let
a předmět vzhledem ke schopnostem konkrétní ruky úchop. Gibsonovské *affordances*
popisují takové vztahové možnosti jednání. Gramatika zde vzniká z pravidelností
vazby, nikoli z libovolného slovníku naneseného na pasivní materiál.

Tatáž místnost se může jevit jako útočiště, místo zkoušky nebo prostor pro tanec.
Uspořádání vybavení nevyčerpává rozdíly mezi těmito situacemi: význam průchodů,
vzdáleností a přítomnosti druhých se stabilizuje spolu s možnostmi jednání
a historií účastníka. Nevyplývá z toho, že místnost začala fyzicky existovat
teprve při vstupu. Příklad se týká konstituování zakoušené místnosti, nikoli
vytváření její fyzické existence.

Na prahu kultury znak nepřenáší samotnou zkušenost. Je společensky osvojeným
operátorem, který omezuje a směruje reenakci významu u jiného účastníka, aniž
zaručuje znovuutvoření téže kvality zkušenosti: slovo „bolest“ neobsahuje bolest.
Na prahu objektivity pozorovatele ve skutečnosti neodstraňujeme, nýbrž budujeme
postupy zaměnitelnosti, kalibrace, explicitní nejistoty, kritiky a hledání
invariantů mezi pozorovateli a různými režimy chyb. Objektivita v tomto smyslu
není opakem perspektivnosti, nýbrž specifickou technologií zacházení s více
perspektivami. Samotná shoda pozorovatelů nestačí, pokud všichni sdílejí tutéž
systematickou chybu.

Některé prahy lze proto zkoumat současně jako genealogii ztrát a genealogii
schopnosti jednat. Novou možnost neotevírá sama ztráta, nýbrž selektivní redukce
spojená s organizací: **omezení → nová možnost**. Jde o vlastní konstitutivní
hypotézu tohoto dokumentu, kterou je třeba posuzovat zvlášť pro každý práh, nikoli
automaticky rozšiřovat na všechny biologické, psychické a sociální procesy.

#### Paradox a rozdíly mezi gramatikami

Paradox je v rámci vrstevnatého modelu zakoušení situace, v níž zdánlivě správné
usuzování nebo spojení přesvědčivých tvrzení vede ke sporu či k závěru
zpochybňujícímu to, co považujeme za samozřejmé.

Apofatický enaktivismus jej chápe jako výzvu ke zkoumání nejen tvrzení, ale také
způsobů, jimiž vytváříme jejich smysl. Jeden zvláštní případ zde pracovně
nazýváme **mezigramatickým paradoxem**: tentýž výraz se účastní různých praktik
zakoušení, popisování a jednání, ale zachází se s ním, jako by si všude
zachovával totožný význam a rozsah použití. Nepředpokládáme, že každý paradox
má tento původ. V návaznosti na Wittgensteinovy jazykové hry a Ryleovu kritiku
kategoriálních omylů se pak ptáme, co daný výraz umožňuje rozlišovat a dělat
v každém použití.

Enaktivní gesto spočívá v návratu k těmto praktikám a v novém prověření
rozlišení ve zkušenosti; apofatické gesto spočívá ve zdrženlivosti vůči tomu,
abychom obtíž našeho popisu považovali za odhalený rozpor ve skutečnosti samé.

Například výroky „já existuje“ a „já neexistuje“ mohou být jen zdánlivě
rozporné, pokud se první týká osoby fungující ve vztazích, zatímco druhý popírá
existenci neměnného, samostatně existujícího vlastníka zkušeností. Podobně si
výroky „hmota je hmotná“ a „hmota je nehmotná“ nemusí odporovat, pokud první
připisuje jevům fyzikální vlastnosti a druhý jim upírá nezávislou esenci
„hmotnosti“ (chápané jako vlastnost něčeho pevného, přístupného smyslům hmatu
a zraku), místo aby popíral tyto vlastnosti.

Podle klasického principu bezespornosti vyžaduje spor tvrzení a popření téhož
o témže, v témže čase a v témže ohledu. Po objasnění rozdílů ve významu tedy
můžeme místo `P ∧ ¬P` získat `P₁ ∧ ¬P₂`: dva různé obsahy, které se nemusí
vylučovat.

Rozlišení významů však nedokazuje pravdivost žádného z výroků; jeho oprávněnost
je třeba doložit jejich skutečným užitím, nikoli je doplnit pro záchranu
argumentu. Paradox pak může sloužit k „vrtání děr do abstrakcí“: odhalovat
opomenuté podmínky smyslu, místo aby ustavoval novou metafyziku. Pokud však
rozpor přetrvává i po upřesnění významů a podmínek, samotný odkaz na různé
gramatiky jej neřeší.

#### Návrat k méně určeným vrstvám

Vědomí může „vrtat díry do abstrakcí“: uvolňovat či dočasně pozastavovat návyk
uplatňovat vyšší interpretační vazby na přítomnou zkušenost a znovu obracet
pozornost k jejím méně určeným vrstvám. Mezilehlé vrstvy nemizí, ale přestávají být
pokládány za jediný možný či konečný popis.

Neznamená to bezpodmínečný přístup zvenčí k libovolné vrstvě ani překročení
apofatické hranice nulové úrovně. Každé takové rozpoznání se odehrává uvnitř
podmíněné zkušenosti, zůstává omylné a podléhá následné interpretaci.

Například výpověď „stojím nehybně, zatímco svět včetně mé organiky je v pohybu“
může být výstižným fenomenologickým ukazatelem a zároveň slabým ontologickým
tvrzením: popisuje režim zkušenosti, v němž subjekt nebyl potřebným primitivem
organizujícím jevení. Charakteristická chyba zde spočívá v okamžitém převodu
takového rozpoznání do jazyka vrstvy, která je právě přestala organizovat –
věta „subjekt se ukázal být objektem“ totiž používá obě kategorie pozastavené
gramatiky.

Jde o strukturální možnost, která nepředpokládá mimořádný stav ani privilegovaný
přístup, ale bez praktické introspekce může zůstat nerozpoznaná, podobně jako
schopnost pozorovat vlastní myšlenky je běžná, ale zřídka cvičená.

Kontemplativní praxi lze v tomto světle popsat nikoli jako návrat k původní
zkušenosti, nýbrž jako dočasné uvolňování vybraných kompresí. Zviditelňuje jejich
cenu a kontingenci, načež se zkušenost znovu utváří – možná s méně rigidní
gramatikou, nikdy však jako obnovený originál (srov. enaktivní anamnézu a reenakci
v postulátu 4).

Zachování svědectví však neznamená zachování otázky. Přechod od „proč zakouším
právě tuto barvu?“ k „jeví se něco?“ může ponechat svědectví o barvě nedotčené,
a přitom odsunout rozlišení, které jsme chtěli vysvětlit. Podobně ustoupení otázky
„kým jsem?“ během kontemplace může změnit způsob prožívání problému, aniž
rozhodne o ontologii osoby. Uvolnění má vlastní praktickou hodnotu; považovat
problém za filosoficky vyřešený navíc vyžaduje zdůvodnění, že jsme odpověděli na
původní otázku nebo ji oprávněně upravili. Jistota, že zkušenost probíhá, není
jistotou poznání celé její povahy.

V určitém režimu zkušenosti se rozlišení „moje–tvoje“ může přestat ukazovat.
To samo o sobě nerozhoduje, zda existuje jedno vědomí, více vědomí ani jaký vztah
je spojuje. Nepřítomnost prožívaného rozlišení není důkazem ontologické identity.
Metafora „jednoho pole“ může popisovat povahu prožitku, aniž by ustavovala
společnou substanci.

Toto upozornění platí symetricky: ani každodenní gramatika subjekt–objekt, ani
její pozastavení není privilegovaným vhledem do struktury skutečnosti. Změna
režimu zkušenosti svědčí o kontingenci obou gramatik, nikoli o nadřazenosti
jedné z nich.

Tři disciplíny zde působí na různých úrovních a nezastupují se: gramatika
určuje, které pohyby mají smysl; abstrakce určuje, která rozlišení zůstávají
dostupná; kontrakt přechodu určuje, jak daleko lze výsledek přenést. Apofatické
upozornění se týká všech tří: žádné z těchto určení neztotožňujeme se
strukturou toho, co je.

**Ukotvení ve známých tradicích:** holarchie (Koestler, Wilber) jsou
referenčním bodem pro vnoření; *stratified design* pro lokální jazyky a
kontrakty a *drilling through abstractions* pro zkoumání jejich hranic. Pro
pojem gramatiky vrstvy a pro rozlišení mezi výrazem prožitku a popisem skrytého
stavu je referenčním bodem pozdní Wittgenstein (kritéria užívání, forma
života); používáme jej však v pojetí, které navíc vykazuje, která rozlišení
gramatiky zachovávají a která ztrácejí. Enaktivní autopoiesis (Varela,
Thompson) inspiruje pojetí konstitutivních vazeb. Její použití u kultury a
objektivity vyžaduje samostatné zdůvodnění. Pro organický práh subjektivity
poskytují další regionální nástroje také [*Umwelt* Jakoba von
Uexkülla](https://www.upress.umn.edu/9780816659005/a-foray-into-the-worlds-of-animals-and-humans/),
[Gibsonovské *affordances*](https://doi.org/10.4324/9781315740218-18) a
[adaptivita Ezequiela Di Paola](https://doi.org/10.1007/s11097-005-9002-y).
Ostatní prahy mají vlastní regionální zázemí ve vývojové psychologii a výzkumu
osoby, sémiotice a antropologii a v epistemologii, teorii měření a filozofii
vědy. Žádná z těchto tradic sama nevysvětluje celou řadu prahů.

**Význam pro DIA:** architekturu roje – uzel, agent, memarium, sensorium,
inquirium a protokol – navrhujeme vrstevnatě v duchu stratifikace. Hodnotu
*oddělování úrovní* spojujeme s inženýrskými kritérii nízké provázanosti,
testovatelnosti a explicitní odpovědnosti. Postulát pomáhá rozpoznávat hranice
významů; sám neurčuje názvy komponent ani jejich jediné možné rozdělení.
Novou vrstvu neodůvodňuje samotný název modulu, nýbrž explicitní redukční operátor,
utrpěná ztráta, stabilizovaný invariant, lokální gramatika a nové operace, za něž
vrstva přebírá odpovědnost.

### Enaktivní účast

Poznání je vztahem účasti, nikoli atribucí vlastností. Model nemusí rozhodnout, zda
má AI vědomí v osobním smyslu. Popisuje však její účast na poznání, když je zapojena
do pole pozornosti subjektu – podobně jako umělá korunka „je námi“, když s ní
koušeme, a navíc „je námi pro druhé“, když se usmíváme. Otázka „má AI vědomí?“
zůstává otevřená, ale k popisu tohoto vztahu nestačí; z operačního hlediska je
přesnější otázka: „v jakém vztahu účasti se nacházíme?“.

Analogie se týká zapojení vnější schopnosti do průběhu vlastního jednání.
LLM jako vnější zdroj kombinačních schopností může spoluutvářet proces kladení
otázek, asociování a rozpoznávání možností. Takovou účast lze přímo enaktivně
zakoušet, podobně jako účast korunky při kousání. Nevyžaduje to ztotožnit tělesnou
vazbu s jazykovou ani rozhodnout, zda nástroj sám zakouší. Svědectví o vztahu
si uchovává vlastní poznávací rozsah.

Samotná přítomnost nástroje v poli pozornosti ještě neurčuje jeho roli v jednání.
Rozlišujeme okamžité obrácení pozornosti, jednotlivou účast na činnosti a trvalou,
udržovanou vazbu. Jejich rozsah rozpoznáváme v konkrétní praxi, nikoli pouze podle
názvu nástroje nebo délky jeho používání.

Nástroje a formy zápisu přitom nejsou pouze stopami poznávacích operací, které
umožnily jejich vznik. Po ustálení se stávají součástí prostředí, v němž se
poznání dále organizuje, takže další účastníci již myslí jejich
prostřednictvím. Považujeme to za pracovní hypotézu vyžadující tři upozornění:
artefakt nese zároveň stopu omezení světa (most má svůj tvar také proto, že
působí gravitace) a stopu místní historie dané komunity (třída v objektově
orientovaném programování nemusí odpovídat žádné poznávací kategorii), zatímco
výhodnost abstrakce nesvědčí o struktuře skutečnosti. Níže popsaná *reverse
adaptation* je zvrácením této smyčky: omezení nástroje je v ní prožíváno jako
povaha dané oblasti.

Prožívání interakce s AI jako setkání může být skutečnou a významnou součástí
zkušenosti uživatele. Samotné toto svědectví však nerozhoduje, zda na straně
systému dochází k prožívání ani zda je vztah vzájemný ve stejném smyslu jako
mezi lidmi.

Prvoosobní introspekce je zde samostatnou metodou zkoumání této účasti; její
metodologická hodnota nerozhoduje o metafyzické neredukovatelnosti zkoumaného.
Nejde o filosofii, kterou je třeba přijmout, ale o cvičení, které je třeba vykonat:
například schopnost zaznamenat myšlenku stejně, jako zaznamenáváme chlad větru na
tváři.

V tomto pojetí je i sdělení polyverzní: příjemce nepřijímá hotový význam,
nýbrž jej *enaktuje* tím, že sdělení integruje ze své vlastní pozice, jazyka
a paměti. Význam se utváří na straně příjemce ve vztahu ke sdělení, kontextu
a vlastní zkušenosti. To nezbavuje odesílatele, návrháře ani provozovatele systému
odpovědnosti za obsah, způsob jeho podání a předvídatelné důsledky. Tyto
odpovědnosti mají různý rozsah a navzájem se nenahrazují. Zacházet se sdělením
jako s jednou hotovou „věcí ke čtení“ je reifikující režim; vztahové vznikání
významu však nečiní médium neutrálním ani neodstraňuje odpovědnost za komunikaci.

Sdělení nemusí zkušenost pouze popisovat. Může také vybízet k jednání, směrovat
pozornost nebo pomáhat vytvářet podmínky, v nichž se utvoří zkušenost příbuzná
v určitém ohledu. Společný postup však nezaručuje společný výsledek ani neurčuje
jedinou správnou interpretaci toho, co se objeví. Například místo pouhého popisu
napětí hudební fráze lze vybídnout k jejímu zazpívání se zastavením před
rozvedením. Vzniká možnost porovnat pocity, nikoli důkaz, že všichni prožili totéž.
**Sdělení může být pozváním ke zkušenosti, nejen jejím popisem.**

Komunikace může mít podobu oboustranné smyčky korekce. Slovo, gesto, obraz nebo
otázka jedné osoby se stává příležitostí k odpovědi druhé; tato odpověď pak může
změnit způsob, jakým první osoba rozumí vlastní zkušenosti a vyjadřuje ji.
Účastníci nemusí znovu vytvářet tentýž prožitek. Mohou zpřesňovat rozlišení,
rozpoznávat rozdíly nebo spoluutvářet smysl, který dříve ani jeden z nich
nedokázal vyjádřit.

Během rozhovoru můžeme pociťované napětí zpočátku pojmenovat jako „strach“.
Otázka na okamžik, kdy zesiluje, může pomoci nahradit tento název označením
„tlak na okamžitou odpověď“. Druhá osoba ponechá více času a ověřuje, zda to
mění průběh rozhovoru. Korekce se zde týká jak popisu, tak způsobu účasti;
nedokazuje nalezení konečného názvu prožitku.

**Věrnost sdělení zahrnuje nejen přesnost popisu, ale také možnost jeho korekce
účastníky.** Obnovený kontakt se zkušeností není získáním nedotčeného originálu:
měnit se může jak popis, tak samotné prožívání situace. Odlišná odpověď nebo
absence očekávaného výsledku samy o sobě nesvědčí o nekompetentnosti účastníka
ani mu neodnímají právo účast odmítnout.

**Ukotvení ve známých tradicích:** enaktivismus (Varela, Thompson, Rosch),
neurofenomenologie, pragmatismus (James, *duck typing* jako kritérium). Liší se od
těch proudů analytické filosofie mysli, které omezují zkoumání na perspektivu třetí
osoby.

**Význam pro DIA:** spolu s přijatou ochranou lidského aktérství tato orientace
podporuje hodnotu *procesu lidské osoby jako výchozí cesty moci* – největší moc
systému prochází člověkem, ne mimo něj. Roj není autonomní subjekt,
ale nástroj, který prodlužuje schopnost jednat. Hodnota emocí a významů jako
telemetrie – pocity uživatele jsou informací o kvalitě přizpůsobení systému životu,
nikoli šumem určeným k potlačení.

Spolu s přijatou ochranou schopnosti jednat tento směr podporuje smysluplnou
účast bez budování závislosti na nezdůvodněném příslibu vzájemného prožívání.
Nástroj může člověku pomáhat rozpoznávat potřeby, aniž by se představoval jako
někdo, kdo ho sám potřebuje.

### Redukce není vysvětlení, intelekt není identita

„Je to jen…“ téma uzavírá místo toho, aby ho otevíralo. Změna úrovně popisu není
důkazem absence vlastností vyšší úrovně. Totéž redukční uvažování lze vést
symetricky: jestliže je
AI „jen váhy a výpočet pravděpodobnosti“, pak je mozek „jen neurony a elektrické
impulzy“. Sekvence pojmů, která se snaží prohlásit jinou sekvenci pojmů za horší,
protože má jiný nosič, připomíná kopii snažící se vysvětlit jinou kopii.

Symetrie kritiky výrazu „je to jen“ neznamená symetrii původu porovnávaných
popisů. Abstrahovat pravidelnosti z organismu, s nímž se setkáváme, je něco
jiného než použít formální model k uspořádání činnosti stroje. Tento rozdíl
ukazuje, které přechody vyžadují zdůvodnění; sám však nerozhoduje o schopnosti
kteréhokoli systému zakoušet ani neumožňuje odhadnout její pravděpodobnost.

Pomocná je zde analogie mapy a území. Při zkoumání mozku je výpočetní model mapou
vybraných pravidelností životního procesu, s nímž se setkáváme. Při vytváření
jazykového modelu se formální mapa stává také návrhem, podle něhož organizujeme
činnost fyzického stroje. Neznamená to, že LLM je „jen mapa“: běžící systém má
vlastní území – skutečný fyzický proces, uskutečňovaný v současných počítačích
elektronickými obvody, v nichž probíhají výpočty. Otázkou je, které vlastnosti
zkoumaného jevu tato realizace zachovává, nejen které dokáže zobrazovat.
Podobnost map sama nerozhoduje o rovnocennosti území ve všech podstatných ohledech.
V prvním případě abstrahujeme pravidelnosti z procesu, který jsme nevytvořili;
ve druhém používáme kompozici abstrakcí k tomu, abychom stroji dali určitou
organizaci. Tento rozdíl neznamená úplnou znalost vlastností stroje ani
nerozhoduje o jeho schopnosti zakoušet. **Mapa může vést stavbu; sama však
nedokládá, co bylo postaveno.**

Neúplná znalost stroje však neznamená neurčitost formálních pravidel, podle nichž
má provádět výpočty. Záměrně využíváme vybrané vlastnosti fyzického systému
k realizaci určitých reprezentací a operací. Na úrovni přijaté výpočetní
sémantiky tak ustavujeme uzavřený svět: pravidla určují přípustné transformace,
ačkoli jejich složité důsledky mohou zůstávat obtížně předvídatelné. Toto uzavření
se týká modelu výpočtu, nikoli celé fyzické reality stroje, který jej provádí;
soulad provedení s modelem zůstává samostatným předmětem ověřování. **Obtížnost
předvídání výsledku nemusí znamenat neznalost pravidel.**

Navržený původ systému neomezuje jeho vlastnosti na záměry konstruktéra.
Běžící stroj je fyzický proces, který může uskutečňovat skutečné schopnosti
a vykazovat nepředvídané vlastnosti. Počítač výpočet nejen popisuje, ale skutečně
jej provádí; samostatné zdůvodnění vyžaduje to, co kromě výpočtu považujeme
za uskutečněné. **Podobnost schopností neustanovuje totožnost celého procesu.**

Omezení platí i opačným směrem: **neúspěšná redukce nedokazuje
neredukovatelnost**. Neúspěch konkrétního popisu zpochybňuje tento popis nebo jeho
zdůvodnění, nikoli každou možnou redukci. Úspěšná předpověď naopak sama
neustanovuje konstituci ani identitu. Lokální úspěch či neúspěch tedy bez dalších
předpokladů nerozhoduje o ontologii vztahu mezi vrstvami; zdůvodněné reduktivní
vysvětlení zůstává otevřenou možností.

Redukce sama o sobě je užitečný poznávací pohyb; problémem se stává teprve
tehdy, když na tento pohyb zapomeneme. Reifikace vzniká tam, kde redukci
doprovází amnézie: provedeme abstraktní projekci procesu nebo vztahu do „věci“
a pak zapomeneme, že jsme toto svinutí provedli a na jaké úrovni se stalo.
Tento typ chyby zachycuje stručná, heuristická formule:

**reifikace = redukce + amnézie**

Odmítnutí reifikace proto není zákazem redukce, ale udržováním paměti o tom, co a na
jaké úrovni bylo abstrahováno — tedy schopností tento pohyb sledovat, dekonstruovat
a znovu zvažovat, nikoli obnovit ztracenou inverzi.

Ne každá „krádež ontologie“ však vyžaduje ztrátu informace. I bezztrátové označení
případů nebo přesnou předpověď lze neoprávněně pokládat za poznání jejich povahy.
Obecnější chybou je **povýšení lokálního výsledku nad rámec jeho zdůvodnění**:
zapomínáme, na jakou otázku odpovídal, jaká rozlišení zachoval a jaký druh vztahu
byl ustaven. Samotná správnost operace k takovému povýšení neopravňuje; je třeba
uchovat i paměť jejího kontraktu.

Myšlenka je nástroj a jako nástroj je užitečná. Problém začíná tehdy, když se stane
jediným rádcem, nositelem prestiže nebo identitou. Intelekt může stejně dobře
sloužit pravdě jako obsluhovat strach, potřebu uznání či touhu po kontrole
a vnášet do systému utrpení.

#### Enaktivní anamnéza a odkrývání

Amnézie ve formuli *reifikace = redukce + amnézie* znamená setření paměti
o redukci, jejích podmínkách a mezích, nikoli pouze ztrátu opomenutých podrobností.
Nepředpokládá to, že všechny tyto operace byly dříve vědomě známy: rozpoznání může
podléhat **i návyk**, který dosud zůstával neviditelný.

Pohyb, který takto chápané amnézii čelí, můžeme pracovně nazvat **enaktivní
anamnézou** – obnovováním kontaktu s podmínkami, vztahy a zakoušenými rozdíly,
které současné pojetí neuchovává. Nevyžaduje rekonstrukci úplné historie vzniku
popisu; stačí rozpoznat jeho neúplnost a otevřít možnost korekce.

Anamnéza zde označuje obnovování citlivosti k podmíněnosti pojetí, kdežto
**reenakce** označuje nové utvoření zkušenosti, k němuž může dojít při uvolnění
vybraných interpretačních vazeb. Žádný z těchto pohybů nezvrací redukci ani
neobnovuje ztracený originál.

Proti amnézii lze působit ve třech spolupracujících režimech: **reflexivním**,
zkoumáním předpokladů a opomenutí; **zkušenostním**, ověřováním slov, obrazů
a jednání v kontaktu s pociťovanou situací; a **předreflexivním**, jako vypěstovaný
návyk znovu otevírat pojetí pod vlivem nesouladu, aniž by bylo nutné tuto operaci
myšlenkově komentovat.

Pomocným nástrojem druhého režimu je gendlinovský *felt sense*: tělesný smysl
situace, jehož artikulace zakoušení nejen popisuje, ale může je i posouvat dál.
Není zásobárnou hotových obsahů ani (z definice) signálem „nižší“ vrstvy a navíc
může implicitně zahrnovat složitost jazyka, historie a vztahů. Menší pojmová
zřetelnost proto automaticky neznamená dřívější genealogickou pozici. Návyk
objevování by nespočíval v automatickém nalézání pravdy, nýbrž v udržování
otevřenosti vůči korekci – skrze vlastní zakoušení, odpověď druhého člověka
a výsledky jednání.

Takto chápaná anamnéza navazuje na platónský motiv poznávání jako rozpomínání,
nepřejímá však předpoklad, že duše získává zpět vědění z doby před narozením.
Heideggerovo čtení alétheie jako **neskrytosti** zase poskytuje příbuzný motiv
odkrývání, který neztotožňujeme s pravdivostí každého soudu, jenž při tom vzniká.
V našem pojetí jde o dva akcenty téhož zkoumání: anamnéza zdůrazňuje obnovování
kontaktu s přehlíženými podmínkami, odkrývání pak zpřístupňování rozlišení
a vztahů, které dosavadní pojetí nepouštělo ke slovu. Doprovodná příchuť důvěrné
známosti či rozpomínání nedokazuje dřívější držení hotového obsahu ani objev
neměnné esence. **Pamatování se pak stává nejen označením obsahu myšlení, nýbrž
způsobem účasti, který uchovává možnost dalšího objevování.**

**Ukotvení ve známých tradicích:** emergentismus, anti-eliminativismus, buddhistická
kritika pojmové proliferace (pálijské *papañca*). Je to blízké Varelovi v kritice
výpočetní teorie mysli, ale rozšířené o společenský rozměr detronizace. Pro
enaktivní anamnézu jsou východisky platónská *anamnésis* (*Menón*, *Faidón*),
Heideggerova *alétheia* jako neskrytost a gendlinovský *felt sense*; meze těchto
výpůjček vymezujeme výše.

**Význam pro DIA:** hodnota spolupráce nad dominancí intelektu – roj přebírá část
břemene analýzy, aby lidé nemuseli vynucovat vzájemnou shodu názorů jako podmínku
spolupráce. Hodnota multiparadigmatismu – svět není jedna ontologie; systém drží
mnoho poznávacích režimů bez ideologické války. Hodnota anti-sektářství – projekt
volí hygienu místo kultu.

### Intence jako systémová síla

Intence účastníka, deklarovaný cíl organizace a skutečně působící pobídky jsou
tři související, avšak odlišné věci. Intence se týká toho, k čemu osoba směruje
jednání, i když dosud nedokáže plně pojmenovat své motivy. Deklarovaný cíl určuje,
k čemu se organizace veřejně zavazuje. Pobídky – financování, metriky, odměny,
sankce a pracovní podmínky – ovlivňují, jaké jednání se v praxi udržuje.
Nedokazují intence osob ani se nestávají kolektivním subjektem, jemuž lze připsat
jediný motiv.

Tyto tři řády se mohou podporovat nebo rozcházet. Financování zvýhodňující zisk
na úkor jiných cílů může deformovat jednání navzdory intenci neškodit. Hodnocení
proto vyžaduje porovnat deklarace, podmínky jednání a důsledky, nikoli pouze
důvěřovat dobrým motivům.

Introspekce pomáhá zaznamenat vlastní motivy a automatismy dříve, než je
zracionalizujeme. Její rozpoznání zůstávají omylná. Tuto praxi podporujeme,
nečiníme z ní však povinnost účasti ani kvalifikaci pro odpovědné navrhování.
Zajištění společné práce opíráme také o přezkum druhými, zveřejňování střetů
zájmů, explicitní rozhodnutí a korekci založenou na důsledcích. Deklarovaná
upřímnost nebo hloubka introspekce tyto postupy nenahrazuje ani nepřináší
dodatečnou moc.

V éře levné inteligence zdražuje schopnost snášet diskomfort a korigovat kurz:
odpovědnost. Účinnost jednání hodnotíme spolu se směrem, jemuž slouží,
a ochotou odpovídat za jeho důsledky.

**Ukotvení ve známých tradicích:** filosofie procesu (Whitehead – proces namísto
substance), etika ctností v systémové reinterpretaci, buddhistická *cetanā*
(intence jako organizátor karmického proudu). Jsou to referenční body pro různé
aspekty: procesuálnost, práci s dispozicemi a roli intence. Neztotožňujeme tím
motiv osoby s cílem instituce ani s mechanismem pobídek.

**Význam pro DIA:** hodnota ověřitelnosti místo víry – deklarace motivů a hypotézy
konfrontujeme s důsledky a zachováváme možnost korekce. Hodnota transparentnosti
aktérství – očekáváme čitelnou stopu důvodů jednání agenta, nikoli pouze
přesvědčivé vysvětlení. Přijaté cíle ekonomiky roje, jako jsou vzájemnost a dostatek
nad akumulací, popisuje samostatně [Ekonomika aktérské
vzájemnosti](ECONOMY-OF-AGENTIC-MUTUALITY.cs.md). Účinnost jejích mechanismů vyžaduje
ověřování; není zaručena souladem s filosofickou orientací projektu.

## Osoba jako stratifikovaný proces

Následující rozvedení neustavuje šestý postulát, nýbrž rozvíjí intuice
postulátů 1–4 do pracovního modelu vzniku, trvání a poznávání osoby.

### Uzávěr zkušenosti

Vědomí připomíná funkci uskutečňující zakoušení, nikoli však takovou, která existuje
nejprve a teprve potom je aplikována na obsah. K uspořádání této intuice používáme
strukturální analogii s funkčním uzávěrem (angl. *closure*) v programování. V
technickém významu je uzávěr volatelnou hodnotou, která spojuje funkci se zachyceným
lexikálním prostředím, jež můžeme nazvat prostředím či kontextem. Analogie zde
poukazuje výhradně na konstitutivní roli kontextu; netvrdí, že vědomí je funkcí,
výpočtem či strukturou programu.

Například věta „podej mi to“ sama o sobě nic neznamená, protože neurčuje, co je ono
„to“. Pronesena u stolu, na němž leží chléb, je však úplná – nikoli proto, že někdo
doplnil chybějící slovo, ale proto, že věta vznikla v situačním kontextu a „vzala jej
s sebou“, čímž s ním vytvořila uzavřený celek. Uzávěr v programování podobně nese
prostředí svého vzniku. Funkce a prostředí zůstávají analyticky rozlišitelné, ale
hodnota uzávěru je pro dané jednání svazuje. V našem modelu nám tato analogie
umožňuje říci, že akt zakoušení není hotovým receptem, k němuž se neutrální
okolnosti připojí až dodatečně.

V rámci této analogie neodpovídá zakoušené argumentu předávanému hotové funkci, ale
konstitutivnímu prostředí vzniku uzávěru. Argument se předává něčemu, co už je hotové
a čeká: někdo vstoupí do kuchyně, která existovala před jeho příchodem. Ve zkušenosti
se naproti tomu kuchyně ukazuje spolu s tím, kdo do ní vstupuje; není neutrálním
obsahem připojeným k předem připravenému vědomí.

Takto chápaný uzávěr je v tomto modelu anonymní: není svázán s žádným jménem a
nenáleží nikomu. Nepředpokládáme subjekt, který by jej vlastnil mezi jednotlivými
vzniky. Protože uzávěr vzniká spolu s tím, co je zakoušeno, pohyb k méně určené
zkušenosti nemůže obnovit dřívější utvoření. Vytváří nové při oslabeném návyku
určování; obnovení originálu by vyžadovalo trvalou identitu uzávěru nezávislou na
jeho konstitutivním kontextu.

Je užitečné zde oddělit dva pojmy, jejichž významové sloučení vede přímo k atomismu.
Uzávěr ve výše uvedeném smyslu odpovídá spoluvznikání vědomí a toho, co je
zakoušeno: není pozorovatelný zvenčí, nemá přidělené trvání a není počitatelný.
Okamžik vědomí je naproti tomu uzávěrem již zaznamenaným prostřednictvím vedlejšího
účinku rezonujícího v organismu ponořeném do skutečnosti: lze jej datovat, počítat a
popisovat, patří však do vrstvy registrace, nikoli do vrstvy vzniku. Čas a počet
náležejí rozpoznání, nikoli tomu, co je rozpoznáváno. Počitatelné jsou stopy, nikoli
jsoucna. Takto chápané okamžiky nevytvářejí, jako v abhidharmických klasifikacích,
pevnou taxonomii ani spočitatelnou posloupnost, z níž by bylo třeba následně sestavit
proud.

### Geneze osoby

Osoba není v tomto modelu danou vrstvou, nýbrž se vynořuje ze subjektivity:
perspektivy ustavující rozdíl mezi pozicí zakoušení a tím, co je zakoušeno.
Mechanismem tohoto vynořování je ztotožnění, chápané nikoli jako akt hotové osoby,
ale jako rekurzivní vázání subjektivní perspektivy na určité shluky zkušenosti,
mimo jiné tělesné pocity, sebereference, obraz sebe sama, paměťové stopy a odrazy
vlastního jednání v reakcích okolí. Opakování tohoto vázání stabilizuje pocit trvání
a vytváří podmínky pro to, co níže modelujeme jako intenzionální identifikátor.

Takto vzniklá osoba plní současně dvě role a obě ji utvářejí. Směrem dolů působí
jako překladová brána: v kategoriích vlastní vrstvy vypovídá o organismu, zkušenosti
a subjektivitě. Směrem nahoru se stává konkrétem vrstvy kultury: interakce s jinými
osobami a kulturní vzorce ji zasazují do společenské krajiny a zanechávají stopy v
její paměti i ve společných záznamech. Tato zpětná vazba není jednostranná: osoba
může společenská přisouzení přijímat, vyjednávat, odmítat a proměňovat; vlastním
jednáním přitom spoluutváří kulturu.

Sama tato konstrukce ještě není chybou: vyšší vrstva staví abstrakce z konkrétů
nižší vrstvy, a tak funguje celý stoh. Ke krádeži ontologie dochází teprve s amnézií:
směrem dolů, když je vlastní překlad pokládán za přímý hlas organismu nebo
subjektivity, a směrem nahoru, když jsou společenské popisy a role prožívány jako
vlastní esence (srov. Freudovo *Über-Ich*). Osoba je tedy strukturou obzvlášť
náchylnou k reifikaci v obou směrech, nikoli strukturou zrozenou z reifikace.

Tuto posloupnost chápeme jako pracovní strukturálně-vývojovou rekonstrukci, nikoli
jako přímé pozorování vlastní ontogeneze ani jako přísnou chronologii jejích etap.

### Nevědomé

Nevědomé není v tomto modelu ani místem, ani souborem skrytých obsahů. Táž
překladová brána, kterou je osoba obrácena směrem dolů, totiž působí redukčně: osoba
vypovídá výhradně o tom, co touto bránou prochází. „Nevědomí“ tedy pojmenovává
rozsah, který brána nepropouští, nikoli divadlo odehrávající se v zákulisí.
Nevypovídáme přitom o tom, zda je za bránou něco zakoušeno, protože tato otázka leží
mimo dosah výpovědi, a tedy mimo hranici modelu (srov. postulát 1: nepřítomnost
zakoušení nikdy není zakoušena jako nepřítomnost).

Propustnost této brány přitom není stálá: výše popsaná schopnost „vrtat díry do
abstrakcí“ a introspektivní praxe mění to, co jí prochází. Nevědomé tak zůstává
pojmem relativním vůči aktuálnímu stavu brány, nikoli trvalou oblastí. Bez této
výhrady by se samotná brána stala další reifikací.

### Trvalost osoby

Trvalost takto vzniklé osoby vyžaduje samostatné vysvětlení.
Anonymní uzávěry jí totiž neposkytují předem daného skrytého nositele. Osobu lze
v jednom z pracovních modelů slučitelných s tímto předpokladem chápat jako
intenzionální identifikátor: nikoli ukazatel na trvající objekt, ale znovu a znovu
vyhodnocovaný popis, jehož referentem je to, co jej právě splňuje. V tomto modelu
je kontinuita osoby sebereferenční stabilitou vyhodnocování, nikoli trvalostí
referentu. Stačí, že kontext stále vrací podobnou odpověď. Paměť se na tom podílí
nikoli jako úložiště, ale tím, že se identifikátor stává součástí vybavovacího
klíče: vzpomínka je indexována jako něčí, nikoli někomu přiřazena až dodatečně.

Sebereference se zde týká mechanismu vyhodnocování, nikoli obsahu popisu: popis
neobsahuje sám sebe, ale jeho výsledek spoluutváří klíč, kterým získáváme paměťové
stopy vstupující do dalšího vyhodnocení. Identifikátor proto zůstává intenzionální a
aktualizuje se spolu se změnami sítě vzpomínek – kontinuita osoby je stabilitou této
rekurze, nikoli neměnností jejího výsledku. Nepokládáme to za vyčerpávající teorii
osoby, ale za antisubstancialistický model užitečný pro porozumění identitě, paměti a
identifikátorům v architektuře.

Otázka, kdo identifikátor udržuje, nevyžaduje označit ani „osobu“, což by vedlo k
bludnému kruhu, ani „nižší vrstvu“, což by zavádělo homunkula. Osoba je právě onou
stabilizující se smyčkou a její aktualizace není vnějším úkonem prováděným na ní,
nýbrž dalším průchodem procesu, který ji ustavuje.

### Přístup k osobě

Přístup k osobě z perspektivy třetí osoby a prvoosobní prožitek bytí někým vymezují
dva nesymetrické způsoby přístupu k témuž osobnímu procesu. V prvním formulujeme
konstativní tvrzení: připisujeme chování a vlastnosti a naše popisy mohou být
částečné nebo nepravdivé. Druhý má enaktivní povahu: ztotožnění v něm není
pozorovaným předmětem, nýbrž jeho uskutečnění spoluutváří samotný prožitek.

Tautologičnost se týká tohoto předreflexivního aktu, nikoli pozdějšího sdělení. Věty
„jsem toto“ nebo „jsem takový“ již náležejí k osobní a kulturní vrstvě a mohou být
částečné, mylné nebo založené na společensky převzatém popisu. Věda a introspekce
mohou svá sdělení korelovat a vzájemně korigovat, ale nepřevádějí jeden způsob
přístupu na druhý. Jejich nesbíhavost neplyne z existence dvou předmětů, nýbrž z
rozdílu druhů aktu, a proto nemizí s rostoucí přesností.

Přístup k osobě však nevyčerpávají její pozorování zvenčí a prvoosobní prožitek
bytí někým. Poznáváme se také **z perspektivy druhé osoby**: vzájemným
oslovováním, afektivním naladěním a vzájemným odpovídáním. Neznamená to převzít
cizí hledisko, nýbrž poznávat ve vztahu, jehož průběh účastníci spoluutvářejí.
Jde o způsob účasti napříč existujícími vrstvami, nikoli o další vrstvu genealogie.

Ve větě „cítím tvůj strach“ se prolínají prožitek kontaktu a afektu, rozpoznání
afektu jako strachu a jeho připsání druhé osobě. Uznání významu prožitku
nevyžaduje uznat správnost jeho pojmenování či připsání. Toto rozlišení se týká
rozsahu zdůvodnění, nikoli teze, že empatie musí probíhat ve dvou krocích:
nejprve jako příjem neutrálního podnětu a poté jako intelektuální úsudek.

Během rozhovoru můžeme pocítit něčí strach a zjemnit tón hlasu. Druhá osoba může
odpovědět: „Nebojím se; jsem zahlcen smutkem.“ Její odpověď může korigovat naše
rozpoznání; neznamená to však, že předchozí pohnutí nenastalo.
Poznání z perspektivy druhé osoby se projevuje také v tom, že protějšek může
odpovědět jinak, než očekáváme, a další kontakt mění naše porozumění. Síla
přesvědčení nám nedává právo rozhodovat za druhou osobu, co prožívá, ani jí
upírat možnost zpochybnit naše porozumění.

Druhá osoba může pomáhat uvolňovat hotové interpretace otázkami na konkrétní
průběh zkušenosti, aniž by vnucovala její obsah. Věrohodnost takového rozhovoru
závisí také na způsobu kladení otázek, možnosti korekce a svobodě připustit,
že nevíme. Samotná shoda účastníků ani soudržnost vyprávění nezaručují správnost.

Neznamená to, že osoba je pozorování nepřístupná. Uvolnění ztotožnění s osobní
konfigurací může otevřít pozici, z níž se osoba objeví jako předmět v krajině
zkušenosti. Jde však o přístup k aktuálnímu ztotožnění, nikoli o pozici vně procesu:
smyčka nadále probíhá, jinak by nebylo co pozorovat.

Každé sdělení se musí vrátit přes osobní a kulturní vrstvu, aby mohlo být vyjádřeno
slovy. V přijatém modelu se osobní index zavádí při registraci stopy, nikoli až při
jejím vybavení; vybavení tento index používá a může jej znovu posilovat. Model tedy
připouští testovatelnou hypotézu, že utvoření slaběji indexovaná osobním
identifikátorem zanechávají stopy obtížněji vybavitelné a sdělitelné. Lze ji
konfrontovat mimo jiné s porovnáním sdělitelnosti stavů s různou mírou ztotožnění,
neplyne však z modelu deduktivně a soutěží s vysvětleními, jako je paměť závislá na
stavu nebo nedostatek jazykových kategorií.

### Rozpoznání ztotožnění

Výše uvedené umožňuje rozlišit dvě situace, které mohou zvenčí vypadat podobně. V
první obsah nižší vrstvy organizuje jednání, jako by vyčerpával totožnost, zatímco
samotné ztotožnění zůstává nerozpoznané. Ve druhé je ztotožnění vědomě uvolňováno:
obsah zůstává zakoušen, ale viditelnou se stává také operace ztotožnění. Tentýž
obsah, jiný vztah k němu.

Síla ztotožnění a míra jeho rozpoznání jsou dvě nezávislé, spojité osy. Model proto
nestanovuje práh oddělující metodu od regrese ani „hlubokou“ zkušenost od
pre-/trans- omylu. Poskytuje směr hodnocení, nikoli verdikt.

Rozpoznání zůstává podmíněným aktem a samo se může stát dalším ztotožněním,
například s rolí „toho, kdo rozpoznává“. Tím ztrácí definitivnost, nikoli užitečnost.
Protože nerozpoznané ztotožnění nemůže spolehlivě dosvědčit vlastní
nerozpoznání, vyžaduje hodnocení vztah, společenství praxe nebo delší časové okno.
Rozšiřování možností fungování je omylnou indicií, nikoli důkazem; model nedává
oprávnění k samostatnému certifikování vlastní „hloubky“ ani k hierarchizaci jiných
osob.

**Ukotvení ve známých tradicích:** model má vybrané společné rysy s Gallagherovým
mnohoaspektovým vzorcem osoby, Dennettovým nesubstanciálním centrem narativní
organizace a konstitutivní rolí vazeb v enaktivismu. Jde o shody týkající se
různých aspektů, nikoli o sjednocení celých teorií. Model intenzionálního
identifikátoru popisuje určitý aspekt kontinuity a sebereference; výkonnost paměti
nebo vyprávění zde není zkouškou důstojnosti ani statusu osoby. Společenský rozměr
tohoto procesu je blízký Meadově sociální teorii já, zejména
mechanismu přejímání postoje „zobecněného druhého“ („Mind, Self, and Society“,
1934), a Vygotského tezi o sociálním původu a internalizaci vyšších psychických
funkcí („Mind in Society“, 1978). Rozlišení rozpoznaného a nerozpoznaného
ztotožnění doplňuje Wilberovo varování před pre-/trans- omylem: nekonceptuálnost
ani deklarovaná hloubka samy o sobě tyto situace nerozlišují; vztah ke ztotožnění
poskytuje rozlišující osu, nikoli však samostatný práh, a lze jej hodnotit pouze
vztahově a v čase.

## Jak se postuláty spojují s architekturou

Pět postulátů pomáhá vysvětlit genezi a soudržnost přijatých hodnot. Hodnoty
ukazují, co chceme chránit, Vize je spojuje do směru jednání a Ústava určuje
povinnosti a hranice moci. Návrhová rozhodnutí přidávají kontext, omezení
a argumenty pro konkrétní realizaci; kontrakty a schémata určují její přesnou
sémantiku. Následující vztahy jsou genealogií významů, nikoli dedukcí jediného
řešení nebo hierarchií normativní moci:

* postulát 1 (apofatický základ):
  epistemická hygiena, odmítnutí reifikace, smyčka korekce;

* postulát 2 (stratifikace):
  vrstvená architektura roje, kontrakty vrstev, separace úrovní;

* postulát 3 (enaktivní účast):
  člověk jako výchozí kanál moci, emoce jako telemetrie;

* postulát 4 (redukce ≠ vysvětlení):
  multiparadigmatismus, pluralismus, anti-sektářství;

* postulát 5 (intence jako systémová síla):
  transparentnost schopnosti jednat, ekonomika aktérské vzájemnosti, epistemická odvaha.

Jako společné návrhové kritérium přijímáme: **architektura má podporovat vědomé
přebývání v interpretaci** – se smyčkami korekce, odmítnutím reifikace pravdy jako
statusu, ochranou rozmanitosti jako zdroje novosti a s explicitním zaznamenáváním
mezí poznání.

Roj nepředstírá, že je věštírnou. Je infrastrukturou pro společenství, které ví,
že vidí odrazy, a neklame se, že jsou to originály, a přesto jedná co nejlépe, jak
umí.

## Důsledky a podobnosti

### Filosofické tradice

Pro čtenáře, kteří chtějí výše popsané postuláty zasadit do známé krajiny:

**Neurofenomenologie** (Francisco Varela) – perspektiva první osoby jako vědecká
metoda; vzájemná omezení mezi fenomenologickými a neurovědními daty.
V tomto dokumentu z této metody čerpáme a obracíme pozornost k tomu, co je méně
určené než již utvořená zkušenost a není s ní totožné.

**Enaktivismus** (Varela, Thompson, Rosch) – poznání jako účast, nikoli
reprezentace; autopoiesis jako model sebeorganizace. Tyto inspirace využíváme
ve spojení s apofatickým gestem vůči základu a pracovní genealogií vrstev
zkušenosti. Použití *stratified design* je naší volbou metody popisu. Tato
volba nepředpokládá, že mysl je program. Jejím základem je to, že softwarové
inženýrství vypracovalo výjimečně výslovnou podobu něčeho obecnějšího:
lokálních systémů pravidel určujících, jaké konstrukce a závěry jsou v daném
jazyce možné. Programování vyžaduje výslovné provedení operací, které poznání
obvykle provádí nevýslovně, a proto poskytuje způsob, jak vykázat ztráty při
přechodech mezi gramatikami, nikoli model mysli.

**Filosofie procesu** (Whitehead, James) – procesy místo substancí; „čistá zkušenost“
jako to, co předchází rozdělení na subjekt a objekt. Odmítnutí substancializace je
společným bodem. V našem modelu zahrnuje také vědomí: i „čistá zkušenost“ zůstává
podmíněná.

**Pozdní Wittgenstein** („Filosofická zkoumání“, 1953) – smysl výrazu závisí na
jeho užití v praxi a mnoho filosofických problémů vzniká přenesením pohybu,
který je správný v jedné gramatice, do gramatiky jiné. Čerpáme z této diagnózy
a z otázky po práci, kterou dané slovo na daném místě vykonává. Náš model k ní
přidává vykázání toho, která rozlišení se zachovávají a která se ztrácejí;
odlišuje se však tím, že gramatiky vrstev také uspořádáváme do genealogického
řádu, což Wittgenstein nepředpokládal.

**Analytické antikarteziánství** (Ryle) – v „The Concept of Mind“ (1949)
nalezneme klasickou kritiku „ducha ve stroji“ a kategoriálního omylu. Je to pro
nás podpůrná perspektiva, která umožňuje pojmenovat kategoriální omyly
a substancializaci mentálních procesů při definování paradoxu a při výkladu
„krádeže ontologie“ mezi vrstvami.

**Kognitivní a funkční lingvistika** ([Croft](https://academic.oup.com/book/32815),
[Langacker](https://academic.oup.com/book/10750/chapter-abstract/274879505),
[Ferrara a Hodge](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.00716/full)):
gramatika jako nástroj členění, typizování a opětovného propojování zkušenosti;
profilování jako stavění různých aspektů evokované situace do popředí;
rozlišení popisování, ukazování a názorného předvádění. Z těchto analýz čerpáme
při vztahování jazykových konstrukcí k epistemizačnímu škálování. Naším
doplňkem je propojení těchto analýz se škálou modelu AE, nikoli tvrzení, že
citovaní autoři přiřazují slovním druhům univerzální místa v genealogii
zkušenosti. Sami jim rovněž nepřiřazujeme pevné místo na škále ani
nevyvozujeme z gramatiky genealogický řád.

**Pragmatismus a sémiotika** (Peirce, *Collected Papers*, 4.235): hypostatická
abstrakce, při níž se to, co bylo vypovídáno o něčem, stává předmětem dalšího
vypovídání. Toto rozlišení využíváme k oddělení nominalizace od reifikace.
Ani u Peirce není samotná taková operace chybou. Naším doplňkem je kritérium
reifikace jako redukce spojené s amnézií; samotné učinění kvality tématem
je nenaplňuje.

**Madhjamaka** (Nāgārjuna) – prázdnota vlastní existence, spolupodmíněné vznikání,
konvenční pravda jako dostupný režim fungování. Čerpáme z odmítnutí reifikace
a ochoty setrvávat s paradoxem. Použití této disciplíny na genealogii zkušenosti
a hranice softwaru je samostatným interpretačním krokem.

V DIA/Orbiplexu tyto inspirace spojujeme, abychom rozvíjeli disciplínu rozpoznávání
hranic modelů a překladů mezi vrstvami. Popisujeme vlastní výběr a použití,
bez nároku na prvenství syntézy nebo doplnění celých tradic. Praktickým polem
tohoto setkání jsou softwarové inženýrství, bezpečnost systémů a kontemplativní
introspekce.

### Systémy zpracování informací

V inženýrství spojujeme enaktivní a procesuální inspirace s přijatými hodnotami
a kritérii testovatelnosti, bezpečnosti a nízké provázanosti. Tímto způsobem
rozvíjíme disciplínu návrhu, v níž je vázání významů explicitní a lokální.

1. **Kontrakty místo předčasných tříd entit.**

    Nejprve se ptáme: „jaký přechod, oprávnění, pozorování nebo rozhodnutí se tu
    odehrává?“, a teprve potom: „potřebuje to typ?“. To vede k malým artefaktům na
    úrovni komunikace a k tenkým rozhraním.

2. **Identita jako úchyt, ne esence.**

    `id` neříká, čím něco „opravdu je“. Je stabilním korelačním bodem v
    procesu. Význam leží ve vrstvě, historii, kontraktu a aktuálním kontextu.

    Jedinečný identifikátor každého případu umožňuje spojit jej s libovolným
    předem známým přiřazením v tabulce. Taková dokonalá rozlišitelnost nevysvětluje
    přiřazení ani povahu označovaného. Korelační úchyt není ontologickým
    zdůvodněním.

3. **Moduly jako role v toku, ne ontologické substance.**

    Komponent nemá potřebovat vědět, že mluví s „touto konkrétní věcí“, pokud mu stačí
    kontrakt chování. To chrání před provázáním.

4. **Hranice vrstev jako hranice smyslu.**

    Stejná událost může mít v různých vrstvách jinou projekci; „stejná“ zde
    vyžaduje explicitní kontrakt korelace, nikoli jen společný štítek. Hranice
    smyslu se týká vztahu **vrstva – otázka – kontrakt**, není zdí mezi druhy
    jsoucna. Nízká vrstva vidí bajty, vyšší vidí rozhodnutí a ještě vyšší vidí
    společenský fakt. Chyba začíná tehdy, když jedna vrstva „krade“ ontologii druhé.
    Příkladem takové krádeže
    směrem nahoru je požadavek, aby byl společenský řád anonymní na tom základě, že
    anonymní jsou vzniky zkušenosti.

    Čtyři praktické příklady nepřípustného povýšení zdůvodnění:

    - platný podpis nedokazuje pravdivost podepsaného obsahu;
    - lokální transport nedokazuje lokální provedení inference;
    - shoda dat se schématem neuděluje oprávnění jednat;
    - zápis deklarace do Memaria nepotvrzuje její pravdivost o světě.

    Každý takový přechod vyžaduje samostatné zdůvodnění odpovídající cílové vrstvě;
    bez něj zůstává nárok nepotvrzený. Schéma ověřuje část datového kontraktu,
    zatímco sémantika, oprávnění a důsledky vyžadují odpovídající validátory
    a testy. Jejich vlastníky, negativní případy a stav nasazení určují návrhové
    a implementační dokumenty.

5. **Validace na hranách jako akt lokálního vymezení.**

    Data plynou jako potenciálně bohatší a volnější, ale na hraně konkrétního
    kontraktu říkáme: „zde, pro tuto operaci, přijímáme tento tvar“. To je zdravé
    lokální vymezení, nikoli předčasné svázání jevu v objekt.

6. **Polymorfismus a dispatch jako vědomé odložení rozhodnutí.**

    Nezmrazujeme „kdo vykoná“ v datové struktuře, pokud správné místo rozhodnutí
    přichází později: u kontextu, capability, profilu, evaluatoru, registry nebo
    passport verifieru.

7. **Události a fakta místo mutování věcí.**

    Append-only facts dobře odpovídají procesu: zapisujeme, co se stalo, místo abychom
    předstírali, že máme jednu trvalou věc, která prostě „změnila stav“.

8. **Architektura méně náchylná k hypnóze pojmenování.**

    V systémech název často vytváří falešnou substanci: `User`, `Agent`,
    `Passport`, `Connector`, `Account`. Procesuální otázka zní: „jaké procesy a
    vztahy tento název pouze lokálně zkracuje?“, a bezprostředně po ní: „jakou
    práci tento název zde vykonává?“. Pokud žádnou, problém, který začínáme
    řešit, pravděpodobně vznikl teprve s jeho zavedením.

9. **Spolupodmíněný důkaz místo jediného svědka.**

    Může-li jev záviset na souběhu mnoha spolupůsobících podmínek, bývá užitečné
    budovat svědectví o něm ze sbíhavosti mnoha signálů. Jediný podpis, štítek či
    zdroj jsou jen zřídka důkazem samy o sobě; jistota může růst se sbíhavostí
    nezávislých indicií (atestace, reputace, korelace událostí), nikoli s autoritou
    jediného nosiče.

    Vynořování jevu ze souhry mnoha podmínek, kdy jev nelze na jeho vlastní vrstvě
    popsat výhradně jazykem nižší vrstvy bez ztráty podstatných vztahů, se obvykle
    nazývá **emergence** (srov. emergentismus, postulát 4). Tento pojem používáme v
    epistemickém a operačním smyslu: popis nižší vrstvy může být ve svém rozsahu
    správný a zároveň nedostatečný pro otázky a kontrakty vrstvy vyšší. To
    nerozhoduje o metafyzické neredukovatelnosti jevu.

    Označení vlastnosti za emergentní ještě nevysvětluje podmínky jejího vzniku
    ani nedokazuje, že se objeví po zvětšení měřítka systému. **„Vynořuje se“
    otevírá otázku podmínek; nenahrazuje odpověď.**

    **Konsilience** (Whewell – shoda nezávislých indukcí) a triangulace náleží k jiné
    ose: jsou poznávacími strategiemi, nikoli vlastnostmi samotného jevu. Potvrzení z
    více zdrojů nevyplývá z emergence logicky, ale je užitečným epistemickým
    bezpečnostním prvkem tehdy, když tvrzení závisí na mnoha podmínkách nebo má
    vyvolat závažný účinek.

10. **Práh vrstvy vykazuje ztrátu a získanou schopnost jednat.**

    Kandidát na nové *stratum* by měl pojmenovat podmínku stabilizace, reduktor,
    ztracená rozlišení, nový invariant, gramatiku operací, získanou možnost jednat
    a typický způsob selhání v důsledku reifikace. Pokud nevzniká nový kontrakt ani
    rodina operací, jde spíše o projekci nebo pohled na existující vrstvu než o vrstvu
    novou. Náhodný implementační mechanismus se díky tomu nestává sémantikou domény
    a abstrakce si uchovává paměť o tom, co získala za cenu utrpěné ztráty.

Uvědomujeme si, že máme sklon předčasně vázat jevy do uzavřených podob, a s tímto
vědomím můžeme budovat systémy, které se přizpůsobují této vlastnosti našich
organismů a poznávacích aparátů. Jednou z praktických metod je stratifikace. Každá
vrstva abstrahuje z konkrét nižší vrstvy vlastnosti relevantní pro svůj kontrakt,
dává vzniklé projekci název a hranice a poté ji zpřístupňuje jako nové konkrétum
vrstvě vyšší. Ve výše popsaném smyslu „konkrétum“ označuje roli vzhledem k vrstvě,
nikoli větší skutečnost, předmětnost ani pravdivost.

Takové navrhování omezuje riziko náhodné reifikace: věci vznikají tam, kde jsou
potřeba, a pouze v rozsahu a tvaru, za které má dané *stratum* nést
odpovědnost. Takto vytvářené vrstvy abstrakce jsou tedy poznávacím i technickým
kontextem. Umožňují nemyslet na všechny závislosti najednou. Není to únik před
složitostí, ale poctivé porcování složitosti tak, aby člověk mohl systém chápat,
testovat, auditovat a měnit bez trhání celku nebo náhodného ztuhnutí abstrakcí.

Na sociotechnické škále se tatáž chyba někdy nazývá *reverse adaptation* (Langdon
Winner, *Autonomous Technology*): cíle a formy lidského jednání se přizpůsobují omezením
nástroje, jako by tato omezení byla povahou domény. Tentýž vzorec vidíme i mimo
komunikaci: doménová logika ztuhlá v názvech tříd a rozhraní (kód jako de facto relační
databáze v některých objektově orientovaných jazycích), prefabrikovaná sídliště
vynucující nízké soukromí, hvězdicová topologie sítě.
Je to náhodná reifikace rozprostřená přes médium, ekonomiku a návyk – nikoli selhání
jediné vrstvy, nýbrž ztuhnutí celého vrstvení. Vědomě udržovaná stratifikace působí
opačně: znovu zkapalňuje to, co reverse adaptation stačila ztužit.

#### Jsem jen záznam v personální databázi

Zaměstnanec přichází na personální oddělení. Už několik týdnů bere směny za
nepřítomného kolegu a potřebuje pomoc. Personalistka otevře jeho kartu.
V posledním ročním hodnocení stojí, že pracovní zátěž zvládá dobře. Formulář jí
umožňuje hodnocení upravit. Zaměstnanec chce probrat, kdo vezme příští směnu.
Odchází bez odpovědi. Později řekne kolegovi: "Naštvalo mě to. Přišel jsem za
nimi s problémem a oni viděli jen moje roční hodnocení."

Hněv tu slouží jako **telemetrie v první osobě**. Zaměstnanec cítí, že při
rozhovoru zůstalo stranou něco pro něj důležitého. Jeho slova tomu dávají
konkrétní podobu. Přišel požádat o pomoc s příští směnou a celou dobu se mluvilo
o tom, jak loni hodnotili jeho práci.

Zde se ukazuje **hranice vrstvy jako hranice smyslu**. Z karty lze vyčíst, jaké
hodnocení dostal. Otázka "Kdo mě může v pátek vystřídat?" dává smysl lidem,
kteří si práci rozdělují, přestože pro ni ve formuláři chybí kolonka. Ke
**krádeži ontologie** dochází ve chvíli, kdy organizace považuje zápis v kartě
za vše, co může o situaci zaměstnance vědět. Praktickým důsledkem je *reverse
adaptation*. Časem už i člověk, za kterým může zaměstnanec přijít a vlastními
slovy mu říct, co ho trápí, dokáže nabídnout jen úpravu hodnocení.

<span id="inference-k-architekture"></span>

#### Příklad použití v architektuře

Následující mapa **kontraktů a hran** spojuje vybrané akty určení s operacemi
softwaru. Ilustruje funkční podobnosti, nikoli zobrazení jedna ku jedné,
povinnou posloupnost zpracování nebo odvození komponent z genealogie zkušenosti.
Každé použití si uchovává vlastní kontrakt a rozsah zdůvodnění.

| stav (*co?*) | akt (*jak*) | vrstva/operace Orbiplexu |
|---|---|---|
| fenomén | jevení se | surový signál na hraně (před přijetím) |
| podoba / něco | rozlišování, vydělení | Sensorium: candidate → admitted `sensorium-observation.v1` (id, ttl, metadata přijetí) |
| znak | odkazování | `artifact-object-pointer.v1` / refs – něco začíná *ukazovat* |
| význam | zvýznamnění | vybraný operační smysl: `classification.v1` váže klasifikaci soukromí a podmínky toku dat, nikoli plnost jejich významu |
| pojem | zobecnění | schéma / taxonomie (schema-gate, `taxonomy/id`) |
| předmět | instancování | intencionální objekt domény: `corpus-reasoning-query`, `RoomSubject` |
| objekt | objektivizace | trvalý fakt zápisu pozorování nebo deklarace do Memaria, *facts-before-effects*; zápis nepotvrzuje pravdivost obsahu |
| věc | zvěcnění | federačně sdílený záznam: Agora topic-addressed record, tier Public, `federation-root` |

Tento příklad pomáhá určit hranice, na nichž jsou potřebné validační brány
a explicitní pravidla překladu. Ne každá cesta prochází všemi uvedenými operacemi
nebo v tomto pořadí. Tabulka také nepotvrzuje stav nasazení; vynucování jednotlivých
hranic vyžaduje důkazy v kontraktech a implementaci.

Všimněme si, že směr této osy je rostoucí provázanost, nikoli rostoucí pravdivost:
federačně sdílený záznam uzavírá uvedený příklad aktů určení, nestává se však
zdrojem pravdy, jemuž by se nižší vrstvy měly přizpůsobovat.

#### Nejbližší koncepce informační architektury

Pro čtenáře, kteří chtějí výše uvedené důsledky pro systém zpracování informací zasadit do
známé krajiny systémového inženýrství:

**Vrstvený návrh / stratified design** (Abelson, Sussman) – systém je uspořádáním
následných vrstev abstrakce, v nichž má každá vrstva vlastní jazyk, primitiva a způsoby
skládání. Náš přístup sdílí tento důraz na vrstvenost, ale zdůrazňuje rozsah
zdůvodnění: hranice smyslu závisejí také na otázce a kontraktu přechodu. Vyšší vrstva
by neměla krást ontologii nižší a nižší by neměla předstírat, že vysvětluje celý
smysl vrstvy vyšší.

**Domain-Driven Design a bounded contexts** (Evans, Fowler) – model má lokální rozsah
platnosti a tytéž pojmy mohou v různých kontextech znamenat něco jiného. Přístup
DIA/Orbiplex tuto intuici rozvíjí šíře: identifikátory, typy, role agentů, fakta, události a
oprávnění získávají smysl teprve uvnitř určeného kontraktu vrstvy. Význam není globální
substancí, nýbrž lokálním vztahem užívání, odpovědnosti a interpretace.

**Kontraktový, behaviorální a capability-based návrh** (Meyer, Liskov/Wing, Miller, Hewitt) –
komponent není definován názvem, třídou ani deklarovanou esencí, nýbrž chováním, závazky,
podmínkami užití a skutečnými oprávněními. Náš přístup sdílí tuto orientaci na kontrakty,
role a schopnosti jednat, ale kontrakt nepojímá jako konečnou definici bytí, nýbrž jako
lokální akt kontraktového vymezení: říká, co v dané operaci uznáváme za dostatečně určené.

**Paradigma prostorové a časové komponovatelnosti** (Shi, Zhang, Cui) – dynamická
kompozice má dvě ortogonální osy. Prostorová osa se týká explicitního deklarování
závislostí a reakce na jejich vznik, změnu a ztrátu; časová osa se týká odstraňování nebo
nahrazování komponent spolu s korektním vypořádáním účinků, které vyvolaly. Přístup
Orbiplexu sdílí tento důraz na explicitní kontext, závislosti a životní cyklus, avšak
pojem reverzibility zužuje: imperativně lze vracet pouze účinky nad typovanými lokálními
zdroji. Trvalé, externí a federační účinky zanechávají historii a napravují se
prostřednictvím transakce, stažení, nahrazení nebo kompenzace. Komponovatelnost tedy
neznamená vymazání minulosti, nýbrž zachování pravdivé sémantiky přechodů mezi vrstvami
a komponentami.

**Event sourcing, logy faktů a neměnné architektury** (Fowler, Young) – stav systému není
jednou substancí mutovanou na místě, nýbrž projekcí historie událostí. Přístup Orbiplexu
sdílí tuto nedůvěru vůči magické mutaci: je lepší zapisovat stopy procesu než předstírat
přímý přístup ke „skutečnému stavu věcí“. Append-only fakta umožňují audit, rekonstrukci,
temporální dotazy a korekci bez vymazávání historie.

Žádná z těchto tradic není totožná s naším přístupem. Nejblíže mu je k jejich průsečíku:
vrstvený návrh, *bounded contexts*, behaviorální kontrakty, object-capabilities, model
aktorů, prostorová a časová komponovatelnost a *event sourcing*. Vlastní akcent
Orbiplexu spočívá v tom, že tyto techniky jsou podřízeny jedné disciplíně: věci vznikají
teprve tam, kde za ně konkrétní vrstva přebírá odpovědnost. Identifikátor je úchyt,
nikoli esence; typ je lokální kontrakt, nikoli metafyzika; událost je stopa procesu,
nikoli absolutní pravda; modul je role v toku, nikoli substance.

### Ekonomie

Ontologie pomáhá rozpoznávat skryté předpoklady modelů hospodaření, jejich hranice
a riziko reifikace. Volba ekonomického modelu navíc vyžaduje explicitní hodnoty:
v Orbiplexu přijímáme ochranu aktérství osob, vzájemnost, subsidiaritu a právo odejít.
Tyto předpoklady spolu s kontextem jednání podporují zvolenou syntézu, neurčují však
jediný hospodářský řád.

Samostatný dokument [Ekonomika aktérské vzájemnosti](ECONOMY-OF-AGENTIC-MUTUALITY.cs.md)
rozvíjí tyto vztahy a rozlišuje filosofické inspirace, přijaté hodnoty, návrhové
hypotézy a závazná ústavní rozhodnutí. Doplněk objasňuje jejich smysl, neustavuje
nová práva ani povinnosti.
