# Rajzolási útmutató

> **Javaslat, nem szabály.** Ez az útmutató azt írja le, hogyan érdemes
> rajzolni, hogy a diagram egyértelmű legyen, és a szimulációs modellbe
> fordítás kevés kérdéssel menjen. Ha valamit másképp rajzolsz, az sem baj:
> ami nem egyértelmű, arra a fordítás rákérdez, és semmit nem talál ki
> magától.

A fogalmak (készlet, áramlás, hurok, polaritás) magyarázata a
[tudásbázisban](tudasbazis/README.md) van.

## 1. Elemek

| Típus | Alak és szín | Mire való |
|---|---|---|
| Készlet | kék téglalap | felhalmozódó mennyiség, pl. várólista |
| Áramlás | zöld ellipszis | egy készlet változási üteme, pl. beutalások |
| Segédváltozó | sárga ellipszis | más értékekből számolt érték, pl. várakozási idő |
| Paraméter | szürke hatszög | állandó feltevés vagy adat, pl. kapacitás |

## 2. Az elem felirata

Soronként, ebben a sorrendben:

1. **Név:** egyedi, és pontosan így szerepel majd az egyenletekben.
2. **Típus:** *Készlet*, *Áramlás*, *Segédváltozó* vagy *Paraméter*.
3. **Érték vagy egyenlet**, mértékegységgel:
   - készletnél a kezdőérték, és ha szeretnéd, a változás;
   - áramlásnál és segédváltozónál az egyenlet, `=` jellel kezdve;
   - paraméternél az érték.

Példák (a táblázat egy-egy oszlopa egy elem felirata, soronként):

| Készlet | Áramlás | Paraméter |
|---|---|---|
| Várólista | Beutalások | Kapacitás |
| Készlet | Áramlás | Paraméter |
| kezdőérték 200 fő | = Szűrés × Pozitivitási arány | 80 fő/hó |
| változás = Beutalások − Vizsgálatok | | |

Tippek:

- Az egyenletben a többi elemre a **pontos nevükkel** hivatkozz.
- Magyar számformátum rendben van: `0,15`, `2 700 000`.
- Hosszú egyenletnél kisebb betűméret és nagyobb doboz segít.

## 3. Nyilak

**Anyagáramlás:** vastag nyíl (vonalvastagság legalább 3) egy áramlás és egy
készlet között.

- Beáramlás: az áramlásból a készletbe (*Beutalások → Várólista*).
- Kiáramlás: a készletből az áramlásba (*Várólista → Vizsgálatok*).

**Hatás:** vékony nyíl, és rajta a polaritás: `+`, `-`, vagy `?`, ha még nem
tudjuk.

- Írhatod a nyílra vagy külön címkébe a nyíl mellé.
- Minden nyíl két végét **kösd hozzá** egy-egy elemhez: a szabadon lógó
  nyilat a fordítás nem tudja értelmezni.

**Egyezés az egyenlettel:** ami szerepel egy elem egyenletében, abból jöjjön
nyíl az elembe, és ami nyíl bejön, az szerepeljen az egyenletben. Ha egy
elemnek több bemenete van, az egyenlet mondja meg, hogyan hatnak együtt
(összeadódnak, szorzódnak stb.); a nyilakból ez nem derül ki.

## 4. Szövegdobozok

Bármi, ami nincs nyíllal elemhez kötve, megjegyzésnek számít. Jó helyük van
itt:

- **Szimulációs beállítások:** időegység, kezdő- és záróidő, időlépés. Például:
  *„Szimuláció a 0. és a 10. év között, 0,125 éves időlépéssel.”*
- **Hurokcímkék:** *R1 – Ajánlás*, *B1 – Torlódás*, a hurok közepén.
- **Feltevések, források,** nyitott kérdések.

Egy adat csak egy helyen szerepeljen: ha egy érték az elem feliratában van,
ne ismételd meg a megjegyzésben, mert az egyik idővel elavul.

## 5. Közös szerkesztés

- A diagramot a Google Drive-on közösen szerkesztjük; ne készíts belőle
  másolatot (első megnyitás:
  [a projekt lépései](tudasbazis/projekt-lepesei.md)).
- A fájl maradjon tömörítetlen (draw.io: *File → Properties*, a *Compressed*
  jelölőnégyzet kikapcsolva), különben a fordítás nem tudja olvasni.
- Késleltetést (például „6 hónap múlva hat”) írj az egyenletbe vagy a nyílra
  szövegként; a fordítás rákérdez a pontos formájára.

## 6. Mikor futtatható a modell?

A fordítás akkor megy kérdés nélkül, ha:

- minden készletnek van kezdőértéke és mértékegysége;
- minden áramlásnak és segédváltozónak van egyenlete;
- minden paraméternek van értéke;
- a nyilak egyeznek az egyenletekkel, és van polaritásuk;
- van szövegdoboz a szimulációs beállításokkal.

Ha valami hiányzik, a fordítás felsorolja, javaslatot tesz, és megvárja a
döntést. A jóváhagyott feltevések megjelölve kerülnek a modellbe.
