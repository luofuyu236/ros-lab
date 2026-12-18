#!/usr/bin/env python
# -*- coding: utf-8 -*-
# 服务（Service）演示节点：
#   依次调用 turtlesim 提供的三个服务，并把调用结果打印到终端
#   （相当于把 rosservice call 命令写成代码）：
#     /clear                       清空画布
#     /turtle1/set_pen             把 turtle1 画笔设为红色（r=255, g=0, b=0，线宽 3）
#     /turtle1/teleport_absolute   把 turtle1 瞬移到圆周上方一点（可见瞬移效果）
import rospy
from std_srvs.srv import Empty
from turtlesim.srv import SetPen, TeleportAbsolute


def main():
    rospy.init_node('service_demo')

    rospy.loginfo('等待 turtlesim 服务 ...')
    rospy.wait_for_service('/clear')
    rospy.wait_for_service('/turtle1/set_pen')
    rospy.wait_for_service('/turtle1/teleport_absolute')
    rospy.loginfo('服务已就绪，开始调用')

    try:
        # 1) 清空画布
        rospy.ServiceProxy('/clear', Empty)()
        rospy.loginfo('已调用 /clear —— 画布已清空')

        # 2) 设置画笔颜色（请求字段：r, g, b, width, off）
        set_pen = rospy.ServiceProxy('/turtle1/set_pen', SetPen)
        set_pen(255, 0, 0, 3, 0)
        rospy.loginfo('已调用 /turtle1/set_pen —— 画笔已设为红色')

        # 3) 瞬移到指定位置（请求字段：x, y, theta）
        teleport = rospy.ServiceProxy('/turtle1/teleport_absolute', TeleportAbsolute)
        teleport(5.544445, 7.544445, 0.0)
        rospy.loginfo('已调用 /turtle1/teleport_absolute —— 海龟瞬移到 (5.54, 7.54)')
    except rospy.ServiceException as e:
        rospy.logerr('服务调用失败: %s', e)
        return

    rospy.loginfo('服务演示完成（节点保持运行，可在 rosnode list 中看到 service_demo）')
    rospy.spin()  # 保持节点存活


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
