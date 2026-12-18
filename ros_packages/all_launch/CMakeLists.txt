cmake_minimum_required(VERSION 3.0.2)
project(all_launch)

find_package(catkin REQUIRED COMPONENTS
  rospy
  geometry_msgs
  std_srvs
)

catkin_package()

# 安装 python 脚本（devel 空间下从源码目录直接运行，此处用于 install 空间）
catkin_install_python(PROGRAMS
  scripts/turtle_circle_driver.py
  scripts/turtle_pose_publisher.py
  scripts/service_demo.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
