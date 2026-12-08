#!/usr/bin/env python3
"""
Tests for capture.mjs script
"""
import subprocess
import tempfile
import os
from pathlib import Path


def test_capture_script_exists():
    """Test that capture.mjs exists and is readable"""
    script_path = Path(__file__).parent.parent / 'scripts' / 'capture.mjs'
    assert script_path.exists(), "scripts/capture.mjs should exist"


def test_capture_takes_screenshot():
    """Test that capture.mjs takes a screenshot of a URL"""
    root = Path(__file__).parent.parent
    script = root / 'scripts' / 'capture.mjs'

    with tempfile.TemporaryDirectory() as tmpdir:
        # Script saves to ROOT/screenshots/<slug>.png by default
        target = root / 'screenshots'

        result = subprocess.run(
            ['node', str(script), 'https://httpbin.org/html'],
            capture_output=True,
            text=True,
            cwd=root
        )

        assert result.returncode == 0, f"Capture failed: {result.stderr}"
        # Script creates screenshots dir at workspace root
        assert target.exists(), "Screenshots directory should be created"
        # Check that a PNG file was created
        png_files = list(target.glob('*.png'))
        assert len(png_files) > 0, "At least one PNG should be created"
        assert png_files[0].stat().st_size > 0, "Screenshot should have non-zero size"


def test_capture_with_custom_output():
    """Test capture with custom output path"""
    root = Path(__file__).parent.parent
    script = root / 'scripts' / 'capture.mjs'

    with tempfile.TemporaryDirectory() as tmpdir:
        output = Path(tmpdir) / 'custom.png'

        result = subprocess.run(
            ['node', str(script), 'https://httpbin.org/html', str(output)],
            capture_output=True,
            text=True,
            cwd=root
        )

        assert result.returncode == 0, f"Capture failed: {result.stderr}"
        assert output.exists(), "Custom output path should exist"
        assert output.stat().st_size > 0, "Custom screenshot should have non-zero size"


def test_capture_invalid_url():
    """Test capture with invalid URL fails gracefully"""
    root = Path(__file__).parent.parent
    script = root / 'scripts' / 'capture.mjs'

    result = subprocess.run(
        ['node', str(script), 'not-a-valid-url'],
        capture_output=True,
        text=True,
        cwd=root
    )

    assert result.returncode != 0, "Should fail with invalid URL"
    assert 'Invalid URL' in result.stderr, "Should report invalid URL error"


if __name__ == '__main__':
    test_capture_script_exists()
    test_capture_takes_screenshot()
    test_capture_with_custom_output()
    test_capture_invalid_url()
    print('All capture tests passed!')
