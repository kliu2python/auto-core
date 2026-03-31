import pytest
import cv2
import numpy as np
import os
from playwright.sync_api import sync_playwright

class VisualDriver:
    def __init__(self, page, elements_dir):
        self.page = page
        self.elements_dir = elements_dir
    def find_and_click(self, img_name, name, action_type="click", text=None):
        img_path = os.path.join(self.elements_dir, img_name)
        screenshot_bytes = self.page.screenshot()
        nparray = np.frombuffer(screenshot_bytes, np.uint8)
        screen_img = cv2.imdecode(nparray, cv2.IMREAD_COLOR)
        template = cv2.imread(img_path, cv2.IMREAD_COLOR)
        if template is None: return False
        res = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(res)
        if max_val > 0.7:
            h, w = template.shape[:2]
            cx, cy = max_loc[0] + w // 2, max_loc[1] + h // 2
            self.page.mouse.click(cx, cy)
            if action_type == "input" and text: self.page.keyboard.type(text)
            return True
        return False

def test_task_52502488():
    elements_path = os.path.join("..", "reports", "task_52502488", "elements")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.goto("http://10.160.13.190")
        driver = VisualDriver(page, elements_path)
        browser.close()