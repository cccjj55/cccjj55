import math

import pytest

from scripts.warehouse_case import RADIUS, trial, warehouse
from src.envs.grid_map import GridMap
from src.planners.rrt_star_planner import Node, RRTStarPlanner


def test_short_goal_connection_across_wall_fails():
    grid = GridMap(4, 2)
    grid.add_rectangle((2.3, 0), 0.1, 2)
    planner = RRTStarPlanner(grid, max_iter=1, step_size=1.0, goal_sample_rate=1)
    # The first extension reaches x=2, within one step of the goal.
    # Its final 0.75 m segment is blocked by the thin wall.
    assert planner.plan((1, 1), (2.75, 1)) is None


def test_rewire_propagates_costs_and_removes_old_child_link():
    planner = RRTStarPlanner(GridMap())
    root, detour, shortcut = Node(0, 0), Node(0, 4), Node(1, 0)
    pivot, child, leaf = Node(2, 0), Node(2, 1), Node(2, 2)
    nodes = [root, detour, shortcut, pivot, child, leaf]
    for n, parent in [(detour, root), (shortcut, root), (pivot, detour),
                      (child, pivot), (leaf, child)]:
        n.parent = parent
        n.cost = parent.cost + planner.dist(parent, n)
    planner.rewire(nodes, [pivot], shortcut)
    assert pivot.parent is shortcut
    assert pivot not in detour.children and pivot in shortcut.children
    assert [n.cost for n in (pivot, child, leaf)] == [2, 3, 4]


def test_optimisation_preserves_clearance_near_shelf():
    grid = GridMap(6, 4)
    grid.add_rectangle((2, 1), 2, 1)
    path = [(1, 2.1), (3, 3), (5, 2.1)]
    assert RRTStarPlanner(grid).optimize_path(path) == [path[0], path[-1]]
    assert RRTStarPlanner(grid, robot_radius=.25).optimize_path(path) == path


def test_zero_radius_still_detects_occupied_point():
    grid = GridMap()
    grid.add_rectangle((1, 1), 1, 1)
    assert grid.is_in_collision((1.5, 1.5))
    assert RRTStarPlanner(grid).plan((1.5, 1.5), (1.5, 1.5)) is None


def test_invalid_boundary_and_coincident_endpoints():
    grid = GridMap()
    planner = RRTStarPlanner(grid, robot_radius=.25)
    assert planner.plan((1, 1), (1, 1)) == [(1, 1)]
    assert planner.plan((.1, 1), (1, 1)) is None
    assert planner.plan((1, 1), (1, 9.9)) is None
    assert grid.is_in_collision((1, 9.9), .25)


@pytest.mark.parametrize("radius", [-0.01, math.inf, math.nan])
def test_invalid_footprint_rejected(radius):
    with pytest.raises(ValueError):
        RRTStarPlanner(GridMap(), robot_radius=radius)


def test_warehouse_counterexample_is_reproducible():
    grid = warehouse()
    point = trial(grid, 0, 0.)
    disc = trial(grid, 0, RADIUS)
    assert point["length_m"] == pytest.approx(12)
    assert point["clearance_m"] == pytest.approx(-.05)
    assert not point["valid"]
    assert disc["valid"] and disc["clearance_m"] > 0
    assert disc["length_m"] > point["length_m"]
    assert trial(grid, 0, RADIUS) == disc


def test_extra_margin_survives_the_final_shortcut():
    row = trial(warehouse(), 0, RADIUS + .10)
    assert row["valid"] and row["clearance_m"] >= .10
