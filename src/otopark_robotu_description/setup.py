import os
from glob import glob
from setuptools import setup

package_name = 'otopark_robotu_description'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        
        # 1. LAUNCH DOSYALARINI TANITIYORUZ
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        
        # 2. URDF/XACRO DOSYALARINI TANITIYORUZ
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
        
        # 3. MESH (3B MODEL) DOSYALARINI TANITIYORUZ (Klasör klasör)
        (os.path.join('share', package_name, 'meshes/base'), glob('meshes/base/*')),
        (os.path.join('share', package_name, 'meshes/sensors'), glob('meshes/sensors/*')),
        (os.path.join('share', package_name, 'meshes/wheels'), glob('meshes/wheels/*')),
        
        # 4. RVIZ AYARLARI (İleride lazım olacak)
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*')),
        
        # 5. CONFIGURATION FILES
        (os.path.join('share', package_name, 'config'), glob('config/*')),
        
        # 6. MAPS
        (os.path.join('share', package_name, 'maps'), glob('maps/*')),
        
        # 7. WORLDS
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Furkan Canisci',
    maintainer_email='furkancanisci@outlook.com',
    description='Robot description package for Otopark Robotu - A parking assistance robot with sensors and wheels',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'parking_assistant = otopark_robotu_description.parking_assistant:main',
            'robot_diagnostics = otopark_robotu_description.diagnostics:main',
        ],
    },
)