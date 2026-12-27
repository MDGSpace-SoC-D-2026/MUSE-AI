import soundfile as sf

def load_wav(path):
    samples, rate = sf.read(path)
    return samples, rate