import logging
from app.engine.soar.core.driver.base import BaseDriver
from app.engine.soar.schemas.web import LoginRequest, ActionResponse

logger = logging.getLogger("WebPortalService")

class WebPortalService:
    """
    Business Logic for FortinetOne Web Portal.
    """

    LOCATORS = {
        "username_field": "input#username",
        "password_field": "input#secretkey",
        "login_button": "button#login_button",
        "two_fa_field": "input#two-factor-code",
        "two_fa_button": "button#two-fa-go",
        "dashboard": "//nu-nav-entry[@aria-label='Dashboard']",
        "user_menu": "div.user-profile-menu",
        "logout_btn": "a.logout-link",
    }

    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def login(self, request: LoginRequest) -> ActionResponse:
        logger.info(f"Starting portal login process for {request.username}")
        try:
            await self.driver.type(self.LOCATORS["username_field"], request.username)
            await self.driver.type(self.LOCATORS["password_field"], request.password)
            await self.driver.click(self.LOCATORS["login_button"])

            # Verify dashboard
            is_visible = await self.driver.is_visible(self.LOCATORS["dashboard"], timeout=15)
            if not is_visible:
                return ActionResponse(success=False, message="Dashboard not visible after login")

            return ActionResponse(success=True, message="Login Verified")
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def logout(self) -> ActionResponse:
        try:
            await self.driver.click(self.LOCATORS["user_menu"])
            await self.driver.click(self.LOCATORS["logout_btn"])
            return ActionResponse(success=True, message="Logged out")
        except Exception as e:
            return ActionResponse(success=False, message=str(e))
