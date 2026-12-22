# tb3_gezgin_py

ROS 2 Humble ve TurtleBot3 Burger için `nav2_simple_commander` tabanlı otonom gezinme (`gezgin_node`) paketi.

## Dosyalar
- `config/waypoints.yaml`: `waypoints_x`, `waypoints_y`, `waypoints_yaw` parametre listeleri
- `maps/map.yaml` & `maps/map.pgm`: Kayıtlı harita dosyaları
- `tb3_gezgin_py/gezgin.py`: Nav2 hedef gönderme düğümü
- `package.xml`, `setup.py`, `setup.cfg`: `ament_python` paket tanımları
- `rviz_nav.png`: RViz2 doğrulama ekran görüntüsü

## Kurulum
```bash
source /opt/ros/humble/setup.bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone [https://github.com/Hilal-Cam/tb3_gezgin_py.git](https://github.com/Hilal-Cam/tb3_gezgin_py.git)
cd ~/ros2_ws
colcon build --packages-select tb3_gezgin_py
source install/setup.bash
```

## Çalıştırma
### 1) Terminal 1 — Gazebo:
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

### 2) Terminal 2 — Nav2:
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
export TURTLEBOT3_MODEL=burger
ros2 launch nav2_bringup bringup_launch.py use_sim_time:=True map:=$HOME/ros2_ws/install/tb3_gezgin_py/share/tb3_gezgin_py/maps/map.yaml
```

### 3) Terminal 3 — gezgin:
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run tb3_gezgin_py gezgin --ros-args --params-file ~/ros2_ws/src/tb3_gezgin_py/config/waypoints.yaml
```

### 4) Terminal 4 — RViz2:
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
export TURTLEBOT3_MODEL=burger
LIBGL_ALWAYS_SOFTWARE=1 ros2 run rviz2 rviz2 -d /opt/ros/humble/share/nav2_bringup/rviz/nav2_default_view.rviz
```

## Ekran Görüntüsü
<img width="1920" height="1080" alt="EKRAN_gezgin" src="https://github.com/user-attachments/assets/ff74c4ec-3580-4efb-892d-8eb8c8c4bfcd" />


