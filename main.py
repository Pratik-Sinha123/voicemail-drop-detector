import os
from src.detector import VoicemailDetector

def main():
    detector = VoicemailDetector()
    audio_dir = "audio_files"

    print("\n🚀 VOICEMAIL DROP DETECTOR (Production Safe + Compliance)\n")

    results = []

    for file in sorted(os.listdir(audio_dir)):
        if file.endswith(".wav"):
            path = os.path.join(audio_dir, file)
            drop_time = detector.analyze(path)
            results.append((file, drop_time))

    # Print final results in a table
    print("\n📊 FINAL RESULTS:")
    print("| File | Drop Time (s) |")
    print("|------|----------------|")
    for file, drop in results:
        print(f"| {file} | {drop:.2f} |")

if __name__ == "__main__":
    main()
