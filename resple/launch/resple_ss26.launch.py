import os
import launch
import launch_ros.actions
import launch.conditions
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():    
    config_yaml_fusion = os.path.join(
        get_package_share_directory('resple'),
        'config',
        'resple_ss26.yaml')
    config_rviz = os.path.join(
        get_package_share_directory('resple'),
        'config',
        'config.rviz')        
    return launch.LaunchDescription([  
        launch.actions.DeclareLaunchArgument(
            'map_saving_node', default_value='false', description='Launch the MapSaving node'),
        launch_ros.actions.Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', config_rviz, '--ros-args', '--log-level', 'WARN']),                   	      
        launch_ros.actions.Node(
            package='resple',
            executable='RESPLE',
            name='RESPLE',
            emulate_tty=True,
            output='both',
            parameters=[config_yaml_fusion],
            arguments=['--ros-args', '--log-level', 'INFO']),                 
        launch_ros.actions.Node(
            package='resple',
            executable='Mapping',
            name='Mapping',
            emulate_tty=True,
            output='both',
            parameters=[config_yaml_fusion],
            arguments=['--ros-args', '--log-level', 'INFO']),                
        launch_ros.actions.Node(
            package='resple',
            executable='MapSaving',
            name='MapSaving',
            emulate_tty=True,
            output='both',
            parameters=[config_yaml_fusion],
            arguments=['--ros-args', '--log-level', 'INFO'],
            condition=launch.conditions.IfCondition(LaunchConfiguration('map_saving_node')))
  ])

