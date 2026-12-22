import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def yaw_to_quat(yaw: float):
    return (0.0, 0.0, math.sin(yaw / 2.0), math.cos(yaw / 2.0))


class GezginNode(Node):
    def __init__(self):
        super().__init__('gezgin_node')
        self.declare_parameter('waypoints', [0.0])
        raw = self.get_parameter('waypoints').value
        if raw and isinstance(raw[0], (list, tuple)):
            self.waypoints = [tuple(map(float, p)) for p in raw]
        else:
            xs = list(self.declare_parameter('waypoints_x', [1.0, 1.5, 0.0, -1.0, 0.0]).value)
            ys = list(self.declare_parameter('waypoints_y', [0.0, 1.0, 1.5, 0.5, 0.0]).value)
            yaws = list(self.declare_parameter('waypoints_yaw', [0.0, 1.57, 3.14, -1.57, 0.0]).value)
            self.waypoints = list(zip(map(float, xs), map(float, ys), map(float, yaws)))


def main():
    rclpy.init()
    node = GezginNode()
    navigator = BasicNavigator()

    navigator.waitUntilNav2Active()

    for idx, (x, y, yaw) in enumerate(node.waypoints, start=1):
        qx, qy, qz, qw = yaw_to_quat(yaw)
        goal = PoseStamped()
        goal.header.frame_id = 'map'
        goal.header.stamp = navigator.get_clock().now().to_msg()
        goal.pose.position.x = x
        goal.pose.position.y = y
        goal.pose.orientation.x = qx
        goal.pose.orientation.y = qy
        goal.pose.orientation.z = qz
        goal.pose.orientation.w = qw

        node.get_logger().info(f'Nokta {idx} hedefleniyor: ({x:.2f}, {y:.2f}, yaw={yaw:.2f})')
        navigator.goToPose(goal)

        while not navigator.isTaskComplete():
            rclpy.spin_once(node, timeout_sec=0.1)

        result = navigator.getResult()
        if result == TaskResult.SUCCEEDED:
            node.get_logger().info(f'SONUC - Nokta {idx}: BASARILI')
        elif result == TaskResult.CANCELED:
            node.get_logger().warn(f'SONUC - Nokta {idx}: IPTAL EDILDI')
        else:
            node.get_logger().error(f'SONUC - Nokta {idx}: BASARISIZ')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
