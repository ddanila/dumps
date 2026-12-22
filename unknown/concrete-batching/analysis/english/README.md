# Concrete batching ROMs in English

The five programmed chips contain **465 distinct text entries**
at 1132 locations. Chip 6 read entirely FF. Use Find to look up an English
term, an original label or a hexadecimal offset.

Each entry appears under the first chip containing it. The location column
lists every matching chip and the offset of its first non-space character
for each occurrence. For example, **2** at `5DFF` means chip 2, file offset
`0x5DFF`. See the [chip inventory](../../) for filenames.

## Reading the screens

- German **Rezept** means a concrete mix design. **Sollwert** is the target
  quantity and **Istwert** is the measured quantity.
- Estonian **hulk**, **vesi**, **niiskus** and **aeg** mean quantity, water,
  moisture and time. **Rida** and German **Zeile** both mean row.
- **LS** usually means a delivery note, **EDV** the computer system and
  **WTB** the plant log. Unresolved codes are retained. A parenthesized
  question mark flags a tentative interpretation.
- Slashes separate neighboring fields or messages. The original column
  preserves spelling and punctuation with spaces collapsed. Some printable
  control bytes appear as stray letters, especially an initial E.
  Repeated report headings are summarized in English.

The index covers recognizable printable text, including fragments.
It excludes binary tables, numeric patterns and short codes without clear
context. Run `python3 extract.py` in this directory to verify the source
images and rebuild this page from [the translation table](translations.tsv).

## Chip 1 · Calibration, silo assignments and moisture

| English | Original | Chip and hex offset |
|---|---|---|
| Calibration data / K value / dosing data / time / moisture / rinse water / memory / ? | `EICH-D K-WERT DOS-DAT AEG NIISKUS SPUE W. SALVESTI ?` | **1** `0345` |
| Dosing unit / calibration data / dosing unit / no. / no. / quantity / 1–0 | `DOS-T EICH-D DOS-T NR NR MENGE 1-0` | **1** `0387`<br>**4** `0387`<br>**5** `0387` |
| Material / silo / silo / overrun / chemical | `ARTIKEL SILO SILO NACHLAUF CHEMISCHE` | **1** `03F4`<br>**4** `03F4`<br>**5** `03F4` |
| Assignment / data / assignment / optimization / admixtures | `BELEGUNG DATEN BELEGUNG OPTIMIERUNG ZUSAETZE` | **1** `042F`<br>**4** `042F`<br>**5** `042F` |
| Mix design data | `REZEPT-DATEN` | **1** `04A7`<br>**4** `04A7`<br>**5** `04A7` |
| Number | `NR` | **1** `04BB`, `0568`<br>**4** `04BB`, `0568`<br>**5** `04BB`, `0568` |
| Total weight / component weight / tare / zero / print actual values (?) / check | `GES-GEW KOMP-GEW TARA NULLST. IW-DR. PRUEFEN` | **1** `04F1`<br>**4** `04F1`<br>**5** `04F1` |
| Dosing unit no. | `DOS-T NR` | **1** `0520`<br>**4** `0520`<br>**5** `0520` |
| Batch report | `CHARGEN-PROTOKOLL` | **1** `054E`<br>**4** `054E`<br>**5** `054E` |
| Dosing unit / calibration factor / preload / test SW / test SP / program | `DOS-T EICHFAKTOR VORLAST PRUEF-SW PRUEF-SP PROGR` | **1** `05CF`<br>**4** `05CF`<br>**5** `05CF` |
| Calibration data | `EICH-D` | **1** `0602`<br>**4** `0602`<br>**5** `0602` |
| Calibration data / K value | `EICH-D K-WERT` | **1** `0635`<br>**4** `0635`<br>**5** `0635` |
| Number / count | `NR ARV` | **1** `0697` |
| Time | `AEG` | **1** `06A4`<br>**3** `00EB` |
| No. / overrun time / closing delay / maximum discharge time / settling time | `NR NACHLAUFZEIT SCHLIESSVERZOEG. MAX.ENTLEERZEIT BERUH. AEG` | **1** `072F` |
| Dosing unit | `DOS-T` | **1** `076C`, `22B1`, `22EB`, `231F`, `2357`, `238C`, `23CC`<br>**4** `076C`, `22B1`, `22EB`, `231F`, `2357`, `238C`, `23CC`<br>**5** `076C`, `22B1`, `22EB`, `231F`, `2357`, `238C`, `23CC` |
| Empty-scale tolerance / weight change / rinsing time | `LEERTOLERANZ GEWICHTSAEND. SPUELZEIT` | **1** `0774`<br>**4** `0774`<br>**5** `0774` |
| No. / zero point / end point / minimum moisture value / fallback moisture value | `NR 0-PKT E-PKT MIN.F-WERT ERSATZ F-WERT` | **1** `07EC`<br>**4** `07EC`<br>**5** `07EC` |
| Moisture probe | `F-SONDE` | **1** `081A`<br>**4** `081A`<br>**5** `081A` |
| Quantity | `MENGE` | **1** `085A`<br>**4** `085A`<br>**5** `085A` |
| Rinse water | `SPUELW` | **1** `0862`<br>**4** `0862`<br>**5** `0862` |
| Save to memory / read from memory / initialize memory | `DATEN NACH SPEICHER DATEN VON SPEICHER INITIALISIEREN SPEICHER` | **1** `0A0C`<br>**4** `0A0C`<br>**5** `0A0C` |
| Transfer data to another PDS | `DATENUEBERTRAGUNG ZU ANDEREM PDS&` | **1** `0A95`<br>**4** `0A95`<br>**5** `0A95` |
| From address | `VON ADRESSE` | **1** `0AB7`<br>**4** `0AB7`<br>**5** `0AB7` |
| To address | `BIS ADRESSE` | **1** `0ACA`<br>**4** `0ACA`<br>**5** `0ACA` |
| From step no. | `VON STEP NR` | **1** `0ADE`<br>**4** `0ADE`<br>**5** `0ADE` |
| To step no. | `BIS STEP NR` | **1** `0AF1`<br>**4** `0AF1`<br>**5** `0AF1` |
| Text for fault no. | `TEXT ZU STOERUNG NR:` | **1** `0BDF` |
| Fault message no. | `ESTOERTEXT-NR:` | **1** `0C31`<br>**4** `0C31`<br>**5** `0C31` |
| Printout | `AUSDRUCK` | **1** `0D02`<br>**4** `0D02`, `1EA4`<br>**5** `0D02`, `1EA4` |
| Fault message no. | `STOERTEXT NR` | **1** `0D0F`<br>**4** `0D0F`<br>**5** `0D0F` |
| Through | `BIS` | **1** `0D1F`, `1DD5`, `1EBB`, `2B9C`, `2F9D`, `33C7`, `3755`<br>**4** `0D1F`, `1DD5`, `1EBB`, `2B9C`, `2F9D`, `33C7`, `3755`<br>**5** `0D1F`, `1DD5`, `1EBB`, `2B9C`, `2F9D`, `33C7`, `3755` |
| Dosing unit | `DOS-T:` | **1** `0F3E`<br>**4** `0F3E`<br>**5** `0F3E` |
| Material no. / actual-value tolerance (?) / specific gravity / K / description / manufacturer / test mark | `ART-N IW-T SPEZ-G K BEZEICHN. HERSTELLER PRUEFZ.` | **1** `0F49`<br>**4** `0F49`<br>**5** `0F49` |
| Dosing unit / silo / coarse and fine feed cutoffs (?) / dosing time / weight change / minimum coarse quantity | `DOS-T SILO GROB-VH FEIN-VH DOS- AEG GEW-AEND MIN-GR.MENGE` | **1** `1005` |
| Description | `BEZEICHNUNG:` | **1** `1049`<br>**4** `1049`<br>**5** `1049` |
| Silo assignment | `SILOBELEGUNG=` | **1** `10F2`<br>**4** `10F2`<br>**5** `10F2` |
| Dosing unit / silo no. / material no. / locked for dosing / description | `DOS-T SILO-NR ART.-NR GESPERRT F.DOS BEZEICHNUNG5` | **1** `1100`<br>**4** `1100`<br>**5** `1100` |
| Probe no. during dosing | `SONDI NR WAEHRD.DOSG` | **1** `114B` |
| Moisture measurement | `FEUCHTE-MESSG:` | **1** `1176`<br>**4** `1176`<br>**5** `1176` |
| Measurement | `MESSG.:` | **1** `118C`, `11AC`<br>**4** `118C`, `11AC`<br>**5** `118C`, `11AC` |
| Temperature measurement | `TEMP.-MESSUNG:` | **1** `1196`<br>**4** `1196`<br>**5** `1196` |
| Dosing unit / damping / maximum correction | `DOS-T DAEMPFUNG MAX-KORREKT` | **1** `11F0`<br>**4** `11F0`<br>**5** `11F0` |
| Overrun optimization | `NACHL-OPTIM` | **1** `1211`<br>**4** `1211`<br>**5** `1211` |
| Material no. / factor / container no. | `ARTIKEL-NR FAKTOR BEHAELTER-NR` | **1** `1254`<br>**4** `1254`<br>**5** `1254` |
| Chemical admixtures | `CHEM-ZUS` | **1** `1277`<br>**4** `1277`<br>**5** `1277` |

