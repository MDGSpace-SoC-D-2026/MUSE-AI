from src.chroma_extractor import frame_to_chroma

def test_frame_to_chroma():
    frame = [0] * 24
    frame[0] = 1.0 #C
    frame[12] = 0.5 #C
    frame[4] = 0.8 #E

    chroma = frame_to_chroma(frame)
    assert chroma[0] == 1.5
    assert chroma[4] == 0.8
    assert chroma[7] == 0