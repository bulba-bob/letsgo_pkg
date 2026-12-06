from setuptools import find_packages, setup

package_name = 'letsgo_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', [
        'launch/my_first_launch.py', 
        'launch/super_launch.py', 
        'launch/robot_system.launch.py',]),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='helga',
    maintainer_email='helga@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'first_node = letsgo_pkg.scripts.first_node:main',
        'talker = letsgo_pkg.scripts.talker:main',
        'listener = letsgo_pkg.scripts.listener:main',
        'even_publisher = letsgo_pkg.scripts.even_number_publisher:main',
        'overflow_listener = letsgo_pkg.scripts.overflow_listener:main',
    ],
},
)