## Chip 1 · Mix designs and grading curves

| English | Original | Chip and hex offset |
|---|---|---|
| Mix design no. | `REZEPT-NR:` | **1** `1681`<br>**4** `1681`<br>**5** `1681` |
| Search term | `SUCHBEGRIFF:` | **1** `1694`, `18B7`<br>**4** `1694`, `18B7`<br>**5** `1694`, `18B7` |
| Delete | `LOESCHEN:` | **1** `16AD`<br>**4** `16AD`<br>**5** `16AD` |
| Mix design name | `REZEPTBEZEICHNUNG:` | **1** `16B9`<br>**4** `16B9`<br>**5** `16B9` |
| Check value | `KONTROLLWERT:` | **1** `16DD`, `1C55`<br>**4** `16DD`, `1C55`<br>**5** `16DD`, `1C55` |
| Dry mixing time / wet mixing time / aggregate grading / strength / development | `T-MISCHZ. N-MISCHZ. KOERNUNG FESTIGKEIT ENTWICKLUNG` | **1** `16ED`<br>**4** `16ED`<br>**5** `16ED` |
| Material no. / FS / target / description / test mark | `ARTIKEL-NR FS SOLLWERT BEZEICHNUNG PRUEFZEICHEN` | **1** `1737`<br>**4** `1737`<br>**5** `1737` |
| Mixer size / properties? | `MISCHERGR. EIGENSCHAFTEN?` | **1** `1772`<br>**4** `1772`<br>**5** `1772` |
| Mix directory / consistency / concrete type / curing I, II, III | `SORTENVERZ. KONSISTENZ BETOONISORT NACHBEHANDLUNG I II III` | **1** `178C` |
| Row 1 | `RIDA 1` | **1** `17CE`<br>**4** `17CE`, `1CA9` |
| Row 2 | `RIDA 2` | **1** `17D8`<br>**4** `17D8`, `1CB3` |
| Row 3 | `RIDA 3` | **1** `17E2`<br>**4** `17E2`, `1CBD` |
| Row 4 | `RIDA 4` | **1** `17EC`<br>**4** `17EC`, `1CC7` |
| Row 5 | `ZEILE 5` | **1** `17F6`, `1CD1`<br>**5** `17F6`, `1CD1` |
| Row 6 | `RIDA 6` | **1** `1800`<br>**4** `1800`, `1CDB` |
| Row 7 | `RIDA 7` | **1** `180A`<br>**4** `180A` |
| Row 8 | `RIDA 8` | **1** `1814`<br>**4** `1814` |
| Row 9 | `RIDA 9` | **1** `181E`<br>**4** `181E` |
| Row 10 | `RIDA 10` | **1** `1828`<br>**4** `1828` |
| Row 11 | `RIDA 11` | **1** `1833`<br>**4** `1833` |
| Unacceptable mix design | `VASTUVOETAMATU RETSEPT:` | **1** `189C` |
| Mix design no. | `REZEPT NR :` | **1** `18C7`, `45DD`, `54D3`<br>**4** `18C7`, `45DD`, `54D3`<br>**5** `18C7`, `45DD`, `54D3` |
| Select mix design by row number | `AUSWAHL REZEPT RIDA NR:` | **1** `195A`<br>**4** `195A` |
| Mix design / strength / grading / consistency / cement / aggregate name / mix design no. | `REZEPT FESTIGKEIT KOERNUNG KONS ZEMENT TAITEAINE NIMI,;.;. REZEPT NR:` | **1** `197A` |
| Enter new mix design no. | `NEUEINGABE REZEPT NR:` | **1** `19CD`<br>**4** `19CD`<br>**5** `19CD` |
| Grading curve no. | `SIEBLINIEN-NR:` | **1** `1C44`<br>**4** `1C44`<br>**5** `1C44` |
| Material no. / moisture probe / volume / target / description / test mark | `ARTIKEL-NR F-SONDE VOL SOLLWERT BEZEICHNUNG PRUEFZEICHEN` | **1** `1C6C`<br>**4** `1C6C`<br>**5** `1C6C` |
| Row 1 | `ZEILE 1` | **1** `1CA9`<br>**5** `17CE`, `1CA9` |
| Row 2 | `ZEILE 2` | **1** `1CB3`<br>**5** `17D8`, `1CB3` |
| Row 3 | `ZEILE 3` | **1** `1CBD`<br>**5** `17E2`, `1CBD` |
| Row 4 | `ZEILE 4` | **1** `1CC7`<br>**5** `17EC`, `1CC7` |
| Row 6 | `ZEILE 6` | **1** `1CDB`<br>**5** `1800`, `1CDB` |
| Print from | `AUSDRUCK VON` | **1** `1DB9`, `2B8C`, `2F8D`, `33B7`, `3745`<br>**4** `1DB9`, `2B8C`, `2F8D`, `33B7`, `3745`<br>**5** `1DB9`, `2B8C`, `2F8D`, `33B7`, `3745` |
| Mix design no. | `REZEPT NR` | **1** `1DC9`<br>**4** `1DC9`<br>**5** `1DC9` |
| Or from | `ODER VON` | **1** `1DDF`, `2BA6`, `2FA7`, `33D1`, `375F`<br>**4** `1DDF`, `2BA6`, `2FA7`, `33D1`, `375F`<br>**5** `1DDF`, `2BA6`, `2FA7`, `33D1`, `375F` |
| Printing | `PRINTIMINE` | **1** `1EA4` |
| Grading curve no. | `SIEBL-NR:` | **1** `1EAF`<br>**4** `1EAF`<br>**5** `1EAF` |
| Transfer to plant no. | `UEBERTR. ZU WERK NR:` | **1** `1EC1`<br>**4** `1EC1`<br>**5** `1EC1` |
| Mix design | `REZEPT:` | **1** `1FA8`<br>**4** `1FA8`<br>**5** `1FA8` |
| Mix design name | `EREZEPTBEZEICHNUNG:` | **1** `1FBD`<br>**4** `1FBD`<br>**5** `1FBD` |
| Grading / strength / development / quality / dry mixing time / wet mixing time | `EKOERNUNG FESTIGK. ENTWICKLUNG QUAL TROCKENMISCHZ NASSMISCHZEIT` | **1** `1FD4`<br>**4** `1FD4`<br>**5** `1FD4` |
| Concrete type / grade / consistency / curing I, II, III | `EBETONSORTE SORTE KONSISTENZ NACHBEHANDLUNG I II III` | **1** `2019`<br>**4** `2019`<br>**5** `2019` |
| Suitability | `EEIGNUNG` | **1** `2054`<br>**4** `2054`<br>**5** `2054` |
| Check value | `EKONTROLLWERT:` | **1** `2060`, `21A8`<br>**4** `2060`, `21A8`<br>**5** `2060`, `21A8` |
| Material no. / volume / P / FS / target / description / test mark | `EARTIKEL-NR VOL P FS SOLLWERT BEZEICHNUNG PRUEFZEICHEN` | **1** `2072`<br>**4** `2072`<br>**5** `2072` |
| Row | `ERIDA` | **1** `20AF`, `219A`<br>**4** `20AF`, `219A` |
| Grading curve | `SIEBLINIE:` | **1** `2141`<br>**4** `2141`<br>**5** `2141` |
| Material no. / moisture / volume / target / description / test mark | `EARTIKEL-NR NIISKUS VOL SOLLWERT BEZEICHNUNG PRUEFZEICHEN` | **1** `2157` |

