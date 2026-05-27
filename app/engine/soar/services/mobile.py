import logging
from dataclasses import dataclass
from typing import Optional

from app.engine.soar.core.driver.base import BaseDriver
from app.engine.soar.schemas.mobile import (
    ActionResponse,
    AppiumSessionLaunchRequest,
    AppiumSessionTerminateRequest,
    FortiTokenMobileStartRequest,
    IosAppStoreInstallRequest,
    IosIpaInstallRequest,
    IosTestFlightInstallRequest,
)

logger = logging.getLogger("MobileService")


@dataclass(frozen=True)
class MobileAppTarget:
    name: str
    bundle_id: str


class MobileService:
    """
    Business logic for mobile app installation and launch flows.
    """

    APP_NAME = "FortiToken Mobile"
    BUNDLE_ID = "com.fortinet.ftm"
    APP_STORE_BUNDLE_ID = "com.apple.AppStore"
    TESTFLIGHT_BUNDLE_ID = "com.apple.TestFlight"
    TESTFLIGHT_VERSION = "16"
    OPEN_BUTTON = "Open"
    APP_STORE_SEARCH_TAB = "Search"
    APP_STORE_SEARCH_FIELD = "Search"
    APP_STORE_SEARCH_KEYBOARD = "Search"
    APP_STORE_INSTALL_BUTTON = "cloud.download"
    APP_STORE_TIMEOUT = 30
    TESTFLIGHT_TIMEOUT = 50
    PHYSICAL_APPIUM_URL = "https://devicehub.qa.fortinet-us.com/grid"

    def __init__(self, driver: BaseDriver):
        self.driver = driver

    async def launch_appium_session(
        self, request: AppiumSessionLaunchRequest
    ) -> ActionResponse:
        appium_url = request.appium_url or self.PHYSICAL_APPIUM_URL
        try:
            config = {
                "platform": request.platform,
                "udid": request.udid,
                "device_id": request.udid,
                "server_url": appium_url,
                "api_url": appium_url.removesuffix("/grid"),
                "provider": "devicehub"
                if request.target_type == "physical"
                else "emulator",
                "capabilities": self._build_appium_capabilities(
                    request.platform,
                    request.udid,
                    request.capabilities,
                ),
            }

            if self._driver_needs_connect():
                if not hasattr(self.driver, "connect"):
                    return ActionResponse(
                        success=False,
                        message="Current mobile driver does not support session launch",
                    )
                if hasattr(self.driver, "executor_url"):
                    self.driver.executor_url = appium_url
                if hasattr(self.driver, "capabilities"):
                    self.driver.capabilities = config["capabilities"]

                try:
                    await self.driver.connect(config)
                except TypeError:
                    await self.driver.connect()

            verification = await self._verify_session_ready()
            if not verification.success:
                return verification

            if hasattr(self.driver, "_log_action"):
                self.driver._log_action(
                    "launch_appium_session",
                    {
                        "target_type": request.target_type,
                        "platform": request.platform,
                        "udid": request.udid,
                        "appium_url": appium_url,
                    },
                )

            return ActionResponse(
                success=True,
                message="Appium session ready",
                data={
                    "target_type": request.target_type,
                    "platform": request.platform,
                    "udid": request.udid,
                    "appium_url": appium_url,
                    "session_id": getattr(self.driver, "session_id", None),
                },
            )
        except Exception as e:
            logger.error("Appium session launch failed: %s", e)
            return ActionResponse(success=False, message=str(e))

    async def terminate_appium_session(
        self, request: AppiumSessionTerminateRequest
    ) -> ActionResponse:
        try:
            if hasattr(self.driver, "stop_recording"):
                try:
                    await self.driver.stop_recording()
                except Exception as e:
                    logger.info("Ignoring recording stop failure during termination: %s", e)

            if hasattr(self.driver, "_log_action"):
                self.driver._log_action(
                    "terminate_appium_session",
                    {"release_device": request.release_device},
                )

            if hasattr(self.driver, "quit"):
                self.driver.quit()
            elif hasattr(self.driver, "driver") and self.driver.driver:
                self.driver.driver.quit()
                self.driver.driver = None

            setattr(self.driver, "_session_terminated", True)
            return ActionResponse(success=True, message="Appium session terminated")
        except Exception as e:
            logger.error("Appium session termination failed: %s", e)
            return ActionResponse(success=False, message=str(e))

    async def start_fortitoken_mobile(
        self, request: FortiTokenMobileStartRequest
    ) -> ActionResponse:
        source = (request.install_source or "installed").strip()
        source_key = source.lower()

        try:
            target = self._resolve_ios_app(request.app_name)
            app_is_active = False
            if source_key in {"dev", "test", "testflight"}:
                logger.info("Launching FortiToken Mobile iOS from TestFlight")
                await self._remove_app(target.bundle_id)
                res = await self.install_app_from_testflight(
                    IosTestFlightInstallRequest(app_name=target.name)
                )
                if not res.success:
                    return res
            elif source_key in {"ga", "appstore", "app_store"}:
                logger.info("Launching FortiToken Mobile iOS from App Store")
                await self._remove_app(target.bundle_id)
                res = await self.install_app_from_app_store(
                    IosAppStoreInstallRequest(app_name=target.name)
                )
                if not res.success:
                    return res
            elif source_key in {"probe", "push", "installed"}:
                logger.info("Activating installed FortiToken Mobile iOS")
                await self._activate_app(target.bundle_id)
                app_is_active = True
                await self._delete_all_users_if_available()
            else:
                logger.info("Launching FortiToken Mobile iOS from IPA file")
                ipa_path = source
                res = await self.install_app_from_ipa_file(
                    IosIpaInstallRequest(ipa_path=ipa_path, app_name=target.name)
                )
                if not res.success:
                    return res

            if not app_is_active:
                await self._activate_app(target.bundle_id)
            await self._prepare_app_if_available()

            return ActionResponse(
                success=True,
                message="FortiToken Mobile launched",
                data={"bundle_id": target.bundle_id, "install_source": source},
            )
        except Exception as e:
            logger.error("Failed to start FortiToken Mobile: %s", e)
            return ActionResponse(success=False, message=str(e))

    async def install_app_from_testflight(
        self, request: IosTestFlightInstallRequest
    ) -> ActionResponse:
        try:
            target = self._resolve_ios_app(request.app_name)
            await self._activate_app(self.TESTFLIGHT_BUNDLE_ID)

            if await self._exists(self.OPEN_BUTTON, timeout=3):
                logger.info("Removing previous app version before TestFlight install")
                await self._remove_app(target.bundle_id)

            if request.app_version:
                snapshot = await self._snapshot()
                if request.app_version not in snapshot:
                    return ActionResponse(
                        success=False,
                        message=f"TestFlight version {request.app_version} not found",
                    )
                logger.info("The TestFlight version matches %s", request.app_version)

            install_locator = (
                self._testflight_install_locator(target.name, self.TESTFLIGHT_VERSION)
            )
            await self.driver.click(install_locator)

            if not await self._exists(self.OPEN_BUTTON, timeout=self.TESTFLIGHT_TIMEOUT):
                return ActionResponse(
                    success=False,
                    message="TestFlight install did not expose the Open button",
                )

            await self._terminate_app(self.TESTFLIGHT_BUNDLE_ID)
            return ActionResponse(
                success=True,
                message=f"{target.name} installed from TestFlight",
                data={"bundle_id": target.bundle_id, "version": self.TESTFLIGHT_VERSION},
            )
        except Exception as e:
            logger.error("TestFlight install failed: %s", e)
            return ActionResponse(success=False, message=str(e))

    async def install_app_from_app_store(
        self, request: IosAppStoreInstallRequest
    ) -> ActionResponse:
        try:
            target = self._resolve_ios_app(request.app_name)
            await self._terminate_app(self.APP_STORE_BUNDLE_ID)
            await self._activate_app(self.APP_STORE_BUNDLE_ID)

            await self.driver.click(self.APP_STORE_SEARCH_TAB)
            await self.driver.click(self.APP_STORE_SEARCH_FIELD)
            await self.driver.type(self.APP_STORE_SEARCH_FIELD, target.name)
            await self.driver.click(self.APP_STORE_SEARCH_KEYBOARD)

            await self.driver.click(target.name)

            if await self._exists(self.OPEN_BUTTON, timeout=3):
                await self._remove_app(target.bundle_id)

            await self.driver.click(self.APP_STORE_INSTALL_BUTTON)
            if not await self._exists(self.OPEN_BUTTON, timeout=self.APP_STORE_TIMEOUT):
                return ActionResponse(
                    success=False,
                    message="App Store install did not expose the Open button",
                )

            await self._terminate_app(self.APP_STORE_BUNDLE_ID)
            return ActionResponse(
                success=True,
                message=f"{target.name} installed from App Store",
                data={"bundle_id": target.bundle_id},
            )
        except Exception as e:
            logger.error("App Store install failed: %s", e)
            return ActionResponse(success=False, message=str(e))

    async def install_app_from_ipa_file(
        self, request: IosIpaInstallRequest
    ) -> ActionResponse:
        try:
            target = self._resolve_ios_app(request.app_name)
            await self._remove_app(target.bundle_id)
            await self._install_app(request.ipa_path)
            await self._activate_app(target.bundle_id)

            return ActionResponse(
                success=True,
                message="IPA installed",
                data={"bundle_id": target.bundle_id, "ipa_path": request.ipa_path},
            )
        except Exception as e:
            logger.error("IPA install failed: %s", e)
            return ActionResponse(success=False, message=str(e))

    def _driver_needs_connect(self) -> bool:
        if getattr(self.driver, "_session_terminated", False):
            return True
        if hasattr(self.driver, "driver"):
            return getattr(self.driver, "driver") is None
        return not bool(getattr(self.driver, "_claimed", True))

    def _build_appium_capabilities(
        self,
        platform: str,
        udid: Optional[str],
        capabilities: dict,
    ) -> dict:
        merged = dict(capabilities or {})
        platform_name = "iOS" if platform == "ios" else "Android"
        merged.setdefault("platformName", platform_name)
        if udid:
            merged.setdefault("appium:udid", udid)
        merged.setdefault(
            "appium:automationName",
            "XCUITest" if platform == "ios" else "UiAutomator2",
        )
        return merged

    async def _verify_session_ready(self) -> ActionResponse:
        session_id = getattr(self.driver, "session_id", None)
        if not session_id:
            return ActionResponse(
                success=False,
                message="Appium session did not expose a session id",
            )

        try:
            screenshot = await self.driver.get_screenshot()
            if not screenshot:
                return ActionResponse(
                    success=False,
                    message="Appium session did not return a screenshot",
                )
        except Exception as e:
            return ActionResponse(
                success=False,
                message=f"Appium screenshot verification failed: {e}",
            )

        try:
            if hasattr(self.driver, "get_snapshot"):
                await self.driver.get_snapshot()
        except Exception as e:
            return ActionResponse(
                success=False,
                message=f"Appium snapshot verification failed: {e}",
            )

        setattr(self.driver, "_session_terminated", False)
        return ActionResponse(success=True, message="Appium session verified")

    def _testflight_install_locator(self, app_name: str, version: str) -> str:
        return (
            "//*[contains(@name, '"
            + app_name
            + "') or contains(@label, '"
            + app_name
            + "')][contains(@name, '"
            + version
            + "') or contains(@label, '"
            + version
            + "')]/..//*[contains(@name, 'Install') or contains(@label, 'Install')]"
        )

    def _resolve_ios_app(self, app_name: Optional[str] = None) -> MobileAppTarget:
        fallback = MobileAppTarget(name=self.APP_NAME, bundle_id=self.BUNDLE_ID)
        if not app_name:
            return fallback

        try:
            from app.core.database import MobileApp, SessionLocal

            db = SessionLocal()
            try:
                app = (
                    db.query(MobileApp)
                    .filter(
                        MobileApp.platform == "ios",
                        (
                            (MobileApp.name == app_name)
                            | (MobileApp.package_id == app_name)
                        ),
                    )
                    .first()
                )
                if app:
                    return MobileAppTarget(name=app.name, bundle_id=app.package_id)
            finally:
                db.close()
        except Exception as e:
            logger.warning("Unable to resolve mobile app configuration: %s", e)

        return MobileAppTarget(name=app_name, bundle_id=fallback.bundle_id)

    async def _exists(self, locator: str, timeout: int = 10) -> bool:
        try:
            result = await self.driver.is_visible(locator, timeout=timeout)
            return bool(result)
        except Exception:
            return False

    async def _snapshot(self) -> str:
        if hasattr(self.driver, "get_snapshot"):
            return await self.driver.get_snapshot()
        return ""

    async def _remove_app(self, bundle_id: str) -> None:
        if hasattr(self.driver, "remove_app"):
            try:
                await self.driver.remove_app(bundle_id)
            except Exception as e:
                logger.info("Ignoring app removal failure for %s: %s", bundle_id, e)

    async def _activate_app(self, bundle_id: str) -> None:
        if hasattr(self.driver, "activate_app"):
            await self.driver.activate_app(bundle_id)
            return
        await self.driver.navigate(bundle_id)

    async def _terminate_app(self, bundle_id: str) -> None:
        if hasattr(self.driver, "terminate_app"):
            try:
                await self.driver.terminate_app(bundle_id)
            except Exception as e:
                logger.info("Ignoring app termination failure for %s: %s", bundle_id, e)

    async def _install_app(self, app_path: str) -> None:
        if hasattr(self.driver, "install_app"):
            await self.driver.install_app(app_path)
            return
        raise RuntimeError("Current mobile driver does not support app installation")

    async def _prepare_app_if_available(self) -> None:
        if hasattr(self.driver, "prepare_app"):
            await self.driver.prepare_app()
            return

        # Minimal default first-launch handling for common iOS prompts.
        for label in ("Allow", "OK", "Continue"):
            if await self._exists(label, timeout=2):
                await self.driver.click(label)

    async def _delete_all_users_if_available(self) -> None:
        if hasattr(self.driver, "delete_all_users"):
            await self.driver.delete_all_users()
            return

        logger.info("delete_all_users is not available for this driver")
