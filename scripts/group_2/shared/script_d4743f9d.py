import os
import cv2
import numpy as np
from playwright.sync_api import sync_playwright

class VisualRunner:
    def __init__(self, page, assets_dir):
        self.page = page
        self.assets_dir = assets_dir
        
    def find_and_act(self, img_name, action="click", text=None):
        img_path = os.path.join(self.assets_dir, img_name)
        if not os.path.exists(img_path): return False
        
        # Take screenshot and find template
        screen_bytes = self.page.screenshot()
        nparray = np.frombuffer(screen_bytes, np.uint8)
        screen_img = cv2.imdecode(nparray, cv2.IMREAD_COLOR)
        template = cv2.imread(img_path, cv2.IMREAD_COLOR)
        
        res = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
        
        if max_val > 0.8:
            h, w = template.shape[:2]
            cx, cy = max_loc[0] + w // 2, max_loc[1] + h // 2
            self.page.mouse.click(cx, cy)
            if action == "input" and text:
                self.page.keyboard.type(text)
            return True
        return False

def run_case():
    assets = os.path.abspath("script_d4743f9d")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.goto("https://fic.fortinet.com")
        runner = VisualRunner(page, assets)
        print('Executing Step 2: Visual state capture')
        runner.find_and_act('step_1.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 3: Visual state capture')
        runner.find_and_act('step_2.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 4: Visual state capture')
        runner.find_and_act('step_3.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 5: Visual state capture')
        runner.find_and_act('step_4.png', action='input')
        page.wait_for_timeout(1000)
        print('Executing Step 6: Visual state capture')
        runner.find_and_act('step_5.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 7: Visual state capture')
        runner.find_and_act('step_6.png', action='input')
        page.wait_for_timeout(1000)
        print('Executing Step 8: Visual state capture')
        runner.find_and_act('step_7.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 10: Visual state capture')
        runner.find_and_act('step_9.png', action='input')
        page.wait_for_timeout(1000)
        print('Executing Step 11: Visual state capture')
        runner.find_and_act('step_10.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 12: Visual state capture')
        runner.find_and_act('step_11.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 13: Visual state capture')
        runner.find_and_act('step_12.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 14: Visual state capture')
        runner.find_and_act('step_13.png', action='click')
        page.wait_for_timeout(1000)
        print('Executing Step 15: Visual state capture')
        runner.find_and_act('step_14.png', action='click')
        page.wait_for_timeout(1000)

        browser.close()

if __name__ == '__main__':
    run_case()