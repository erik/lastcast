"""
Validation tests to ensure the testing infrastructure is properly set up.
"""
import pytest
import sys
from pathlib import Path


class TestSetupValidation:
    """Test that the testing infrastructure is properly configured."""
    
    def test_python_version(self):
        """Test that Python version meets requirements."""
        assert sys.version_info >= (3, 7), "Python 3.7+ is required"
    
    def test_pytest_running(self):
        """Test that pytest is properly configured."""
        assert True
    
    def test_project_structure(self):
        """Test that the project structure is as expected."""
        project_root = Path(__file__).parent.parent
        
        # Check main package exists
        assert (project_root / "lastcast").exists()
        assert (project_root / "lastcast" / "__init__.py").exists()
        assert (project_root / "lastcast" / "__main__.py").exists()
        
        # Check configuration files
        assert (project_root / "pyproject.toml").exists()
    
    def test_fixtures_available(self, temp_dir, mock_config, sample_track_data):
        """Test that common fixtures are available and working."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test mock_config fixture
        assert mock_config.last_fm_username == "test_user"
        
        # Test sample_track_data fixture
        assert sample_track_data["title"] == "Test Song"
        assert sample_track_data["artist"] == "Test Artist"
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit test marker works."""
        assert True
    
    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration test marker works."""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow test marker works."""
        assert True