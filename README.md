# Turtle Shapes (ROS2)

This package controls `turtlesim` to draw shapes.

## 1) Setup (new terminal)

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
colcon build --packages-select turtle_shapes
source install/setup.bash
```

## 2) Run with separate commands

Open terminal 1:

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run turtlesim turtlesim_node
```

Open terminal 2:

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run turtle_shapes task_shapes
```

## 3) Run `task_shapes_free`

Make sure `turtlesim_node` is running, then:

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run turtle_shapes task_shapes_free
```

## 4) Teleop only (optional)

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run turtlesim turtle_teleop_key
```

## 5) Launch files (single command)

### A) `task_shapes_launch.py`
Starts:
- `turtlesim_node`
- `turtle_teleop_key`
- `task_shapes` after 5 seconds

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch turtle_shapes task_shapes_launch.py
```

### B) `task_shapes_free_launch.py`
Starts:
- `turtlesim_node`
- `task_shapes_free` after 2 seconds

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch turtle_shapes task_shapes_free_launch.py
```

## 6) Rebuild after code changes

```bash
cd /home/amrut/task
source /opt/ros/humble/setup.bash
colcon build --packages-select turtle_shapes
source install/setup.bash
```
