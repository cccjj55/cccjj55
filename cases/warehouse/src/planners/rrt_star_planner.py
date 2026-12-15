"""
RRT* Global Path Planner Module
Static global planning with explicit footprint and edge checks.
"""

import random
import math
from shapely.geometry import Point, LineString

class Node:
    """RRT* tree node"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self._parent = None
        self.children = set()
        self.cost = 0.0

    @property
    def parent(self):
        return self._parent

    @parent.setter
    def parent(self, value):
        if self._parent is not None:
            self._parent.children.discard(self)
        self._parent = value
        if value is not None:
            value.children.add(self)


class RRTStarPlanner:
    """
    RRT* Global Path Planner

    RRT* (Rapidly-exploring Random Tree Star) is a global path planning algorithm
    with local rewiring. This implementation stops at the first feasible path.

    Parameters:
        map_obj: Map object
        max_iter: Maximum iterations
        step_size: Extension step size
        goal_sample_rate: Goal sampling rate
        search_radius: Search radius
        robot_radius: Disc footprint in map units (0 for a point robot)
        seed: Optional seed for a private random stream
    """

    def __init__(self, map_obj, max_iter=500, step_size=0.5, goal_sample_rate=0.1,
                 search_radius=2.0, *, robot_radius=0.0, seed=None):
        if not math.isfinite(robot_radius) or robot_radius < 0:
            raise ValueError("robot_radius must be finite and nonnegative")
        self.robot_radius = robot_radius
        self.rng = random if seed is None else random.Random(seed)
        self.map = map_obj
        self.max_iter = max_iter
        self.step_size = step_size
        self.goal_sample_rate = goal_sample_rate
        self.search_radius = search_radius

    def plan(self, start, goal):
        """
        Execute RRT* path planning

        Parameters:
            start: Start point (x, y)
            goal: Goal point (x, y)

        Returns:
            list: Path point list, returns None if failed
        """
        start_node = Node(start[0], start[1])
        goal_node = Node(goal[0], goal[1])

        if self.check_collision(start_node, start_node) or self.check_collision(goal_node, goal_node):
            return None
        if self.dist(start_node, goal_node) == 0:
            return [(start_node.x, start_node.y)]

        node_list = [start_node]

        for i in range(self.max_iter):
            # Sample random point
            if self.rng.random() > self.goal_sample_rate:
                rnd_node = self.sample_random_node()
            else:
                rnd_node = goal_node

            # Find nearest node
            nearest_node = self.nearest_node(node_list, rnd_node)

            # Extend new node
            new_node = self.steer(nearest_node, rnd_node)

            if new_node and not self.check_collision(nearest_node, new_node):
                # Find nodes within neighborhood
                near_nodes = self.near_nodes(node_list, new_node)

                # Choose optimal parent node
                new_node = self.choose_parent(near_nodes, nearest_node, new_node)

                # Add new node
                node_list.append(new_node)

                # Rewire
                self.rewire(node_list, near_nodes, new_node)

                # Check if goal is reached
                gap = self.dist(new_node, goal_node)
                if gap == 0:
                    goal_node = new_node
                    break
                if gap <= self.step_size and not self.check_collision(new_node, goal_node):
                    goal_node.parent = new_node
                    goal_node.cost = new_node.cost + self.dist(new_node, goal_node)
                    node_list.append(goal_node)
                    break

        # Extract path
        if goal_node.parent is None:
            return None  # Planning failed

        path = self.extract_path(goal_node)

        # Path optimization: remove redundant nodes
        if path:
            path = self.optimize_path(path)

        return path

    def sample_random_node(self):
        """Sample random node"""
        x = self.rng.uniform(0, self.map.width)
        y = self.rng.uniform(0, self.map.height)
        return Node(x, y)

    def nearest_node(self, node_list, rnd_node):
        """Find nearest node"""
        min_dist = float('inf')
        nearest = None
        for node in node_list:
            dist = self.dist(node, rnd_node)
            if dist < min_dist:
                min_dist = dist
                nearest = node
        return nearest

    def steer(self, from_node, to_node):
        """Extend new node from from_node toward to_node"""
        dist = self.dist(from_node, to_node)
        if dist <= self.step_size:
            return Node(to_node.x, to_node.y)

        theta = math.atan2(to_node.y - from_node.y, to_node.x - from_node.x)
        new_x = from_node.x + self.step_size * math.cos(theta)
        new_y = from_node.y + self.step_size * math.sin(theta)

        new_node = Node(new_x, new_y)
        return new_node

    def check_collision(self, from_node, to_node):
        """Check if path between two nodes collides"""
        return self._blocked((from_node.x, from_node.y), (to_node.x, to_node.y))

    def _blocked(self, start, end):
        # The inset workspace is convex, so checking both endpoints suffices.
        r = self.robot_radius
        for x, y in (start, end):
            if not (r <= x <= self.map.width - r and r <= y <= self.map.height - r):
                return True
        segment = Point(start) if start == end else LineString([start, end])
        return any(segment.distance(obs) <= r for obs in self.map.get_all_obstacles())

    def near_nodes(self, node_list, new_node):
        """Find nodes within neighborhood of new node"""
        r = min(self.search_radius * math.sqrt(math.log(len(node_list)) / len(node_list)), self.step_size)
        near_nodes = []
        for node in node_list:
            if self.dist(node, new_node) <= r:
                near_nodes.append(node)
        return near_nodes

    def choose_parent(self, near_nodes, nearest_node, new_node):
        """Choose optimal parent node"""
        if not near_nodes:
            new_node.parent = nearest_node
            new_node.cost = nearest_node.cost + self.dist(nearest_node, new_node)
            return new_node

        min_cost = nearest_node.cost + self.dist(nearest_node, new_node)
        best_parent = nearest_node

        for near_node in near_nodes:
            if not self.check_collision(near_node, new_node):
                cost = near_node.cost + self.dist(near_node, new_node)
                if cost < min_cost:
                    min_cost = cost
                    best_parent = near_node

        new_node.parent = best_parent
        new_node.cost = min_cost
        return new_node

    def rewire(self, node_list, near_nodes, new_node):
        """Rewire optimization"""
        for near_node in near_nodes:
            if near_node == new_node.parent:
                continue

            if not self.check_collision(new_node, near_node):
                new_cost = new_node.cost + self.dist(new_node, near_node)
                if new_cost < near_node.cost:
                    near_node.parent = new_node
                    near_node.cost = new_cost
                    # Recursively update child node costs
                    self.update_children_cost(near_node)

    def update_children_cost(self, node):
        """Propagate rewires through every descendant, even for deep trees."""
        pending = [node]
        while pending:
            parent = pending.pop()
            for child in parent.children:
                child.cost = parent.cost + self.dist(parent, child)
                pending.append(child)

    def extract_path(self, goal_node):
        """Extract path"""
        path = []
        node = goal_node
        while node is not None:
            path.append((node.x, node.y))
            node = node.parent
        path.reverse()
        return path

    def dist(self, node1, node2):
        """Calculate distance between two nodes"""
        return math.sqrt((node1.x - node2.x)**2 + (node1.y - node2.y)**2)

    def optimize_path(self, path):
        """Keep the farthest visible waypoint using the same footprint as planning."""
        if not path:
            return path
        result = [path[0]]
        i = 0
        while i < len(path) - 1:
            for j in range(len(path) - 1, i, -1):
                if not self._blocked(path[i], path[j]):
                    result.append(path[j])
                    i = j
                    break
            else:
                return None
        return result
