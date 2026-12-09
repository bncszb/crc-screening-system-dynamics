# A modellezés menete a repóban

A modell három alakban létezik, és mindegyiknek megvan a maga szerepe:

| Fájl | Mi ez? | Ki szerkeszti? |
|---|---|---|
| `docs/model.drawio` | a diagram: szerkezet, egyenletek, értékek | ember, draw.io-ban |
| `models/model.mdl` | Vensim-modell, a szimuláció forrása | Claude, a diagram alapján |
| `src/crc_screening/gen/model.py` | futtatható PySD-modell | automatikusan generált |

## Lépések

1. **A diagram letöltése** a Google Drive-ról:
   `just download-model`. Felülírja a helyi példányt.
2. **A diagram szerkesztése.** Minden elemnél az első sor a név; alatta a
   típus (*Készlet*, *Áramlás*, *Segédváltozó*, *Paraméter*), majd az érték
   vagy az egyenlet, például `= Szűrés × FIT-pozitivitási arány`. A nyilakra
   írjuk a polaritást (`+` vagy `-`); az anyagáramlás vastag nyíl.
3. **A Vensim-modell elkészítése:** `just diagram-to-mdl`. Claude elolvassa a
   diagramot, rákérdez a hiányzó vagy ellentmondó részekre, majd megírja a
   `models/model.mdl` fájlt. Feltevést csak jóváhagyással rögzít.
4. **A PySD-modell generálása:** `just translate`.
5. **Ellenőrzés:**
   - `just mismatches` felsorolja, hol tér el a modell a diagramtól
     (hiányzó elem vagy kapcsolat, eltérő polaritás);
   - `just figure` megrajzolja a modellt a diagram elrendezésében
     (`docs/model-from-mdl.svg`), az eltéréseket pirossal.
6. **A diagram feltöltése** a Drive-ra, ha módosítottuk:
   `just upload-model`. Nem írja felül a Drive-on közben történt
   változásokat; `just upload-model force` igen.

Kódváltozás után: `just test` (tesztek) és `just check` (ruff és ty).

## Példa: polaritás ellenőrzése

A `just figure` a polaritást a modellből méri: a forrást egy kicsit
megnöveli, és megnézi, merre mozdul a cél. Ha a diagramon `+` áll, a
modellben viszont a hatás negatív, a nyíl piros lesz, és a
`just mismatches` ezt írja ki:

```
- Polarity differs: X -> S is - in the model, + in the diagram
```

A `0` azt jelenti, hogy a kapcsolat a jelenlegi értékek mellett hatástalan,
például ha egy szorzó paraméter értéke nulla.
