import librosa
import numpy as np
import soundfile as sf
from src.detector import VoicemailDetector


def generate_compliant_message(sr=16000):
    """
    Simulated agent message:
    'Hi, this is ClearPath Finance. Please call us back at 800-555-0199.'
    """
    duration = 6.5
    t = np.linspace(0, duration, int(sr * duration))

    voice = (
        1.2 * np.sin(2 * np.pi * 220 * t) +
        0.6 * np.sin(2 * np.pi * 440 * t) +
        0.3 * np.sin(2 * np.pi * 880 * t)
    )

    return voice


def create_demo_audio(voicemail_path, drop_time):
    sr = 16000

    # Load voicemail
    voicemail, _ = librosa.load(voicemail_path, sr=sr)

    # Generate agent message
    agent_audio = generate_compliant_message(sr)

    # Create output buffer
    total_len = max(
        len(voicemail),
        int(drop_time * sr) + len(agent_audio)
    )

    output = np.zeros(total_len)

    # Copy voicemail
    output[:len(voicemail)] = voicemail

    # Insert agent at drop time
    start = int(drop_time * sr)
    output[start:start + len(agent_audio)] += agent_audio

    return output, sr


async def run_demo(file_path):
    print(f"\n🎧 DEMO MODE: {file_path}")
    print("-" * 50)

    detector = VoicemailDetector()
    drop_time = await detector.analyze(file_path)

    print(f"✅ Drop detected at: {drop_time:.2f}s")

    final_audio, sr = create_demo_audio(file_path, drop_time)

    out_file = f"demo_output_{file_path.split('/')[-1]}"
    sf.write(out_file, final_audio, sr)

    print(f"🎯 Demo audio created: {out_file}")
    print("▶ Play this file to hear EXACTLY what the consumer hears.\n")


if __name__ == "__main__":
    import asyncio
    asyncio.run(run_demo("audio_files/vm1_output.wav"))
