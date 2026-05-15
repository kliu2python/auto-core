import logging
from app.engine.soar.core.driver.base import BaseDriver
from app.engine.soar.schemas.fic import FICLoginRequest, ActionResponse

logger = logging.getLogger("FICService")

class FICService:
    """
    Business Logic for Fortinet Identity Center (FIC).
    """

    LOCATORS = {
        "username_field": "input#username",
        "next_button": "button:has-text('Next')",
        "password_field": "input#password",
        "signin_button": "button:has-text('Sign In')",
        "otp_field": "input[name='verification_code']",
        "continue_button": "button:has-text('Continue')",
    }

    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def fic_login_with_otp(self, request: FICLoginRequest) -> ActionResponse:
        logger.info(f"Starting FIC login for {request.username}")
        try:
            await self.driver.navigate("https://fic.fortinet.com")
            
            # Step 1: Username
            await self.driver.type(self.LOCATORS["username_field"], request.username)
            await self.driver.click(self.LOCATORS["next_button"])
            
            # Step 2: Password
            await self.driver.type(self.LOCATORS["password_field"], request.password)
            await self.driver.click(self.LOCATORS["signin_button"])
            
            # Step 3: MFA/OTP
            otp = request.otp or await self.driver.fetch_otp()
            if otp:
                logger.info("Applying OTP code")
                await self.driver.type(self.LOCATORS["otp_field"], otp)
                await self.driver.click(self.LOCATORS["continue_button"])
            else:
                return ActionResponse(success=False, message="OTP required but not found/provided")

            return ActionResponse(success=True, message="FIC Login Successful")
            
        except Exception as e:
            logger.error(f"FIC Login failed: {e}")
            return ActionResponse(success=False, message=str(e))


# Backward-compatible name used by older generated scripts.
FicWebService = FICService
