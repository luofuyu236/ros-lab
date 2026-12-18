#!/usr/bin/env python
# -*- coding: utf-8 -*-
# 话题（Topic）演示节点之二：把小海龟的数据发布出来。
#   订阅 turtlesim 的 /turtle1/pose（turtlesim/Pose：x、y、theta、线速度、角速度），
#   把海龟的位姿数据发布到自定义话题 /turtle1/pose_data，
#   同时在终端以 1Hz 打印一行可读数据，便于用 rostopic echo / rostopic hz 查看。
import rospy
from turtlesim.msg import Pose


class TurtlePosePublisher(object):
    def __init__(self):
        rospy.init_node('turtle_pose_publisher')
        # 自定义的数据话题：把海龟数据发布出去
        self.pub = rospy.Publisher('/turtle1/pose_data', Pose, queue_size=10)
        self.sub = rospy.Subscriber('/turtle1/pose', Pose, self.pose_callback, queue_size=10)
        self.last_log = rospy.Time(0)
        rospy.loginfo('turtle_pose_publisher 已启动：订阅 /turtle1/pose，发布 /turtle1/pose_data')

    def pose_callback(self, msg):
        # 1) 把海龟数据发布到自定义话题
        self.pub.publish(msg)

        # 2) 每秒在终端打印一行，方便肉眼观察
        now = rospy.Time.now()
        if now - self.last_log > rospy.Duration(1.0):
            self.last_log = now
            rospy.loginfo('海龟数据  x=%.3f  y=%.3f  theta=%.3f  线速度=%.3f  角速度=%.3f',
                          msg.x, msg.y, msg.theta, msg.linear_velocity, msg.angular_velocity)


if __name__ == '__main__':
    try:
        publisher = TurtlePosePublisher()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass
