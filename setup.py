from setuptools import setup
import os
from glob import glob

package_name = 'gaz_sim'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        # Index resource
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        # Package.xml
        ('share/' + package_name, ['package.xml']),

        # Launch files
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.py')),

        # URDF files
        (os.path.join('share', package_name, 'urdf'),
            glob('urdf/*')),

        # World files
        (os.path.join('share', package_name, 'world'),
            glob('world/*')),

        #controllers
        (os.path.join('share', package_name, 'config'),
            glob('config/*.yaml')),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='edupez05',
    maintainer_email='edupez05@todo.todo',
    description='Gazebo simulation package for custom robot',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [],
    },
)

