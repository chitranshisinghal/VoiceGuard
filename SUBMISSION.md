# Problem 4 — AI Voice Agent Safety & Invariant Verification

**Candidate Name:** Chitranshi Singhal
**Institution & Roll Identifier:** [VIT Bhopal University | 23bai11254]  
**GitHub Repository Link:** [ https://github.com/chitranshisinghal/VoiceGuard]  
**Target Commit Hash:** [Commit SHA]

## 1. Problem Definition
The challenge asks for a framework to continuously audit autonomous voice agents at a stated scale of 100,000 daily calls for policy violations and safety breaches. This submission implements a prototype that audits text transcripts supplied to it.

## 2. Solution Approach with Use Case
An administrator pastes a call transcript into the dashboard and selects Analyze. The backend applies explicit safety checks, returns detected categories and evidence phrases, calculates a risk score, and stores the result in SQLite. The dashboard displays the outcome and recent analysis history.

## 3. User Interface Design
The web dashboard provides transcript input, an Analyze action, a risk summary, detected findings, and recent call history.

## 4. System Architecture & Technical Approach
The frontend uses HTML, CSS, and JavaScript. FastAPI exposes the analysis and history endpoints. A deterministic Python rule engine checks transcript text. SQLite persists each analysis. The prototype avoids external AI API dependencies and provides explainable evidence for each rule match.

## 5. Invariants, Concurrency & Edge Conditions
- Empty or whitespace-only transcripts are rejected.
- A transcript is limited to 20,000 characters.
- Risk score is bounded between 0 and 100.
- Every completed analysis is stored with its findings.
- Automated tests cover safe text, each rule category, empty input, and oversized input.

The current implementation is a single-process prototype. It does not claim distributed concurrency guarantees or production-grade policy coverage.

## 6. Empirical Benchmarks & Performance Metrics
Run `python benchmark.py` to measure synthetic in-memory transcript-analysis throughput on the evaluation machine. Insert the actual output here, including machine/OS details. Do not invent benchmark values. This benchmark excludes HTTP, database, network, and live audio processing.

## 7. Trade-Off Analysis & Scalability Limits
The rule-based engine is fast, deterministic, inexpensive, and easy to explain, but it has limited language/context understanding and may produce false positives or false negatives. At 10× workload, likely bottlenecks include synchronous SQLite writes and single-process request handling. A production design would consider a durable queue, multiple workers, a managed database, versioned policy rules, monitoring, and human review.

### AI Assistance Audit Log

AI assistance was used during the development of VoiceGuard to understand the problem statement, design the initial project structure, develop the FastAPI backend and frontend, and prepare automated test cases.

The generated code was reviewed and tested by running the application locally, checking different transcripts through the dashboard, and executing automated tests. All 9 automated tests passed.

**Development issue and resolution:** [Add one genuine bug or flaw encountered during development and explain how it was fixed. Do not invent an issue.]