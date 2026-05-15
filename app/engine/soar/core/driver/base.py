from abc import ABC, abstractmethod
from typing import Any, Callable, Dict, Optional

class BaseDriver(ABC):
    """
    Enhanced AI-Friendly Driver Interface.
    PEP8 Compliant (80 chars).
    """

    @property
    @abstractmethod
    def session_id(self) -> str:
        pass

    @abstractmethod
    async def find(self, locator: str, timeout: int = 10) -> Any:
        pass

    @abstractmethod
    async def find_by_text(
        self, text: str, exact: bool = True, timeout: int = 10
    ) -> Any:
        pass

    @abstractmethod
    async def click(self, locator: str) -> None:
        pass

    @abstractmethod
    async def scroll_to(self, direction: str) -> None:
        pass

    @abstractmethod
    async def scroll_into_view(self, locator: str) -> None:
        pass

    @abstractmethod
    async def shadow_click(self, host_selector: str, inner_css: str) -> None:
        pass

    @abstractmethod
    async def type(self, locator: str, text: str, clear: bool = True) -> None:
        pass

    @abstractmethod
    async def is_visible(
        self, locator: str, timeout: Optional[int] = None
    ) -> bool:
        pass

    @abstractmethod
    async def get_text(self, locator: str) -> str:
        pass

    @abstractmethod
    async def get_attribute(self, locator: str, attr: str) -> str:
        pass

    @abstractmethod
    async def execute_script(self, script: str, *args: Any) -> Any:
        pass

    @abstractmethod
    async def switch_to_frame(self, locator: Optional[str] = None) -> None:
        pass

    @abstractmethod
    async def switch_to_window(self, handle: str) -> None:
        pass

    @abstractmethod
    async def get_url(self) -> str:
        pass

    @abstractmethod
    async def refresh(self) -> None:
        pass

    @abstractmethod
    async def back(self) -> None:
        pass

    @abstractmethod
    async def get_viewport_size(self) -> Dict[str, int]:
        pass

    @abstractmethod
    async def wait_until(
        self, predicate: Callable[[], Any], timeout: int = None
    ) -> bool:
        pass

    @abstractmethod
    async def wait_for_condition(
        self, condition: Any, timeout: int = None
    ) -> Any:
        pass

    @abstractmethod
    async def get_screenshot(self) -> bytes:
        pass

    @abstractmethod
    async def navigate(self, url: str) -> None:
        pass

    @abstractmethod
    def quit(self) -> None:
        pass
