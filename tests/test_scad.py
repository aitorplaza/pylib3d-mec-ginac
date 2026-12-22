'''
Description: Unit tests for scad_to_stl behavior when OpenSCAD is missing
'''

import pytest

scad_mod = pytest.importorskip('lib3d_mec_ginac.drawing.scad')


def test_scad_to_stl_missing_executable(tmp_path, monkeypatch):
    '''
    When OPENSCADCMD is not installed / not in PATH, scad_to_stl should emit a
    UserWarning and fire stl_model_loading_failed without spawning a crashing thread.
    '''
    scad_file = tmp_path / 'model.scad'
    scad_file.write_text('cube([1, 1, 1]);\n')
    stl_file = tmp_path / 'model.stl'

    monkeypatch.setattr(scad_mod.runtime_config, 'OPENSCADCMD', 'nonexistent_openscad_binary_xyz')

    manager = scad_mod.ScadToStlManager()
    events = []

    def handler(event_type, *args, **kwargs):
        events.append((event_type, args))

    manager.add_event_handler(handler, 'stl_model_loading_failed')
    try:
        with pytest.warns(UserWarning, match='not found in PATH'):
            result = scad_mod.scad_to_stl(str(scad_file), str(stl_file))
    finally:
        manager.remove_event_handler(handler, 'stl_model_loading_failed')

    assert any(ev == 'stl_model_loading_failed' and str(stl_file) in args for ev, args in events)
    assert str(stl_file) not in manager._loading_stls
