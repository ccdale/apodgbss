#
# Copyright (c) 2023, Chris Allison
#
#     This file is part of apodgbss.
#
#     apodgbss is free software: you can redistribute it and/or modify
#     it under the terms of the GNU General Public License as published by
#     the Free Software Foundation, either version 3 of the License, or
#     (at your option) any later version.
#
#     apodgbss is distributed in the hope that it will be useful,
#     but WITHOUT ANY WARRANTY; without even the implied warranty of
#     MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#     GNU General Public License for more details.
#
#     You should have received a copy of the GNU General Public License
#     along with apodgbss.  If not, see <http://www.gnu.org/licenses/>.
#

import subprocess
import sys
from pathlib import Path

import ccalogging
import tomllib

log = ccalogging.log


def errorNotify(exci, e, fname=None):
    lineno = exci.tb_lineno
    if fname is None:
        fname = exci.tb_frame.f_code.co_name
    ename = type(e).__name__
    msg = f"{ename} Exception at line {lineno} in function {fname}: {e}"
    log.error(msg)


def errorRaise(exci, e, fname=None):
    errorNotify(exci, e, fname)
    raise


def errorExit(exci, e, fname=None):
    errorNotify(exci, e, fname)
    sys.exit(1)

def gitroot() -> str:
    """
    Get the root directory of the current git repository.
    Returns:
        str: Path to the root directory of the git repository.
    """
    try:
        return (
            subprocess.check_output(
                ["git", "rev-parse", "--show-toplevel"], text=True
            )  # noqa: E501
            .splitlines()
            .pop()
        )
    except Exception as e:
        errorExit(sys.exc_info()[2], e)
        return ""


def getVersion() -> str:
    """
    Get the version of the project from pyproject.toml.
    Returns:
        str: The version string.
    """
    try:
        git_root = gitroot()
        if not git_root:
            return "0.0.0"
        pyproject_path = Path(git_root) / "pyproject.toml"
        if not pyproject_path.exists():
            return "0.0.0"
        with open(pyproject_path, "rb") as f:
            pyproject_data = tomllib.load(f)
        return pyproject_data.get("project", {}).get("version", "0.0.0")
    except Exception as e:
        errorExit(sys.exc_info()[2], e)
        return "0.0.0"

__version__ = getVersion()
__appname__ = "apodgbss"