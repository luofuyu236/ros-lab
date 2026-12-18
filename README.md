# ros-lab —— ROS 综合实验（小海龟：话题 / 服务 / TF 树 / launch 演示）

运行环境：**Ubuntu 18.04 + ROS Melodic**（虚拟机）

## 一、目录结构

```
ros-lab/
├── README.md
└── ros_packages/                拷到 ~/catkin_ws/src/
    ├── all_launch/              小海龟那套演示 + 综合入口
    │   ├── launch/01_sim.launch           仿真器（环境变量换背景色 $(optenv SIM_BG_*)）
    │   ├── launch/02_topics.launch        话题：键盘控制 turtle1 + 海龟数据发布 /turtle1/pose_data
    │   ├── launch/03_services.launch      服务：/clear、/turtle1/set_pen、/turtle1/teleport_absolute
    │   ├── launch/04_tf.launch            TF 树：双海龟跟随（复用 test_tf 的节点）
    │   ├── launch/full_demo.launch        总入口（02 + 03 + 04）
    │   ├── launch/ALLlaunch.launch        全部演示（小海龟 + 摄像头 YOLO，跨包包含）
    │   └── scripts/                       三个 Python 演示节点
    └── test_tf/                TF 实验的广播器与监听器（被 04_tf.launch 复用）
        ├── src/turtle_tf_broadcaster.cpp
        └── src/turtle_tf_listener.cpp
```

> **摄像头 YOLO 识别已单独拆成另一个项目：[`yolo-camera`](https://github.com/luofuyu236/yolo-camera)。**
> `ALLlaunch.launch` 会跨包包含它的 `camera_launch`，所以"小海龟 + 摄像头一起跑"时，
> 需要把两个项目的包都拷到 `~/catkin_ws/src/`。

## 二、怎么跑

```bash
cp -r ros_packages/* ~/catkin_ws/src/
cd ~/catkin_ws && catkin_make && source devel/setup.bash

roslaunch all_launch full_demo.launch      # 只跑小海龟那套（话题 / 服务 / TF）
roslaunch all_launch 02_topics.launch      # 单独跑某个模块（01/02/03/04 都能单独跑）
roslaunch all_launch ALLlaunch.launch      # 小海龟 + 摄像头 YOLO（需先开 yolo-camera 的主机脚本）
```

常用参数：

- `keyboard:=false` —— turtle1 不接键盘，自动画圆；
- 换背景色（环境变量演示）：`export SIM_BG_R=255 SIM_BG_G=255 SIM_BG_B=255` 后再 roslaunch；
- 键盘控制前先用鼠标点一下运行 launch 的终端（按键只在获得焦点的终端里生效）。

## 三、验证

```bash
rosnode list                            # /sim /teleop /turtle_pose_publisher /service_demo /listener ...
rostopic echo /turtle1/pose_data        # 海龟位姿数据（x、y、theta、线速度、角速度）
rosservice list                         # /clear、/spawn、/turtle1/set_pen、/turtle1/teleport_absolute
rosrun tf view_frames                   # TF 树（world -> turtle1 / turtle2）
rqt_graph                               # 节点/话题拓扑图（截图适合放报告）
```

## 四、依赖

- ROS Melodic、`turtlesim`、`test_tf`（本仓库自带）、`rqt_image_view` / `rqt_graph` 等
- 跑 `ALLlaunch.launch` 还需要 `yolo-camera` 仓库里的 `camera_launch` 功能包（提供 `camera_yolo.launch`）
  - 仅跑小海龟部分（`full_demo.launch`）不需要它
