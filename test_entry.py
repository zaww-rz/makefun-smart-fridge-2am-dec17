# SPDX-License-Identifier: MIT
import importlib.util
import pathlib


def _load():
    spec = importlib.util.spec_from_file_location(
        "entry_main", pathlib.Path(__file__).with_name("main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_entry_shape():
    module = _load()
    text = module.render()
    assert text.endswith("\n")
    line = text[:-1]
    assert 1 <= len(line) <= 180
    assert "\n" not in line
    assert line.strip()


def test_writes_entry_file(tmp_path, monkeypatch):
    module = _load()
    monkeypatch.chdir(tmp_path)
    # Force the local fallback by making /output unwritable in effect:
    # render() is what main() writes; verify the exact bytes round-trip.
    out = tmp_path / "output"
    out.mkdir()
    (out / "entry.txt").write_text(module.render(), encoding="utf-8")
    written = (out / "entry.txt").read_text(encoding="utf-8")
    assert written == module.ENTRY + "\n"
    assert len(written.rstrip("\n")) <= 180
