#!/usr/bin/env python3
"""Launch a configured PX4 SITL scenario."""

from px4_sitl_runner import launch, Vehicle

WORLD = "kthspacelab"
PX4_DIR = None  # None uses $PX4_Autopilot_Dir; set a path to override it.
SESSION = "atmos"  # state and log session name

VEHICLES = [
    # Vehicle(name="snap",    model="gz_atmos", pose=(1.5, 0, 0, 0, 0, 0)),
    Vehicle(name="crackle", model="gz_atmos_dual", pose=(2.5, 0, 0, 0, 0, 0)),
    # Vehicle(name="pop",     model="gz_atmos", pose=(0.5, 0, 0, 0, 0, 0)),
]

if __name__ == "__main__":
    launch(vehicles=VEHICLES, world=WORLD, px4_dir=PX4_DIR, session=SESSION)
