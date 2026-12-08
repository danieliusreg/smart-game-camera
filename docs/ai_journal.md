# AI sprendimų žurnalas

Projektas: 01. Išmani žaidimo kamera

Naudojamas AI įrankis: ChatGPT.

## 1 sprendimas – temos ir technologijų pasirinkimas

**Data:** 2026-11-26

**Užduotis AI:** Išanalizuoti namų darbo reikalavimus, palyginti temas ir pasiūlyti tinkamą įgyvendinimo būdą.

**AI pasiūlymas:** Pasirinkti išmanios žaidimo kameros temą ir naudoti Python bei Pygame.

**Patikrinimas:** Temos reikalavimai palyginti su dėstytojo pateiktu užduoties aprašu. Python aplinka sukurta, reikalingos bibliotekos sėkmingai įdiegtos.

**Priimtas sprendimas:** Pasirinkta 01 tema. Projektas kuriamas naudojant Python, Pygame ir GitHub.

**Pagrindimas:** Nedidelė 2D aplinka leidžia daugiau dėmesio skirti valdymo metodams, eksperimentams ir rezultatų analizei.


## 2 sprendimas – PD valdiklis ir judėjimo apribojimai

**Data:** 2026-11-26

**Užduotis AI:** Padėti įgyvendinti PD valdiklį ir kameros greičio bei pagreičio ribojimą.

**AI pasiūlymas:** Kameros pagreitį apskaičiuoti pagal padėties ir greičio paklaidas. Naudoti pradinius Kp = 4 ir Kd = 3 parametrus.

**Patikrinimas:** Atliktos trys programinės patikros:

1. Rankinio skaičiavimo palyginimas – gauta komanda [450, 0].
2. Nulinės paklaidos patikra – gauta komanda [0, 0].
3. Greičio ir pagreičio ribų patikra – per 1200 simuliacijos žingsnių ribos neviršytos.

Visos trys patikros sėkmingos. Vizualiai patikrinta, kad kamera seka veikėją.

**Priimtas sprendimas:** Palikti PD valdiklį kaip bazinį palyginimo metodą.

**Pagrindimas:** Valdiklis veikia pagal numatytą formulę ir laikosi nustatytų ribų. Parametrų optimalumas dar nevertintas.

## 3 sprendimas – MLP patobulinimas – atsparumas stebėjimo triukšmui

**Data:** 2026-12-08

**Užduotis AI:** Išanalizuoti derinimo eksperimentų rezultatus ir pasiūlyti vieną pagrįstą valdymo metodo patobulinimą.

**Nustatyta problema:** Trečiajame scenarijuje MLP modelis su sėkla 42 bandyme validation_3_6 pasiekė 111,76 px RMS sekimo paklaidą, o veikėjas už kadro buvo 13,58 % laiko. Bandymas neatitiko nustatyto sėkmės kriterijaus.

**AI pasiūlymas:** Papildyti mokymo įvestis padėties ir greičio triukšmu, nekeičiant eksperto komandų, modelio architektūros ir mokymo biudžeto.

**Priimtas sprendimas:** Sukurti atskirą MLP V2 versiją ir pakartoti mokymą su sėklomis 42 ir 123.

**Hipotezė:** Modelis taps atsparesnis stebėjimo triukšmui, sumažės sekimo paklaida ir laikas už kadro.

**Patikrinimas:** Bus atliktas pakartotinis vertinimas. Pradiniai modeliai išsaugomi prieš patobulinimą. Galutinio testavimo duomenys mokymui nenaudojami.

**Patikrinimo rezultatai:** Atlikta 60 papildomų derinimo eksperimentų. Vidutinis RMS komandos pokytis sumažėjo nuo 44,25 iki 27,70 (37,4 %), tačiau RMS sekimo paklaida padidėjo nuo 40,68 iki 51,92 px (27,6 %).

