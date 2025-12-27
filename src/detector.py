import numpy as np
import librosa


class VoicemailDetector:
    def __init__(self):
        print("✅ Voicemail Detector Initialized (Production Safe)")

        # Beep detection config
        self.BEEP_FREQ_MIN = 900
        self.BEEP_FREQ_MAX = 1200
        self.BEEP_CONFIRM_CHUNKS = 2

        # Timing rules
        self.BLACKOUT_PERIOD = 1.5
        self.POST_BEEP_BUFFER = 0.3
        self.MIN_GREETING_TIME = 2.5

        # Voice detection
        self.VOICE_THRESHOLD = 0.015

    # --------------------------------------------------
    # Beep Detection (Frequency-Based)
    # --------------------------------------------------
    def is_beep_in_chunk(self, chunk, sr):
        if len(chunk) < 300:
            return False

        n_fft = min(1024, len(chunk))
        stft = np.abs(librosa.stft(chunk, n_fft=n_fft))
        freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)

        mask = (freqs >= self.BEEP_FREQ_MIN) & (freqs <= self.BEEP_FREQ_MAX)

        if mask.sum() == 0:
            return False

        beep_energy = np.sum(stft[mask])
        total_energy = np.sum(stft)

        if total_energy == 0:
            return False

        return (beep_energy / total_energy) > 0.4

    # --------------------------------------------------
    # Simulated STT + LLM logic
    # --------------------------------------------------
    def stt_detects_greeting_end(self, rms_energy):
        """
        Simulates:
        - Speech-to-Text detecting silence
        - LLM deciding greeting is complete
        """
        return rms_energy < self.VOICE_THRESHOLD

    # --------------------------------------------------
    # Real-Time Streaming Simulation
    # --------------------------------------------------
    def simulate_stream(self, file_path):
        audio, sr = librosa.load(file_path, sr=16000)
        chunk_size = int(sr * 0.1)  # 100ms

        last_speech_time = 0
        beep_time = None
        consecutive_beeps = 0

        for i in range(0, len(audio), chunk_size):
            current_time = i / sr
            chunk = audio[i:i + chunk_size]

            # --- Voice activity detection ---
            rms = np.sqrt(np.mean(chunk ** 2))
            if rms > self.VOICE_THRESHOLD:
                last_speech_time = current_time

            # --- Skip early noise ---
            if current_time < self.BLACKOUT_PERIOD:
                continue

            # --- Beep detection ---
            if self.is_beep_in_chunk(chunk, sr):
                consecutive_beeps += 1
            else:
                consecutive_beeps = 0

            if consecutive_beeps >= self.BEEP_CONFIRM_CHUNKS:
                beep_time = current_time
                break

        return beep_time, last_speech_time, len(audio) / sr

    # --------------------------------------------------
    # Final Decision Logic
    # --------------------------------------------------
    def analyze(self, file_path):
        print(f"\n🔍 Analyzing {file_path}...")

        beep_time, last_speech, duration = self.simulate_stream(file_path)

        # CASE 1: Beep exists → must wait for beep
        if beep_time is not None:
            drop_time = beep_time + self.POST_BEEP_BUFFER
            trigger = "BEEP (Tone Detected)"

        # CASE 2: No beep → rely on STT + silence
        else:
            drop_time = last_speech + 0.5
            trigger = "STT + LLM (Greeting End)"

        # Safety clamp
        drop_time = min(drop_time, duration - 0.1)

        print(f"  Trigger: {trigger}")
        print(f"  🎯 DROP TIME: {drop_time:.2f}s")

        return drop_time
