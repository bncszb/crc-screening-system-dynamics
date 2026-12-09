# Alapfogalmak

A rendszerdinamikai modell azt írja le, hogyan változnak mennyiségek az
időben, és mi okozza a változást. Négyféle elemből épül fel.

## Készlet (stock)

Olyan mennyiség, amely felhalmozódik, és egy adott pillanatban megszámolható.
Csak az áramlásokon keresztül változik.

> **Példa:** a *Kolonoszkópos várólista* azoknak a száma, akik pozitív
> FIT-teszt után kolonoszkópiára várnak. Kezdőértéke 5 000 fő.

A diagramon: kék téglalap.

## Áramlás (flow)

Egy készlet növekedésének vagy csökkenésének üteme, időegységre vetítve.

> **Példa:** a *Pozitív FIT-beutalók* (fő/év) a várólistát növelik, a
> *Kolonoszkópiák* (fő/év) csökkentik.

A diagramon: zöld ellipszis, vastag nyíllal a készlethez kötve.

A készlet változása mindig a beáramlások és a kiáramlások különbsége:

```
várólista változása = Pozitív FIT-beutalók − Kolonoszkópiák
```

A szimuláció ezt kis időlépésekben összegzi (Euler-módszer):

```
készlet(t + Δt) = készlet(t) + Δt × (beáramlás − kiáramlás)
```

> **Számpélda:** az első időpontban 22 680 beutaló és 20 000 kolonoszkópia
> jut egy évre, a nettó áramlás tehát 2 680 fő/év. Egy 0,125 éves lépés alatt
> a várólista 0,125 × 2 680 = 335 fővel nő: 5 000-ről 5 335-re.

## Segédváltozó (auxiliary)

Más változókból számolt érték, amely nem halmozódik fel: minden pillanatban
újra kiszámolható.

> **Példa:** *Várakozási idő* = *Kolonoszkópos várólista* / *Kolonoszkópos
> kapacitás*. 5 000 fő és évi 20 000 vizsgálat esetén 0,25 év, azaz három
> hónap.

A diagramon: sárga ellipszis.

## Paraméter (parameter)

Állandónak tekintett feltevés vagy bemenő adat. Ezeket változtatjuk
forgatókönyvekben, és ezeket illesztjük kalibráláskor.

> **Példa:** *Célpopuláció* (2 700 000 fő), *FIT-pozitivitási arány* (0,07),
> *Kolonoszkópos kapacitás* (20 000 fő/év).

A diagramon: szürke hatszög.

## Mértékegységek

Minden változónak van mértékegysége, és az egyenletek két oldalán ezeknek meg
kell egyezniük. Ez az egyik legegyszerűbb hibakeresési eszköz.

> **Példa:** *Szűrés* = *Célpopuláció* × *Részvételi arány*
> → fő × 1/év = fő/év. Ha a részvételi arányt évi értékként adjuk meg, a szűrés
> is évi érték lesz.

A dimenzió nélküli mennyiségek (arányok, indexek) egysége `dmnl`.

## Hogyan döntsük el, mi micsoda?

- Megszámolható egy pillanatfelvételen, és emlékszik a múltjára? → **készlet**
- Időegységenkénti ütem, amely egy készletet változtat? → **áramlás**
- Más értékekből most kiszámolható? → **segédváltozó**
- Kívülről adott feltevés? → **paraméter**

A *Szűrt lakosság* készlet, mert az elvégzett szűrések felhalmozódnak benne;
a *Részvételi arány* segédváltozó, mert minden pillanatban újraszámolható.
