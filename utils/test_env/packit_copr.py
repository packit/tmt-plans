"""
Test environment from a copr build in packit.
"""

from __future__ import annotations

import logging
import os

from .copr import CoprTestEnv

logger = logging.getLogger("tmt_plans.utils.test_env.packit_copr")


class PackitCoprTestEnv(CoprTestEnv):
    """
    Test environment from a copr build in packit.
    """

    _order = 75

    # TODO(python3.12): Add typing.override
    @classmethod
    def is_valid_env(cls) -> bool:  # noqa: D102
        return bool(os.environ.get("PACKIT_COPR_BUILD_ID"))
