# Differential Drive Vehicle Control with ROS2 and Gazebo

Dự án điều khiển xe robot differential drive sử dụng ROS2 Jazzy và Gazebo Harmonic.

## Cấu trúc File

- `controller.py` - Điều khiển robot theo quỹ đạo định sẵn sử dụng ROS2
- `simple_controller.py` - Điều khiển robot đi đến một vị trí cụ thể sử dụng ROS2
- `diff_vehicle.sdf` - File mô tả môi trường và model robot trong Gazebo
- `gps_2_enu.py` - Chuyển đổi tọa độ từ GPS sang hệ tọa độ ENU (East-North-Up)

## Yêu Cầu Hệ Thống

### Phần mềm
- **Gazebo Harmonic** - Môi trường mô phỏng
- **ROS2 Jazzy** - Framework điều khiển robot

### Thư viện Python
```bash
pip install rclpy nav_msgs geometry_msgs pymap3d
```

Hoặc cài đặt qua ROS2:
```bash
sudo apt install ros-jazzy-rclpy ros-jazzy-nav-msgs ros-jazzy-geometry-msgs python3-pymap3d
```

## Hướng Dẫn Sử Dụng

### 1. Khởi động môi trường mô phỏng

Chạy model và world trong Gazebo:

```bash
gz sim diff_vehicle.sdf
```

### 2. Kết nối ROS2 với Gazebo

Tạo bridge để ROS2 và Gazebo giao tiếp với nhau:

```bash
ros2 run ros_gz_bridge parameter_bridge \
  /cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist \
  /odom@nav_msgs/msg/Odometry@gz.msgs.Odometry
```

### 3. Điều khiển bằng Gazebo

Gửi lệnh điều khiển trực tiếp qua Gazebo topic:

```bash
gz topic -t "/cmd_vel" -m gz.msgs.Twist -p "linear: {x: 0.5}, angular: {z: 0.05}"
```

Trong đó:
- `linear: {x: 0.5}` - Vận tốc tuyến tính (m/s)
- `angular: {z: 0.05}` - Vận tốc góc (rad/s)

### 4. Điều khiển bằng bàn phím

Để sử dụng bàn phím điều khiển:

1. Chuyển sang chế độ **KeyPublisher** trong Gazebo
2. Thêm plugin vào file SDF:

```xml
<plugin
  filename="gz-sim-triggered-publisher-system"
  name="gz::sim::systems::TriggeredPublisher">
  <!-- Cấu hình plugin ở đây -->
</plugin>
```

### 5. Điều khiển bằng ROS2

Chạy controller Python:

```bash
# Cấp quyền thực thi
chmod +x controller.py

# Chạy controller
python3 controller.py
```

Hoặc sử dụng simple controller:

```bash
chmod +x simple_controller.py
python3 simple_controller.py
```

## Chuyển Đổi Tọa Độ GPS

Sử dụng `gps_2_enu.py` để chuyển đổi tọa độ GPS sang hệ tọa độ ENU:

```bash
python3 gps_2_enu.py
```

## Ghi Chú

- Đảm bảo các terminal chạy bridge và controller đều được source ROS2 workspace
- Kiểm tra topic đang hoạt động: `ros2 topic list`
- Xem dữ liệu topic: `ros2 topic echo /odom`

## Troubleshooting

### Bridge không kết nối
```bash
# Kiểm tra Gazebo topics
gz topic -l

# Kiểm tra ROS2 topics
ros2 topic list
```

### Controller không chạy
```bash
# Kiểm tra Python dependencies
pip list | grep -E "rclpy|nav_msgs|geometry_msgs|pymap3d"
```

## Tác Giả

[Tên của bạn]

## License

[Loại license của bạn]
