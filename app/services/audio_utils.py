import base64
import tempfile
import os
from pydub import AudioSegment
import librosa
import numpy as np

def base64_to_mp3(audio_base64: str) -> str:
    """
    Decodes Base64 audio and saves it as a temporary MP3 file.
    Returns the file path.
    """
    audio_bytes = base64.b64decode(audio_base64)

    temp_mp3 = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    temp_mp3.write(audio_bytes)
    temp_mp3.close()

    return temp_mp3.name

def mp3_to_wav(mp3_path: str) -> str:
    """
    Converts MP3 to WAV using pydub.
    Returns WAV file path.
    """
    audio = AudioSegment.from_mp3(mp3_path)

    temp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    audio.export(temp_wav.name, format="wav")
    temp_wav.close()

    return temp_wav.name

def load_audio(wav_path: str):
    """
    Loads WAV audio into librosa without altering sample rate.
    """
    y, sr = librosa.load(wav_path, sr=None, mono=True)
    return y, sr

def cleanup_files(*file_paths):
    for path in file_paths:
        if path and os.path.exists(path):
            os.remove(path)

def extract_features(y, sr):
    features = []

    # 1. MFCCs (13 coefficients)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    features.extend(mfcc.mean(axis=1))
    features.extend(mfcc.std(axis=1))

    # 2. Pitch (Fundamental Frequency)
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_values = pitches[pitches > 0]

    if len(pitch_values) > 0:
        features.append(pitch_values.mean())
        features.append(pitch_values.std())
    else:
        features.extend([0.0, 0.0])

    # 3. Spectral Flatness
    flatness = librosa.feature.spectral_flatness(y=y)
    features.append(flatness.mean())
    features.append(flatness.std())

    # 4. Zero Crossing Rate
    zcr = librosa.feature.zero_crossing_rate(y)
    features.append(zcr.mean())
    features.append(zcr.std())

    # 5. RMS Energy
    rms = librosa.feature.rms(y=y)
    features.append(rms.mean())
    features.append(rms.std())

    return features

def extract_audio_features_from_base64(audio_base64: str):
    mp3_path = None
    wav_path = None

    try:
        mp3_path = base64_to_mp3(audio_base64)
        wav_path = mp3_to_wav(mp3_path)

        y, sr = load_audio(wav_path)
        features = extract_features(y, sr)

        return features

    finally:
        cleanup_files(mp3_path, wav_path)
