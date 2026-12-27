import numpy as np
import soundfile as sf
from src.audio_io import load_wav


def test_load_wav(tmp_path):
    data = np.zeros(22050)
    path = tmp_path/"file.wav"
    sf.write(path, data, 22050)
    samples, rate = load_wav(path)
    assert len(samples) == 22050
    assert rate == 22050