**Hipotezės įvertinimas:** Hipotezė pasitvirtino iš dalies. Valdymas tapo sklandesnis, tačiau bendras sekimo tikslumas suprastėjo. Konkrečiame validation_3_6 bandyme su sėkla 42 laikas už kadro sumažėjo nuo 13,58 % iki 4,75 %.

**Išvada:** Patobulinimas atskleidė kompromisą tarp valdymo sklandumo ir sekimo tikslumo. Abi modelio versijos išsaugomos galutiniam vertinimui.

## 4 sprendimas – rezultatų matavimas ir patikros

**Užduotis AI:** Sukurti RMS paklaidos, matomumo, komandų pokyčio ir delsos matavimą bei automatines patikras.

**AI pasiūlymas:** Kaupti kvadratines paklaidas kiekviename žingsnyje ir apskaičiuoti RMS bandymo pabaigoje. Matomumui tikrinti visą veikėjo apskritimą.

**Patikrinimas:** Vartotojas paleido test_metrics.py ir test_controllers.py, visos terminale išvardytos patikros praėjo. Rankinis RMS pavyzdys: sqrt(30² + 40²) = 50 px, programos rezultatas 50 px. Taip pat patikrintos kryptys, MPC būsenos nekeičiamumas ir triukšmo atkuriamumas.

**Sprendimas ir pagrindimas:** Palikti matavimo formules; ribotuvų suveikimus skirti nuo pažeidimų.

## 5 sprendimas – galutinių rezultatų vaizdavimas

**Užduotis AI:** Parengti grafikus iš galutinių CSV rezultatų ir laiko eilučių.

**AI pasiūlymas:** Lyginti scenarijus, delsą logaritminėje skalėje, mokymo kreives ir MLP versijų pokyčius. Papildomai pakartoti test_3_9 su visais variantais nekeičiant parametrų.

**Patikrinimas:** Vartotojas sugeneravo ir pateikė septynis grafikus. Vizualiai patikrintos ašys, legendos ir kreivės. Pakartotinio test_3_9 bandymo 8400 įrašų RMS paklaidos perskaičiuotos iš timeseries.csv; visų septynių variantų reikšmės sutapo su ankstesniais rezultatais iki 0,01 px. Kiti rodikliai šiuo būdu netikrinti.

**Sprendimas ir pagrindimas:** Grafikus naudoti ataskaitai, pirmojo grafiko legendą prireikus perkelti. Galutinio testo rezultatais valdikliai neperderinami.

## 6 sprendimas – atkuriamumo taisymas

**Užduotis AI:** Patikrinti GitHub projektą ir sutvarkyti dokumentaciją bei paleidimo kliūtis.

**AI pasiūlymas:** MLP modelius užkrauti tik tada, kai jų reikia, ir laikyti atmintyje, kad PD eksperto duomenis būtų galima generuoti net nesant išmokytų modelių.

**Patikrinimas:** Peržiūrėtas pirminis kodas: modeliai buvo užkraunami importuojant controllers.py. Pakeitimas pateiktas atskiroje šakoje. Vartotojas paleido atnaujintas valdiklių ir statistikos patikras; pateiktame išraše patvirtintos abi V2 sėklos, tačiau MPC judėjimo ribų eilutė nepateikta. Laikinai pervadinus models aplanką, PD importas suveikė. Atskiroje laikinoje kopijoje be modelių, naudojant esamą Python 3.11.9 virtualią aplinką, sėkmingai paleisti train.py ir train_v2.py: visų keturių modelių epochų skaičiai (15, 14, 16, 16) ir nuostoliai (0,000057; 0,000073; 0,000126; 0,000095) sutapo pateiktu tikslumu. Naujos aplinkos diegimas ir svorių tapatumas netikrinti. Pirmojo MLP iškvietimo delsa po pakeitimo gali apimti modelio įkėlimą.

**Sprendimas ir pagrindimas:** Patikrintas techninis atkuriamumo taisymas, nekeičiantis valdiklių formulių, modelių svorių ar išsaugotų eksperimentų rezultatų. Galutinis priėmimas po komandos patikros.
