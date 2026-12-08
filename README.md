# Išmani žaidimo kamera

VILNIUS TECH – Intelektualios valdymo sistemos, 01 tema.

2D simuliacijoje kamera seka judantį veikėją. Lyginami PD, Fuzzy, MPC ir imitacinio mokymosi MLP valdikliai. MLP turi dvi versijas ir dvi mokymo sėklas (42, 123).

## Paleidimas (Windows PowerShell)

Rekomenduojama Python 3.11.9. Komandas vykdykite projekto šakniniame aplanke.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Demonstracijai reikalingi keturi projekto aplanke models/ išsaugoti modeliai. Įkelkite tik patikimus joblib failus.

## Valdymas

| Klavišas | Veiksmas |
|---|---|
| 1 / 2 / 3 | PD / Fuzzy / MPC |
| 4 / 5 | MLP V1 / V2 (sėkla 42) |
| F1 / F2 / F3 | Įprastas judėjimas / staigūs posūkiai / greitis ir triukšmas |
| SPACE | Pauzė / tęsti |
| R | Pradėti bandymą iš naujo |
| ESC | Išeiti |

Žalias apskritimas – veikėjas, mėlynas stačiakampis – kameros kadras, geltona linija – sekimo paklaida. Bandymas trunka 20 simuliacijos sekundžių.

## Atkūrimas ir patikros

Norint iš naujo mokyti modelius ir vykdyti eksperimentus, rekomenduojama naudoti atskirą projekto kopiją, nes komandos perrašo modelius ir rezultatų failus.

```powershell
python test_cases.py
python train.py
python train_v2.py
python test_controllers.py
python test_metrics.py
python evaluate.py
python evaluate_v2.py
python evaluate_final.py
python plot_results.py
python plot_timeseries.py
```

Mokymo duomenys: 60 trajektorijų, 72 000 žingsnių. Derinimo ir galutinio testavimo rinkiniai: po 30 atskirų trajektorijų. Kiekviename rinkinyje vertinami 7 variantai (210 bandymų). Galutinio testo rezultatai nenaudojami parametrams derinti.

## Projekto struktūra

- config.py – bendrieji parametrai.
- scenarios.py, environment.py – judėjimo scenarijai ir simuliacija.
- controllers.py – valdikliai.
- metrics.py – sekimo paklaida, laikas už kadro, komandos pokytis, delsa ir ribų pažeidimai.
- train.py, train_v2.py – MLP mokymas.
- evaluate*.py – eksperimentai.
- plot*.py – grafikai.
- data/ – bandymų sąlygos.
- models/ – išmokyti modeliai.
- results/ – CSV rezultatai ir grafikai.
- docs/ – specifikacija ir AI sprendimų žurnalas.

## Dokumentacija

- [Specifikacija](docs/specification.md)
- [AI sprendimų žurnalas](docs/ai_journal.md)

Sėkmingas bandymas: visas veikėjas kadre bent 95 % laiko ir nėra užregistruotų greičio ar ribotos pagreičio komandos pažeidimų.
