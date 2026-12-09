# Visszacsatolási hurkok

Egy rendszer viselkedését főként a visszacsatolási hurkai határozzák meg:
olyan ok-okozati körök, amelyekben egy változás végül visszahat önmagára. A
példák a [példamodellből](README.md#a-példamodell) valók, amelyben három hurok
van.

## Polaritás

Egy kapcsolat polaritása azt mondja meg, merre mozdul a cél, ha a forrás nő,
**minden más változatlansága mellett**.

- **+ (pozitív):** a forrás növekedése növeli a célt.
  *Szűrés → Beutalások*: több teszt, több pozitív eredmény.
- **− (negatív):** a forrás növekedése csökkenti a célt.
  *Várakozási idő → Részvételi arány*: hosszabb várakozás, kevesebb résztvevő.

A polaritás csak az irányt adja meg, az erősséget nem. Azt az egyenlet
határozza meg.

Készletnél a beáramlás pozitív, a kiáramlás negatív hatású: a *Lejárat*
csökkenti a *Szűrtek* számát.

## Erősítő hurok (R, reinforcing)

A változást felerősíti: a növekedés további növekedést, a csökkenés további
csökkenést okoz.

```mermaid
flowchart LR
  szures(["Szűrés"]) -->|+| szurtek["Szűrtek"] -->|+| ajanlas("Ajánlás hatása") -->|+| reszvetel("Részvételi arány") -->|+| szures
  classDef stock fill:#dae8fc,stroke:#6c8ebf
  classDef flow fill:#d5e8d4,stroke:#82b366
  classDef aux fill:#fff2cc,stroke:#d6b656
  class szurtek stock
  class szures flow
  class ajanlas,reszvetel aux
```

> **R1 – Ajánlás:** minél többen vettek részt, annál többen ajánlják
> ismerőseiknek, így annál többen mennek el.

Erősítő hurok okozhat gyors növekedést, de összeomlást is, ha fordítva indul
be (például ha rossz tapasztalatok terjednek).

## Kiegyenlítő hurok (B, balancing)

A változással szemben hat, egy határ vagy cél felé tereli a rendszert.

```mermaid
flowchart LR
  szures(["Szűrés"]) -->|+| beutalasok(["Beutalások"]) -->|+| varolista["Várólista"] -->|+| ido("Várakozási idő") -->|−| reszvetel("Részvételi arány") -->|+| szures
  classDef stock fill:#dae8fc,stroke:#6c8ebf
  classDef flow fill:#d5e8d4,stroke:#82b366
  classDef aux fill:#fff2cc,stroke:#d6b656
  class varolista stock
  class szures,beutalasok flow
  class reszvetel,ido aux
```

> **B1 – Torlódás:** több szűrés hosszabb várólistát okoz, a hosszú várakozás
> pedig visszafogja a részvételt.

```mermaid
flowchart LR
  szurtek["Szűrtek"] -->|+| lejarat(["Lejárat"]) -->|−| szurtek
  classDef stock fill:#dae8fc,stroke:#6c8ebf
  classDef flow fill:#d5e8d4,stroke:#82b366
  classDef aux fill:#fff2cc,stroke:#d6b656
  class szurtek stock
  class lejarat flow
```

> **B2 – Lejárat:** minél több a szűrt, annál többnél jár le két év után a
> szűrés. Ez a hurok a *Szűrtek* számát egy egyensúlyi szint felé húzza.

## Melyik fajta egy hurok?

Számoljuk meg a hurokban a negatív kapcsolatokat:

- páros szám (a nulla is) → **erősítő (R)**
- páratlan szám → **kiegyenlítő (B)**

R1-ben nincs negatív kapcsolat, tehát erősítő. B1-ben és B2-ben egy-egy van,
tehát kiegyenlítők.

## Késleltetés

Az okok és a hatások között gyakran idő telik el. A késleltetés miatt a
rendszer túllőhet a célon vagy ingadozhat.

> **Példa:** a várólista maga is késleltetés: a pozitív teszt és a vizsgálat
> között 2,5 hónap telik el. Hasonlóan, az ajánlás hatása sem jelentkezik
> azonnal; a példamodell ezt egyszerűsítve kihagyja.

## Hurokdominancia

Egyszerre több hurok működik, és az időben változhat, melyik az erősebb.

> **Példa:** amíg a várólista rövid, R1 dominál, és a részvétel nő. Ahogy a
> várólista hosszabbodik, B1 egyre erősebb, és a részvétel megáll vagy
> visszaesik. Ha a kapacitás nő, B1 gyengül, és R1 újra túlsúlyba kerül.

## Miért fontos ez a beavatkozásoknál?

- **Erősítő hurok elindítása:** egy egyszeri ráfordítás (kampány, háziorvosi
  képzés) tartós hatású lehet, ha utána egy elég erős erősítő hurok viszi
  tovább a változást. Ha a hurok gyenge, a hatás elhal.
- **Kiegyenlítő hurok lazítása:** ha egy korlát fogja vissza a rendszert
  (például a kapacitás), annak bővítése többet ér, mint a kereslet további
  növelése.

Hogy egy hurok elég erős-e, azt a [kalibrálás](kalibralas-es-elemzes.md)
mondja meg.
