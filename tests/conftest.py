import os
from pathlib import Path

import pytest

REQUIRED_ARTIFACTS = [Path("model"), Path("data/diabetes.csv")]


@pytest.fixture(scope="session", autouse=True)
def require_artifacts_in_ci():
    """In CI, missing DVC artifacts must fail the run instead of skipping tests."""
    if os.environ.get("REQUIRE_ARTIFACTS") != "1":
        return
    missing = [str(path) for path in REQUIRED_ARTIFACTS if not path.exists()]
    if missing:
        pytest.fail(
            f"REQUIRE_ARTIFACTS=1 but required artifacts are missing: {missing}"
            "dvc pull did not restore the pipeline outputs",
            returncode=1,
        )