## Chip 1 · Weighing, dosing and consumption

| English | Original | Chip and hex offset |
|---|---|---|
| Mixer no. | `MISCHER NR :` | **1** `221C`, `45F3`<br>**4** `221C`, `45F3`<br>**5** `221C`, `45F3` |
| Mixer capacity | `MISCHERGROESSE :` | **1** `2232`<br>**4** `2232`<br>**5** `2232` |
| Cement delay factor | `FAKTOR ZEMENTVERZ.:` | **1** `2248`<br>**4** `2248`<br>**5** `2248` |
| Water delay factor | `FAKTOR VEE VERZ.:` | **1** `225E` |
| Mixing time factor | `FAKTOR SEGAMISE AEG` | **1** `2274` |
| Check | `PRUEFEN` | **1** `22BB`<br>**4** `22BB`<br>**5** `22BB` |
| Total weight | `GES-GEW` | **1** `22F3`<br>**4** `22F3`<br>**5** `22F3` |
| Component weight | `KOMP-GEW` | **1** `2327`<br>**4** `2327`<br>**5** `2327` |
| Tare | `TARA` | **1** `235F`<br>**4** `235F`<br>**5** `235F` |
| Zero the scale | `NULLST.` | **1** `2394`<br>**4** `2394`<br>**5** `2394` |
| Print actual values (?) | `IW-DR.` | **1** `23D4`<br>**4** `23D4`<br>**5** `23D4` |
| Moisture fault | `STOERUNG FEUCHTE` | **1** `243A` |
| Acknowledge error | `QUITT. FEHLER` | **1** `2451`<br>**4** `2451`<br>**5** `2451` |
| Continue | `WEITER` | **1** `2465`<br>**4** `2465`<br>**5** `2465` |
| Resume dosing / acknowledge actual-value error (IWF?) | `WEITERDOSIEREN IWF-QUITTIEREN #` | **1** `246E`<br>**4** `246E`<br>**5** `246E` |
| Dosing unit no. / 0–1 | `DOS-T NR 0-1` | **1** `2495`<br>**4** `2495`<br>**5** `2495` |
| No. / value | `NR WERT` | **1** `24E3`<br>**4** `0697`, `24E3`<br>**5** `0697`, `24E3` |
| Moisture | `FEUCHTE` | **1** `24EE`<br>**4** `24EE`<br>**5** `24EE` |
| Quantity by material | `HULK ARTIKKEL` | **1** `2599` |
| Daily report / monthly report / annual report | `PAEVAPROTOKOLL KUUPROTOKOLL AASTAPROTOKOLL` | **1** `25AD` |
| Range | `VAHEMIK:` | **1** `25E8` |
| End | `END:` | **1** `25F4`, `2609`, `261E`, `2BF2`, `2FF4`, `341D`, `37AC`, `3C96`<br>**4** `25F4`, `2609`, `261E`, `2BF2`, `2FF4`, `341D`, `37AC`, `3C96`<br>**5** `25F4`, `2609`, `261E`, `2BF2`, `2FF4`, `341D`, `37AC`, `3C96` |
| Range | `VAHEMIK :` | **1** `25FC`, `2611` |
| Batch report no. | `CHARG-PROT NR:` | **1** `2641`<br>**4** `2641`<br>**5** `2641` |
| Consumption report | `VERBRAUCHS-PROTOKOLL:=` | **1** `267F`<br>**4** `267F`<br>**5** `267F` |
| Material no. / target / actual / description | `ARTIKEL-NR SOLLWERT ISTWERT BESCHREIBUNG =` | **1** `2696`<br>**4** `2696`<br>**5** `2696` |
| Material no. / target / actual / manual dosing / description | `ARTIKEL-NR SOLLWERT ISTWERT HANDDOSIERG BESCHREIBUNG` | **1** `26D4`<br>**4** `26D4`<br>**5** `26D4` |
| Page (?) | `LKULG` | **1** `2712` |
| Fill level report | `FUELLSTANDS-PROTOKOLL:` | **1** `2743`<br>**4** `2743`<br>**5** `2743` |
| Page | `SEITE` | **1** `275B`, `27CF`<br>**4** `2712`, `275B`, `27CF`<br>**5** `2712`, `275B`, `27CF` |
| Material no. / quantity / description | `ART-NR MENGE BESCHREIBUNG` | **1** `276C` |
| Manual consumption | `HANDVERBRAUCH:` | **1** `27BB`<br>**4** `27BB`<br>**5** `27BB` |
| Dosing unit / manual dosing | `DOS-T KASIDOSEERIM` | **1** `27D7` |
| From | `E VOM:` | **1** `28A3`, `3079`<br>**4** `28A3`, `3079`<br>**5** `28A3`, `3079` |
| Time | `EZEIT:` | **1** `28B8`, `308E`<br>**4** `28B8`, `308E`<br>**5** `28B8`, `308E` |
| To | `E BIS:` | **1** `28C5`, `309B`<br>**4** `28C5`, `309B`<br>**5** `28C5`, `309B` |

## Chip 1 · Customer, truck and material reports

