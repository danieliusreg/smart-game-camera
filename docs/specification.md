# 01. Išmani žaidimo kamera

## Projekto tikslas

Sukurti 2D simuliaciją, kurioje kamera seka judantį veikėją. Kamera turi judėti sklandžiai, neviršyti nustatytų judėjimo ribų ir nepamesti veikėjo.

## Sistemos būsena

- Veikėjo padėtis X ir Y koordinatėse.
- Veikėjo greitis X ir Y kryptimis.
- Kameros padėtis X ir Y koordinatėse.
- Kameros greitis X ir Y kryptimis.
- Ankstesnė valdymo komanda.

## Valdymo veiksmas

Kiekviename simuliacijos žingsnyje valdiklis apskaičiuoja kameros pagreitį X ir Y kryptimis.

## Apribojimai

- Ribotas kameros greitis.
- Ribotas kameros pagreitis.
- Fiksuotas kameros priartinimas.
- Vienodos sąlygos visiems metodams.
- Valdikliai negali matyti tikros būsimos veikėjo trajektorijos.

## Valdymo metodai

1. PD – klasikinis valdiklis.
2. Fuzzy – neraiškiosios logikos valdiklis.
3. MPC – trumpasis prognozuojantis valdymas.
4. MLP – neuroninis tinklas, mokomas iš eksperto demonstracijų.

## Testavimo scenarijai

1. Įprastas veikėjo judėjimas.
2. Staigūs veikėjo krypties pakeitimai.
3. Nematytas greičio profilis ir stebėjimo triukšmas.

## Vertinimo rodikliai

- RMS sekimo paklaida.
- Laiko dalis už kameros kadro (%).
- RMS valdymo komandos pokytis.
- Sprendimo delsa (ms).

## Sėkmės kriterijai

- Veikėjas kameros kadre išlieka bent 95 % bandymo laiko.
- Nepažeidžiamos kameros greičio ir pagreičio ribos.

## Eksperimentų planas

- Atskiri mokymo, derinimo ir galutinio testavimo duomenys.
- 3 scenarijai po 10 skirtingų bandymų.
- 2 MLP mokymo sėklos.
- Mažiausiai 150 pagrindinių vertinimo bandymų.
- Papildomas patobulinimo prieš ir po eksperimentas.
- Rezultatai išsaugomi CSV formatu.

## Naudojamos technologijos

- Python 3.11.9
- Pygame
- NumPy
- Scikit-learn
- Pandas
- Matplotlib
- GitHub

## Numatomas rezultatas

Veikianti 2D programa, leidžianti pasirinkti valdymo metodą ir scenarijų, paleisti bei sustabdyti simuliaciją, stebėti sistemos būseną, valdymo komandas ir rezultatus.