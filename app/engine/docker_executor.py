import docker
import os
import logging
import tarfile
import io
from pathlib import Path
from typing import Sequence, Union

logger = logging.getLogger("DockerExecutor")

# Core Fix: Rename variable to avoid conflict with config.client
def get_docker_client():
    try:
        return docker.from_env()
    except Exception as e:
        logger.error(f"Failed to connect to Docker Daemon: {e}")
        return None

docker_sdk_client = None

IMAGE_NAME = "automation-factory-executor:2.0"

class DockerManager:
    @staticmethod
    def _normalize_exec_cmd(cmd: Union[str, Sequence[str]]):
        if isinstance(cmd, str):
            return ["bash", "-lc", cmd]
        return cmd

    @staticmethod
    def _get_network():
        """Try to detect the current docker network if running inside one."""
        try:
            client = get_docker_client()
            if not client: return None
            # If we are in a container, we can try to find our own network
            hostname = os.uname()[1]
            try:
                me = client.containers.get(hostname)
                networks = me.attrs['NetworkSettings']['Networks']
                if networks:
                    return list(networks.keys())[0]
            except:
                pass
        except:
            pass
        return None

    @staticmethod
    def start_container(task_id: str):
        global docker_sdk_client
        if not docker_sdk_client:
            docker_sdk_client = get_docker_client()
        if not docker_sdk_client: raise RuntimeError("Docker Daemon unreachable")

        container_name = f"exec_{task_id}"
        network = DockerManager._get_network()

        # Clean up any existing container for this task first
        try:
            existing_container = docker_sdk_client.containers.get(container_name)
            if existing_container:
                logger.info(f"Removing existing container: {container_name}")
                existing_container.stop()
                existing_container.remove(force=True)
        except docker.errors.NotFound:
            pass  # Expected - no existing container
        except Exception as e:
            logger.warning(f"Error removing old container: {e}")

        # Create fresh container
        try:
            from app.core.config import REPORTS_DIR
            host_path = str(REPORTS_DIR.absolute() / task_id)
            # Ensure host directory exists before mounting
            os.makedirs(host_path, exist_ok=True)
            from app.core.config import APP_HOST_PATH, REPORTS_HOST_PATH, SCRIPTS_HOST_PATH
            host_path = f"{REPORTS_HOST_PATH}/{task_id}"
            # Ensure host directory exists before mounting
            from app.core.config import APP_HOST_PATH, REPORTS_HOST_PATH, SCRIPTS_HOST_PATH
            host_path = f"{REPORTS_HOST_PATH}/{task_id}"
            # Ensure host directory exists before mounting
            os.makedirs(str(REPORTS_DIR / task_id), exist_ok=True)
            logger.info(f"Starting container: {container_name} with mount: {host_path}")
            return docker_sdk_client.containers.run(
                IMAGE_NAME,
                name=container_name,
                detach=True,
                remove=False,
                tty=True,
                network=network,
                shm_size="2g",
                volumes={
                    host_path: {'bind': f'/app/reports/{task_id}', 'mode': 'rw'},
                    SCRIPTS_HOST_PATH: {'bind': '/app/scripts', 'mode': 'ro'},
                    APP_HOST_PATH: {'bind': '/app/app', 'mode': 'ro'}
                }
            )
        except Exception as e:
            logger.error(f"Failed to create container: {e}")
            raise

    @staticmethod
    def run_command(task_id: str, cmd: str, env: dict = None):
        exit_code, output = DockerManager.run_command_ex(task_id, cmd, env)
        return output

    @staticmethod
    def run_command_ex(task_id: str, cmd: str, env: dict = None):
        global docker_sdk_client
        if not docker_sdk_client:
            docker_sdk_client = get_docker_client()
        if not docker_sdk_client: raise RuntimeError("Docker Daemon unreachable")
        
        container_name = f"exec_{task_id}"
        try:
            container = docker_sdk_client.containers.get(container_name)
            if container.status != "running":
                # Check why it's not running
                exit_info = container.attrs.get('State', {})
                exit_code = exit_info.get('ExitCode', 'unknown')
                error_msg = exit_info.get('Error', '')
                raise RuntimeError(f"Execution container exited unexpectedly (Code: {exit_code}). Error: {error_msg}")
            
            exec_cmd = DockerManager._normalize_exec_cmd(cmd)
            logger.info(f"[Docker:{task_id}] CMD: {cmd} ENV: {env}")
            exit_code, output = container.exec_run(exec_cmd, environment=env)
            
            result = output.decode('utf-8')
            if exit_code is not None and exit_code != 0:
                logger.warning(f"[Docker:{task_id}] Command returned non-zero exit code: {exit_code}")
            
            return exit_code, result
        except docker.errors.NotFound:
            raise RuntimeError(f"Execution container {container_name} not found.")
        except Exception as e:
            logger.error(f"[Docker:{task_id}] Command execution failed: {e}")
            raise e

    @staticmethod
    def run_command_stream(task_id: str, cmd: str):
        global docker_sdk_client
        if not docker_sdk_client:
            docker_sdk_client = get_docker_client()
        if not docker_sdk_client: raise RuntimeError("Docker Daemon unreachable")
        
        container_name = f"exec_{task_id}"
        container = docker_sdk_client.containers.get(container_name)
        
        exec_cmd = DockerManager._normalize_exec_cmd(cmd)
        logger.info(f"[Docker:Stream:{task_id}] CMD: {cmd}")
        # exec_run with stream=True returns a generator of output chunks
        exit_code, output = container.exec_run(exec_cmd, stream=True)
        return output

    @staticmethod
    def get_file_from_container(task_id: str, container_path: str, local_path: Path):
        global docker_sdk_client
        if not docker_sdk_client:
            docker_sdk_client = get_docker_client()
        if not docker_sdk_client: raise RuntimeError("Docker Daemon unreachable")
        
        container_name = f"exec_{task_id}"
        container = docker_sdk_client.containers.get(container_name)
        
        stream, stat = container.get_archive(container_path)
        file_obj = io.BytesIO()
        for chunk in stream:
            file_obj.write(chunk)
        file_obj.seek(0)
        
        with tarfile.open(fileobj=file_obj) as tar:
            member = tar.getmembers()[0]
            content = tar.extractfile(member).read()
            local_path.write_bytes(content)

    @staticmethod
    def put_file_to_container(task_id: str, local_path: Path, container_path: str):
        global docker_sdk_client
        if not docker_sdk_client:
            docker_sdk_client = get_docker_client()
        if not docker_sdk_client: raise RuntimeError("Docker Daemon unreachable")
        
        container_name = f"exec_{task_id}"
        container = docker_sdk_client.containers.get(container_name)
        
        # Create a tar archive of the local file
        tar_stream = io.BytesIO()
        with tarfile.open(fileobj=tar_stream, mode='w') as tar:
            tar.add(str(local_path), arcname=os.path.basename(container_path))
        tar_stream.seek(0)
        
        # Put the archive into the container
        dest_dir = os.path.dirname(container_path)
        # Ensure destination directory exists in container
        container.exec_run(f"mkdir -p {dest_dir}")
        container.put_archive(dest_dir, tar_stream)

    @staticmethod
    def put_directory_to_container(task_id: str, local_dir: Path, container_dest_dir: str):
        global docker_sdk_client
        if not docker_sdk_client:
            docker_sdk_client = get_docker_client()
        if not docker_sdk_client: raise RuntimeError("Docker Daemon unreachable")
        
        container_name = f"exec_{task_id}"
        container = docker_sdk_client.containers.get(container_name)
        
        tar_stream = io.BytesIO()
        with tarfile.open(fileobj=tar_stream, mode='w') as tar:
            tar.add(str(local_dir), arcname=os.path.basename(local_dir))
        tar_stream.seek(0)
        
        container.exec_run(f"mkdir -p {container_dest_dir}")
        container.put_archive(container_dest_dir, tar_stream)

    @staticmethod
    def stop_container(task_id: str):
        global docker_sdk_client
        if not docker_sdk_client:
            docker_sdk_client = get_docker_client()
        if not docker_sdk_client: return # Can't stop if client is not available

        try:
            container = docker_sdk_client.containers.get(f"exec_{task_id}")
            container.stop()
        except: pass