| English | Original | Chip and hex offset |
|---|---|---|
| Quantity by customer — interim and final reports for each day, month and year | `MENGE/KUNDE TAGES-ZWISCHENPROTOKOLL MENGE/KUNDE TAGES-ABSCHLUSSPROTOKOLL MENGE/KUNDE MONATS-ZWISCHENPROTOKOLL MENGE/KUNDE MONATS-ABSCHLUSSPROTOKOLLMENGE/KUNDE JAHRES-ZWISCHENPROTOKOLL MENGE/KUNDE JAHRES-ABSCHLUSSPROTOKOLL` | **1** `297D` |
| Customer no. | `KUNDE-NR` | **1** `2B81`<br>**4** `2B81`<br>**5** `2B81` |
| Include construction site | `MIT BAUSTELLE` | **1** `2BB2`, `2FB3`, `33DD`, `376B`<br>**4** `2BB2`, `2FB3`, `33DD`, `376B`<br>**5** `2BB2`, `2FB3`, `33DD`, `376B` |
| Quantity by customer | `MENGE-KUNDE` | **1** `2BC2` |
| Day | `TAG` | **1** `2BD0`, `2FD2`, `33FB`, `378A`, `3C74`<br>**2** `5CD1`<br>**4** `2BD0`, `2FD2`, `33FB`, `378A`, `3C74`<br>**5** `2BD0`, `2FD2`, `33FB`, `378A`, `3C74` |
| Month | `MONAT` | **1** `2BD6`, `2FD8`, `3401`, `3790`, `3C7A`<br>**4** `2BD6`, `2FD8`, `3401`, `3790`, `3C7A`<br>**5** `2BD6`, `2FD8`, `3401`, `3790`, `3C7A` |
| Year | `JAHR` | **1** `2BDE`, `2FE0`, `3409`, `3798`, `3C82`<br>**4** `2BDE`, `2FE0`, `3409`, `3798`, `3C82`<br>**5** `2BDE`, `2FE0`, `3409`, `3798`, `3C82` |
| Interim | `ZWISCHEN:` | **1** `2BE5`, `2FE7`, `3410`, `379F`, `3C89`<br>**4** `25E7`, `25FC`, `2611`, `2BE5`, `2FE7`, `3410`, `379F`, `3C89`<br>**5** `25E7`, `25FC`, `2611`, `2BE5`, `2FE7`, `3410`, `379F`, `3C89` |
| Customer no. | `EKUNDEN-NR` | **1** `2C3B`<br>**4** `2C3B`<br>**5** `2C3B` |
| Total quantity (m³) | `EGESAMTMENGE(m3)` | **1** `2C49` |
| Construction site | `EBAUSTELLE` | **1** `2C93`<br>**4** `2C93`<br>**5** `2C93` |
| Quantity (m³) | `EMENGE(m3)` | **1** `2CA1` |
| Mix design no. | `EREZEPT NR:` | **1** `2CD5`<br>**4** `2CD5`<br>**5** `2CD5` |
| Interim daily report | `TAGES-ZWISCHENPROTOKOLL` | **1** `2D80`<br>**4** `2D80`<br>**5** `2D80` |
| Final daily report | `TAGES-ABSCHLUSSPROTOKOLL` | **1** `2DAC`<br>**4** `2DAC`<br>**5** `2DAC` |
| Interim monthly report | `MONATS-ZWISCHENPROTOKOLL` | **1** `2DD8`<br>**4** `2DD8`<br>**5** `2DD8` |
| Final monthly report | `MONATS-ABSCHLUSSPROTOKOLL` | **1** `2E04`<br>**4** `2E04`<br>**5** `2E04` |
| Interim annual report | `JAHRES-ZWISCHENPROTOKOLL` | **1** `2E30`<br>**4** `2E30`<br>**5** `2E30` |
| Final annual report | `JAHRES-ABSCHLUSSPROTOKOLL` | **1** `2E5C`<br>**4** `2E5C`<br>**5** `2E5C` |
| Mix design no. | `REZEPT-NR` | **1** `2F81`<br>**4** `2F81`<br>**5** `2F81` |
| Quantity by mix design | `MENGE-REZEPT` | **1** `2FC3` |
| Mix design no. / description / grade / total quantity (m³) | `EREZEPT-NR BEZEICHNUNG SORTE GESAMTMENGE(m3)` | **1** `30B0` |
| Quantity by mix design | `MENGE/REZEPT` | **1** `30EE` |
| Quantity by truck — interim and final reports for each day, month and year | `MENGE/AUTO TAGES-ZWISCHENPROTOKOLL MENGE/AUTO TAGES-ABSCHLUSSPROTOKOLL MENGE/AUTO MONATS-ZWISCHENPROTOKOLL MENGE/AUTO MONATS-ABSCHLUSSPROTOKOLLMENGE/AUTO JAHRES-ZWISCHENPROTOKOLL MENGE/AUTO JAHRES-ABSCHLUSSPROTOKOLL` | **1** `31BD` |
| Truck no. | `AUTO-NR` | **1** `33AD`<br>**4** `33AD`<br>**5** `33AD` |
| Quantity by truck | `MENGE-AUTO` | **1** `33ED` |
| Truck no. | `EAUTO-NR:` | **1** `3453`, `382D`<br>**4** `3453`, `382D`<br>**5** `3453`, `382D` |
| Total quantity | `EGESAMTMENGE:` | **1** `3460`, `37EA` |
| License plate | `EKENNZ.:` | **1** `347D`<br>**4** `347D`<br>**5** `347D` |
| Zone no. | `EZONE-NR:` | **1** `34AD`<br>**4** `34AD`<br>**5** `34AD` |
| Quantity by driver — interim and final reports for each day, month and year | `MENGE/FAHRER TAGES-ZWISCHENPROTOKOLL MENGE/FAHRER TAGES-ABSCHLUSSPROTOKOLL MENGE/FAHRER MONATS-ZWISCHENPROTOKOLL MENGE/FAHRER MONATS-ABSCHLUSSPROTOKOLLMENGE/FAHRER JAHRES-ZWISCHENPROTOKOLL MENGE/FAHRER JAHRES-ABSCHLUSSPROTOKOLL` | **1** `3549` |
| Driver no. | `FAHRER-NR` | **1** `3739`<br>**4** `3739`<br>**5** `3739` |
| Quantity by driver | `MENGE-FAHRER` | **1** `377B` |
| Driver | `EFAHRER` | **1** `37DF`<br>**4** `37DF`<br>**5** `37DF` |
| Sum of all quantities (m³) | `SUMME ALLER GESAMTMENGEN m3` | **1** `3859` |
| Dosing unit / silo / correction quantity / description | `DOS-T SILO KORREKTURMENGE BEZEICHNUNG:` | **1** `3922` |
| Silo level | `SILOSTAND :` | **1** `396F` |
| Incoming materials — interim and final reports for each day, month and year | `MATERIALANLIEFERUNGTAGES-ZWISCHENPROTOKOLL MATERIALANLIEFERUNGTAGES-ABSCHLUSSPROTOKOLL MATERIALANLIEFERUNGMONATS-ZWISCHENPROTOKOLL MATERIALANLIEFERUNGMONATS-ABSCHLUSSPROTOKOLLMATERIALANLIEFERUNGJAHRES-ZWISCHENPROTOKOLL MATERIALANLIEFERUNGJAHRES-ABSCHLUSSPROTOKOLL` | **1** `3A19`<br>**4** `3A19`<br>**5** `3A19` |
| Material delivery | `MATERIALANLIEFERUNG` | **1** `3C5E`<br>**4** `3C5E`<br>**5** `3C5E` |
| Dosing unit / total quantity (kg) | `EDOS-T: GESAMTMENGE: kg` | **1** `3CED` |
| Description / manufacturer / quantity delivered | `EBEZEICHNUNG HERSTELLER LIEFERMENGE` | **1** `3D22` |

## Chip 1 · Faults and printing

| English | Original | Chip and hex offset |
|---|---|---|
| Emergency mix design | `NOTREZEPT` | **1** `3D6B`<br>**4** `3D6B`<br>**5** `3D6B` |
| Manual operation | `HANDBETRIEB` | **1** `3D8B`<br>**4** `3D8B`<br>**5** `3D8B` |
| Code unavailable | `CODE NICHT VORHANDEN` | **1** `3DAB`<br>**4** `3DAB`<br>**5** `3DAB` |
| Memory full | `SPEICHER VOLL` | **1** `3DD3`<br>**4** `3DD3`<br>**5** `3DD3` |
| Diskette error | `DISKETTENFEHLER` | **1** `3DF7`<br>**4** `3DF7`<br>**5** `3DF7` |
| Printer off | `DRUCKER AUS` | **1** `3E1B` |
| Printer busy | `DRUCKER BELEGT` | **1** `3E3F` |
| Input error | `EINGABEFEHLER` | **1** `3E63`<br>**4** `3E63`<br>**5** `3E63` |
| Floppy drive off | `FLOPPY AUS` | **1** `3E87`<br>**4** `3E87`<br>**5** `3E87` |
| Data locked | `DATENSPERRE` | **1** `3EA7`<br>**4** `3EA7`<br>**5** `3EA7` |
| Delivery note printer off / data line interrupted | `LS-DR.AUS-DATENL.UNTERBRUCH` | **1** `3EC7`<br>**4** `3EC7`<br>**5** `3EC7` |
| Delivery note printer offline / out of paper | `LS-DR. OFF LINE-PAPIERENDE` | **1** `3EF7`<br>**4** `3EF7`<br>**5** `3EF7` |
| No response from delivery note printer | `LS-DR. OHNE RUECKMELDUNG` | **1** `3F27`<br>**4** `3F27`<br>**5** `3F27` |
| Delivery note printer error | `LS-DRUCKER FEHLER` | **1** `3F57` |
| Parity error | `PARITY ERROR` | **1** `3F87`<br>**4** `3F87`<br>**5** `3F87` |
| Print delivery note in manual mode | `LS-AUSDR. HANDBETRIEB` | **1** `3FB7`<br>**4** `3FB7`<br>**5** `3FB7` |
| Delivery note code unavailable | `LS - CODE NICHT VORHANDEN` | **1** `3FE7`<br>**4** `3FE7`<br>**5** `3FE7` |
| Fault message | `STOERMELDUNG` | **1** `4036`<br>**4** `4036`<br>**5** `4036` |
| Data transfer to plant / error code | `EDATENUEBERTRAGUNG ZU WERK: FEHLERCODE:` | **1** `406B` |
| Date | `DATUM: . .` | **1** `40D7`<br>**5** `40D7` |
| Time | `AEG : :` | **1** `40E9`<br>**4** `40E9` |

## Chip 1 · Batch records and laboratory results

