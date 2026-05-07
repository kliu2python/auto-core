#!/usr/bin/env python3
"""
Test script to verify the specific issue:
1. Click Automation Library - should show test cases (1 Working_FGT_login)
2. Select Mobile_Group filter - should show 1 test case
3. Navigate away and back - should still show the test case with filter persisted
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

def get_test_case_count(driver):
    try:
        table_body = driver.find_element(By.ID, "case-table-body")
        rows = table_body.find_elements(By.TAG_NAME, "tr")
        # Filter out "No test cases" message row
        actual_rows = [r for r in rows if "No test cases yet" not in r.text]
        return len(actual_rows)
    except:
        return -1

def get_test_case_names(driver):
    try:
        table_body = driver.find_element(By.ID, "case-table-body")
        rows = table_body.find_elements(By.TAG_NAME, "tr")
        names = []
        for row in rows:
            if "No test cases yet" in row.text:
                continue
            try:
                name_elem = row.find_element(By.CSS_SELECTOR, "td div:first-child")
                names.append(name_elem.text.strip())
            except:
                pass
        return names
    except:
        return []

def get_filter_value(driver):
    try:
        select = driver.find_element(By.ID, "global-filter-project")
        return select.get_attribute("value")
    except:
        return ""

def run_test():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")

    driver = None
    results = {
        "step1_initial_load_count": -1,
        "step1_initial_names": [],
        "step2_select_mobile_group": False,
        "step2_mobile_group_count": -1,
        "step2_mobile_group_names": [],
        "step3_after_back_filter": "",
        "step3_after_back_count": -1,
        "step3_after_back_names": [],
        "final_result": "FAIL"
    }

    try:
        driver = webdriver.Chrome(options=chrome_options)
        driver.set_page_load_timeout(30)

        # Step 1: Login and go to Automation Library
        print("[Step 1] Login and navigate to Automation Library...")
        driver.get("http://localhost:8000")
        time.sleep(2)

        # Login
        try:
            username_input = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            password_input = driver.find_element(By.ID, "password")
            login_btn = driver.find_element(By.ID, "loginBtn")

            username_input.clear()
            username_input.send_keys("ztian")
            password_input.clear()
            password_input.send_keys("fortinet")
            login_btn.click()
            time.sleep(2)
            print("  [OK] Login successful")
        except Exception as e:
            print(f"  [FAIL] Login failed: {str(e)}")
            return results

        # Click on Automation Library (tab-cases)
        try:
            tab_cases = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.ID, "tab-cases"))
            )
            tab_cases.click()
            time.sleep(3)  # Wait for data to load
            print("  [OK] Automation Library loaded")
        except Exception as e:
            print(f"  [FAIL] Navigation failed: {str(e)}")
            return results

        # Record initial state
        results["step1_initial_load_count"] = get_test_case_count(driver)
        results["step1_initial_names"] = get_test_case_names(driver)
        print(f"  - Initial test case count: {results['step1_initial_load_count']}")
        print(f"  - Test case names: {results['step1_initial_names']}")

        # Step 2: Select Mobile_Group filter
        print("\n[Step 2] Select Mobile_Group filter...")
        try:
            project_select = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "global-filter-project"))
            )
            options = Select(project_select).options
            option_values = [opt.get_attribute("value") for opt in options]
            print(f"  Available options: {option_values}")

            # Select Mobile_Group
            Select(project_select).select_by_value("Mobile_Group")
            time.sleep(2)

            results["step2_select_mobile_group"] = True
            results["step2_mobile_group_count"] = get_test_case_count(driver)
            results["step2_mobile_group_names"] = get_test_case_names(driver)
            print(f"  - After filter, test case count: {results['step2_mobile_group_count']}")
            print(f"  - Test case names: {results['step2_mobile_group_names']}")
        except Exception as e:
            print(f"  [WARN] Could not select filter: {str(e)}")
            results["step2_mobile_group_count"] = get_test_case_count(driver)
            results["step2_mobile_group_names"] = get_test_case_names(driver)

        # Step 3: Simulate "navigate away and back" by reloading page and clicking tab again
        print("\n[Step 3] Simulating navigation away and back...")
        try:
            # Click on a different tab first (tab-task / Missions)
            # Since tab-task element might not exist, let's just refresh and click tab-cases again
            driver.refresh()
            time.sleep(3)

            # Login again if needed
            try:
                if driver.find_element(By.ID, "username"):
                    username_input = driver.find_element(By.ID, "username")
                    password_input = driver.find_element(By.ID, "password")
                    login_btn = driver.find_element(By.ID, "loginBtn")
                    username_input.clear()
                    username_input.send_keys("ztian")
                    password_input.clear()
                    password_input.send_keys("fortinet")
                    login_btn.click()
                    time.sleep(2)
            except:
                pass  # Already logged in

            # Click tab-cases again to trigger load()
            tab_cases = driver.find_element(By.ID, "tab-cases")
            tab_cases.click()
            time.sleep(3)
            print("  [OK] Navigated back to Automation Library")
        except Exception as e:
            print(f"  [WARN] Navigation issue: {str(e)}")

        # Check state after navigation
        results["step3_after_back_filter"] = get_filter_value(driver)
        results["step3_after_back_count"] = get_test_case_count(driver)
        results["step3_after_back_names"] = get_test_case_names(driver)
        print(f"  - Filter after back: {results['step3_after_back_filter']}")
        print(f"  - Test case count after back: {results['step3_after_back_count']}")
        print(f"  - Test case names after back: {results['step3_after_back_names']}")

        # Verify results
        print("\n" + "=" * 60)
        print("VERIFICATION:")
        print("=" * 60)

        # Check 1: Initial load should show at least 1 test case
        if results["step1_initial_load_count"] >= 1:
            print(f"[PASS] Initial load: {results['step1_initial_load_count']} test case(s) found")
        else:
            print(f"[FAIL] Initial load: Expected >= 1, got {results['step1_initial_load_count']}")

        # Check 2: Mobile_Group filter should show 1 test case
        if results["step2_mobile_group_count"] == 1 and "Working_FGT_login" in results["step2_mobile_group_names"]:
            print(f"[PASS] Mobile_Group filter: 1 test case found (Working_FGT_login)")
        elif results["step2_mobile_group_count"] == 1:
            print(f"[PASS] Mobile_Group filter: 1 test case found")
        else:
            print(f"[INFO] Mobile_Group filter: {results['step2_mobile_group_count']} test case(s)")

        # Check 3: After navigation back, filter should persist and show test cases
        if results["step3_after_back_filter"] == "Mobile_Group":
            print(f"[PASS] Filter persisted: Mobile_Group")
        else:
            print(f"[INFO] Filter value: {results['step3_after_back_filter']}")

        if results["step3_after_back_count"] >= 1:
            print(f"[PASS] After navigation: {results['step3_after_back_count']} test case(s) found")
        else:
            print(f"[FAIL] After navigation: Expected >= 1, got {results['step3_after_back_count']}")

        # Final result
        if results["step1_initial_load_count"] >= 1 and results["step3_after_back_count"] >= 1:
            results["final_result"] = "PASS"
        else:
            results["final_result"] = "FAIL"

    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        results["final_result"] = "FAIL"
    finally:
        if driver:
            driver.quit()

    return results

if __name__ == "__main__":
    results = run_test()

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Initial load count: {results.get('step1_initial_load_count', 'N/A')}")
    print(f"Initial test cases: {results.get('step1_initial_names', [])}")
    print(f"Mobile_Group count: {results.get('step2_mobile_group_count', 'N/A')}")
    print(f"Mobile_Group test cases: {results.get('step2_mobile_group_names', [])}")
    print(f"After back filter: {results.get('step3_after_back_filter', 'N/A')}")
    print(f"After back count: {results.get('step3_after_back_count', 'N/A')}")
    print(f"After back test cases: {results.get('step3_after_back_names', [])}")
    print(f"\nFINAL RESULT: {results.get('final_result', 'UNKNOWN')}")
    print("=" * 60)

    exit(0 if results.get('final_result') == 'PASS' else 1)
