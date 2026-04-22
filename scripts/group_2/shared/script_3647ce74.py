import os
import cv2
import numpy as np
import time
from playwright.sync_api import sync_playwright

class VisualRunner:
    def __init__(self, page, assets_dir):
        self.page = page
        self.assets_dir = assets_dir
        
    def find_and_act(self, img_name, action="click", text=None):
        img_path = os.path.join(self.assets_dir, img_name)
        if not os.path.exists(img_path): 
            print(f"  [Error] Asset not found: {img_name}")
            return False
        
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
            print(f"  [Match] Found at ({cx}, {cy}) with confidence {max_val:.2f}")
            self.page.mouse.click(cx, cy)
            if action == "input" and text:
                self.page.keyboard.type(text)
            return True
        print(f"  [Miss] No match found. Best confidence: {max_val:.2f}")
        return False

def run_case():
    assets = os.path.abspath("script_3647ce74")
    print(f"--- Starting Case: FGT_Change_DNS ---")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.goto("http://10.160.13.190")
        runner = VisualRunner(page, assets)
        print('\nStep 1: Visual state capture')
        success = runner.find_and_act('step_0.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 2: Visual state capture')
        success = runner.find_and_act('step_1.png', action='input')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 3: Visual state capture')
        success = runner.find_and_act('step_2.png', action='input')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 4: Visual state capture')
        success = runner.find_and_act('step_3.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 5: Visual state capture')
        page.wait_for_timeout(1000)
        print('\nStep 6: Visual state capture')
        success = runner.find_and_act('step_5.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 7: Visual state capture')
        success = runner.find_and_act('step_6.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 8: Visual state capture')
        success = runner.find_and_act('step_7.png', action='input')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 9: Visual state capture')
        success = runner.find_and_act('step_8.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 10: Visual state capture')
        success = runner.find_and_act('step_9.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 11: Visual state capture')
        success = runner.find_and_act('step_10.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 12: Visual state capture')
        success = runner.find_and_act('step_11.png', action='input')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 13: Visual state capture')
        success = runner.find_and_act('step_12.png', action='input')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 14: Visual state capture')
        success = runner.find_and_act('step_13.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 15: Visual state capture')
        page.wait_for_timeout(1000)
        print('\nStep 16: Visual state capture')
        success = runner.find_and_act('step_15.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 17: Visual state capture')
        success = runner.find_and_act('step_16.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 18: Visual state capture')
        success = runner.find_and_act('step_17.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)
        print('\nStep 19: Visual state capture')
        success = runner.find_and_act('step_18.png', action='click')
        if not success: print('  [Warning] Step failed to find visual target.')
        page.wait_for_timeout(1000)

        print('\n--- Case Execution Finished ---')
        browser.close()

if __name__ == '__main__':
    run_case()