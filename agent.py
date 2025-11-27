#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import pyautogui
import time
import random
import requests

class AutomationNode(Node):
    def __init__(self):
        super().__init__('automation_node')
        self.sub = self.create_subscription(String, '/rarity', self.callback, 10)
        self.last = None
        self.get_logger().info("AutomationNode started, waiting for /rarity...")
        self.coordinate = {'pokeball': (1625, 1430), 
                           'greatball': (1700, 1430), 
                           'superball': (1775, 1430), 
                           'ultraball': (1850, 1430), 
                           'premierball': (1925, 1430), 
                           'masterball': (2000, 1430), 
                           'continue': (1752, 1544)}
        
        self.rarity_map = {'common': 'pokeball',
                           'uncommon': 'pokeball',
                           'rare': 'greatball',
                           'super': 'greatball',
                           'superrare': 'greatball',
                           'legendary': 'premierball',
                           'shiny': 'masterball',
                           'continue': 'continue'}
    
    def click_at(self, position):
        start_time = time.time()
        while time.time() - start_time < 2.0:
            x, y = position
            pyautogui.click(x, y)
            time.sleep(random.uniform(0.1, 0.2))

    def solve_captcha(self, url):
        resp = requests.get(url)

        if resp.status_code == 200:
            with open("captcha.png", "wb") as f:
                f.write(resp.content)
            print("✅ Image saved as captcha.png")
        else:
            print(f"⚠️ Failed to fetch image: {resp.status_code}")

    def callback(self, msg: String):
        rarity = msg.data
        if rarity != self.last:
            self.get_logger().info(f"🧠 Received rarity: {rarity}")
            # Example automation behavior
            time.sleep(random.uniform(1.0, 2.0))

            if rarity not in self.rarity_map: # captcha
                self.solve_captcha(rarity)

            else:
                try:
                    ball_type = self.rarity_map[rarity]
                    self.click_at(self.coordinate[ball_type])
                    if rarity == "continue":
                        pyautogui.press(";")
                        time.sleep(random.uniform(0.4, 0.6))
                        pyautogui.press("p")
                        time.sleep(random.uniform(0.3, 0.5))
                        pyautogui.press("enter")

                except Exception as e:
                    self.get_logger().error(f"Error occurred while clicking: {e}")
                    pass
            self.last = rarity

def main():
    rclpy.init()
    node = AutomationNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
