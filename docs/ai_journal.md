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