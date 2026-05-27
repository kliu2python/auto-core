import asyncio

from app.engine.soar.schemas.mobile import AppiumSessionLaunchRequest
from app.engine.soar.schemas.mobile import AppiumSessionTerminateRequest
from app.engine.soar.schemas.mobile import FortiTokenMobileStartRequest
from app.engine.soar.schemas.mobile import IosTestFlightInstallRequest
from app.engine.soar.services.mobile import MobileService


class FakeMobileDriver:
    def __init__(self):
        self.calls = []
        self.snapshot = "FortiToken Mobile 5.4.0 Install Open"
        self._session_id = "fake-mobile-session"

    @property
    def session_id(self):
        return self._session_id

    async def connect(self, config=None):
        self.calls.append(("connect", config))
        self._claimed = True

    def quit(self):
        self.calls.append(("quit",))
        self._session_terminated = True

    async def get_screenshot(self):
        self.calls.append(("get_screenshot",))
        return b"png"

    async def stop_recording(self):
        self.calls.append(("stop_recording",))

    async def activate_app(self, bundle_id):
        self.calls.append(("activate_app", bundle_id))

    async def terminate_app(self, bundle_id):
        self.calls.append(("terminate_app", bundle_id))

    async def remove_app(self, bundle_id):
        self.calls.append(("remove_app", bundle_id))

    async def install_app(self, app_path):
        self.calls.append(("install_app", app_path))

    async def click(self, locator):
        self.calls.append(("click", locator))

    async def type(self, locator, text, clear=True):
        self.calls.append(("type", locator, text, clear))

    async def is_visible(self, locator, timeout=None):
        self.calls.append(("is_visible", locator, timeout))
        return locator == "Open"

    async def get_snapshot(self):
        self.calls.append(("get_snapshot",))
        return self.snapshot


def run(coro):
    return asyncio.run(coro)


def test_start_fortitoken_mobile_routes_ga_to_app_store():
    driver = FakeMobileDriver()
    service = MobileService(driver)

    result = run(
        service.start_fortitoken_mobile(
            FortiTokenMobileStartRequest(install_source="ga")
        )
    )

    assert result.success
    assert ("remove_app", "com.fortinet.ftm") in driver.calls
    assert ("activate_app", "com.apple.AppStore") in driver.calls
    assert ("activate_app", "com.fortinet.ftm") in driver.calls


def test_start_fortitoken_mobile_routes_test_to_testflight():
    driver = FakeMobileDriver()
    service = MobileService(driver)

    result = run(
        service.install_app_from_testflight(
            IosTestFlightInstallRequest(app_version="5.4.0")
        )
    )

    assert result.success
    assert ("activate_app", "com.apple.TestFlight") in driver.calls
    assert ("get_snapshot",) in driver.calls


def test_start_fortitoken_mobile_routes_ipa_path_to_install_app():
    driver = FakeMobileDriver()
    service = MobileService(driver)

    result = run(
        service.start_fortitoken_mobile(
            FortiTokenMobileStartRequest(
                install_source="/tmp/FortiToken.ipa",
            )
        )
    )

    assert result.success
    assert ("install_app", "/tmp/FortiToken.ipa") in driver.calls
    assert ("activate_app", "com.fortinet.ftm") in driver.calls


def test_start_fortitoken_mobile_activates_installed_app():
    driver = FakeMobileDriver()
    service = MobileService(driver)

    result = run(
        service.start_fortitoken_mobile(
            FortiTokenMobileStartRequest(install_source="installed")
        )
    )

    assert result.success
    assert ("activate_app", "com.fortinet.ftm") in driver.calls
    assert not any(call[0] == "install_app" for call in driver.calls)


def test_launch_appium_session_defaults_physical_devicehub_url():
    driver = FakeMobileDriver()
    driver._claimed = False
    service = MobileService(driver)

    result = run(
        service.launch_appium_session(
            AppiumSessionLaunchRequest(
                target_type="physical",
                platform="ios",
                udid="physical-udid",
            )
        )
    )

    assert result.success
    connect_call = next(call for call in driver.calls if call[0] == "connect")
    config = connect_call[1]
    assert config["server_url"] == "https://devicehub.qa.fortinet-us.com/grid"
    assert config["device_id"] == "physical-udid"
    assert config["capabilities"]["appium:udid"] == "physical-udid"
    assert config["capabilities"]["appium:automationName"] == "XCUITest"
    assert ("get_screenshot",) in driver.calls
    assert ("get_snapshot",) in driver.calls


def test_launch_appium_session_accepts_platform_target_aliases():
    physical = AppiumSessionLaunchRequest(
        target_type="ios_real",
        platform="ios",
        udid="physical-udid",
    )
    emulator = AppiumSessionLaunchRequest(
        target_type="android_emulator",
        platform="android",
        appium_url="http://appium.example/wd/hub",
    )

    assert physical.target_type == "physical"
    assert emulator.target_type == "emulator"


def test_launch_appium_session_requires_emulator_url():
    try:
        AppiumSessionLaunchRequest(target_type="emulator", platform="android")
    except ValueError as exc:
        assert "appium_url is required" in str(exc)
    else:
        raise AssertionError("emulator sessions should require appium_url")


def test_terminate_appium_session_stops_recording_and_quits():
    driver = FakeMobileDriver()
    service = MobileService(driver)

    result = run(
        service.terminate_appium_session(
            AppiumSessionTerminateRequest(release_device=True)
        )
    )

    assert result.success
    assert ("stop_recording",) in driver.calls
    assert ("quit",) in driver.calls
    assert driver._session_terminated is True
