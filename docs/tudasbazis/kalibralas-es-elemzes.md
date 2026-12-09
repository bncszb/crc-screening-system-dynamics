# Kalibrálás és elemzés

A kalibrálás során úgy állítjuk be a paramétereket, hogy a modell visszaadja
a ténylegesen megfigyelt adatokat. Csak kalibrált modell előrejelzéseiben és
forgatókönyveiben bízhatunk.

## Mérhető és illesztendő paraméterek

Nem minden paramétert kell illeszteni.

- **Közvetlenül mérhető:** az adatokból kiolvasható.
  *Célpopuláció* (népességi adatok), *FIT-pozitivitási arány* (a
  szűrőprogram adatai), *Kolonoszkópos kapacitás* (elvégzett vizsgálatok).
- **Illesztendő:** viselkedést ír le, közvetlenül nem figyelhető meg.
  *Alap részvételi arány*, *Normaerősség*, *Várakozási érzékenység*.

## Milyen adatok kellenek?

Évenkénti idősorok, amelyek egy-egy modellváltozónak felelnek meg:

| Adat | Modellváltozó |
|---|---|
| elvégzett FIT-tesztek száma | *Szűrés* |
| pozitív tesztek száma | *Pozitív FIT-beutalók* |
| követő kolonoszkópiák száma | *Kolonoszkópiák* |
| várakozási idő vagy várólista | *Várakozási idő*, *Kolonoszkópos várólista* |
| 50–70 évesek száma | *Célpopuláció* |

Lehetséges források: KSH, NEAK, a szűrőprogram jelentései. Hogy pontosan mi
érhető el, azt még ellenőrizni kell. Megyei bontású adatok különösen
hasznosak: az eltérések segítenek szétválasztani a hasonló hatású
paramétereket (például az alap részvételt és a normaerősséget).

## Az illesztés menete

1. **Célfüggvény:** a szimulált és a megfigyelt idősorok súlyozott
   négyzetes eltérése. Minden idősort a saját nagyságrendjéhez mérünk, hogy
   egyik se nyomja el a többit.
2. **Optimalizálás:** a PySD-modellt különböző paraméterértékekkel futtatjuk
   (`model.run(params={...})`), egy optimalizáló (például
   `scipy.optimize.least_squares`) pedig megkeresi a legjobb értékeket.
   Bizonytalansági tartományokhoz bayesi módszer kell (emcee, PyMC).
3. **Illeszkedés mérése:** R², átlagos abszolút százalékos hiba (MAPE) és a
   Theil-féle egyenlőtlenségi mutatók, amelyek megmutatják, hogy a hiba
   torzításból, eltérő szóródásból vagy zajból ered.
4. **Érvényesítés:** néhány évet kihagyunk az illesztésből (például 2023–2024),
   és megnézzük, a modell előre jelzi-e őket.

> **Példa:** ha a modell 2019–2022 adataira illesztve 2023-ra 12%-os
> részvételt jósol, és a valóságban 11,5% volt, az jó jel. Ha 20%, a
> szerkezet hiányos.

Az illesztett értékek külön fájlba kerülnek (például
`models/calibrated_params.json`), nem a `model.mdl`-be, mert azt a diagram
következő fordítása felülírná.

## Elemzés a kalibrálás után

- **Viselkedési tesztek:** szélsőséges feltételek (nulla kapacitás, teljes
  részvétel) mellett is értelmes-e a modell.
- **Érzékenységvizsgálat:** a paramétereket a bizonytalansági tartományukban
  változtatva mely feltevések befolyásolják leginkább az eredményt
  (Monte Carlo, Sobol-indexek a SALib csomaggal).
- **Forgatókönyvek:** beavatkozások összehasonlítása az alapfutással, például
  kapacitásbővítés, emlékeztető levelek vagy a háziorvosok nagyobb szerepe.
- **Hurokdominancia:** mikor melyik hurok van túlsúlyban.

## Egyszeri beavatkozások vizsgálata

Az olcsó vagy egyszeri ráfordítással elérhető tartós javulás kulcsa egy elég
erős erősítő hurok. A vizsgálat módja az **impulzuskísérlet**:

1. egy évig emeljük a részvételt (például kampánnyal),
2. utána megszüntetjük a beavatkozást,
3. megmérjük, a részvétel visszaesik-e az alapszintre, vagy magasabban marad.

A tartósan megmaradó többlet az, amit a ráfordítással megvásárolunk. Ha ezt
elosztjuk a költséggel, összehasonlíthatók a beavatkozások: hány további
szűrés jut egy forintra.

> **Figyelem:** a jelenlegi modellben a *Szűrt lakosság* minden valaha
> elvégzett tesztet tartalmaz, és sosem csökken. Ezért itt minden egyszeri
> kampány hatása örökre megmaradna. Impulzuskísérlet előtt ezt a készletet
> „az elmúlt két évben szűrtek” készletére kell cserélni, kiáramlással.

Ígéretes erősítő hurkok, amelyeket érdemes lehet felrajzolni és adatokkal
ellenőrizni:

- **Ismételt részvétel:** aki egyszer elment, nagyobb eséllyel megy újra.
- **Háziorvosi elköteleződés:** több szűrés, több tapasztalat, nagyobb
  ösztönzés.
- **Bizalom az eredmények révén:** a korán felismert esetek híre növeli a
  bizalmat.
- **Kapacitásbeli tanulás:** a több vizsgálat gyorsabb ellátást hoz, ami
  gyengíti a B1 fékező hatását.
