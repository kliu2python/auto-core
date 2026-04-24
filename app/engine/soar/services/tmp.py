from pydantic import BaseModel
from app.engine.soar.core.driver.base import BaseDriver

class FICLoginWithOTPParams(BaseModel):
    username: str
    password: str

class TmpService:
    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def fic_login_with_otp(self, params: FICLoginWithOTPParams):
        await self.driver.navigate("https://fic.fortinet.com")
        await self.driver.type("input#username", params.username)
        await self.driver.click("button:has-text('Next')")
        await self.driver.type("input[type='email']", params.username)
        await self.driver.type("input[type='password']", params.password)
        await self.driver.click("button:has-text('Sign In')")
        otp = await self.driver.fetch_otp()
        if otp:
            await self.driver.type("input[name='verification_code']", otp)
        await self.driver.click("button:has-text('Continue')")