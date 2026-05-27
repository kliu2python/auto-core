import logging
import asyncio
import re
import socket
from app.engine.soar.core.driver.base import BaseDriver
from app.engine.soar.schemas.fgt import (
    ActionResponse,
    FgtAdminCreateRequest,
    FgtCliBatchRequest,
    FgtCliCommandRequest,
    FgtCliConfigRequest,
    FgtCliNamedObjectRequest,
    FgtCliPingRequest,
    FgtCliRequest,
    FgtCliRouteLookupRequest,
    FgtWebLoginRequest,
)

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

    async def run_cli_command(self, request: FgtCliCommandRequest) -> ActionResponse:
        try:
            output = await self._run_cli(request, [request.command])
            check = self._verify_cli_output(output, request)
            if not check.success:
                return check
            return ActionResponse(success=True, message="CLI command completed", data={"output": output})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def assert_cli_contains(self, request: FgtCliCommandRequest) -> ActionResponse:
        return await self.run_cli_command(request)

    async def assert_cli_not_contains(self, request: FgtCliCommandRequest) -> ActionResponse:
        return await self.run_cli_command(request)

    async def assert_cli_regex(self, request: FgtCliCommandRequest) -> ActionResponse:
        return await self.run_cli_command(request)

    async def execute_cli_batch(self, request: FgtCliBatchRequest) -> ActionResponse:
        try:
            output = await self._run_cli(request, request.commands)
            return ActionResponse(success=True, message="CLI batch completed", data={"output": output})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def apply_cli_config(self, request: FgtCliConfigRequest) -> ActionResponse:
        try:
            output = await self._run_cli(request, request.commands + request.verify_commands)
            failure_markers = ("Command fail", "Return code -", "parse error", "node_check_object fail")
            lowered = output.lower()
            for marker in failure_markers:
                if marker.lower() in lowered:
                    return ActionResponse(success=False, message=f"FortiGate rejected config: {marker}", data={"output": output})
            return ActionResponse(success=True, message="CLI config applied", data={"output": output})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def backup_config(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "show full-configuration", "Configuration captured")

    async def get_system_status(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "get system status", "System status captured")

    async def get_system_performance_status(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "get system performance status", "Performance status captured")

    async def get_interfaces(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "show system interface", "Interfaces captured")

    async def get_interface(self, request: FgtCliNamedObjectRequest) -> ActionResponse:
        return await self._single_cli(request, f'show system interface "{request.name}"', "Interface captured")

    async def get_firewall_policies(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "show firewall policy", "Firewall policies captured")

    async def get_firewall_policy(self, request: FgtCliNamedObjectRequest) -> ActionResponse:
        return await self._single_cli(request, f"show firewall policy {request.name}", "Firewall policy captured")

    async def get_static_routes(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "show router static", "Static routes captured")

    async def get_routing_table(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "get router info routing-table all", "Routing table captured")

    async def lookup_route(self, request: FgtCliRouteLookupRequest) -> ActionResponse:
        return await self._single_cli(request, f"get router info routing-table details {request.destination}", "Route lookup captured")

    async def get_vpn_ipsec_status(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "diagnose vpn tunnel list", "IPsec VPN status captured")

    async def get_sdwan_status(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "diagnose sys sdwan service", "SD-WAN status captured")

    async def get_ha_status(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "get system ha status", "HA status captured")

    async def get_admins(self, request: FgtCliRequest) -> ActionResponse:
        return await self._single_cli(request, "show system admin", "Admins captured")

    async def ping(self, request: FgtCliPingRequest) -> ActionResponse:
        commands = [
            f"execute ping-options repeat-count {request.count}",
            f"execute ping {request.target}",
        ]
        try:
            output = await self._run_cli(request, commands)
            failed = " 0% packet loss" not in output and "0% packet loss" not in output
            if request.expect_success and failed:
                return ActionResponse(success=False, message="Ping did not report 0% packet loss", data={"output": output})
            return ActionResponse(success=True, message="Ping completed", data={"output": output})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    async def _single_cli(self, request: FgtCliRequest, command: str, message: str) -> ActionResponse:
        try:
            output = await self._run_cli(request, [command])
            return ActionResponse(success=True, message=message, data={"output": output})
        except Exception as e:
            return ActionResponse(success=False, message=str(e))

    def _verify_cli_output(self, output: str, request: FgtCliCommandRequest) -> ActionResponse:
        for needle in request.expected_contains:
            if needle not in output:
                return ActionResponse(success=False, message=f"CLI output missing expected text: {needle}", data={"output": output})
        for needle in request.expected_not_contains:
            if needle in output:
                return ActionResponse(success=False, message=f"CLI output contained forbidden text: {needle}", data={"output": output})
        if request.expected_regex and not re.search(request.expected_regex, output, re.MULTILINE):
            return ActionResponse(success=False, message=f"CLI output did not match regex: {request.expected_regex}", data={"output": output})
        return ActionResponse(success=True, message="CLI output verified", data={"output": output})

    async def _run_cli(self, request: FgtCliRequest, commands: list[str]) -> str:
        if request.protocol == "telnet":
            return await asyncio.to_thread(self._run_telnet, request, commands)
        return await asyncio.to_thread(self._run_ssh, request, commands)

    def _run_ssh(self, request: FgtCliRequest, commands: list[str]) -> str:
        try:
            import paramiko
        except ImportError as exc:
            raise RuntimeError("SSH CLI blocks require the 'paramiko' package") from exc

        port = request.port or 22
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(
            request.host,
            port=port,
            username=request.username,
            password=request.password,
            timeout=request.timeout,
            look_for_keys=False,
            allow_agent=False,
        )
        try:
            channel = client.invoke_shell()
            channel.settimeout(request.timeout)
            output = self._read_ssh_until_idle(channel, request.timeout)
            for command in commands:
                channel.send(command + "\n")
                output += self._read_ssh_until_idle(channel, request.timeout)
            return output
        finally:
            client.close()

    def _read_ssh_until_idle(self, channel, timeout: int) -> str:
        import time

        end = time.time() + timeout
        idle_deadline = time.time() + 0.8
        chunks = []
        while time.time() < end:
            if channel.recv_ready():
                data = channel.recv(65535).decode("utf-8", errors="replace")
                chunks.append(data)
                idle_deadline = time.time() + 0.8
            elif time.time() > idle_deadline:
                break
            else:
                time.sleep(0.1)
        return "".join(chunks)

    def _run_telnet(self, request: FgtCliRequest, commands: list[str]) -> str:
        try:
            import telnetlib
        except ImportError as exc:
            raise RuntimeError("Telnet is not available in this Python runtime") from exc

        port = request.port or 23
        output = []
        with telnetlib.Telnet(request.host, port, request.timeout) as tn:
            tn.read_until(b"login: ", request.timeout)
            tn.write(request.username.encode("utf-8") + b"\n")
            tn.read_until(b"Password: ", request.timeout)
            tn.write(request.password.encode("utf-8") + b"\n")
            output.append(tn.read_until(b"#", request.timeout).decode("utf-8", errors="replace"))
            for command in commands:
                tn.write(command.encode("utf-8") + b"\n")
                output.append(tn.read_until(b"#", request.timeout).decode("utf-8", errors="replace"))
        return "\n".join(output)