| English | Original | Chip and hex offset |
|---|---|---|
| Batch report | `CHARGENPROTOKOLL` | **1** `41AB`<br>**4** `41AB`<br>**5** `41AB` |
| Batch report no. | `ECHARGENPROT.-NR:` | **1** `41BF`<br>**4** `41BF`<br>**5** `41BF` |
| Delivery note no. | `ELIEFERSCHEIN-NR:` | **1** `41D4`<br>**4** `41D4`<br>**5** `41D4` |
| Customer / construction site / mix design / truck | `E KUNDE BAUSTELLE REZEPT AUTO` | **1** `41E9`<br>**4** `41E9`<br>**5** `41E9` |
| Quantity / remaining quantity / returned quantity / added water / mixing time / flow spread / degree of compactability | `EMENGE RESTMENGE RUECKMENGE ZUGABE VESI MISCHAEG AUSBR.-M VERD.-M` | **1** `421A` |
| Kilograms | `KG` | **1** `4261`<br>**4** `4261`<br>**5** `4261` |
| Description / material no. / silo / target / actual / tolerance / deviation / moisture / water content / dry weight | `EBEZEICHG ART.-NR SILO SOLLW ISTWERT IW-TOL IW-ABW FEUCHTE W-GEH TROCKEN` | **1** `4266`<br>**4** `4266`<br>**5** `4266` |
| Rinse water | `ESPUEL VESI :` | **1** `4365` |
| Total dry aggregate | `EGESAMTZUSCHLAG TROCKEN:` | **1** `4380`<br>**4** `4380`<br>**5** `4380` |
| Water–cement ratio | `EW/Z WERT:` | **1** `43A5`<br>**4** `43A5`<br>**5** `43A5` |
| Total water | `EGESAMT VESI :` | **1** `43B6` |
| Total weight | `E GESAMTGEWICHT:` | **1** `43D0`<br>**4** `43D0`<br>**5** `43D0` |
| Laboratory values | `LABOR-WERTE` | **1** `4547`<br>**4** `4547`<br>**5** `4547` |
| Batch report no. | `CH-PROT. NR:` | **1** `456A`<br>**4** `456A`<br>**5** `456A` |
| Laboratory flow spread | `LABOR AUSBR.MASS:` | **1** `4579`, `4620`<br>**4** `4579`, `4620`<br>**5** `4579`, `4620` |
| Degree of compactability | `VERD.MASS:` | **1** `4597`, `45C2`, `463C`, `4665`<br>**4** `4597`, `45C2`, `463C`, `4665`<br>**5** `4597`, `45C2`, `463C`, `4665` |
| Displayed flow spread | `ANZEIGE AUSBR.MASS:` | **1** `45A4`, `4649`<br>**4** `45A4`, `4649`<br>**5** `45A4`, `4649` |
| Manual entry | `HANDEINGABE $` | **1** `45CF`<br>**4** `45CF`<br>**5** `45CF` |
| Reference point | `STUETZWERT :` | **1** `4602`<br>**4** `4602`<br>**5** `4602` |
| Quantity | `MENGE :` | **1** `4611` |
| Value 1 | `WERT 1` | **1** `4672`<br>**4** `4672`<br>**5** `4672` |
| Value 2 | `WERT 2` | **1** `467A`<br>**4** `467A`<br>**5** `467A` |
| Value 3 | `WERT 3` | **1** `4682`<br>**4** `4682`<br>**5** `4682` |

## Chip 1 · Consistency control and water correction

| English | Original | Chip and hex offset |
|---|---|---|
| Consistency | `KONSISTENZ` | **1** `49BD`<br>**4** `49BD`<br>**5** `49BD` |
| Mixer no. | `MISCHER NR:` | **1** `49C9`, `54EA`<br>**4** `49C9`, `54EA`<br>**5** `49C9`, `54EA` |
| Consistency check / empty check / mixer empty / APW-MI / material APW | `KONS-KONTR. LEER-KONTR. MI-LEER APW-MI MAT.APW` | **1** `49D7`<br>**4** `49D7`<br>**5** `49D7` |
| Mix design no. for consistency in manual mode | `REZEPT NR FUER KONSISTENZ IM HANDBETRIEB:` | **1** `4A15`<br>**4** `4A15`<br>**5** `4A15` |
| Effect of admixtures on consistency | `EINFLUSS VON ZUS-M AUF KONSISTENZ` | **1** `4A41`<br>**4** `4A41`<br>**5** `4A41` |
| Material no. / percentage / at liters / water correction / description | `ARTIKELNUMMER PROZ. BEI LITER VEE KORREKT. BEZEICHNUNG` | **1** `4A67` |
| Solids content of wastewater | `FESTSTOFFG. IM SCHMUTZW.:` | **1** `4AA4`<br>**4** `4AA4`<br>**5** `4AA4` |
| Filler allowance for water–cement ratio (?) | `ANR. FUELLER FUER W-Z:` | **1** `4AC5`<br>**4** `4AC5`<br>**5** `4AC5` |
| Power measurement | `MESSG.LEISTUNG` | **1** `4AE0`<br>**4** `4AE0`<br>**5** `4AE0` |
| Probe measurement | `MESSUNG SONDE` | **1** `4AF0`<br>**4** `4AF0`<br>**5** `4AF0` |
| Consistency chart | `KONSISTENZDIAGRAMM:` | **1** `4AFF`<br>**4** `4AFF`<br>**5** `4AFF` |
| Copy calibration curves from mix design | `KOPIEREN EICHKURVEN VON REZEPT:` | **1** `4BC8`<br>**4** `4BC8`<br>**5** `4BC8` |
| To mix design | `NACH REZEPT:` | **1** `4BFD`<br>**4** `4BFD`<br>**5** `4BFD` |
| Delete calibration curves | `LOESCHEN EICHKURVEN :` | **1** `4C0C`<br>**4** `4C0C`<br>**5** `4C0C` |
| Delete trend curves (?) | `LOESCHEN VERL-KURVEN:` | **1** `4C24`<br>**4** `4C24`<br>**5** `4C24` |
| Display calibration curve | `ANZEIGE EICHKURVE :` | **1** `4C3C`<br>**4** `4C3C`<br>**5** `4C3C` |
| Display trend curve (?) | `ANZEIGE VERL.-KURVE :` | **1** `4C54`<br>**4** `4C54`<br>**5** `4C54` |
| Mix design no. | `REZ.-NR:` | **1** `4C6C`, `50EB`<br>**4** `4C6C`, `50EB`<br>**5** `4C6C`, `50EB` |
| Mixer no. | `MI-NR:` | **1** `4C7D`, `50FC`<br>**4** `4C7D`, `50FC`<br>**5** `4C7D`, `50FC` |
| Reference point | `STUETZWERT:` | **1** `4C87`, `5106`<br>**4** `4C87`, `5106`<br>**5** `4C87`, `5106` |
| Mixer size as a percentage | `MI-GR IN PROZENT:` | **1** `4C96`<br>**4** `4C96`<br>**5** `4C96` |
| Quantity as a percentage | `MENGE IN PROZENT:` | **1** `5115` |
| Position / degree of compactability / flow spread (three groups) | `POS. VERD.M. AUSB.M. POS. VERD.M. AUSB.M. POS. VERD.M. AUSB.M.` | **1** `5129`<br>**4** `5129`<br>**5** `5129` |
| Consistency control parameters | `KONSISTENZ-REGELPARAMETER` | **1** `54B8`<br>**4** `54B8`<br>**5** `54B8` |
| Reference points 1, 2, 3 and 4 | `STUETZW.1 STUETZW.2 STUETZW.3 STUETZW.4` | **1** `5513`<br>**4** `5513`<br>**5** `5513` |
| Response time (probable typo, compare chip 4) | `REAKTIONSARG :` | **1** `5543` |
| Moisture probe reading | `F-SONDE MESSUNG :` | **1** `5558`<br>**4** `5558`<br>**5** `5558` |
| Water held in reserve (?) | `VORHALTE VESI :` | **1** `556D` |
| Water correction value | `VESI KORR.-WERT:` | **1** `5583` |
| Number of measurements | `ANZ. MESSUNGEN :` | **1** `5597`<br>**4** `5597`<br>**5** `5597` |
| Permitted water deviation | `ZUL. VESI ABWEI.:` | **1** `55AC` |
| Minimum and maximum water | `MIN-MAX WASSER :` | **1** `55C1`<br>**4** `55C1`<br>**5** `55C1` |
| Water learning value (?) | `LERN - VESI :` | **1** `55D6` |
| Control interval | `REGELINTERVALL :` | **1** `55EB`<br>**4** `55EB`<br>**5** `55EB` |
| Date | `DATUM :` | **1** `5600` |
| Time | `AEG :` | **1** `563F` |
| Minimum water reserve (?) | `MIN.-VORH. VESI :` | **1** `567E` |
| Calibration factor correction | `KORR.EICHFAKTOR :` | **1** `5693`<br>**4** `5693`<br>**5** `5693` |
| Preload correction | `KORREKTUR VORLAST:` | **1** `56A8`<br>**4** `56A8`<br>**5** `56A8` |
| Added-water factor | `FAKTOR ZUGABEW. :` | **1** `56BD`<br>**4** `56BD`<br>**5** `56BD` |

## Chip 2 · Service and drive diagnostics

