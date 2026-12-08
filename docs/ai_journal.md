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

## MLP patobulinimas – atsparumas stebėjimo triukšmui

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