import os
import cv2
import numpy as np
import time
import allure
import json
import asyncio
import pytest
from playwright.async_api import async_playwright
from app.engine.soar.core.driver.playwright_driver import PlaywrightDriver

# Directly import SOAR services for better readability and grouping
from app.engine.soar.services.web import WebPortalService
from app.engine.soar.services.fgt import FgtWebService
from app.engine.soar.services.fic import FICService

# Directly import Request Schemas for explicit parameterization
from app.engine.soar.schemas.fgt import FgtWebLoginRequest, FgtAdminCreateRequest

class CaseRunner:
    def __init__(self, page, assets_dir, task_id):
        self.page = page
        self.assets_dir = assets_dir
        self.driver = PlaywrightDriver(task_id)
        self.driver.page = page 
        
        # Initialize SOAR services
        self.web = WebPortalService(self.driver)
        self.fgt = FgtWebService(self.driver)
        self.fic = FICService(self.driver)
        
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

async def attach_failure_screenshot(page, name="Failure screenshot"):
    try:
        screenshot = await page.screenshot(full_page=True)
        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)
    except Exception as screenshot_error:
        allure.attach(str(screenshot_error), name="Failure screenshot capture error", attachment_type=allure.attachment_type.TEXT)

@allure.title("FGT_login_positive_1")
def test_run_case(config):
    asyncio.run(_run_case(config))

async def _run_case(config):
    # assets are in the same folder
    assets = os.path.dirname(__file__)
    target_url = config.get("url") or os.getenv("TARGET_URL") or "https://auto-core.qa.fortinet-us.com"
    task_id = os.getenv("TASK_ID") or config.get("task_id", "case_8f791f14")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(ignore_https_errors=True, viewport={"width": 1920, "height": 1080})
        page = await context.new_page()
        await page.goto(target_url)
        runner = CaseRunner(page, assets, task_id)
        
        # Initialize driver for Lego blocks
        runner.driver.credentials = config.get("credentials", {})
        with allure.step('Manually added step'):
            print('Executing Lego Block: fgt.login')
            try:
                res = await runner.fgt.login(FgtWebLoginRequest(**{}))
                if not res.success:
                    await attach_failure_screenshot(page, 'Failure after fgt.login')
                    pytest.fail(res.message)
            except Exception as e:
                await attach_failure_screenshot(page, 'Exception during fgt.login')
                pytest.fail(f'Lego execution failed: {e}')
            await page.wait_for_timeout(1000)
        with allure.step('Manually added step'):
            print('Executing Lego Block: fgt.create_admin')
            try:
                res = await runner.fgt.create_admin(FgtAdminCreateRequest(**{}))
                if not res.success:
                    await attach_failure_screenshot(page, 'Failure after fgt.create_admin')
                    pytest.fail(res.message)
            except Exception as e:
                await attach_failure_screenshot(page, 'Exception during fgt.create_admin')
                pytest.fail(f'Lego execution failed: {e}')
            await page.wait_for_timeout(1000)
        with allure.step('Manually added step'):
            print('Executing Lego Block: fgt.logout')
            try:
                res = await runner.fgt.logout(**{})
                if not res.success:
                    await attach_failure_screenshot(page, 'Failure after fgt.logout')
                    pytest.fail(res.message)
            except Exception as e:
                await attach_failure_screenshot(page, 'Exception during fgt.logout')
                pytest.fail(f'Lego execution failed: {e}')
            await page.wait_for_timeout(1000)

        await browser.close()

if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '--alluredir=./allure-results'])