from launch import LaunchDescription
from launch.actions import TimerAction
from launch_ros.actions import Node


def generate_launch_description():
    turtlesim_node = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='turtlesim_node',
        output='screen',
    )

    teleop_node = Node(
        package='turtlesim',
        executable='turtle_teleop_key',
        name='turtle_teleop_key',
        output='screen',
        emulate_tty=True,
    )

    delayed_shape_runner = TimerAction(
        period=5.0,
        actions=[
            Node(
                package='turtle_shapes',
                executable='task_shapes',
                name='task_shapes_runner',
                output='screen',
            )
        ],
    )

    return LaunchDescription([
        turtlesim_node,
        teleop_node,
        delayed_shape_runner,
    ])
