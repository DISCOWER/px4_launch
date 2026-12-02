# PX4 SITL Launcher

Configure and launch one or more PX4 SITL vehicles in Gazebo from
`launch_px4_sitl.py`. The shared launch code is in `px4_sitl_runner.py`.

## Setup

Set the PX4 checkout path (or set `PX4_DIR` in the scenario file):

```bash
export PX4_Autopilot_Dir=~/PX4-Autopilot
```

## Configure

Edit the settings at the top of `launch_px4_sitl.py`.

`pose` is `(x, y, z, roll, pitch, yaw)`; `Vehicle.name` is used for the DDS
namespace and output prefix. Supported models are `gz_atmos`,
`gz_atmos_dual`, and `gz_uuv_bluerov2_heavy`, but more can be easily added.

## Run and manage

```bash
python3 launch_px4_sitl.py          # foreground; Ctrl-C stops the scenario
python3 launch_px4_sitl.py --detach # launch in the background
python3 launch_px4_sitl.py --status
python3 launch_px4_sitl.py --stop
```

State files are stored under `~/.cache/px4-sitl/`. Build the matching PX4
target before launching: `px4_sitl_spacecraft` for the atmos models or
`px4_sitl_uuv` for `gz_uuv_bluerov2_heavy`. To add a model, update
`MODEL_AUTOSTART` and `MODEL_BUILD` in `px4_sitl_runner.py`.

For ROS 2 integration, run `micro-xrce-dds-agent udp4 -p 8888` in a separate
terminal.
