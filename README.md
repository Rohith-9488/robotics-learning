# Robotics Learning - Rohith R

3rd year B.E. Robotics and Automation student at Erode Sengunthar Engineering College.
This repo has my hands-on ROS 2 practice. I use AI tools to learn faster, and I test and run everything myself.

## 1. ROS 2 Obstacle Stop Demo (ROS 2 Lyrical, Python)

- `sensor.py` publishes a simulated distance on the `/distance` topic.
- `brain.py` subscribes to `/distance` and prints **STOP** (below 30 cm) or **FORWARD**.
- Built with AI help as part of my learning; I ran and tested both nodes.

### Run

```bash
source /opt/ros/lyrical/setup.bash
python3 sensor.py   # terminal 1
python3 brain.py    # terminal 2
```

## 2. Nav2 + SLAM Simulation (TurtleBot3, Gazebo)

- Ran the ready-made Nav2 TurtleBot3 demo with SLAM in Gazebo.
- RViz "Nav2 Goal" click did not work, so I sent a `NavigateToPose` goal from the terminal. It finished with status SUCCEEDED, which showed that Nav2 and SLAM were fine and the issue was only in the RViz click path.
- Viewed the TF tree (map -> odom -> base -> sensors): see the `frames_*.pdf` files.
- Demo video: [Screencast](Screencast%20From%202026-12-01%2011-11-43.webm)

## Currently Learning

ROS 2, SLAM, Nav2, Gazebo, Python, C++

## Next

- Move my SewerX drainage-inspection rover control onto ROS 2 (Raspberry Pi + ESP32).
