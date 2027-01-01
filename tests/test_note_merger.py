from src.note_merger import merge_notes

def test_merge_notes():
    frames = [(0.0, 69), (0.5, 69), (1.0, None), (1.5, 71), (2.0, 71)] # (time, midi)
    assert merge_notes(frames) == [(69, 0.0, 1.0), (71, 1.5, 2.5)]