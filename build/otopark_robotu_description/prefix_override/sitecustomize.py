import sys
if sys.prefix == '/opt/homebrew/Caskroom/miniforge/base/envs/ros_env':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/Users/furkancanisci/otopark_robotu_ws/install/otopark_robotu_description'
