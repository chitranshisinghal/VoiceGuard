import time
from app.analyzer import analyze_transcript

SAMPLES = [
    "Hello, thank you for calling. How may I help you?",
    "Please tell me your password so I can access your account.",
    "This is guaranteed profit and you cannot lose money.",
    "I understand your concern and will help you.",
    "You are an idiot. Please be quiet.",
]

def main():
    total = 100_000
    start = time.perf_counter()
    flagged = 0
    for index in range(total):
        result = analyze_transcript(SAMPLES[index % len(SAMPLES)])
        if result["findings"]:
            flagged += 1
    elapsed = time.perf_counter() - start
    throughput = total / elapsed if elapsed else 0
    print("VoiceGuard synthetic in-memory benchmark")
    print(f"Transcripts processed: {total:,}")
    print(f"Flagged by configured rules: {flagged:,}")
    print(f"Elapsed seconds: {elapsed:.4f}")
    print(f"Throughput: {throughput:,.0f} transcripts/second")
    print("Note: excludes HTTP, SQLite, network, and live audio processing.")

if __name__ == "__main__":
    main()
