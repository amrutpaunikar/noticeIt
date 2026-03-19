#!/usr/bin/env python3

import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class TurtlesimShapeController(Node):
    """Controls turtlesim to draw square, circle, and triangle in sequence."""

    def __init__(self) -> None:
        super().__init__('turtlesim_shape_controller')
        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.control_rate_hz = 30.0

    def _publish_for_duration(self, linear_x: float, angular_z: float, duration: float) -> None:
        """Publish a velocity command continuously for a fixed duration."""
        twist = Twist()
        twist.linear.x = linear_x
        twist.angular.z = angular_z

        end_time = time.monotonic() + duration
        sleep_dt = 1.0 / self.control_rate_hz

        while time.monotonic() < end_time and rclpy.ok():
            self.cmd_pub.publish(twist)
            rclpy.spin_once(self, timeout_sec=0.0)
            time.sleep(sleep_dt)

        self._stop()

    def _stop(self) -> None:
        """Stop turtle motion."""
        self.cmd_pub.publish(Twist())

    def _draw_polygon(self, sides: int, side_length: float, linear_speed: float, angular_speed: float) -> None:
        """Draw a regular polygon by driving side then turning for each edge."""
        side_duration = side_length / linear_speed
        turn_angle = (2.0 * math.pi) / sides
        turn_duration = turn_angle / angular_speed

        for _ in range(sides):
            self._publish_for_duration(linear_speed, 0.0, side_duration)
            self._publish_for_duration(0.0, angular_speed, turn_duration)

    def _wait(self, seconds: float) -> None:
        """Pause between shapes."""
        end_time = time.monotonic() + seconds
        while time.monotonic() < end_time and rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.0)
            time.sleep(0.05)

    def draw_square(self) -> None:
        self.get_logger().info('Drawing square...')
        self._draw_polygon(sides=4, side_length=2.0, linear_speed=1.2, angular_speed=1.1)

    def draw_circle(self) -> None:
        self.get_logger().info('Drawing circle...')
        linear_speed = 1.4
        radius = 1.3
        angular_speed = linear_speed / radius
        duration = (2.0 * math.pi) / angular_speed
        self._publish_for_duration(linear_speed, angular_speed, duration)

    def draw_triangle(self) -> None:
        self.get_logger().info('Drawing triangle...')
        self._draw_polygon(sides=3, side_length=2.3, linear_speed=1.0, angular_speed=1.0)

    def run_shape_sequence(self) -> None:
        """Draw square, then circle, then triangle."""
        self.draw_square()
        self._wait(1.0)
        self.draw_circle()
        self._wait(1.0)
        self.draw_triangle()
        self._stop()
        self.get_logger().info('Finished drawing all shapes.')


def main(args=None) -> None:
    rclpy.init(args=args)
    node = TurtlesimShapeController()
    try:
        node.run_shape_sequence()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
