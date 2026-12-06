from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node

def generate_launch_description():
    mode_arg = DeclareLaunchArgument(
        'mode',
        default_value='default',
        description='Режим: fast, slow или default'
    )

    mode = LaunchConfiguration('mode')

    freq = PythonExpression([
        "20.0 if '", mode, "' == 'fast' else (5.0 if '", mode, "' == 'slow' else 8.0)"
    ])
    
    thresh = PythonExpression([
        "50 if '", mode, "' == 'fast' else (150 if '", mode, "' == 'slow' else 80)"
    ])
    
    topic = PythonExpression([
        "'/even_numbers_fast' if '", mode, "' == 'fast' else ('/even_numbers_slow' if '", mode, "' == 'slow' else '/even_numbers')"
    ])

    return LaunchDescription([
        mode_arg,
        Node(
            package='letsgo_pkg',
            executable='even_publisher',
            name='even_pub',
            output='screen',
            parameters=[{
                'publish_frequency': freq,
                'overflow_threshold': thresh,
                'topic_name': topic
            }]
        ),
        Node(
            package='letsgo_pkg',
            executable='overflow_listener',
            name='overflow_listener',
            output='screen'
        )
    ])
