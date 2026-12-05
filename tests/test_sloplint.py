#!/usr/bin/env python3
"""
Tests for sloplint static checks
"""
import subprocess
import json
import tempfile
import os
from pathlib import Path


def run_sloplint(args=None, cwd=None):
    """Run sloplint.mjs with given args and return result"""
    root = Path(__file__).parent.parent
    script = root / 'scripts' / 'sloplint.mjs'
    cmd = ['node', str(script)] + (args or [])
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd or root)
    return result


def test_sloplint_passes_all_themes():
    """Test that sloplint reports FINISH on the shipped themes"""
    result = run_sloplint()
    assert result.returncode == 0, f"sloplint should exit 0, got {result.returncode}: {result.stderr}"
    assert 'FINISH' in result.stdout, "sloplint should report FINISH"
    assert 'FAIL' not in result.stdout, "sloplint should not report FAIL on shipped themes"


def test_sloplint_reports_all_six_themes():
    """Test that sloplint checks every theme in the index"""
    result = run_sloplint()
    for name in ['Clean Minimal', 'Editorial Magazine', 'Technical Docs',
                 'Warm Organic', 'Dark Mode First', 'Brutalist']:
        assert name in result.stdout, f"sloplint should check theme {name}"


def test_sloplint_detects_cliche_and_missing_tokens():
    """Test that sloplint FAILs a synthetic theme with slop and missing tokens"""
    with tempfile.TemporaryDirectory() as tmp:
        bad_theme = Path(tmp) / 'bad-theme.md'
        bad_theme.write_text(
            "# Bad Theme\n\n"
            "## Design Tokens\n"
            "This theme is content-first and built for storytelling.\n"
            "Zero decoration, generic cards everywhere.\n\n"
            "## Usage Notes\n"
            "Use it for anything.\n",
            encoding='utf-8',
        )
        # Build a temporary theme index pointing at the bad theme
        index = {
            'version': '1.0.0',
            'themes': [{'id': 'bad-theme', 'name': 'Bad Theme',
                        'file': 'bad-theme.md', 'genre': 'clean'}],
        }
        # sloplint resolves index relative to ROOT, so copy script-relative layout
        scripts_dir = Path(tmp) / 'scripts'
        refs_dir = Path(tmp) / 'references' / 'themes'
        scripts_dir.mkdir(parents=True)
        refs_dir.mkdir(parents=True)
        (refs_dir / 'bad-theme.md').write_text(bad_theme.read_text(encoding='utf-8'),
                                               encoding='utf-8')
        (refs_dir / 'index.json').write_text(json.dumps(index), encoding='utf-8')
        # Copy the real script so ROOT resolves to the temp dir
        root = Path(__file__).parent.parent
        (scripts_dir / 'sloplint.mjs').write_text(
            (root / 'scripts' / 'sloplint.mjs').read_text(encoding='utf-8'),
            encoding='utf-8')

        result = subprocess.run(['node', str(scripts_dir / 'sloplint.mjs')],
                                capture_output=True, text=True, cwd=tmp)
        assert result.returncode == 1, "sloplint should exit 1 on a failing theme"
        assert 'FAIL' in result.stdout, "sloplint should report FAIL"
        assert 'cliche-phrases' in result.stdout, "should flag cliche phrases"
        assert 'missing-colors' in result.stdout, "should flag missing color tokens"
        assert 'reduced-motion' in result.stdout, "should flag missing reduced-motion"


def test_sloplint_line_numbers_reported():
    """Test that cliche failures include a 1-indexed line number"""
    with tempfile.TemporaryDirectory() as tmp:
        scripts_dir = Path(tmp) / 'scripts'
        refs_dir = Path(tmp) / 'references' / 'themes'
        scripts_dir.mkdir(parents=True)
        refs_dir.mkdir(parents=True)
        # cliche phrase on line 4
        (refs_dir / 'bad.md').write_text(
            "# T\n\n## Design Tokens\ncontent-first\n",
            encoding='utf-8')
        index = {'version': '1.0.0',
                 'themes': [{'id': 'bad', 'name': 'Bad', 'file': 'bad.md',
                             'genre': 'clean'}]}
        (refs_dir / 'index.json').write_text(json.dumps(index), encoding='utf-8')
        root = Path(__file__).parent.parent
        (scripts_dir / 'sloplint.mjs').write_text(
            (root / 'scripts' / 'sloplint.mjs').read_text(encoding='utf-8'),
            encoding='utf-8')

        result = subprocess.run(['node', str(scripts_dir / 'sloplint.mjs')],
                                capture_output=True, text=True, cwd=tmp)
        assert 'Line: ~4' in result.stdout, "cliche on line 4 should report Line: ~4"


if __name__ == '__main__':
    import sys
    tests = [
        test_sloplint_passes_all_themes,
        test_sloplint_reports_all_six_themes,
        test_sloplint_detects_cliche_and_missing_tokens,
        test_sloplint_line_numbers_reported,
    ]

    failed = 0
    for test in tests:
        try:
            test()
            print(f'\u2705 {test.__name__}')
        except Exception as e:
            print(f'\u274c {test.__name__}: {e}')
            failed += 1

    if failed:
        print(f'\n{failed} test(s) failed')
        sys.exit(1)
    else:
        print('\n\u2705 All tests passed!')
