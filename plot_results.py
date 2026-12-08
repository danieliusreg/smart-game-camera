from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

RESULTS = Path('results')
GRAPHS = RESULTS / 'graphs'
GRAPHS.mkdir(parents=True, exist_ok=True)

ORDER = ['PD', 'Fuzzy', 'MPC', 'MLP V1 (42)', 'MLP V1 (123)',
         'MLP V2 (42)', 'MLP V2 (123)']
SCENARIOS = {1: 'Įprastas judėjimas', 2: 'Staigūs posūkiai',
             3: 'Greitis ir triukšmas'}


def label(row):
    if row['method'] != 'MLP':
        return row['method']
    version = 'V2' if row['version'] == 'v2' else 'V1'
    return f"MLP {version} ({int(row['training_seed'])})"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(GRAPHS / f'{name}.png', dpi=300, bbox_inches='tight')
    plt.close(fig)


def scenario_plot(df, metric, ylabel, title, name):
    table = df.groupby(['variant', 'scenario'])[metric].mean().unstack()
    table = table.reindex(index=ORDER, columns=[1, 2, 3])
    table = table.rename(columns=SCENARIOS)
    ax = table.plot.bar(figsize=(11, 5), rot=20)
    ax.set(title=title, ylabel=ylabel, xlabel='Valdymo metodas')
    ax.grid(axis='y', alpha=0.25)
    ax.legend(title='Scenarijus')
    save(ax.figure, name)


def main():
    df = pd.read_csv(RESULTS / 'final_results.csv')
    df['variant'] = df.apply(label, axis=1)
    assert len(df) == 210
    assert not df.duplicated(['variant', 'test_case_id']).any()
    assert set(df['variant']) == set(ORDER)
    assert (df.groupby(['variant', 'scenario']).size() == 10).all()
    assert len(df.groupby(['variant', 'scenario'])) == 21

    # 1. Sekimo tikslumas pagal scenarijus
    scenario_plot(df, 'rms_error', 'RMS paklaida (px)',
                  'Sekimo tikslumas pagal scenarijus', '01_rms_error')

    # 2. Valdymo sklandumas pagal scenarijus
    scenario_plot(df, 'rms_action_change', 'RMS komandos pokytis (px/s²)',
                  'Valdymo sklandumas pagal scenarijus', '02_smoothness')

    # 3. Sprendimo delsa (logaritminė skalė)
    delay = df.groupby('variant')['mean_delay_ms'].mean().reindex(ORDER)
    ax = delay.plot.bar(figsize=(10, 5), rot=20, logy=True)
    ax.set(title='Vidutinė sprendimo delsa', ylabel='Delsa (ms, log skalė)',
           xlabel='Valdymo metodas')
    ax.grid(axis='y', alpha=0.25)
    save(ax.figure, '03_delay')

    # 4. MLP prieš ir po: pokytis procentais nuo V1
    mlp = df[df['method'] == 'MLP']
    metrics = ['rms_error', 'rms_action_change', 'outside_percent']
    means = mlp.groupby('version')[metrics].mean()
    change = (means.loc['v2'] / means.loc['baseline'] - 1) * 100
    change.index = ['Sekimo paklaida', 'Komandos pokytis', 'Laikas už kadro']
    ax = change.plot.bar(figsize=(9, 5), rot=0)
    ax.axhline(0, linewidth=1)
    ax.set(title='MLP V2 pokytis, palyginti su V1 (abi sėklos)',
           ylabel='Santykinis pokytis (%)', xlabel='Rodiklis')
    ax.grid(axis='y', alpha=0.25)
    save(ax.figure, '04_mlp_comparison')

    # 5. MLP mokymo kreivės
    fig, ax = plt.subplots(figsize=(9, 5))
    for version, prefix in [('V1', 'mlp'), ('V2', 'mlp_v2')]:
        for seed in [42, 123]:
            loss = pd.read_csv(RESULTS / f'{prefix}_loss_seed_{seed}.csv')
            ax.plot(loss['epoch'], loss['loss'], marker='o',
                    label=f'{version} ({seed})')
    ax.set(title='MLP mokymo kreivės', xlabel='Epocha', ylabel='Mokymo nuostolis')
    ax.set_yscale('log')
    ax.grid(alpha=0.25)
    ax.legend()
    save(fig, '05_training_loss')

    # Suvestinės ataskaitai: vidurkiai, SD, blogiausios reikšmės
    measured = ['rms_error', 'outside_percent', 'rms_action_change',
                'mean_delay_ms', 'acceleration_limits', 'speed_limits',
                'evaluation_time_seconds']
    for keys, name in [(['variant'], 'overall_summary'),
                       (['variant', 'scenario'], 'scenario_summary')]:
        groups = df.groupby(keys)
        stats = groups[measured].agg(['mean', 'std', 'max'])
        stats.columns = ['_'.join(col) for col in stats.columns]
        stats['runs'] = groups.size()
        stats['success_count'] = groups['success'].sum()
        stats['success_percent'] = 100 * stats['success_count'] / stats['runs']
        stats['violation_count_total'] = groups['violation_count'].sum()
        stats['evaluation_time_seconds_total'] = groups['evaluation_time_seconds'].sum()
        stats.to_csv(RESULTS / f'{name}.csv')

    worst = df.loc[df.groupby(['variant', 'scenario'])['rms_error'].idxmax()]
    worst.to_csv(RESULTS / 'worst_runs.csv', index=False)
    print('Sugeneruoti 5 grafikai:', GRAPHS)
    print('Sugeneruotos 3 rezultatų suvestinės:', RESULTS)


if __name__ == '__main__':
    main()