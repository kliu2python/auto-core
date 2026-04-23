from app.core.test_registry import meta_testcase
import asyncio

@meta_testcase(
    name="Standard Portal Login",
    type="action",
    tags=["login", "portal", "auth"],
    group_id=1
)
async def portal_login(driver, credentials):
    """
    Performs a standard login using provided credentials.
    Automatically detects username and password fields and submits.
    """
    if not credentials:
        raise ValueError("No credentials provided for login step.")
    
    # 1. Input Username
    # Try common selectors
    username_selectors = ["input[type='text']", "input[name='username']", "input#username", "input[placeholder*='User']"]
    user_filled = False
    for sel in username_selectors:
        if await driver.is_visible(sel):
            await driver.type(sel, credentials['u'])
            user_filled = True
            break
    
    # 2. Input Password
    password_selectors = ["input[type='password']", "input[name='password']", "input#password"]
    pass_filled = False
    for sel in password_selectors:
        if await driver.is_visible(sel):
            await driver.type(sel, credentials['p'])
            pass_filled = True
            break
            
    # 3. Click Login
    login_selectors = ["button[type='submit']", "button#login", "input[type='submit']", "button:has-text('Login')", "button:has-text('Authenticate')"]
    for sel in login_selectors:
        if await driver.is_visible(sel):
            await driver.click(sel)
            break
    
    # 4. Wait for transition
    await asyncio.sleep(3)
