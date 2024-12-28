#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist

def move():
    rospy.init_node('maze_mover', anonymous=True)
    velocity_publisher = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    vel_msg = Twist()

    # Basit ileri hareket
    vel_msg.linear.x = 0.2  # İleri hız
    vel_msg.angular.z = 0.0  # Dönüş hızı

    rate = rospy.Rate(10)  # 10 Hz
    while not rospy.is_shutdown():
        velocity_publisher.publish(vel_msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        move()
    except rospy.ROSInterruptException:
        pass
