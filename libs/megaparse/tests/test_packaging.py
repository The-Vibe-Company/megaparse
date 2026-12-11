import tomllib
from pathlib import Path

from packaging.requirements import Requirement

PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"


def test_api_extra_does_not_require_uvloop_on_windows():
    project = tomllib.loads(PYPROJECT.read_text())["project"]
    windows_env = {"sys_platform": "win32", "platform_system": "Windows"}

    for spec in project["optional-dependencies"]["api"]:
        requirement = Requirement(spec)
        if requirement.name == "uvloop":
            assert requirement.marker is not None
            assert not requirement.marker.evaluate(windows_env)
