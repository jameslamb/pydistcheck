# Copyright (c) 2022-2026 the pydistcheck developers. All rights reserved.
"""
Central location for import stuff used to make the project compatible
with a wide range of dependency versions.
"""

import tarfile
import tomllib
from functools import cache
from typing import Any


@cache
def _tf_extractall_has_filter() -> bool:
    """
    tarfile.TarFile.extractall() picked up a new argument ``filter`` in Python 3.12,
    to make extraction more secure.

    That was backported all the way back to Python 3.8 (https://github.com/python/cpython/issues/102950),
    but this function exists to account for older patch versions without the backport.

    On GitHub Actions, for example, 'actions/setup-python' seems to set up
    Python 3.9.13 for CPython on Windows and the backport was in 3.9.17 (https://github.com/python/cpython/pull/104382).

    This can be removed when the oldest support Python here is at least 3.12.
    """
    import inspect  # noqa: PLC0415
    import tarfile  # noqa: PLC0415

    return "filter" in inspect.signature(tarfile.TarFile.extractall).parameters


def _safe_extractall(
    tf: tarfile.TarFile,
    *,
    path: str,
    members: list[tarfile.TarInfo],
) -> None:
    """
    tarfile.TarFile.extractall() picked up a new argument ``filter`` in Python 3.12,
    to make extraction more secure.

    That was backported all the way back to Python 3.8 (https://github.com/python/cpython/issues/102950),
    but this function exists to account for older patch versions without the backport.

    On GitHub Actions, for example, 'actions/setup-python' seems to set up
    Python 3.9.13 for CPython on Windows and the backport was in 3.9.17 (https://github.com/python/cpython/pull/104382).

    This can be removed when the oldest support Python here is at least 3.12.
    """
    if _tf_extractall_has_filter():
        tf.extractall(path=path, members=members, filter="data")
    else:  # pragma: no cover
        tf.extractall(path=path, members=members)


def _import_zstandard() -> Any:  # pragma: no cover
    try:
        import zstandard  # noqa: PLC0415

        return zstandard
    except ModuleNotFoundError as err:
        err_msg = (
            "Checking zstd-compressed files requires the 'zstandard' library. "
            "Install it with e.g. 'pip install zstandard' or 'conda install -c conda-forge zstandard'."
        )
        raise ModuleNotFoundError(err_msg) from err


__all__ = [
    "_import_zstandard",
    "_safe_extractall",
    "tomllib",
]
