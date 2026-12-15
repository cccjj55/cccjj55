"""Seeded warehouse routing comparison. Run with python -m scripts.warehouse_case."""
from argparse import ArgumentParser
import json
from pathlib import Path

from shapely.geometry import LineString

from src.envs.grid_map import GridMap
from src.envs.robot import DiffDriveRobot
from src.planners.rrt_star_planner import RRTStarPlanner

START = (1., 4.)
GOAL = (13., 4.)
RADIUS = DiffDriveRobot().radius
PLANNING_RADII = (0., RADIUS, RADIUS + 0.10)
OPTIONS = dict(max_iter=2000, step_size=0.65, search_radius=4.0, goal_sample_rate=0.1)


def warehouse():
    grid = GridMap(14, 8)
    for x in (2, 6, 10):
        for y in (1.6, 4.2):
            grid.add_rectangle((x, y), 2, 2.2)
    return grid


def trial(grid, seed, planning_radius):
    path = RRTStarPlanner(grid, seed=seed, robot_radius=planning_radius, **OPTIONS).plan(START, GOAL)
    row = dict(seed=seed, planning_radius_m=planning_radius, path=path, valid=False,
               length_m=None, clearance_m=None)
    if path is None:
        return row
    # Audit the complete polyline against the actual robot, even for point planning.
    route = LineString(path)
    left, bottom, right, top = route.bounds
    wall = min(left, bottom, grid.width - right, grid.height - top)
    rack = min(route.distance(obs) for obs in grid.get_all_obstacles())
    return dict(row, length_m=route.length, clearance_m=min(wall, rack) - RADIUS,
                valid=wall >= RADIUS and rack > RADIUS)


def draw(grid, point, disc, filename):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle

    ink, faint, red, green = '#132c42', '#667f90', '#ce492e', '#007f73'
    fig = plt.figure(figsize=(13.5, 6.6), facecolor='#f8fafc')
    fig.text(.045, .90, 'Can a 50 cm robot fit through a 40 cm gap?',
             fontsize=24, weight='bold', color=ink)
    fig.text(.045, .842, 'RRT*   /   14 × 8 m warehouse   /   same start, goal and seed   /   static geometry',
             fontsize=13, color=faint)
    ax = fig.add_axes([.035, .085, .635, .695])
    ax.set(xlim=(0, 14), ylim=(0, 8), aspect='equal')
    ax.set_facecolor('#ffffff')
    ax.set_xticks(range(0, 15, 2))
    ax.set_yticks(range(0, 9, 2))
    ax.tick_params(labelsize=11, colors=faint, length=0, pad=6)
    ax.set_axisbelow(True)
    ax.grid(color='#edf2f6', linewidth=1)
    for spine in ax.spines.values():
        spine.set_color('#b9c6d0')
    for i, obs in enumerate(grid.get_all_obstacles()):
        x, y, x1, y1 = obs.bounds
        ax.add_patch(Rectangle((x, y), x1-x, y1-y, color='#cedbe6'))
        for j in range(3):
            ax.add_patch(Rectangle((x+.08, y+.09+j*.70), 1.84, .62, color='#e3ebf2'))
        ax.text(x+1, y+1.1, f'RACK  {i+1:02}', ha='center', va='center',
                fontsize=10, weight='bold', color='#496780')
    for row, color, style in ((point, red, '--'), (disc, green, '-')):
        route = LineString(row['path'])
        ax.fill(*route.buffer(RADIUS).exterior.xy, color=color, alpha=.18, lw=0)
        ax.plot(*route.xy, ls=style, lw=2.8, color=color)
    for xy, label in [(START, 'PICK'), (GOAL, 'PACK')]:
        ax.add_patch(Circle(xy, RADIUS, fc=ink, ec='white', lw=1.5, zorder=5))
        ax.text(xy[0], xy[1]+.5, label, ha='center', fontsize=11, weight='bold', color=ink)
    for y, row, label, color in [(.717, point, '01    POINT MODEL', red),
                                 (.435, disc, '02    DISC MODEL', green)]:
        fig.text(.70, y, label, fontsize=13, weight='bold', color=color)
        fig.text(.70, y-.093, f"{row['length_m']:.2f} m", fontsize=31, weight='bold', color=ink)
        gap = row['clearance_m'] * 100
        fig.text(.70, y-.153, f"{abs(gap):.1f} cm " + ('clearance' if gap > 0 else 'overlap'),
                 fontsize=16, weight='bold', color=color)
    fig.text(.70, .103, 'Shading shows the swept footprint.\nSeed 0   /   no controller or policy',
             fontsize=12, linespacing=1.5, color=faint)
    fig.savefig(filename, dpi=125)
    plt.close(fig)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path('results/warehouse'))
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    grid = warehouse()
    rows = [trial(grid, seed, radius) for seed in range(20) for radius in PLANNING_RADII]
    report = dict(start=START, goal=GOAL, robot_radius_m=RADIUS,
                  workspace_m=[grid.width, grid.height],
                  rack_bounds_m=[r.bounds for r in grid.get_all_obstacles()],
                  planner=OPTIONS, runs=rows)
    (args.out / 'warehouse_cases.json').write_text(
        json.dumps(report, indent=2, allow_nan=False) + '\n', encoding='utf8')
    for radius in PLANNING_RADII:
        subset = [r for r in rows if r['planning_radius_m'] == radius]
        print(f"radius={radius:.2f} m   found={sum(r['path'] is not None for r in subset)}"
              f"   footprint-valid={sum(r['valid'] for r in subset)}/{len(subset)}")
    if not rows[0]['path'] or rows[0]['valid'] or not rows[1]['valid']:
        raise RuntimeError('Seed 0 failed to reproduce the narrow-aisle counterexample')
    draw(grid, rows[0], rows[1], args.out / 'warehouse_clearance.png')


if __name__ == '__main__':
    main()
