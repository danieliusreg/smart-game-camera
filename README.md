# Smart Game Camera

[English](#smart-game-camera) | [Lietuviškai](#išmani-žaidimo-kamera)

A VILNIUS TECH university team project for the Intelligent Control Systems course (2026). A 2D Python simulation compares camera controllers that track a moving character while respecting velocity and acceleration constraints.

## Features

- Interactive Pygame simulation with three movement scenarios, including abrupt turns and observation noise.
- PD, fuzzy logic, model predictive control (MPC), and imitation-learning MLP controllers.
- Two MLP versions, each trained with two random seeds (42 and 123); V2 adds noise to training inputs.
- Separate training, validation and final test trajectories: 60 / 30 / 30, with 72,000 training steps per dataset and 210 final evaluation runs across seven variants.
- Tracking error, visibility, command smoothness, controller latency and constraint checks; CSV exports and Matplotlib charts.

## Results

Saved final-test results (30 runs per variant). Lower RMS error and command change are preferable; success means the entire character remains visible for at least 95% of the run without recorded speed or bounded acceleration-command violations.

| Controller | Mean RMS error (px) | Successful runs |
|---|---:|---:|
| PD | 37.54 | 30/30 |
| Fuzzy | 45.68 | 29/30 |
| MPC | 27.73 | 30/30 |
| MLP V1 (42) | 41.45 | 29/30 |
| MLP V1 (123) | 37.64 | 29/30 |
| MLP V2 (42) | 50.79 | 29/30 |
| MLP V2 (123) | 53.07 | 30/30 |

MPC achieved the lowest mean tracking error but greater command variation and computation latency. MLP V2 reduced mean command variation relative to V1 at both seeds, with worse mean tracking accuracy. These are results for this simulation, not general controller performance guarantees.

![Tracking error comparison](results/graphs/01_rms_error.png)

![MLP comparison](results/graphs/04_mlp_comparison.png)

Full data: [overall summary](results/overall_summary.csv), [final results](results/final_results.csv), [graphs](results/graphs/).

## Running locally (Windows PowerShell)

Python 3.11.9 is recommended by the original project documentation. Dependency installation in a fresh environment has not been independently reverified for this README update.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

The demo requires the four saved models in `models/`. Only load trusted joblib files; loading untrusted serialized models can execute code.

Controls: 1–3 PD/Fuzzy/MPC; 4–5 MLP V1/V2 (seed 42); F1–F3 scenarios; Space pause/resume; R reset; Esc exit. Each run lasts 20 simulated seconds. Green circle: character; blue rectangle: camera; yellow line: tracking error.

## Reproduction and tests

See the original Lithuanian instructions below for training, evaluation and plotting commands. Use a separate working copy because these commands overwrite model and result files. Final-test data was not used for tuning. The specification documents a shared initial-velocity simplification and the exact scope of constraint metrics.

## Team and AI assistance

This is a collaborative academic project, not a solo implementation. ChatGPT supported technical decisions, implementation, testing and analysis; the [AI decision journal](docs/ai_journal.md) records the proposals, checks and limitations. The [project specification](docs/specification.md) describes the methods and experiment design (Lithuanian).

---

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
