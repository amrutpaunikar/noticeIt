#!/usr/bin/env python3

import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from turtlesim.srv import Kill, SetPen, Spawn, TeleportAbsolute


class TurtlesimShapeFreeController(Node):
    """Spawns a turtle and draws spaced shapes."""

    def __init__(self) -> None:
        super().__init__('turtlesim_shape_free_controller')
        self.turtle_name = 'shape_drawer'
        self.cmd_pub = None
        self.pen_client = None
        self.teleport_client = None
        self.control_rate_hz = 30.0

        self.spawn_client = self.create_client(Spawn, '/spawn')
        self.kill_client = self.create_client(Kill, '/kill')

    def _wait_for_service(self, client, service_name: str) -> None:
        while not client.wait_for_service(timeout_sec=1.0) and rclpy.ok():
            self.get_logger().info(f'Waiting for {service_name} service...')

    def _call_service(self, client, request, service_name: str):
        future = client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is None:
            raise RuntimeError(f'Failed to call {service_name}: {future.exception()}')
        return future.result()

    def _spawn_turtle_middle_left(self) -> None:
        self._wait_for_service(self.kill_client, '/kill')
        self._wait_for_service(self.spawn_client, '/spawn')

        for name in ('turtle1', self.turtle_name):
            try:
                kill_req = Kill.Request()
                kill_req.name = name
                self._call_service(self.kill_client, kill_req, '/kill')
            except RuntimeError:
                pass

        spawn_req = Spawn.Request()
        spawn_req.x = 1.5
        spawn_req.y = 5.5
        spawn_req.theta = 0.0
        spawn_req.name = self.turtle_name
        self._call_service(self.spawn_client, spawn_req, '/spawn')

        self.cmd_pub = self.create_publisher(Twist, f'/{self.turtle_name}/cmd_vel', 10)
        self.pen_client = self.create_client(SetPen, f'/{self.turtle_name}/set_pen')
        self.teleport_client = self.create_client(TeleportAbsolute, f'/{self.turtle_name}/teleport_absolute')
        self._wait_for_service(self.pen_client, f'/{self.turtle_name}/set_pen')
        self._wait_for_service(self.teleport_client, f'/{self.turtle_name}/teleport_absolute')

    def _set_pen_enabled(self, enabled: bool) -> None:
        req = SetPen.Request()
        req.r = 255
        req.g = 255
        req.b = 255
        req.width = 3
        req.off = 0 if enabled else 1
        self._call_service(self.pen_client, req, f'/{self.turtle_name}/set_pen')

    def _move_to(self, x: float, y: float, theta: float) -> None:
        self._set_pen_enabled(False)
        req = TeleportAbsolute.Request()
        req.x = x
        req.y = y
        req.theta = theta
        self._call_service(self.teleport_client, req, f'/{self.turtle_name}/teleport_absolute')
        self._set_pen_enabled(True)

    def _publish_for_duration(self, linear_x: float, angular_z: float, duration: float) -> None:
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
        self.cmd_pub.publish(Twist())

    def _draw_polygon(self, sides: int, side_length: float, linear_speed: float, angular_speed: float) -> None:
        side_duration = side_length / linear_speed
        turn_angle = (2.0 * math.pi) / sides
        turn_duration = turn_angle / angular_speed

        for _ in range(sides):
            self._publish_for_duration(linear_speed, 0.0, side_duration)
            self._publish_for_duration(0.0, angular_speed, turn_duration)

    def _wait(self, seconds: float) -> None:
        end_time = time.monotonic() + seconds
        while time.monotonic() < end_time and rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.0)
            time.sleep(0.05)

    def draw_square(self) -> None:
        self.get_logger().info('Drawing square...')
        self._draw_polygon(sides=4, side_length=1.6, linear_speed=1.0, angular_speed=1.1)

    def draw_circle(self) -> None:
        self.get_logger().info('Drawing circle...')
        linear_speed = 1.2
        radius = 0.8
        angular_speed = linear_speed / radius
        duration = (2.0 * math.pi) / angular_speed
        self._publish_for_duration(linear_speed, angular_speed, duration)

    def draw_triangle(self) -> None:
        self.get_logger().info('Drawing triangle...')
        self._draw_polygon(sides=3, side_length=1.7, linear_speed=1.0, angular_speed=1.0)

    def run_shape_sequence(self) -> None:
        self._spawn_turtle_middle_left()

        
        self._move_to(1.5, 5.5, 0.0)
        self.draw_square()
        self._wait(0.5)

        
        self._move_to(5.0, 5.5, 0.0)
        self.draw_circle()
        self._wait(0.5)

       
        self._move_to(7.5, 5.5, 0.0)
        self.draw_triangle()

        self._stop()
        self.get_logger().info('Finished drawing square, circle, and triangle with gaps.')


def main(args=None) -> None:
    rclpy.init(args=args)
    node = TurtlesimShapeFreeController()
    try:
        node.run_shape_sequence()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
