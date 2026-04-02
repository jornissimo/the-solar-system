import numpy as np
from manim import *

class FullSolarSystem(MovingCameraScene):
    def construct(self):
        # Planets
        planets_config = {
            "Mercury": {"a": 0.8, "e": 0.205, "color": GRAY, "speed": 1.5, "radius": 0.05},
            "Venus":   {"a": 1.3, "e": 0.007, "color": ORANGE, "speed": 1.1, "radius": 0.08},
            "Earth":   {"a": 2.0, "e": 0.017, "color": BLUE, "speed": 0.9, "radius": 0.09},
            "Mars":    {"a": 2.8, "e": 0.093, "color": RED, "speed": 0.7, "radius": 0.07},
            "Jupiter": {"a": 4.2, "e": 0.048, "color": LIGHT_BROWN, "speed": 0.4, "radius": 0.18},
            "Saturn":  {"a": 5.8, "e": 0.056, "color": GOLD, "speed": 0.25, "radius": 0.15},
            "Uranus":  {"a": 7.2, "e": 0.046, "color": TEAL, "speed": 0.15, "radius": 0.12},
            "Neptune": {"a": 8.5, "e": 0.010, "color": DARK_BLUE, "speed": 0.1, "radius": 0.12},
        }
        
        # Moons
        moons_map = {
            "Earth": [
                {"name": "Moon", "a": 0.25, "e": 0.05, "color": WHITE, "speed": 3.0, "r": 0.03}
            ],
            "Mars": [
                {"name": "Phobos", "a": 0.15, "e": 0.01, "color": GRAY_A, "speed": 4.5, "r": 0.02},
                {"name": "Deimos", "a": 0.22, "e": 0.00, "color": GRAY_B, "speed": 3.5, "r": 0.02}
            ],
            "Jupiter": [
                {"name": "Io", "a": 0.3, "e": 0.00, "color": YELLOW_A, "speed": 4.0, "r": 0.03},
                {"name": "Europa", "a": 0.4, "e": 0.01, "color": WHITE, "speed": 3.0, "r": 0.03},
                {"name": "Ganymede", "a": 0.55, "e": 0.00, "color": GRAY_B, "speed": 2.2, "r": 0.04},
                {"name": "Callisto", "a": 0.7, "e": 0.01, "color": GRAY_C, "speed": 1.5, "r": 0.04}
            ],
            "Saturn": [
                {"name": "Tethys", "a": 0.35, "e": 0.00, "color": GRAY_A, "speed": 3.8, "r": 0.02},
                {"name": "Dione", "a": 0.45, "e": 0.00, "color": GRAY_B, "speed": 3.2, "r": 0.02},
                {"name": "Rhea", "a": 0.55, "e": 0.00, "color": GRAY_C, "speed": 2.5, "r": 0.03},
                {"name": "Titan", "a": 0.75, "e": 0.03, "color": LIGHT_BROWN, "speed": 1.8, "r": 0.05},
                {"name": "Iapetus", "a": 0.95, "e": 0.03, "color": WHITE, "speed": 1.2, "r": 0.03}
            ],
            "Uranus": [
                {"name": "Miranda", "a": 0.25, "e": 0.00, "color": GRAY_A, "speed": 4.2, "r": 0.02},
                {"name": "Ariel", "a": 0.35, "e": 0.00, "color": GRAY_B, "speed": 3.5, "r": 0.02},
                {"name": "Umbriel", "a": 0.45, "e": 0.00, "color": GRAY_C, "speed": 2.8, "r": 0.02},
                {"name": "Titania", "a": 0.55, "e": 0.00, "color": GRAY_A, "speed": 2.1, "r": 0.03},
                {"name": "Oberon", "a": 0.65, "e": 0.00, "color": GRAY_B, "speed": 1.6, "r": 0.03}
            ]
        }

        sun = Dot(color=YELLOW, radius=0.25)
        self.add(sun)

        # Math func for elliptical positon
        def get_ellipse_pos(a, e, theta):
            r = (a * (1 - e**2)) / (1 + e * np.cos(theta))
            return np.array([r * np.cos(theta), r * np.sin(theta), 0])

        for p_name, cfg in planets_config.items():
            # Create Orbit
            orbit = ParametricFunction(
                lambda t, c=cfg: get_ellipse_pos(c["a"], c["e"], t),
                t_range=[0, TAU], color=WHITE, stroke_opacity=0.1
            )
            
            # Create Planet
            planet = Dot(color=cfg["color"], radius=cfg["radius"])
            # Start Randomly
            planet.theta = np.random.uniform(0, TAU)
            
            # Planet Motion
            def p_update(mob, dt, c=cfg):
                mob.theta += c["speed"] * dt
                mob.move_to(get_ellipse_pos(c["a"], c["e"], mob.theta))
            
            planet.add_updater(p_update)
            self.add(orbit, planet)

            # Saturn´s Rings
            if p_name == "Saturn":
                rings = Annulus(inner_radius=0.22, outer_radius=0.38, fill_opacity=0.3, color=GOLD_A)
                rings.add_updater(lambda m, p=planet: m.move_to(p.get_center()))
                self.add(rings)

            if p_name in moons_map:
                for m_cfg in moons_map[p_name]:
                    moon = Dot(color=m_cfg["color"], radius=m_cfg["r"])
                    moon.theta = np.random.uniform(0, TAU)
                    
                    def m_update(mob, dt, p=planet, c=m_cfg):
                        mob.theta += c["speed"] * dt
                        rel_pos = get_ellipse_pos(c["a"], c["e"], mob.theta)
                        mob.move_to(p.get_center() + rel_pos)
                    
                    moon.add_updater(m_update)
                    self.add(moon)

        # Camera Settings
        self.camera.frame.scale(2.5) 
        self.wait(20)
