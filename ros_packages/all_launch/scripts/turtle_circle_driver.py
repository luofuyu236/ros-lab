#!/usr/bin/env python
# -*- coding: utf-8 -*-
# 话题（Topic）演示节点：
#   持续向 /turtle1/cmd_vel（geometry_msgs/Twist 速度话题）发布指令，驱动 turtle1 运动。
#   发布模式由环境变量 DRIVE_MODE 控制（launch 文件的 <env> 元素设置），
#   本脚本用 os.environ 读取环境变量，体现"设置环境变量"这一用法：
#     circle —— 画圆（线速度 2.0、角速度 1.0）
#     square —— 画正方形（直行 1 秒，左转约 90 度，循环）
import os

import rospy
from geometry_msgs.msg import Twist


def main():
    rospy.init_node('turtle_circle_driver')

    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)

    # 读取环境变量（未设置时默认 circle）
    mode = os.environ.get('DRIVE_MODE', 'circle')
    rospy.loginfo('DRIVE_MODE = %s', mode)

    # 等待 turtlesim 订阅该话题后再开始发布
    while pub.get_num_connections() == 0 and not rospy.is_shutdown():
        rospy.sleep(0.1)
    rospy.loginfo('turtlesim 已连接，开始发布速度指令')

    rate = rospy.Rate(10)  # 10 Hz
    tick = 0
    while not rospy.is_shutdown():
        msg = Twist()
        if mode == 'square':
            phase = tick % 20           # 每 20 个周期（2 秒）为一个循环
            if phase < 10:
                msg.linear.x = 1.0      # 直行 1 秒（边长约 1 米）
            else:
                msg.angular.z = 1.5708  # 左转 1 秒（约 90 度）
        else:
            msg.linear.x = 2.0
            msg.angular.z = 1.0         # 线速度 2、角速度 1 ——> 画圆
        pub.publish(msg)
        tick += 1
        rate.sleep()


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
