"""Recompute weighted completion from the exported site counts, without importing the simulator."""
import argparse
import csv
import math
from pathlib import Path

from openpyxl import load_workbook


def audit(path):
    book = load_workbook(path, data_only=True, read_only=True)
    try:
        records = book['airport_metrics'].values
        keys = next(records)
        rows = [dict(zip(keys, row)) for row in records if row[0] is not None]
    finally:
        book.close()
    if len(rows) < 2 or rows[-1]['机场'] != '全局合计':
        raise ValueError('Missing sites or total row')
    sites, total = rows[:-1], rows[-1]
    if len({r['机场'] for r in sites}) != len(sites):
        raise ValueError('Duplicate site identifier')
    for field in ['任务波次', '完成任务', '失败任务']:
        values = [r[field] for r in sites]
        if any(type(n) is not int or n < 0 for n in values) or sum(values) != total[field]:
            raise ValueError(f'Invalid counts or total in {field}')
    for r in rows:
        n = r['任务波次']
        if n <= 0 or n != r['完成任务'] + r['失败任务']:
            raise ValueError('Only fully resolved, non-empty runs can be compared')
        if not math.isclose(r['任务成功率(%)'], 100*r['完成任务']/n, abs_tol=.005):
            raise ValueError('Rate and counts disagree')
    return [(r['机场'], r['完成任务'], r['任务波次']) for r in sites]


def render(sites, out):
    import matplotlib.pyplot as plt
    out.mkdir(parents=True, exist_ok=True)
    with (out/'counts.csv').open('w', newline='', encoding='utf-8') as fh:
        writer = csv.writer(fh)
        writer.writerow(['site', 'completed', 'total'])
        writer.writerows(sites)
    hits = sum(k for _, k, _ in sites)
    size = sum(n for _, _, n in sites)
    macro = sum(k/n for _, k, n in sites) / len(sites)
    print(f'pooled={hits}/{size} = {hits/size:.2%}, mean across sites={macro:.2%}')
    green, navy, gray = '#087d71', '#172f42', '#cddae4'
    fig, ax = plt.subplots(figsize=(10, 4.2), facecolor='#f3f7fa')
    fig.subplots_adjust(left=.15,right=.96,bottom=.19,top=.71)
    fig.text(.05, .865, f'{hits} of {size} jobs completed', size=21, color=navy, weight='bold')
    fig.text(.05,.765,f'All jobs   {hits/size:.2%}      /      Equal weight per site   {macro:.2%}      /      Simulated workload', size=12, color=green)
    max_n = max(n for _, _, n in sites)
    for i, (site, k, n) in enumerate(sites):
        ax.barh(i,n, height=.56,color=gray)
        ax.barh(i,k, height=.56,color=green)
        ax.text(-max_n*.03,i, f'Site {site}', color=navy, weight='bold', ha='right', va='center',size=13)
        ax.text(n+max_n*.025,i,f'{k} / {n}    {k/n:.1%}',color=navy,va='center',size=12)
    ax.set_xlim(0,max_n*1.36)
    ax.set_ylim(len(sites)-.5,-.5)
    ax.axis('off')
    fig.text(.15,.085,'■  Completed', color=green, size=12)
    fig.text(.36,.085,'■  Unsuccessful', color='#647d96',size=12)
    fig.savefig(out/'completion.png',dpi=140)
    plt.close(fig)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('summary', type=Path, help='global_summary.xlsx or counts.csv')
    ap.add_argument('--out', type=Path, default=Path('docs'))
    args = ap.parse_args()
    if args.summary.suffix.lower() == '.csv':
        with args.summary.open(encoding='utf-8', newline='') as f:
            sites = [(r['site'], int(r['completed']), int(r['total'])) for r in csv.DictReader(f)]
        if not sites or any(n <= 0 or not 0 <= k <= n for _, k, n in sites):
            raise ValueError('Expected 0 <= completed <= total and total > 0')
        if len({s for s, _, _ in sites}) != len(sites):
            raise ValueError('Duplicate site identifier')
    else:
        sites = audit(args.summary)
    render(sites, args.out)
