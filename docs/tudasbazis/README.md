# Tudásbázis: rendszerdinamika a vastagbélszűrés példáján

Rövid, magyar nyelvű bevezető a rendszerdinamika alapfogalmaihoz. A példák
egy egyszerű, kitalált [példamodellből](#a-példamodell) származnak, nem a
projekt aktuális modelljéből. A számok szemléltetők.

1. [Alapfogalmak](alapfogalmak.md): készlet, áramlás, segédváltozó, paraméter,
   mértékegységek.
2. [Visszacsatolási hurkok](hurkok.md): polaritás, erősítő és kiegyenlítő
   hurok, késleltetés, hurokdominancia.
3. [A projekt lépései](projekt-lepesei.md): a diagram megosztásától az
   erős erősítő hurkok kereséséig.
4. [Kalibrálás és elemzés](kalibralas-es-elemzes.md): adatok, illesztés,
   érvényesítés, forgatókönyvek, egyszeri beavatkozások.
5. [A magyarországi vastagbélszűrés](vastagbelszures.md): jogosultság, a
   szűrés lépései, fogalmak és indikátorok.
6. [Szótár](szotar.md): magyar–angol szakszavak.

A diagram rajzolásához: [rajzolási útmutató](../rajzolasi-utmutato.md).

## A példamodell

Egy képzeletbeli megye szűrőprogramja, havi bontásban. A meghívottak egy
része elvégzi a szűrőtesztet; a pozitív eredményűek kolonoszkópiára várnak.
Akik részt vettek, ajánlják a szűrést ismerőseiknek, a hosszú várakozás
viszont elriaszt.

```mermaid
flowchart LR
  celcsoport@{ shape: hex, label: "Célcsoport" }
  reszvetel("Részvételi arány")
  szures(["Szűrés"])
  szurtek["Szűrtek"]
  lejarat(["Lejárat"])
  ajanlas("Ajánlás hatása")
  beutalasok(["Beutalások"])
  pozitivitas@{ shape: hex, label: "Pozitivitási arány" }
  varolista["Várólista"]
  vizsgalatok(["Vizsgálatok"])
  ido("Várakozási idő")
  kapacitas@{ shape: hex, label: "Kapacitás" }

  szures ==> szurtek ==> lejarat
  beutalasok ==> varolista ==> vizsgalatok
  celcsoport -->|+| szures
  reszvetel -->|+| szures
  szurtek -->|+| ajanlas -->|+| reszvetel
  szures -->|+| beutalasok
  pozitivitas -->|+| beutalasok
  varolista -->|+| ido -->|−| reszvetel
  kapacitas -->|+| vizsgalatok
  kapacitas -->|−| ido

  classDef stock fill:#dae8fc,stroke:#6c8ebf
  classDef flow fill:#d5e8d4,stroke:#82b366
  classDef aux fill:#fff2cc,stroke:#d6b656
  classDef param fill:#f5f5f5,stroke:#666666
  class szurtek,varolista stock
  class szures,lejarat,beutalasok,vizsgalatok flow
  class reszvetel,ajanlas,ido aux
  class celcsoport,pozitivitas,kapacitas param
```

Jelmagyarázat: kék téglalap = készlet, zöld lekerekített = áramlás, sárga =
segédváltozó, szürke hatszög = paraméter. Vastag nyíl: anyagáramlás; vékony
nyíl: hatás, polaritással.

| Elem | Érték vagy összefüggés |
|---|---|
| Célcsoport | 50 000 fő |
| Részvételi arány | kezdetben 4% havonta; az ajánlás növeli, a várakozás csökkenti |
| Szűrés | Célcsoport × Részvételi arány (fő/hó) |
| Szűrtek | akik az elmúlt két évben részt vettek (fő) |
| Lejárat | Szűrtek / 24 hónap (fő/hó): két év után újra esedékes a szűrés |
| Pozitivitási arány | 5% |
| Beutalások | Szűrés × Pozitivitási arány (fő/hó) |
| Várólista | kolonoszkópiára várók, kezdetben 200 fő |
| Kapacitás | 80 vizsgálat havonta |
| Vizsgálatok | Kapacitás (fő/hó) |
| Várakozási idő | Várólista / Kapacitás (hónap) |
