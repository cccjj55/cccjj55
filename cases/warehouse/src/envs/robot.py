"""
Robot Kinematics Module
Provides kinematic model and control for differential drive robots.
"""

import numpy as np

class DiffDriveRobot:
    """
    Two-wheel differential drive robot kinematic model (simplified model)

    This model implements the basic kinematic characteristics of a two-wheel differential drive robot.
    Uses forward Euler integration for state updates.

    State variables:
        x, y: Robot position coordinates (meters)
        theta: Robot heading angle (radians)
        v: Linear velocity (meters/second)
        omega: Angular velocity (radians/second)

    Control inputs:
        v_cmd: Desired linear velocity
        omega_cmd: Desired angular velocity

    Attributes:
        radius (float): Robot radius, used for collision detection (meters)
        max_v (float): Maximum linear velocity
        max_omega (float): Maximum angular velocity
    """
    def __init__(self, x=0., y=0., theta=0., max_v=1.5, max_omega=1.8):
        """
        Initialize robot

        Parameters:
            x (float): Initial x coordinate, default 0.0
            y (float): Initial y coordinate, default 0.0
            theta (float): Initial heading angle (radians), default 0.0
            max_v (float): Maximum linear velocity, default 1.5 m/s
            max_omega (float): Maximum angular velocity, default 1.8 rad/s
        """
        self.x = x
        self.y = y
        self.theta = theta
        self.v = 0.0
        self.omega = 0.0
        self.max_v = max_v
        self.max_omega = max_omega
        self.radius = 0.25  # Robot radius (meters), used for collision detection

    def step(self, ctrl, dt):
        """
        Execute one step of kinematic update

        Updates robot state using forward Euler method. Control inputs are clipped to allowed range.

        Parameters:
            ctrl (tuple): Control input (v_cmd, omega_cmd)
                v_cmd: Desired linear velocity
                omega_cmd: Desired angular velocity
            dt (float): Time step (seconds)
        """
        v_cmd, w_cmd = ctrl
        # Clip control inputs to allowed range
        v = float(np.clip(v_cmd, -self.max_v, self.max_v))
        w = float(np.clip(w_cmd, -self.max_omega, self.max_omega))
        # Update state using forward Euler integration
        self.x += v * np.cos(self.theta) * dt
        self.y += v * np.sin(self.theta) * dt
        self.theta += w * dt
        self.v = v
        self.omega = w

    def state(self):
        """
        Get current state vector

        Returns:
            np.ndarray: State vector [x, y, theta, v, omega]
        """
        return np.array([self.x, self.y, self.theta, self.v, self.omega])
