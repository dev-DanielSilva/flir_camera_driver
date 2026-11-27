from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    driver_launch_path = PathJoinSubstitution(
        [FindPackageShare('spinnaker_camera_driver'), 'launch', 'driver_node.launch.py']
    )

    cameras = {
        'flir_cam_A': '23015084',
        'flir_cam_B': '24031513',
        'flir_cam_C': '24065588',
        'flir_cam_D': '',
        'flir_cam_E': '',
        'flir_cam_F': '',
        'flir_cam_G': '',
        'flir_cam_H': '',
    }

    launch_actions = []
    for cam_name, serial in cameras.items():
        if not serial:
            continue

        launch_actions.append(
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(driver_launch_path),
                launch_arguments={
                    'camera_name': cam_name,
                    'serial': f"'{serial}'",
                }.items()
            )
        )

    return LaunchDescription(launch_actions)