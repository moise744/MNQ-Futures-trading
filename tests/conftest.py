from pathlib import Path

import pytest

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"

# A calm, low-volatility day and the known 2020-03-13 crossed-book /
# COVID-crash day (see project history) -- deliberately including a
# stress day in the sample set rather than only a benign one.
SAMPLE_FILES = {
    "calm_2020_01_02": DATA_DIR / "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
    "stress_2020_03_13": DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-13.dbn.zst",
    "recent_2026_01_02": DATA_DIR / "glbx-mdp3-mnq-mbo-2026-01-02.dbn.zst",
}


def _require(path: Path) -> Path:
    if not path.exists():
        pytest.skip(f"corpus file not present: {path}")
    return path


@pytest.fixture
def calm_day_file() -> Path:
    return _require(SAMPLE_FILES["calm_2020_01_02"])


@pytest.fixture
def stress_day_file() -> Path:
    return _require(SAMPLE_FILES["stress_2020_03_13"])


@pytest.fixture
def recent_day_file() -> Path:
    return _require(SAMPLE_FILES["recent_2026_01_02"])
