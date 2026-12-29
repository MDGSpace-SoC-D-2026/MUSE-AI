from src.midi_converter import bin_to_midi, midi_to_pitch_class, midi_to_frequency
import pytest

def test_bin_to_midi():
    assert bin_to_midi(0, min_midi=24) == 24
    assert bin_to_midi(45, min_midi=24) == 69
    assert bin_to_midi(0, min_midi=36) == 36

def test_midi_to_pitch_class():
    assert midi_to_pitch_class(24) == "C"
    assert midi_to_pitch_class(69) == "A"
    assert midi_to_pitch_class(67) == "G"

def test_midi_to_frequency():
    assert midi_to_frequency(69) == 440
    assert midi_to_frequency(81) == 880
    assert midi_to_frequency(60) == pytest.approx(261.63, abs=0.01)