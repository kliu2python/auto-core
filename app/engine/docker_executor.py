import docker
import os
import logging
import tarfile
import io
from pathlib import Path

logger = logging.getLogger("DockerExecutor")

# Core Fix: Rename variable to avoid conflict with config.client
try:
    docker_sdk_client = docker.from_env()
except Exception as e:
    logger.error(f"Failed to connect to Docker Daemon: {e}")
    docker_sdk_client = None

IMAGE_NAME = "automation-factory-executor"

class DockerManager:
    @staticmethod
    def start_container(task_id: str):
        if not docker_sdk_client: raise RuntimeError("Docker Daemon unreachable")
        container_name = f"exec_{task_id}"
        try:
            container = docker_sdk_client.containers.get(container_name)
            if container.status != "running":
                container.start()
            return container
        except docker.errors.NotFound:
            logger.info(f"Starting container: {container_name}")
            return docker_sdk_client.containers.run(
                IMAGE_NAME,
                name=container_name,
                detach=True,
                remove=True,
                tty=True
            )

    @staticmethod
    def run_command(task_id: str, cmd: str):
        container_name = f"exec_{task_id}"
        container = docker_sdk_client.containers.get(container_name)
        logger.info(f"[Docker:{task_id}] CMD: {cmd}")
        exit_code, output = container.exec_run(cmd)
        return output.decode('utf-8')

    @staticmethod
    def get_file_from_container(task_id: str, container_path: str, local_path: Path):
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
    def stop_container(task_id: str):
        try:
            container = docker_sdk_client.containers.get(f"exec_{task_id}")
            container.stop()
        except: pass
