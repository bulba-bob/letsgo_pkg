
#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Первый узел (публикатор)
        Node(
            package='letsgo_pkg',
            executable='even_publisher',
            name='even_pub',
            output='screen'
        ),
        # Второй узел (слушатель)
        Node(
            package='letsgo_pkg',
            executable='overflow_listener',
            name='overflow_listener',
            output='screen'
        )
    ])
