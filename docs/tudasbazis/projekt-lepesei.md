# A projekt lépései

A modell nem egy lépésben készül el: a diagramtól az elemzésig több
szakaszon megy végig, és közben gyakran vissza kell lépni.

```mermaid
flowchart TD
  megosztas["1. A diagram megosztása"] --> rajzolas["2. Közös modellrajzolás"]
  rajzolas --> adatok["3. Adatgyűjtés"]
  adatok --> forditas["4. A szimulációs modell elkészítése"]
  forditas --> ellenorzes["5. A fordítás ellenőrzése"]
  ellenorzes --> kalibralas["6. Kalibrálás"]
  kalibralas --> hurkok["7. Erős erősítő hurkok keresése"]
  ellenorzes -. eltérés .-> rajzolas
  kalibralas -. nem illeszkedik .-> rajzolas
  hurkok -. új hurok ötlete .-> rajzolas

  classDef step fill:#dae8fc,stroke:#6c8ebf
  class megosztas,rajzolas,adatok,forditas,ellenorzes,kalibralas,hurkok step
```

## 1. A diagram megosztása

A modell diagramja egy draw.io-fájl a Google Drive-on. A résztvevők
szerkesztési jogot kapnak hozzá, így mindenki ugyanazt a változatot látja és
módosítja.

Az első megnyitás:

1. **Szerkesztői jog:** a fájl tulajdonosa megosztja a fájlt a Google-fiókoddal,
   szerkesztői joggal.
2. **Megnyitás a diagrams.net-ben:** a fájl a draw.io webes változatában
   (diagrams.net) nyílik meg:
   [a modell diagramja](https://app.diagrams.net/#G1KFedmKP1mpuokNLk-DRWpbdUQQ5bpUg3).
3. **A draw.io engedélyezése:** első alkalommal a diagrams.net engedélyt kér a
   Google Drive-hoz. Jelentkezz be azzal a Google-fiókkal, amellyel a fájlt
   megosztották, és engedélyezd, hogy a draw.io szerkessze ezt a fájlt. Az
   engedély a draw.io-val megnyitott fájlokra vonatkozik, nem a teljes
   Drive-ra.
4. **Másik út:** a Google Drive-ban jobb gomb a fájlon → *Megnyitás a
   következővel* → *diagrams.net*. Ha nincs a listában: *További alkalmazások
   csatlakoztatása* → diagrams.net.

A változások automatikusan a Drive-on lévő fájlba mentődnek. Ne töltsd le és
töltsd fel kézzel, mert úgy könnyen felülírod mások munkáját.

## 2. Közös modellrajzolás

A diagramot közösen rajzoljuk draw.io-ban: készleteket, áramlásokat,
segédváltozókat, paramétereket és a köztük lévő hatásokat, polaritással.
Minden elemre ráírjuk az értékét vagy az egyenletét. A jelölések az
[alapfogalmak](alapfogalmak.md) és a [hurkok](hurkok.md) oldalon szerepelnek.

## 3. Adatgyűjtés

Megkeressük és letöltjük a modellhez szükséges adatokat (például KSH, NEAK, a
szűrőprogram jelentései), és a forrással, a letöltés dátumával együtt a
projekt tárolójába tesszük. [Milyen adatok kellenek?](kalibralas-es-elemzes.md#milyen-adatok-kellenek)

## 4. A szimulációs modell elkészítése

A diagramot egy nyelvi modell (Claude) fordítja szimulációs modellé (Vensim
formátum, majd Python). Ahol a diagram hiányos vagy ellentmondásos, rákérdez;
feltevést csak jóváhagyással rögzít, és megjelöli.

## 5. A fordítás ellenőrzése

A szimulációs modellből automatikusan ábra készül a diagram elrendezésében,
a modellből számolt polaritásokkal. Ami eltér a diagramtól (hiányzó elem
vagy kapcsolat, ellentétes polaritás), az pirossal jelenik meg. A modell
Vensimben is megnyitható és összevethető.

## 6. Kalibrálás

A közvetlenül nem mérhető paramétereket úgy állítjuk be, hogy a modell
visszaadja a megfigyelt adatokat, majd az illesztésből kihagyott éveken
ellenőrizzük. Részletek: [kalibrálás és elemzés](kalibralas-es-elemzes.md).

## 7. Erős erősítő hurkok keresése

A kalibrált modellben megnézzük, mely erősítő hurkok elég erősek ahhoz, hogy
egy olcsó vagy egyszeri beavatkozás (kampány, képzés) hatását tartósan
továbbvigyék. Ehhez impulzuskísérleteket és hurokdominancia-elemzést
végzünk. Részletek: [egyszeri beavatkozások vizsgálata](kalibralas-es-elemzes.md#egyszeri-beavatkozások-vizsgálata).
