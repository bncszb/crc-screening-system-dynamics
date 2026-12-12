# A magyarországi vastagbélszűrés

Összefoglaló a szervezett vastagbélszűrés menetéről és mutatóiról, a
modellezéshez szükséges részletekkel. Forrás: a projekt módszertani
dokumentuma (*Módszertan.docx*). A szakszavak angol megfelelői a
[szótárban](szotar.md) vannak.

## Jogszabályi háttér

A népegészségügyi célú, célzott, szervezett vastagbélszűrést az **51/1997.
(XII. 18.) NM rendelet** határozza meg (*a kötelező egészségbiztosítás
keretében igénybe vehető, betegségek megelőzését és korai felismerését
szolgáló egészségügyi szolgáltatásokról és a szűrővizsgálatok igazolásáról*).

## Ki jogosult?

Jogosult minden nő és férfi, aki

- érvényes egészségbiztosítási jogviszonnyal rendelkezik,
- születési éve alapján 50 és 70 év közötti,
- az elmúlt 2 évben nem volt vastagbéltükrözésen, és nem volt székletvér
  kimutatására irányuló immunkémiai vizsgálata,
- nincs igazolt vastag- és végbéldaganata vagy gyulladásos bélbetegsége.

A szűrés tehát kétévente ismétlődik.

## A szűrés menete

```mermaid
flowchart TD
  meghivas["Meghívás<br>(ONI levél vagy Egészségablak)"]
  egyedi["Egyedi meghívás<br>(saját jelentkezés)"]
  csomag["Mintavételi egységcsomag<br>(háziorvos vagy posta)"]
  minta["Otthoni mintavétel<br>két egymást követő napon"]
  labor["Székletvér-vizsgálat<br>(ONI laboratórium)"]
  negativ["Negatív lelet<br>→ két év múlva újra"]
  nemneg["Nem-negatív lelet"]
  ertekelhetetlen["Értékelhetetlen lelet"]
  kolonoszkopia["Vastagbéltükrözés<br>(kolonoszkópia)"]

  meghivas --> csomag
  egyedi --> csomag
  csomag --> minta --> labor
  labor --> negativ
  labor --> nemneg --> kolonoszkopia
  labor --> ertekelhetetlen -->|"egyszer ismételhető"| minta
```

### 1. Meghívás

A szűrés szervezett formában zajlik. A népegészségügy előre ütemezi, mikor
mely háziorvosi praxisok kerülnek sorra, és praxisonként elkészíti a
meghívandó lakosok adatbázisát. Az ütemezés szerinti időszakban minden
érintett névre szóló **meghívólevelet** kap az Országos Népegészségügyi
Intézettől (ONI). A meghívót a bejelentett állandó lakcímre küldik, vagy az
Egészségablak alkalmazásba töltik fel.

**Egyedi meghívás:** aki 50–70 éves, de a praxisában még nem esedékes a
szűrés, elektronikusan jelentkezhet (jelentkezes@nngyk.gov.hu). Meg kell adnia
a nevét, születési dátumát, TAJ-számát, háziorvosa nevét, levelezési címét és
telefonszámát. A jogosultság ellenőrzése után, ha nincs kizáró ok, postán
kapja meg a mintavételi csomagot.

### 2. Székletvér-vizsgálat (első lépés)

A lakos a háziorvosától vagy postán kapja meg a mintavételi egységcsomagot:
2 mintavételi tartály, gumikesztyű, használati útmutató és ingyenesen
visszaküldhető válaszboríték. A két mintát két egymást követő napon kell
venni, a tartály kupakjáról lecsavarható pálcikával.

A mintákat az ONI laboratóriuma immunkémiai módszerrel (FIT) értékeli, és az
eredményt a háziorvosnak küldi. A feladás után körülbelül két héttel lehet a
háziorvosnál érdeklődni; EESZT-hozzáféréssel vagy az Egészségablak
alkalmazásban online is megtekinthető.

### Lehetséges eredmények

A szűrésben nem „pozitív”, hanem **nem-negatív** leletről beszélünk: a lelet
akkor nem-negatív, ha a keresett elváltozás megléte nem zárható ki; negatív,
ha a mintában kizárható.

