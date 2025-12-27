Ran the system on 7 voicemail samples using streaming simulation.

Detected:
- Beep-based drop for vm3 and vm7
- STT + LLM-based greeting end for others

Sample output:
vm3_output.wav → BEEP detected → Drop at 15.50s  
vm4_output.wav → Greeting end detected → Drop at 5.40s  

Logic uses:
• Real-time streaming
• Frequency-based beep detection
• Simulated STT + LLM phrase detection


## 📊 Test Results

| File | Beep Present | Detection Used | Drop Time |
|------|--------------|----------------|-----------|
| vm1  | Yes | LLM Logic | 11.20s |
| vm2  | No  | LLM Logic | 9.50s |
| vm3  | Yes | Beep Detection | 15.50s |
| vm4  | No  | LLM Logic | 5.40s |
| vm5  | No  | LLM Logic | 14.80s |
| vm6  | No  | LLM Logic | 4.30s |
| vm7  | Yes | Beep Detection | 13.00s |
