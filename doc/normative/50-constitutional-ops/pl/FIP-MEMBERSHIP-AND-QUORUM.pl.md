# Federacja Izb Pieczęciowych - członkostwo i quorum

## Status dokumentu

| Pole | Wartość |
| :--- | :--- |
| `policy-id` | `DIA-FIP-QUORUM-001` |
| `typ` | Ustawa wykonawcza / członkostwo i quorum |
| `wersja` | 0.1.0-draft |
| `data` | 2026-03-12 |

---

## 1. Cel dokumentu

Niniejszy dokument definiuje minimalne zasady członkostwa, aktywności i quorum
w Federacji Izb Pieczęciowych (`FIP`), tak aby tor odpieczętowania nie opierał
się na pojedynczym organie ani przypadkowej grupie jurysdykcyjnie bliskich izb.

---

## 2. Relacja do ogólnej federacji

`FIP` jest federacją szczególnego celu. Nie zastępuje ogólnych reguł federacji z
`FEDERATION-MEMBERSHIP-AND-QUORUM.pl.md`, lecz nakłada dodatkowe wymogi na organy,
które chcą uczestniczyć w odpieczętowaniu `U2-U3`.

Jeżeli zachodzi kolizja, dla `FIP` pierwszeństwo mają wymogi ostrzejsze.

---

## 3. Statusy izb

Izba może mieć status:

- `candidate`,

- `active`,

- `restricted`,

- `suspended`,

- `retired`.

### 3.1. `candidate`

Izba przechodzi screening, nie bierze udziału w quorum `U3`, może brać udział
obserwacyjny albo testowy.

### 3.2. `active`

Izba spełnia wymogi aktywności, różnorodności jurysdykcyjnej i bezpieczeństwa.
Może brać udział w quorum `U2-U3`.

### 3.3. `restricted`

Izba działa, ale ma czasowo zawężone kompetencje, np. tylko do `U2` albo bez prawa
bycia izbą prowadzącą.

### 3.4. `suspended`

Izba jest czasowo wyłączona z quorum z powodu konfliktu interesów, odwetu,
podejrzenia przejęcia albo utraty zdolności operacyjnej.

### 3.5. `retired`

Izba została wycofana z federacji; nie bierze udziału w nowych sprawach, ale może
pozostawać stroną audytu spraw wcześniejszych.

---

## 4. Minimalne warunki statusu `active`

1. co najmniej `min_members = 3` kwalifikowanych członków izby,

2. każdy z nich ma `IAL4`,

3. izba ma jurysdykcyjne umocowanie IRL albo porównywalny kontrakt prawny,

4. izba utrzymuje bezpieczny kanał przyjmowania spraw i depozyt udziałów sekretu,

5. izba przechodzi okresowy audyt proceduralny,

6. izba nie jest pod dominującą kontrolą jednego podmiotu, który kontroluje też
    inne izby w danym quorum.

---

## 5. Quorum

### 5.1. Dla `U2`

Domyślne quorum wynosi `2 z 3` izb `active` albo `restricted` uprawnionych do
`U2`. Izby zatwierdzające decyzję muszą spełnić oba poniższe warunki.

- Co najmniej jedna izba pochodzi spoza federacji wnioskodawcy.

- Co najmniej jedna izba pochodzi spoza jurysdykcji strony objętej sprawą.

### 5.2. Dla `U3`

Domyślne quorum wynosi `3 z 5` izb `active`. Izby zatwierdzające MUSZĄ
reprezentować co najmniej trzy jurysdykcje i co najmniej dwie federacje.
Żadna organizacja nie może kontrolować więcej niż jednej z tych izb.

### 5.3. Tryb awaryjny

Jeżeli nie da się zbudować quorum `3 z 5`, dopuszczalny jest tryb awaryjny `3 z 4`,
ale tylko gdy:

- jedna lub więcej izb ma status `suspended` z powodu odwetu, awarii albo siły
  wyższej,

- zachowane są wszystkie wymogi pkt 5.2 dotyczące jurysdykcji, federacji
  i niezależności kontroli,

- decyzja jest automatycznie oznaczona do rewizji ex post.

### 5.4. Faktyczna kontrola nad udziałami

