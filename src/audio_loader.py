import librosa
import os
def load_audio(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Audio file not found: {file_path}"
        )
    if not file_path.lower().endswith((".wav", ".mp3")):
        raise ValueError("Only WAV and MP3 files are supported.")
    audio, sr = librosa.load(
        file_path,
        sr=None,
        mono=False
    )
    print("Audio loaded successfully!")
    print("Sampling rate:", sr)
    print("Audio shape:", audio.shape)
    print("Duration:", audio.shape[-1] / sr)
    return audio, sr

    from audio_loader import load_audio

audio, sr = load_audio("test.wav")
    