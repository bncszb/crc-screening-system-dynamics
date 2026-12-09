# Alapfogalmak

A rendszerdinamikai modell azt írja le, hogyan változnak mennyiségek az
időben, és mi okozza a változást. Négyféle elemből épül fel. A példák a
[példamodellből](README.md#a-példamodell) valók.

```mermaid
flowchart LR
  beutalasok(["Beutalások<br>100 fő/hó"]) ==> varolista["Várólista<br>200 fő"] ==> vizsgalatok(["Vizsgálatok<br>80 fő/hó"])
  kapacitas@{ shape: hex, label: "Kapacitás<br>80 fő/hó" } --> vizsgalatok
  varolista --> ido("Várakozási idő<br>2,5 hónap")
  kapacitas --> ido

  classDef stock fill:#dae8fc,stroke:#6c8ebf
  classDef flow fill:#d5e8d4,stroke:#82b366
  classDef aux fill:#fff2cc,stroke:#d6b656
  classDef param fill:#f5f5f5,stroke:#666666
  class varolista stock
  class beutalasok,vizsgalatok flow
  class ido aux
  class kapacitas param
```

## Készlet (stock)

Olyan mennyiség, amely felhalmozódik, és egy adott pillanatban megszámolható.
Csak az áramlásokon keresztül változik.

> **Példa:** a *Várólista* azoknak a száma, akik pozitív szűrőteszt után
> kolonoszkópiára várnak. Kezdetben 200 fő.

A diagramon: kék téglalap.

## Áramlás (flow)

Egy készlet növekedésének vagy csökkenésének üteme, időegységre vetítve.

> **Példa:** a *Beutalások* (100 fő/hó) a várólistát növelik, a *Vizsgálatok*
> (80 fő/hó) csökkentik.

A diagramon: zöld, vastag nyíllal a készlethez kötve.

A készlet változása mindig a beáramlások és a kiáramlások különbsége:

```
várólista változása = Beutalások − Vizsgálatok
```

A szimuláció ezt kis időlépésekben összegzi (Euler-módszer):

```
készlet(t + Δt) = készlet(t) + Δt × (beáramlás − kiáramlás)
```

> **Számpélda:** a nettó áramlás 100 − 80 = 20 fő/hó. Egy negyedhónapos
> lépés alatt (Δt = 0,25 hó) a várólista 0,25 × 20 = 5 fővel nő: 200-ról
> 205-re.

## Segédváltozó (auxiliary)

Más változókból számolt érték, amely nem halmozódik fel: minden pillanatban
újra kiszámolható.

> **Példa:** *Várakozási idő* = *Várólista* / *Kapacitás* = 200 fő / 80 fő/hó
> = 2,5 hónap.

A diagramon: sárga.

## Paraméter (parameter)

Állandónak tekintett feltevés vagy bemenő adat. Ezeket változtatjuk
forgatókönyvekben, és ezeket illesztjük kalibráláskor.

> **Példa:** *Kapacitás* (80 vizsgálat havonta), *Célcsoport* (50 000 fő),
> *Pozitivitási arány* (5%).

A diagramon: szürke hatszög.

## Mértékegységek

Minden változónak van mértékegysége, és az egyenletek két oldalán ezeknek meg
kell egyezniük. Ez az egyik legegyszerűbb hibakeresési eszköz.

> **Példa:** *Szűrés* = *Célcsoport* × *Részvételi arány*
> → 50 000 fő × 0,04 1/hó = 2 000 fő/hó. Ha a részvételi arány havi érték,
> a szűrés is havi érték lesz.

A dimenzió nélküli mennyiségek (arányok, indexek) egysége `dmnl`.

## Hogyan döntsük el, mi micsoda?

- Megszámolható egy pillanatfelvételen, és emlékszik a múltjára? → **készlet**
- Időegységenkénti ütem, amely egy készletet változtat? → **áramlás**
- Más értékekből most kiszámolható? → **segédváltozó**
- Kívülről adott feltevés? → **paraméter**

A *Szűrtek* készlet, mert a részvevők felhalmozódnak benne (és a *Lejárat*
révén távoznak); a *Részvételi arány* segédváltozó, mert minden pillanatban
újraszámolható.