Quorum decyzyjne i faktyczną zdolność otwarcia dowodu sprawdza się osobno.
Przed uruchomieniem, po zmianie pieczy i przed ujawnieniem należy sprawdzić,
kto kontroluje udziały, dostęp administracyjny, kopie zapasowe i odzyskiwanie.
Każdy zbiór zdolny odtworzyć chronione powiązanie MUSI spełniać właściwe
wymogi niezależności i różnorodności, również w trybie awaryjnym. Żaden
operator ani żadne państwo nie może samodzielnie kontrolować wystarczającego
zbioru. Nieustalona kontrola lub słabsza ścieżka odzyskiwania blokuje otwarcie.

Należy wskazać, które ograniczenia wymusza mechanizm, a które zależą od
zweryfikowanych ustaleń organizacyjnych. Same różne klucze, siedziby lub
jurysdykcje podpisujących nie dowodzą niezależności ani nie gwarantują
odporności na przymus. Należy ocenić, czy jeden organ może wywrzeć przymus
na kilka urzędów, w tym na operatorów spoza izb. Ryzyko to odnotowuje się
osobno od możliwości odtworzenia sekretu z udziałów. Ocena nie daje izbom
dostępu do zapisów innych urzędów ani nowych uprawnień do otwierania lub
ujawniania dowodów. Wydanie danych pod przymusem wymaga niezależnej kontroli
według [protokołu ujawniania nadużyć](ABUSE-DISCLOSURE-PROTOCOL.pl.md).

### 5.5. Niezależne odwołanie

Przed pierwotną decyzją należy sprawdzić, czy odwołanie może rozpoznać
inne uprawnione quorum z zachowaniem tych samych gwarancji i wyłączeniem izb
uczestniczących w pierwotnej decyzji oraz kontrolujących je organizacji.
Trzeba uwzględnić zastępstwa spoza pierwotnej puli. Jeżeli wszystkich izb
jest pięć, po decyzji trzech zabraknie izb do niezależnego rozpatrzenia
odwołania przez kolejne trzy. Bez rezerwy należy wstrzymać ujawnienie
i zachować możliwość odwracalnej ochrony.

---

## 6. Migawka składu i konfliktów

1. Każda sprawa `U2-U3` MUSI mieć `fip_snapshot_id`.

2. Migawka składu MUSI zamrażać listę izb kwalifikowalnych na moment budowy quorum.

3. Izba objęta konfliktem interesów jest wyłączana ze sprawy, ale nie traci przez
    to automatycznie statusu `active` globalnie.

4. Należy zapisać odniesienia o ograniczonej dostępności do oceny kontroli
    i rezerwy odwoławczej. Obie trzeba ponownie sprawdzić przed użyciem.
    Zastępstwo lub odwołanie wymaga nowej migawki powiązanej z poprzednią.
    Migawka nie może zawierać udziałów sekretu.

---

## 7. Minimalny model danych

```yaml
fip_chamber_record:
  chamber_id: "[identyfikator izby]"
  status: "[candidate | active | restricted | suspended | retired]"
  federation_ref: "[identyfikator federacji]"
  jurisdiction_ref: "[identyfikator jurysdykcji]"
  qualified_member_refs:
    - "[identyfikator członka IAL4]"
  capabilities:
    can_lead_u2: true
    can_lead_u3: true
    can_hold_secret_share: true
  last_audit_at: "[ISO 8601]"
  suspension_reason: null
```

```yaml
fip_snapshot:
  fip_snapshot_id: "[identyfikator migawki]"
  case_ref: "[case_id]"
  prior_snapshot_id: "[fip_snapshot_id | null]"
  custody_assessment_ref: "[ocena o ograniczonej dostępności]"
  appeal_reserve_ref: "[plan niezależnego quorum]"
  eligible_chambers:
    - "[chamber_id]"
  excluded_chambers:
    - chamber_id: "[identyfikator]"
      reason: "[COI | suspended | unreachable]"
  created_at: "[ISO 8601]"
```

---

## 8. Relacje do innych dokumentów

- `IDENTITY-UNSEALING-BOARD.pl.md` definiuje rolę `FIP` i progi `U2-U3`.

- `ROLE-TO-IAL-MATRIX.pl.md` definiuje minimalny `IAL4` dla członków izb.

- `FEDERATION-MEMBERSHIP-AND-QUORUM.pl.md` pozostaje aktem ogólnym dla federacji,
  ale `FIP` jest jego wyspecjalizowanym zaostrzeniem.
