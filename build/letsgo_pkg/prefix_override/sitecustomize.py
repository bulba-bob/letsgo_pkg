import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/helga/ros2_ws/src/letsgo_pkg/install/letsgo_pkg'
