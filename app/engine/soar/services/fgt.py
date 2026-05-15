import logging
from app.engine.soar.core.driver.base import BaseDriver
from app.engine.soar.schemas.fgt import FgtWebLoginRequest, FgtAdminCreateRequest, ActionResponse

logger = logging.getLogger("FgtWebService")

class FgtWebService:
    """
    Business Logic for FortiGate Web Portal (FOS).
    """

    LOCATORS = {
        "username_field": "input#username, input[name='username']",
        "password_field": "input#secretkey, input[name='secretkey']",
        "login_button": "button#login_button, button[type='submit']",
        "sidebar_system": "li.menu-System, text='System'",
        "menu_administrators": "li.menu-Administrators, text='Administrators'",
        "btn_create_new": "button#create-new, .btn-create-new",
        "input_new_user": "input#name, input[name='name']",
        "input_new_pass": "input#password, input[name='password']",
        "input_confirm_pass": "input#confirm-password, input[name='confirm-password']",
        "btn_ok": "button#ok, button.btn-primary",
        "user_menu": "button.user-menu, .user-info",
        "logout_btn": "button.logout, text='Logout'"
    }

    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def login(self, request: FgtWebLoginRequest) -> ActionResponse:
        host = request.host
        if "://" in host:
            host = host.split("://")[-1]
        
        # Try HTTPS first, fallback to HTTP if needed
        url = f"https://{host}/login"
        logger.info(f"Logging in to FortiGate: {url}")
        try:
            await self.driver.navigate(url)
            # Check if we landed on a page with username field
            if not await self.driver.is_visible(self.LOCATORS["username_field"], timeout=5):
                logger.warning("HTTPS failed or timed out, trying HTTP")
                await self.driver.navigate(f"http://{host}/login")

            await self.driver.type(self.LOCATORS["username_field"], request.username)
            await self.driver.type(self.LOCATORS["password_field"], request.password)
            await self.driver.click(self.LOCATORS["login_button"])

            # Verify login success
            is_logged_in = await self.driver.is_visible(self.LOCATORS["sidebar_system"], timeout=30)
            if not is_logged_in:
                return ActionResponse(success=False, message="Login verification failed")

            return ActionResponse(success=True, message="Login successful")
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def create_admin(self, request: FgtAdminCreateRequest) -> ActionResponse:
        logger.info(f"Creating FGT Admin: {request.username}")
        try:
            await self.driver.click(self.LOCATORS["sidebar_system"])
            await self.driver.click(self.LOCATORS["menu_administrators"])
            await self.driver.click(self.LOCATORS["btn_create_new"])
            await self.driver.type(self.LOCATORS["input_new_user"], request.username)
            await self.driver.type(self.LOCATORS["input_new_pass"], request.password)
            await self.driver.type(self.LOCATORS["input_confirm_pass"], request.password)
            await self.driver.click(self.LOCATORS["btn_ok"])

            # Verify creation
            user_row = f"text='{request.username}'"
            is_created = await self.driver.is_visible(user_row, timeout=5)
            if not is_created:
                return ActionResponse(success=False, message="Admin creation verification failed")

            return ActionResponse(success=True, message="Admin created successfully")
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def logout(self) -> ActionResponse:
        try:
            await self.driver.click(self.LOCATORS["user_menu"])
            await self.driver.click(self.LOCATORS["logout_btn"])
            return ActionResponse(success=True, message="Logged out")
        except Exception as e:
            return ActionResponse(success=False, message=str(e))
