# Robotics Learning - Rohith R
3rd year B.E. Robotics and Automation student.

## ROS 2 Obstacle Stop Demo (Lyrical, Python)
sensor.py publishes simulated distance data on /distance.
brain.py subscribes and decides STOP (below 30 cm) or FORWARD.
Built with AI help as part of my learning.

### Run
source /opt/ros/lyrical/setup.bash
python3 sensor.py   (terminal 1)
python3 brain.py    (terminal 2)

## Currently Learning
ROS 2, SLAM, Nav2, Python, C++

## Practice: Nav2 + SLAM Simulation (ROS 2 Lyrical)
- Ran the ready-made Nav2 TurtleBot3 demo with SLAM in Gazebo
- Sent navigation goals from the terminal
- Viewed the TF tree (map -> odom -> base -> sensors)
- [Demo video](PASTE_LINK_HERE)
