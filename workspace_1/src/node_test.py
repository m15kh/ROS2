import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Quaternion


def callback(data):
    x = data.x
    y = data.y
    z = data.z
    w = data.w
    print(f'hello here your coordination x:{x}, y:{y}, z:{z}, w:{w}')


rclpy.init()

node = rclpy.create_node("first_nodes")

publisher = node.create_publisher(Quaternion, 'my_first_publisher_topic', 10)

subscriber = node.create_subscription(Quaternion, 'my_first_subscription', callback, 10)

D = Quaternion()
D.x = 1.0
D.y = 2.0
D.z = 3.0
D.w = 3.0

publisher.publish(D)

rclpy.spin(node)
