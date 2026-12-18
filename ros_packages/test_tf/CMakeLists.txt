cmake_minimum_required(VERSION 3.0.2)
project(test_tf)

find_package(catkin REQUIRED COMPONENTS
  geometry_msgs
  roscpp
  tf
  turtlesim
)

catkin_package()

include_directories(
  ${catkin_INCLUDE_DIRS}
)

# 可执行文件名必须与 launch 文件中节点的 type 一致
add_executable(my_tf_broadcaster src/turtle_tf_broadcaster.cpp)
target_link_libraries(my_tf_broadcaster ${catkin_LIBRARIES})

add_executable(my_tf_listener src/turtle_tf_listener.cpp)
target_link_libraries(my_tf_listener ${catkin_LIBRARIES})
