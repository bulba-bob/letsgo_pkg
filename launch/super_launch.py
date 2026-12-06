#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # 1. Получаем путь к папке share вашего пакета
    pkg_share = get_package_share_directory('letsgo_pkg')
    
    # 2. Формируем полный путь к вложенному файлу
    # (не забудьте, что у нас он называется my_first_launch.py)
    included_launch_file = os.path.join(pkg_share, 'launch', 'my_first_launch.py')

    # 3. Создаем действие IncludeLaunchDescription
    my_other_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(included_launch_file)
    )

    # 4. Возвращаем общий список (матрешка)
    return LaunchDescription([
        my_other_launch
    ])
