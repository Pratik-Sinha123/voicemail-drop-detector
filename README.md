# 📞 Voicemail Drop Detector

A Python-based simulation of a voicemail detection system that determines **when to drop a prerecorded message** during an automated call.

This project mimics real-world call center logic using:
- Audio signal processing
- Beep tone detection
- Simulated Speech-to-Text (STT)
- Simulated LLM reasoning for greeting completion

---

## 📁 Project Structure

```
VOICEMAIL-DROP-DETECTOR/
├── audio_files/          # Test voicemail recordings (.wav)
├── src/
│   ├── __init__.py
│   ├── detector.py       # Core voicemail detection logic
│   └── processor.py      # (Optional) audio helpers
├── demo_audio.py         # Demo runner (optional)
├── demo_results.md       # Output observations
├── main.py               # Main execution file
├── requirements.txt
└── README.md
```

---

## 🚀 How It Works

### 1️⃣ Voice Activity Detection
- Uses RMS energy to detect speech presence
- Tracks last spoken timestamp

### 2️⃣ Beep Detection
- FFT-based frequency analysis
- Detects tones between **900–1200 Hz**
- Requires multiple consecutive confirmations
- Ignores early noise using a blackout window

### 3️⃣ Simulated Speech-to-Text (STT)
- Mimics a streaming STT engine
- Returns typical voicemail phrases
- Designed to be replaced by Deepgram / Whisper later

### 4️⃣ Simulated LLM Logic
- Detects end-of-greeting using phrase reasoning:
  - “leave your message”
  - “after the beep”
  - “not available”
- Represents how an LLM would interpret text contextually

---

## ▶️ How to Run

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run detector
```bash
python main.py
```

---

## 🧪 Sample Output

```
🔍 Analyzing vm3_output.wav...
Trigger: BEEP (Tone Detected)
🎯 DROP TIME: 15.50s
```




## 🧠 Design Choices

- Beep detection has higher priority than speech
- LLM logic is used when beep is absent
- No external APIs used (offline & deterministic)
- Architecture matches real-world voicemail systems
- Easily extendable to real STT / LLM APIs

---

## ⚠️ Limitations

- STT and LLM are simulated (no API calls)
- No async streaming
- No ML models used
- No confidence scoring

---

## 🚀 Future Improvements

- Integrate Deepgram / Whisper for real STT
- Replace rule-based LLM with OpenAI / Claude
- Add streaming audio support
- Visual waveform debugging
- Confidence-based decision engine

---

## ✅ Summary

This project demonstrates:
- Real-world voicemail detection logic
- Audio signal processing
- LLM-style reasoning
- Clean modular design

It is production-inspired, interview-ready, and easy to extend.

---

📌 **Author:** Pratik  
📌 **Use Case:** Voice AI / Voicemail Drop Detection  
📌 **Tech Stack:** Python, NumPy, Librosa  
