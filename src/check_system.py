import os
import platform
import shutil
import subprocess
from pathlib import Path


def run_cmd(cmd: list[str]) -> str:
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
        return out.strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        return "Not found"


def check_l4t_release() -> str:
    release_file = Path("/etc/nv_tegra_release")
    if release_file.exists():
        return release_file.read_text().splitlines()[0].strip()
    return "Not detected (not running on Jetson L4T)"


def check_nvme_storage() -> str:
    total, used, free = shutil.disk_usage("/")
    gb = 1024 ** 3
    return f"{used / gb:.1f} GB used / {total / gb:.1f} GB total ({free / gb:.1f} GB free)"


def check_cuda_version() -> str:
    nvcc_out = run_cmd(["nvcc", "--version"])
    if nvcc_out != "Not found":
        for line in nvcc_out.splitlines():
            if "release" in line:
                return line.strip()
    cuda_link = Path("/usr/local/cuda")
    if cuda_link.exists():
        return f"Detected at {cuda_link.resolve()}"
    return "Not found in PATH (check /usr/local/cuda/bin)"


def check_python_packages() -> dict[str, str]:
    packages = {
        "torch": "PyTorch",
        "tensorrt": "TensorRT",
        "cv2": "OpenCV",
        "numpy": "NumPy",
        "PIL": "Pillow",
    }
    results = {}
    for module_name, label in packages.items():
        try:
            mod = __import__(module_name)
            version = getattr(mod, "__version__", "installed")
            if module_name == "torch":
                cuda_ok = mod.cuda.is_available()
                device = mod.cuda.get_device_name(0) if cuda_ok else "CPU only"
                results[label] = f"{version} (CUDA available: {cuda_ok} | {device})"
            else:
                results[label] = str(version)
        except ImportError:
            results[label] = "Not installed yet"
    return results


def check_cameras() -> list[str]:
    video_devices = sorted(Path("/dev").glob("video*"))
    return [str(dev) for dev in video_devices]


def main() -> None:
    print("=" * 60)
    print("NVIDIA Jetson Orin Nano Super — System & Vision Readiness")
    print("=" * 60)
    print(f"OS / Kernel   : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python        : {platform.python_version()}")
    print(f"L4T Release   : {check_l4t_release()}")
    print(f"Root Storage  : {check_nvme_storage()}")
    print(f"CUDA Compiler : {check_cuda_version()}")

    power_mode = run_cmd(["nvpmodel", "-q"])
    if power_mode != "Not found":
        first_line = power_mode.splitlines()[0]
        print(f"Power Mode    : {first_line}")

    cameras = check_cameras()
    print(f"Video Devices : {', '.join(cameras) if cameras else 'None detected'}")

    print("\nPython Vision & AI Libraries:")
    for label, status in check_python_packages().items():
        print(f"  - {label:<10}: {status}")
    print("=" * 60)


if __name__ == "__main__":
    main()