| Lelet | Jelentés | Következő lépés |
|---|---|---|
| negatív | rejtett vér nem volt kimutatható | két év múlva újabb szűrés |
| nem-negatív | rejtett vér volt kimutatható | vastagbéltükrözés a vérzés okának tisztázására |
| értékelhetetlen | technikai hiba a minta feldolgozásában | a háziorvos egy alkalommal újabb 2 mintavevőt ad |

### 3. Vastagbéltükrözés (második lépés)

Nem-negatív lelet után a vérzés forrását vastagbéltükrözéssel
(kolonoszkópiával) tisztázzák. Előkészítés (diéta, hashajtás, gyógyszerek
módosítása) után a szakrendelőben vagy szakambulancián egy rugalmas csőre
erősített kamerával a vastagbél teljes hosszát átvizsgálják. A vizsgálat során
bizonyos elváltozások eltávolíthatók, és szövetminta is vehető.

## Fogalmak

- **Szervezett (organizált) szűrés:** az egészségügyi ellátórendszer által
  kezdeményezett és finanszírozott, az életkor alapján veszélyeztetett
  lakosság nagy részére kiterjedő, szakmailag indokolt időközönként ismételt
  szűrővizsgálat. Feltétele, hogy a módszer hatásosságát a célbetegség okozta
  halálozás csökkenése igazolja. Ilyen az emlőszűrés mammográfiával, a
  méhnyakszűrés sejtvizsgálattal (citológia) és a vastagbélszűrés a
  székletben rejtett vér kimutatásával.
- **Célpopuláció:** a szervezett területi szűrőprogram által kiszolgált,
  adott közigazgatási egységben lakó, életkor alapján veszélyeztetett
  személyek összessége.
- **Szűrésre jogosultak:** a célpopuláció, levonva azokat, akik valamilyen
  okból nem hívhatók be (például a célbetegség miatt korábban operáltak).
- **Meghívottak:** dinamikus kohort. A NEAK évente vizsgálja a korcsoportba
  tartozást: hozzáadja, akik az adott évben betöltik az alsó korhatárt, és
  törli, akik túllépik a felső korhatárt.
- **Részvételi arány (compliance):** a szűrővizsgálaton részt vettek száma a
  meghívottak számához viszonyítva.

## Indikátorok

A szűrési részvétel mutatói: a célpopuláció, a meghívottak és a résztvevők
száma, valamint a részvételi arány. A számlálót és a nevezőt külön, a szűrés
típusa és a vizsgált időablak szerint kell közölni; területi bontásban a kis
elemszámú adatokat védeni kell.

| Indikátor | Képlet | Célérték | Adatforrás |
|---|---|---|---|
| Célpopulációs meghívási arány | ciklusban meghívott jogosultak / ciklusban jogosult célpopuláció × 100 | ≥ 95% a ciklus végére (vastagbél és emlő: 2 év; méhnyak: 3–5 év) | számláló: OSZR meghívási napló; nevező: KSH lakossági adatok és NEAK TAJ-törzs, a kizárások levonásával |
| Szűrési részvételi arány | érvényes szűrővizsgálaton megjelentek / meghívottak × 100 | vastagbél: ≥ 45–50% (emlő: ≥ 70%, legalább 50%; méhnyak: ≥ 70%) | OSZR megjelenési adatok és NEAK elszámolt OENO-kódok |

## Rövidítések

| Rövidítés | Jelentés |
|---|---|
| EESZT | Elektronikus Egészségügyi Szolgáltatási Tér |
| FIT | széklet immunkémiai teszt (faecal immunochemical test) |
| KSH | Központi Statisztikai Hivatal |
| NEAK | Nemzeti Egészségbiztosítási Alapkezelő |
| ONI | Országos Népegészségügyi Intézet |
| OENO | az orvosi eljárások kódrendszere, amelyben a NEAK elszámol |
| OSZR | a szűrések meghívási és megjelenési nyilvántartása |
| TAJ | társadalombiztosítási azonosító jel |
