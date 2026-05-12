import os
import cv2
import numpy as np
import time
import allure
import json
import asyncio
import pytest
from playwright.sync_api import sync_playwright
from app.engine.soar.core.driver.playwright_driver import PlaywrightDriver
from app.engine.soar.registry import registry

class CaseRunner:
    def __init__(self, page, assets_dir):
        self.page = page
        self.assets_dir = assets_dir
        self.driver = PlaywrightDriver("case_20414395") 
        self.driver.page = page 
        
    def find_and_act(self, img_name, action="click", text=None):
        img_path = os.path.join(self.assets_dir, img_name)
        if not os.path.exists(img_path): 
            allure.attach(f"Asset not found: {img_name}", name="Error", attachment_type=allure.attachment_type.TEXT)
            return False
        
        screen_bytes = self.page.screenshot()
        allure.attach(screen_bytes, name=f"Before {action} on {img_name}", attachment_type=allure.attachment_type.PNG)
        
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
            
            time.sleep(0.5)
            post_bytes = self.page.screenshot()
            allure.attach(post_bytes, name=f"After {action} on {img_name}", attachment_type=allure.attachment_type.PNG)
            return True
        
        allure.attach(f"No match found for {img_name}. Best confidence: {max_val:.2f}", name="Failure Detail", attachment_type=allure.attachment_type.TEXT)
        return False

@allure.title("fgt_create_admin")
def test_run_case():
    assets = os.path.abspath("case_20414395")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        page.goto("https://auto-core.qa.fortinet-us.com")
        runner = CaseRunner(page, assets)
        
        # Initialize driver for Lego blocks
        runner.driver.credentials = {} # Could load from vault if needed
        with allure.step('Authenticate to the Fortigate web portal using the provided credentials.'):
            print('Executing Lego Block: web.login')
            try:
                loop = asyncio.get_event_loop()
                loop.run_until_complete(registry.execute('web.login', runner.driver, **{'username': 'admin', 'password': 'fortinet', 'otp': ''}))
            except Exception as e: pytest.fail(f'Lego execution failed: {e}')
            page.wait_for_timeout(1000)
        with allure.step('Manually added step'):
            print('Executing Lego Block: fgt.create_admin')
            try:
                loop = asyncio.get_event_loop()
                loop.run_until_complete(registry.execute('fgt.create_admin', runner.driver, **{'username': 'auto-test2', 'password': 'fortinet', 'accprofile': 'super_admin'}))
            except Exception as e: pytest.fail(f'Lego execution failed: {e}')
            page.wait_for_timeout(1000)
        with allure.step('Manually added step'):
            print('Executing Lego Block: fgt.logout')
            try:
                loop = asyncio.get_event_loop()
                loop.run_until_complete(registry.execute('fgt.logout', runner.driver, **{}))
            except Exception as e: pytest.fail(f'Lego execution failed: {e}')
            page.wait_for_timeout(1000)

        browser.close()

if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '--alluredir=./allure-results'])