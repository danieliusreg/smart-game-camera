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

## Galutinė realizacija

- Simuliacijos žingsnis: 1/60 s; bandymas: 20 s (1200 žingsnių).
- Aplinka: 1100 × 700 px; kameros kadras: 400 × 300 px; veikėjo spindulys: 12 px.
- Didžiausias kameros greitis: 300 px/s; pagreitis: 600 px/s² (vektoriaus normos).
- PD: Kp = 4, Kd = 3.
- Fuzzy: trys priklausomybės kiekvienai įvesčiai, devynios taisyklės vienai ašiai.
- MPC: 25 kandidatų kombinacijos, pastovi komanda prognozės horizonte (30 žingsnių), veikėjo greitis prognozėje laikomas pastoviu. Paklaidos svoris 1, komandos pokyčio svoris 0,01.
- MLP: 6 įvestys (padėties ir greičio paklaidų bei ankstesnės komandos komponentės), 32 ReLU neuronai, 2 išvestys, 290 mokomų parametrų, StandardScaler ir Adam, iki 100 epochų, mokymo sėklos 42 ir 123.
- V2: prie mokymo įvesčių pridedamas normalusis triukšmas (padėties σ = 5 px, greičio σ = 10 px/s, sėkla 2026), eksperto komandos nekeičiamos.
- Mokymas: 60 trajektorijų iš pirmų dviejų scenarijų (72 000 žingsnių vienam duomenų rinkiniui); derinimas ir testas: po 30 atskirų trajektorijų, 150 pradinių ir 60 V2 bandymų kiekviename rinkinyje.
- Matomumas: visas veikėjo apskritimas turi tilpti kameros kadre. Komandos pokytis skaičiuojamas nuo ankstesnės ribotos komandos (pradinė – nulinė). Delsa – valdiklio iškvietimo trukmė, ne viso kadro trukmė.

## Ribotumai

MPC prognozuoja tik pagal dabartinius stebėjimus, tačiau aplinkos pradinio greičio reikšmė visiems metodams apskaičiuojama vieno žingsnio pirmyn skirtumu. Tai bendras inicializacijos supaprastinimas; vėliau greitis skaičiuojamas iš praėjusio žingsnio. Galutinių eksperimentų aplinka dėl palyginamumo nekeičiama. Ribų pažeidimų rodiklis tikrina kameros greitį ir ribotą pagreičio komandą, o ribotuvų suveikimai registruojami atskirai.
