from typing import Any, Dict, Literal, Optional

from pydantic import BaseModel, Field, field_validator, model_validator


class ActionResponse(BaseModel):
    """Standardized response for mobile actions."""

    success: bool
    message: str
    data: Optional[dict] = None


class IosAppStoreInstallRequest(BaseModel):
    """Install an iOS app from the App Store."""

    app_name: Optional[str] = Field(
        None,
        description="Mobile Apps configuration name; defaults to FortiToken Mobile",
    )


class IosTestFlightInstallRequest(BaseModel):
    """Install an iOS app from TestFlight and optionally verify its version text."""

    app_name: Optional[str] = Field(
        None,
        description="Mobile Apps configuration name; defaults to FortiToken Mobile",
    )
    app_version: Optional[str] = Field(None, description="Expected app build/version text")


class IosIpaInstallRequest(BaseModel):
    """Install an iOS app from an IPA file path."""

    ipa_path: str = Field(..., description="Path to IPA available to the executor/Appium host")
    app_name: Optional[str] = Field(
        None,
        description="Mobile Apps configuration name; defaults to FortiToken Mobile",
    )


class FortiTokenMobileStartRequest(BaseModel):
    """Launch FortiToken Mobile using the requested iOS install source."""

    install_source: str = Field(
        "installed",
        description="test for TestFlight, ga for App Store, installed, or IPA path",
    )
    app_name: Optional[str] = Field(
        None,
        description="Mobile Apps configuration name; defaults to FortiToken Mobile",
    )


class AppiumSessionLaunchRequest(BaseModel):
    """Launch or validate a mobile Appium session."""

    target_type: Literal["physical", "emulator"] = Field(
        ...,
        description="Physical device or emulator Appium target",
    )
    platform: Literal["ios", "android"] = Field(..., description="Mobile platform")
    udid: Optional[str] = Field(
        None,
        description="Required for physical devices; optional for emulators",
    )
    appium_url: Optional[str] = Field(
        None,
        description="Required for emulators; defaults for physical devices",
    )
    capabilities: Dict[str, Any] = Field(
        default_factory=dict,
        description="Additional Appium capabilities",
    )

    @field_validator("target_type", mode="before")
    @classmethod
    def normalize_target_type(cls, value):
        if isinstance(value, str):
            normalized = value.strip().lower()
            if normalized in {"ios_real", "android_real", "real", "real_device"}:
                return "physical"
            if normalized in {"android_emulator", "ios_emulator", "simulator"}:
                return "emulator"
        return value

    @model_validator(mode="after")
    def validate_target(self):
        if self.target_type == "physical" and not self.udid:
            raise ValueError("udid is required for physical Appium sessions")
        if self.target_type == "emulator" and not self.appium_url:
            raise ValueError("appium_url is required for emulator Appium sessions")
        return self


class AppiumSessionTerminateRequest(BaseModel):
    """Terminate a mobile Appium session."""

    release_device: bool = Field(
        True,
        description="Release the claimed physical device or mobile provider lease",
    )