| English | Original | Chip and hex offset |
|---|---|---|
| No translation program | `NO TRANSL.PROGR.` | **2** `1934` |
| No test RAM | `NO TEST RAM` | **2** `1946` |
| No program in test RAM | `NO PROGR.IN TEST RAM` | **2** `1954` |
| Please enter password | `PASSWORD PLEASE` | **2** `29A2` |
| Service mode | `SERVICE MODE` | **2** `29B2` |
| Hard disk / drive / head / track / sector | `WINCHESTER DRIVE HEAD SPUR SEKTOR` | **2** `4AAB` |
| Tape storage / drive / stream / segment / sector | `BANDPEICH. DRIVE STREAM SEGM. SEKTOR` | **2** `4AD4` |

## Chip 2 · Production reports and plant faults

| English | Original | Chip and hex offset |
|---|---|---|
| Invalid step address / process / process / input error | `FALSCHE STEP ADRESSE PROZ: PROZ: EINGABEFEHLER` | **2** `5000` |
| No calibration factor available / PROM full / calibration ZR (?) | `KEIN EICHF.VORH.PROM VOLLEICH ZR` | **2** `5040` |
| Read/write error | `READ WRITE ERROR` | **2** `5061` |
| Process / code / data no. | `PROZESS: CODE: DATEN-NR.:` | **2** `5074` |
| Transfer complete | `UEBERTR.FERTIG` | **2** `5090` |
| Total water / negative actual value | `GESAMTWASSER: NEGATIVER ISTWERT` | **2** `50A0` |
| Water / rinse water | `WASSER: SPUELWASSER:` | **2** `50C4` |
| Dosing unit | `DOSIERTEIL` | **2** `50E8` |
| Delivery note printer (?) | `LS-PR` | **2** `50FB` |
| Disk error / P / E | `DISK-ERROR P: E:` | **2** `5101` |
| Switching to manual mode | `UMSCHALTUNG AUF HAND` | **2** `5115` |
| Automatic | `AUTOMATIC` | **2** `512B` |
| Plant in manual mode | `ANLAGE IN HANDBETRIEB` | **2** `5136` |
| Delivery note parity error | `LS-PARITY FEHLER` | **2** `514D` |
| Delivery note printer error / switch to manual / actual-value error / manual request | `LS-DRUCKER FEHLER HANDUMSCHALTUNG ISTWERTFEHLER HANDABRUF` | **2** `516C` |
| Moisture error | `FEUCHTEFEHLER` | **2** `51E0` |
| Actual value / SN / ST | `IW SN ST` | **2** `5201` |
| N-report no. / consumption | `N-PROT. NR: VERBRAUCHS` | **2** `5219` |
| Interim / final / dosing unit / component / quantity | `ZWISCHEN- END- DOS-T KOMP HULK` | **2** `523F` |
| Production report | `PRODUKTIONS-PROTOKOLL` | **2** `526B` |
| Mix design / quantity (m³) | `REZEPT HULK (m3)` | **2** `5286` |
| Target / actual | `SOLLWERT ISTWERT` | **2** `52A3` |
| Values / fill level | `WERTE FUELLSTANDS` | **2** `52BD` |
| Total | `TOTAL` | **2** `52D0` |
| Positive / negative / end / data / dosing unit / silo / material no. | `POS NEG ENDE DATEN DOS-T SILO ART-NR` | **2** `52D6` |
| Inspection required | `PRUEFUNG ERFORDERLICH` | **2** `5301` |
| Batch missing from plant log | `CHARGE NICHT IM WERKTAGEBUCH` | **2** `5319` |
| Final total / plant log full | `ABSCHLUSSGESAMT: WTB VOLL` | **2** `5339` |
| Plant log almost full | `WTB FAST VOLL` | **2** `5355` |
| Grade / new inspection interval / ST value error (?) / edit mix design | `SORTE NEUES PRUEFINTERVALL STWERTFEHLER REZEPTBEARB.` | **2** `5366` |
| Check value / calibration factors | `KONTROLLW. EICHFAKTOREN` | **2** `53A2` |
| Memory error | `SPEICHER FEHLER` | **2** `53C2` |
| Incorrect component number | `KOMP.-NR NICHT RICHTIG` | **2** `53E2` |
| End / power off | `ENDE NETZ AUS` | **2** `5401` |
| Report printing canceled at the keyboard | `ABBRUCH PROTOKOLLAUSDRUCK DURCH TASTATUR` | **2** `5417` |
| End of report printout | `ENDE PROTOKOLLAUSDRUCK` | **2** `5447` |
| Target / actual / manual dosing / description | `SOLLWERT ISTWERT HANDDOSIERG BEZEICHNUNG` | **2** `5460` |
| Quantity by component / daily / monthly / cannot save data from the computer | `MENGE/KOMPONENTETAGES- MONATS- DATEN VON EDV NICHT SPEICHERBAR` | **2** `5490` |
| Fault | `ESTOERUNG` | **2** `54D2` |
| Fault no. | `STOERUNG NR:` | **2** `54E3` |
| Material no. | `ARTIKEL-NR` | **2** `54F0` |
| Incorrect calibration factors | `EICHFAKTOREN FALSCH` | **2** `5501` |
| Transfer error | `ULEKANDMISE _VIGA` | **2** `5522` |
| Moisture too high | `FEUCHTE ZU HOCH` | **2** `553F` |
| Incorrect check value | `KONTROLLWERT FALSCH` | **2** `555F` |
| Incorrect reference point | `STUETZWERT FALSCH` | **2** `557F` |
| Incorrect grading curves | `SIEBLINIEN FALSCH` | **2** `559F` |
| Incorrect silo assignment | `SILOBELEGUNG FALSCH` | **2** `55BF` |
| Switch to manual mode | `UMSCHALTEN AUF HANDBETRIEB` | **2** `55DF` |
| No loading program in mix design (?) | `KEIN BESCH.PROGRAMM IM REZEPT` | **2** `55FF` |
| Incorrect mixer loading program (?) | `FALSCHES BESCH.PROGR.MISCHER` | **2** `561F` |
| Invalid product code for manual consumption | `PRODUKTCODE FALSCH F.HANDVERBR` | **2** `563F` |
| Plant / site / annual | `WERK BAUST JAHRES-` | **2** `565E` |
| Plant / construction site | `WERK BAUSTELLE` | **2** `567E` |

## Chip 2 · Computer transfers, disk and order handling

