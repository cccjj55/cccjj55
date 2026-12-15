"""
Grid map module
Provides the representation and management of continuous two-dimensional maps, including the handling of both static and dynamic obstacles.
"""

import numpy as np
import shapely
from shapely.geometry import Point, Polygon

class GridMap:

    def __init__(self, width=10.0, height=10.0):
        self.width = width
        self.height = height
        self.static_obstacles = []
        self.dynamic_obstacles = []

    def add_circle(self, center, radius, dynamic=False, vel=(0.0,0.0)):
        c = Point(center).buffer(radius, resolution=32)
        if dynamic:
            self.dynamic_obstacles.append({'shape': c, 'vel': np.array(vel)})
        else:
            self.static_obstacles.append(c)

    def add_rectangle(self, bottom_left, width, height, dynamic=False, vel=(0.0,0.0)):
        x,y = bottom_left
        poly = Polygon([(x,y),(x+width,y),(x+width,y+height),(x,y+height)])
        if dynamic:
            self.dynamic_obstacles.append({'shape': poly, 'vel': np.array(vel)})
        else:
            self.static_obstacles.append(poly)

    def is_in_collision(self, point, radius=0.0):
        if not np.isfinite(radius) or radius < 0:
            raise ValueError("radius must be finite and nonnegative")
        x, y = point
        if not (radius <= x <= self.width - radius and radius <= y <= self.height - radius):
            return True
        # Point.buffer(0) is empty, so compare actual distance for every radius.
        p = Point(point)
        return any(p.distance(obs) <= radius for obs in self.get_all_obstacles())

    def step_dynamic(self, dt):
        new_dyn = []
        for d in self.dynamic_obstacles:
            geom = d['shape']
            vx,vy = d['vel']
            moved = shapely.affinity.translate(geom, xoff=vx*dt, yoff=vy*dt)
            minx, miny, maxx, maxy = moved.bounds
            vel = d['vel'].copy()
            if minx < 0 or maxx > self.width:
                vel[0] *= -1
                moved = shapely.affinity.translate(geom, xoff=vel[0]*dt, yoff=vel[1]*dt)
            if miny < 0 or maxy > self.height:
                vel[1] *= -1
                moved = shapely.affinity.translate(geom, xoff=vel[0]*dt, yoff=vel[1]*dt)
            new_dyn.append({'shape': moved, 'vel': vel})
        self.dynamic_obstacles = new_dyn

    def get_all_obstacles(self):
        return self.static_obstacles + [d['shape'] for d in self.dynamic_obstacles]

    def ray_cast(self, origin, angle, max_range=5.0, steps=200):
        ox, oy = origin
        xs = np.linspace(0, max_range, steps)
        for r in xs:
            x = ox + r * np.cos(angle)
            y = oy + r * np.sin(angle)
            if x < 0 or x > self.width or y < 0 or y > self.height:
                return r
            for s in self.get_all_obstacles():
                if s.contains(Point(x,y)):
                    return r
        return max_range
