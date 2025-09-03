import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def mock_config():
    """Create a mock configuration object."""
    config = MagicMock()
    config.last_fm_username = "test_user"
    config.last_fm_password_hash = "test_hash"
    config.last_fm_api_key = "test_api_key"
    config.last_fm_api_secret = "test_secret"
    return config


@pytest.fixture
def mock_chromecast():
    """Create a mock chromecast object."""
    chromecast = MagicMock()
    chromecast.device.friendly_name = "Test Chromecast"
    chromecast.device.uuid = "test-uuid"
    return chromecast


@pytest.fixture
def sample_track_data():
    """Provide sample track data for testing."""
    return {
        "title": "Test Song",
        "artist": "Test Artist",
        "album": "Test Album",
        "duration": 180,
        "track_number": 1
    }


@pytest.fixture
def mock_lastfm_network():
    """Create a mock Last.fm network object."""
    network = MagicMock()
    network.get_user.return_value = MagicMock()
    return network