| English | Original | Chip and hex offset |
|---|---|---|
| Computer disk error | `EDV DISK FEHLER` | **2** `5800` |
| Wrong computer disk | `FALSCHE EDV DISK` | **2** `5814` |
| Computer disk full | `EDV-DISK VOLL` | **2** `5828` |
| Computer disk almost full | `EDV DISK FAST VOLL` | **2** `583B` |
| Floppy drive off | `FLOPPY DISK AUS` | **2** `5850` |
| Delivery data missing from disk / incorrect data from computer | `LIEFERD.N.AUF DISKFALSCHE DATEN VON EDV` | **2** `5864` |
| Data from computer disk / invalid delivery note | `DATEN VON EDV-DISK LIEFERSCHEIN UNGUELTIG (` | **2** `5890` |
| Data to computer disk | `DATEN ZU EDV-DISK (` | **2** `58C0` |
| Invalid computer-generated delivery note | `EDV-LS UNGUELTIG (` | **2** `58D4` |
| Computer disk ready | `EDV-DISK FERTIG` | **2** `58E8` |
| Read | `READ` | **2** `58FF` |
| Write error | `WRITE ERROR` | **2** `5905` |
| Process / code / data no. / transfer complete | `PROZESS: CODE: DATEN-NR.: UEBERTR.FERTIG` | **2** `5912` |
| Error / computer no. / sequence no. / track / sector / scale from 1 to 64 | `ERROR EDV-NR LF.NR SP SEK 1 5 10 16 20 25 32 35 40 45 50 55 60 64` | **2** `5940` |
| Storage full | `SPEICHERPLATZ VOLL` | **2** `59AE` |
| Incorrect data | `DATEN FALSCH` | **2** `59C2` |
| Computer buffer full — re-enter data | `EDV BUFFER VOLL-NEUEINGABE ERFORDERLICH` | **2** `59D2` |
| Insert continuation disk / enter new disk | `FORTSETZUNGSDISKETTE EINLEGEN-EINGABE NEUE DISK` | **2** `5A00` |
| Initialization complete | `INITIALISIERUNG FERTIG` | **2** `5A37` |
| Processing complete | `BEARBEITUNG FERTIG` | **2** `5A4F` |
| Computer process busy | `EDV-PROZESS BELEGT` | **2** `5A63` |
| Status | `STATUS` | **2** `5A76` |
| Buffer empty | `BUFFER LEER` | **2** `5A7F` |
| Data already sent to computer | `DATEN SCHON AN EDV GESENDET` | **2** `5A9F` |
| Editing unavailable | `KEIN EDITIEREN MOEGLICH` | **2** `5ABF` |
| Cannot save pointer | `POINTER NICHT ABSPEICHERBAR` | **2** `5ADF` |
| Buffer full — please start the computer system | `BUFFER VOLL BITTE EDV-START` | **2** `5AFF` |
| Memory error | `SPEICHERFEHLER` | **2** `5B1F` |
| Incorrect starting data | `FALSCHE STARTDATEN` | **2** `5B3F` |
| Start a new transfer | `NEUE UEBERTRAGUNG STARTEN` | **2** `5B5F` |
| Data conversion error | `FEHLER BEI DATENUMWANDLUNG` | **2** `5B7F` |
| File name not found | `FILENAME NICHT GEFUNDEN` | **2** `5B9F` |
| Record not found | `SATZ NICHT GEFUNDEN` | **2** `5BBF` |
| Wrong computer disk inserted | `FALSCHE EDV-DISK EINGELEGT` | **2** `5BDF` |
| Transfer to plant XXX interrupted! / in / from / no order with this number / memory error / dispatch memory full / no master order / invalid order number | `0CUEBERTRAGUNG ZU ANLAGE XXX IST GESTOERT! IN VONKEIN AUFTRAG UNTER DIESER NR SPEICHER FEHLER DISPOSITIONSSPEICHER IST VOLL KEIN GRUNDAUFTRAG VORHANDEN AUFTRAGS NR IST UNZULAESSIG` | **2** `5BFC` |

## Chip 2 · Calendar, delivery notes and dispatch

| English | Original | Chip and hex offset |
|---|---|---|
| 1 Monday | `1 MONTAG` | **2** `5CD6` |
| 2 Tuesday | `2 DIENSTAG` | **2** `5CE4` |
| 3 Wednesday | `3 MITTWOCH` | **2** `5CF2` |
| 4 Thursday | `4 DONNERSTAG` | **2** `5D00` |
| 5 Friday | `5 FREITAG` | **2** `5D0E` |
| 6 Saturday | `6 SAMSTAG` | **2** `5D1C` |
| 7 Sunday | `7 SONNTAG` | **2** `5D2A` |
| Please reopen the screen and repeat the entry | `BITTE SCHIRM U. EINGABE WIEDERH.` | **2** `5D3E` |
| Material number does not exist | `ARTIKEL NR NICHT VORHANDEN` | **2** `5D5F` |
| Correct quantity delivered in the main order | `GEL.MENGE IN HAUPTAUFTR. KORR.` | **2** `5D7F` |
| Cash customer | `BARZAHLER` | **2** `5D9F` |
| Cement from mix design used | `ZEMENT AUS REZEPT EINGESETZT` | **2** `5DBF` |
| Maximum zero adjustment exceeded | `MAX. NULLSTELLWERT UEBERSCHR.` | **2** `5DDF` |
| Truck will be overloaded | `AUTO WIRD UEBERLADEN` | **2** `5DFF` |
| Computer disk is write-protected | `EDV-DISK SCHREIBGESCHUETZT` | **2** `5E1F` |
| Really delete all data? | `WIRKLICH ALLE DATEN LOESCHEN ?` | **2** `5E3F` |
| Plasticizer added at the construction site at … o’clock / added at the plant / extended working time … hours | `Zugabe von Fliessmittel auf der Baustelle um ....... Uhrim Werk erfolgt Verlaengerte Verarbeitbarkeitszeit: , Std` | **2** `5F2E` |

## Chip 3 · Mixer display and printer status

