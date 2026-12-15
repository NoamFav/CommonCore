import os
import site
import sys

if __name__ == "__main__":
    in_venv = sys.prefix != sys.base_prefix
    py_exe = sys.executable
    py_env = (
        os.path.basename(
            sys.prefix,
        )
        if in_venv
        else "None detected"
    )
    pkg_path = site.getsitepackages()[0]

    print(
        "MATRIX STATUS: Welcome to the construct"
        if in_venv
        else "MATRIX STATUS: You're still plugged in"
    )

    print(
        f"Current Python: {py_exe}\nVirtual Environment: {py_env}\n"
        + (f"Environment Path: {sys.prefix}\n" if in_venv else ""),
    )

    print(
        f"""SUCCESS: You're in an isolated environment!
Safe to install packages without affecting the global system.
Package installation path: {pkg_path}"""
        if in_venv
        else """WARNING: You're in the global environment!
The machines can see everything you install.

To enter the construct, run:
python -m venv matrix_env
source matrix_env/bin/activate # On Unix
matrix_env\\Scripts\\activate # On Windows

Then run this program again"""
    )
