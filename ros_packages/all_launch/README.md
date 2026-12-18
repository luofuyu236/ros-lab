# all_launch —— roslaunch 综合演示功能包

配合 `catkin_ws` 使用（Ubuntu 18.04 + ROS Melodic）。演示内容全部基于 turtlesim 海龟仿真，
把 roslaunch 的五个核心用法组织成一个可一键运行的演示：

| 演示内容 | 对应文件 / 节点 | 效果 |
| --- | --- | --- |
| 话题 Topic | `turtlesim` 的 `turtle_teleop_key`（或 `scripts/turtle_circle_driver.py`）、`scripts/turtle_pose_publisher.py` | ① 键盘方向键控制 turtle1（`keyboard:=false` 时改为自动画圆）；② 把小海龟的位姿数据发布到 `/turtle1/pose_data` |
| 服务 Service | `scripts/service_demo.py` | 调用 `/clear`、`/turtle1/set_pen`、`/turtle1/teleport_absolute` |
| TF 树 | `launch/04_tf.launch`（复用 test_tf 的节点） | world→turtle1、world→turtle2 变换广播，turtle2 跟随 turtle1 |
| 嵌套包含 | `launch/full_demo.launch` → `<include>` 02/03/04 → 再 `<include>` 01 | 一条命令启动全部演示 |
| 环境变量 | `01_sim.launch` 的 `$(optenv SIM_BG_*)`、`02_topics.launch` 的 `<env DRIVE_MODE>` | 换窗口背景色 / 换运动模式 |
| 组合演示 | `ALLlaunch.launch` | 小海龟那套 + 摄像头手机识别 **全部一起启动**（跨包包含 `camera_launch` 的 launch） |

## 一、目录结构

```
all_launch/
├── package.xml
├── CMakeLists.txt
├── README.md
├── launch/
│   ├── full_demo.launch      总入口（嵌套包含 02/03/04）
│   ├── 01_sim.launch         仿真基础：turtlesim 仿真器（$(optenv ...) 环境变量演示）
│   ├── 02_topics.launch      话题演示：包含 01 + 键盘控制 turtle1（或自动画圆）+ 海龟数据发布节点
│   ├── 03_services.launch    服务演示：包含 01 + 服务调用节点
│   ├── 04_tf.launch          TF 树演示：包含 01 + test_tf 的广播器×2 与监听器
│   └── ALLlaunch.launch      小海龟 + 摄像头识别（全部演示，跨包包含 camera_launch）
└── scripts/
    ├── turtle_circle_driver.py     话题发布脚本：发 cmd_vel 驱动海龟画圆（Python）
    ├── turtle_pose_publisher.py    话题发布脚本：把小海龟的位姿数据发布出来（Python）
    └── service_demo.py             服务调用脚本（Python）
```

## 二、拷贝与编译

```bash
# 1. 把 all_launch 整个文件夹拷进工作空间
cp -r /拷贝路径/all_launch ~/catkin_ws/src/

# 2. 补上脚本的可执行权限（从 Windows 拷贝过来会丢失，必须执行）
chmod +x ~/catkin_ws/src/all_launch/scripts/*.py

# 3. 编译并刷新环境变量（每开一个新终端都要 source）
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

## 三、运行

**方式一：一键启动全部演示（推荐）**

```bash
roslaunch all_launch full_demo.launch
```

现象：海龟窗口弹出后，**先用鼠标点一下运行 launch 的这个终端**，然后用键盘方向键控制 turtle1 运动，
turtle2 追着 turtle1 跑；终端里每秒打印一行小海龟数据（x、y、theta、线速度、角速度），
以及 service_demo 每次服务调用的日志。
不想用键盘、让 turtle1 自己画圆时：`roslaunch all_launch full_demo.launch keyboard:=false`

**方式二：单独运行某个演示**（每个文件都能独立启动）

```bash
roslaunch all_launch 01_sim.launch        # 只启动仿真器
roslaunch all_launch 02_topics.launch     # 仿真器 + 键盘控制 turtle1 + 发布海龟数据（话题）
roslaunch all_launch 03_services.launch   # 仿真器 + 服务调用
roslaunch all_launch 04_tf.launch         # 仿真器 + TF 广播/监听（依赖 test_tf 已编译）
roslaunch all_launch ALLlaunch.launch     # 小海龟 + 摄像头识别 全部一起启动（需先开 cam_server）
```

**环境变量用法**

```bash
# ① $(optenv ...)：启动前 export，改变窗口背景色（255,255,255 = 白色）
export SIM_BG_R=255 SIM_BG_G=255 SIM_BG_B=255
roslaunch all_launch full_demo.launch

# ② <env> 元素：把 02_topics.launch 里 DRIVE_MODE 的值改成 square，重跑后 turtle1 画正方形
```

## 四、验证（实验报告可用）

```bash
rosnode list                              # 应看到 /sim、/circle_driver、/service_demo、两个广播器、/listener
rostopic list                             # /turtle1/cmd_vel、/turtle1/pose、/turtle2/pose、/tf 等
rostopic echo /turtle1/cmd_vel            # 查看画圆节点发布的速度数据
rostopic echo /turtle1/pose_data          # 查看发布出来的小海龟数据（x、y、theta、线速度、角速度）
rostopic hz /turtle1/pose_data            # 查看海龟数据的发布频率
rosservice list                           # /clear、/spawn、/turtle1/set_pen、/turtle1/teleport_absolute 等
rosrun tf tf_echo /world /turtle1         # 实时查看 TF 变换
rosrun tf view_frames                     # 生成 TF 树图（需 sudo apt install graphviz）
```

想看键盘遥控 turtle1（可另开终端）：`rosrun turtlesim turtle_teleop_key`。

## 五、常见问题

1. **Permission denied**：忘记执行第二步的 `chmod +x scripts/*.py`。
2. **python 报 `bad interpreter` 或 `\r` 错误**：文件行尾是 Windows 格式，执行
   `sudo apt install dos2unix && dos2unix scripts/*.py` 转换后再运行。
3. **04_tf.launch 报找不到 my_tf_broadcaster**：说明 test_tf 功能包尚未编译，先 `catkin_make`。
4. **不要把仿真器启动两次**：03/04 单独运行时自带 `start_sim:=true` 会自动启动仿真器；
   被 full_demo 包含时传入 `start_sim:=false` 避免重复启动（同一时间只能有一个 turtlesim）。
5. **换终端后环境变量失效**：`export` 只对当前终端有效，换终端要重新 export，或直接改 launch 文件里的默认值。
6. **方向键控制不了海龟**：按键只在获得焦点的终端里生效——先用鼠标点一下运行 roslaunch 的那个终端；
   也可以不加键盘、改用自动画圆：`roslaunch all_launch 02_topics.launch keyboard:=false`，
   或者另开一个终端 `rosrun turtlesim turtle_teleop_key`。