| English | Original | Chip and hex offset |
|---|---|---|
| Empty | `TYHI` | **3** `00E1` |
| Actual-value error (?) | `IWF` | **3** `00E6` |
| Offline — out of paper | `-OFF LINE-PABERILOPP` | **3** `0133` |
| Printer error | `-PRINTER VIGA` | **3** `0149` |
| Parity error | `-PARITY VIGA` | **3** `015F` |
| Printer off / data line interrupted | `-DR.AUS-DL.UNTERBRUCH` | **3** `0175` |
| No response from printer | `-DR.OHNE RUECKMELDUNG` | **3** `018B` |
| Code not used | `-KOODI EI KASUTATA` | **3** `01A1` |
| Mixer off | `M I K S E R O F F` | **3** `01E4` |
| Date | `KUUP _ \ \` | **3** `0202` |
| Time | `AEG _ _ _` | **3** `0234` |
| W1 additive | `W1 LISAAINE` | **3** `02C9` |
| W2 cement | `W2 ZEMENT` | **3** `02EA` |
| W3 water | `W3 VESI` | **3** `0413` |
| W4 chemicals | `W4 KEEMIA\` | **3** `0434` |
| Mixing time | `SEGAM AEG_` | **3** `054B` |
| Mix design / quantity / customer / construction site / truck / POL / identifier / no. / no. | `REZEPT HULK KUNDE E-OBJEKT AUTO POL\[TUNNUS NR NR` | **3** `05A1` |
| Mixer (?) | `MI_` | **3** `05E0` |
| Mix design / quantity / customer / site / truck / RUEB / ZUG / cement / ZUS / ZUS / no. | `REZEPT HULK KUNDE BAUST\ AUTO RUEB ZUG ZEM ZUS ZUS NR` | **3** `0625` |
| Cement (?) | `ZE_` | **3** `0664` |
| BD (unresolved) | `BD_` | **3** `06A6` |
| Aggregate (?) | `ZU_` | **3** `06E8` |

## Chip 3 · Mixer diagnostics and program steps

| English | Original | Chip and hex offset |
|---|---|---|
| Input error | `EINGABEFEHLER *` | **3** `61C7` |
| …operation (fragment) | `50TRIEB` | **3** `62AD` |
| Consistency error | `KONSISTENZFEHLER` | **3** `62B8` |
| No consistency table | `KEINE KONS.TABELLE` | **3** `62CB` |
| Mixer 1 power | `MI 1 LEISTUNG` | **3** `62DE` |
| Mixer 1, probe 1 | `MI 1 SONDE 1` | **3** `62EC` |
| Mixer 1, S… (fragment) | `MI 1 S` | **3** `62FA` |
| Bank / plant / P per step (eight columns) / print step assignments / new bank / set unused steps to zero | `BANK: ANLAGE:7P/STEP P/STEP P/STEP P/STEP P/STEP P/STEP P/STEP P/STEP0AUSDR.STEPBEL: NEUE BANK: FREIE STEP AUF 0:` | **3** `7A7E` |
| Invalid step / no. | `FALSCHER STEP: NR:` | **3** `7B13` |
| Absolute address | `ABSOL-ADRESSE:` | **3** `7DCA` |
| Byte address | `BYTE-ADRESSE:` | **3** `7DDA` |
| External memory code | `CODE EXTERNSP:` | **3** `7DE8` |

## Chip 4 · Alternative wording on chip 4

| English | Original | Chip and hex offset |
|---|---|---|
| Calibration data / K value / dosing data / time / moisture probe / rinse water / memory / ? | `EICH-D K-WERT DOS-DAT ZEIT F-SONDE SPUELW. SPEICHER ?` | **4** `0345`<br>**5** `0345` |
| Time | `ZEIT` | **4** `06A4`<br>**5** `06A4` |
| No. / overrun time / closing delay / maximum discharge time / settling time | `NR NACHLAUFZEIT SCHLIESSVERZOEG. MAX.ENTLEERZEIT BERUH.ZEIT` | **4** `072F`<br>**5** `072F` |
| Text for fault no. | `TEXT ZU HAIRE NR:` | **4** `0BDF`<br>**5** `0BDF` |
| Dosing unit / silo / coarse and fine feed cutoffs (?) / dosing time / weight change / minimum coarse quantity | `DOS-T SILO GROB-VH FEIN-VH DOS-ZEIT GEW-AEND MIN-GR.MENGE` | **4** `1005`<br>**5** `1005` |
| Probe no. during dosing | `SONDE-NR WAEHRD.DOSG` | **4** `114B`<br>**5** `114B` |
| Mix directory / consistency / concrete type / curing I, II, III | `SORTENVERZ. KONSISTENZ BETONSORTE NACHBEHANDLUNG I II III` | **4** `178C`<br>**5** `178C` |
| Row 5 | `RIDA 5` | **4** `17F6`, `1CD1` |
| No mix design specified | `REZEPT NICHT ANGEGEBEN:` | **4** `189C`<br>**5** `189C` |
| Mix design / strength / grading / consistency / cement / filler type | `REZEPT FESTIGKEIT KOERNUNG KONS ZEMENT FUELLER SORTE` | **4** `197A`<br>**5** `197A` |
| Search starting at mix design no. | `SUCHEN AB REZEPT NR:` | **4** `19B6`<br>**5** `19B6` |
| Material no. / moisture probe / volume / target / description / test mark | `EARTIKEL-NR F-SONDE VOL SOLLWERT BEZEICHNUNG PRUEFZEICHEN` | **4** `2157`<br>**5** `2157` |
| Water delay factor | `FAKTOR WASSERVERZ.:` | **4** `225E`<br>**5** `225E` |
| Mixing time factor | `FAKTOR MISCHZEIT :` | **4** `2274`<br>**5** `2274` |
| Moisture fault | `HAIRE NIISKUS` | **4** `243A`<br>**5** `243A` |
| Quantity by material | `HULK-ARTIKEL` | **4** `259A`<br>**5** `259A` |
| Daily report / monthly report / annual report | `TAGESPROTOKOLL MONATSPROTOKOLL JAHRESPROTOKOLL` | **4** `25AD`<br>**5** `25AD` |
| Material no. / quantity / description | `ART-NR HULK BESCHREIBUNG` | **4** `276C`<br>**5** `276C` |
| Dosing unit / manual dosing | `DOS-T HANDDOSIERUNG` | **4** `27D7`<br>**5** `27D7` |
| Quantity by customer — interim and final reports for each day, month and year | `HULK /KUNDE TAGES-ZWISCHENPROTOKOLL HULK /KUNDE TAGES-ABSCHLUSSPROTOKOLL HULK /KUNDE MONATS-ZWISCHENPROTOKOLL HULK /KUNDE MONATS-ABSCHLUSSPROTOKOLLHULK /KUNDE JAHRES-ZWISCHENPROTOKOLL HULK /KUNDE JAHRES-ABSCHLUSSPROTOKOLL` | **4** `297D`<br>**5** `297D` |
| Quantity by customer | `HULK -KUNDE` | **4** `2BC2`<br>**5** `2BC2` |
| Total quantity (m³) | `EGESAMTHULK (m3)` | **4** `2C49`<br>**5** `2C49` |
| Quantity (m³) | `EHULK (m3)` | **4** `2CA1`<br>**5** `2CA1` |
| Quantity by mix design | `HULK -REZEPT` | **4** `2FC3`<br>**5** `2FC3` |
| Mix design no. / description / grade / total quantity (m³) | `EREZEPT-NR BEZEICHNUNG SORTE GESAMTHULK (m3)` | **4** `30B0`<br>**5** `30B0` |
| Quantity by mix design | `HULK /REZEPT` | **4** `30EE`<br>**5** `30EE` |
| Quantity by truck — interim and final reports for each day, month and year | `HULK /AUTO TAGES-ZWISCHENPROTOKOLL HULK /AUTO TAGES-ABSCHLUSSPROTOKOLL HULK /AUTO MONATS-ZWISCHENPROTOKOLL HULK /AUTO MONATS-ABSCHLUSSPROTOKOLLHULK /AUTO JAHRES-ZWISCHENPROTOKOLL HULK /AUTO JAHRES-ABSCHLUSSPROTOKOLL` | **4** `31BD`<br>**5** `31BD` |
| Quantity by truck | `HULK -AUTO` | **4** `33ED`<br>**5** `33ED` |
| Total quantity | `EGESAMTHULK :` | **4** `3460`, `37EA`<br>**5** `3460`, `37EA` |
| Quantity by driver — interim and final reports for each day, month and year | `HULK /FAHRER TAGES-ZWISCHENPROTOKOLL HULK /FAHRER TAGES-ABSCHLUSSPROTOKOLL HULK /FAHRER MONATS-ZWISCHENPROTOKOLL HULK /FAHRER MONATS-ABSCHLUSSPROTOKOLLHULK /FAHRER JAHRES-ZWISCHENPROTOKOLL HULK /FAHRER JAHRES-ABSCHLUSSPROTOKOLL` | **4** `3549`<br>**5** `3549` |
| Quantity by driver | `HULK -FAHRER` | **4** `377B`<br>**5** `377B` |
| Sum of all quantities (m³) | `SUMME ALLER GESAMTHULK m3` | **4** `3859`<br>**5** `3859` |
| Dosing unit / silo / correction quantity / description | `DOS-T SILO KORREKTURHULK NIMETUS :` | **4** `3922`<br>**5** `3922` |
| Silo no. | `SILO NR :` | **4** `396F`<br>**5** `396F` |
| Dosing unit / total quantity (kg) | `EDOS-T: GESAMTHULK : kg` | **4** `3CED`<br>**5** `3CED` |
| Description / manufacturer / delivery note | `ENIMETUS VALMISTAJA SAATELEHT` | **4** `3D22`<br>**5** `3D22` |
| Printer off | `PRINTER AUS` | **4** `3E1B`<br>**5** `3E1B` |
| Printer busy | `PRINTER BELEGT` | **4** `3E3F`<br>**5** `3E3F` |
| Delivery note printer error | `LS-PRINTER VIGA` | **4** `3F57`<br>**5** `3F57` |
| Data transfer to plant / error code | `EDATENUEBERTRAGUNG ZU WERK: VEAKOOD :` | **4** `406B`<br>**5** `406B` |
| Date | `KUUP:: . .` | **4** `40D7` |
| Quantity / remaining quantity / returned quantity / added water / mixing time / flow spread / degree of compactability | `EHULK RESTHULK RUECKHULK ZUGABEWASSER MISCHZEIT AUSBR.-M VERD.-M` | **4** `421A`<br>**5** `421A` |
| Rinse water | `ESPUELWASSER:` | **4** `4365`<br>**5** `4365` |
| Total water | `EGESAMTWASSER:` | **4** `43B6`<br>**5** `43B6` |
| Quantity | `HULK :` | **4** `4611`<br>**5** `4611` |
| Material no. / percentage / at liters / water correction / description | `ARTIKELNUMMER PROZ. BEI LITER WASSERKORREK. NIMETUS` | **4** `4A67`<br>**5** `4A67` |
| Quantity as a percentage | `HULK IN PROZENT:` | **4** `5115`<br>**5** `5115` |
| Response time | `REAKTIONSZEIT :` | **4** `5543`<br>**5** `5543` |
| Water held in reserve (?) | `VORHALTE WASSER :` | **4** `556D`<br>**5** `556D` |
| Water correction value | `WASSER KORR.-WERT:` | **4** `5582`<br>**5** `5582` |
| Permitted water deviation | `ZUL. WASSERABWEI.:` | **4** `55AC`<br>**5** `55AC` |
| Water learning value (?) | `LERN - WASSER :` | **4** `55D6`<br>**5** `55D6` |
| Date | `KUUP: :` | **4** `5600`<br>**5** `5600` |
| Time | `ZEIT :` | **4** `563F`<br>**5** `563F` |
| Minimum water reserve (?) | `MIN.-VORH. WASSER:` | **4** `567E`<br>**5** `567E` |

## Chip 5 · Alternative wording on chip 5

| English | Original | Chip and hex offset |
|---|---|---|
| Row 7 | `ZEILE 7` | **5** `180A` |
| Row 8 | `ZEILE 8` | **5** `1814` |
| Row 9 | `ZEILE 9` | **5** `181E` |
| Row 10 | `ZEILE 10` | **5** `1828` |
| Row 11 | `ZEILE 11` | **5** `1833` |
| Select mix design by row number | `AUSWAHL REZEPT ZEILE NR:` | **5** `195A` |
| Row | `EZEILE` | **5** `20AF`, `219A` |
| Time | `ZEIT : :` | **5** `40E9` |
