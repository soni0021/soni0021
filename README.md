# Hi, I'm Manish Soni

**Founding Engineer @ MentorBox.ai** · Backend · Realtime Systems · AI Agents
IIIT Nagpur CSE '26 · Previously SWE Intern @ Morphle Labs (YC W20)

I build production systems where correctness and latency both matter.

## What I've shipped

- **Go realtime quiz server** (MentorBox.ai) — WebSockets, one actor goroutine per room, DynamoDB journal, active/standby failover on ECS Fargate. Synthetic 10,000-student load on one 4 vCPU node: answer-receipt p99 54 ms, 285,085 answers, 0 duplicates. Chaos-tested failover (toxiproxy): takeover p95 4.1 s, every answer scored exactly once.
- **LangGraph counselling copilot** (MentorBox.ai) — conditional routing, escalation policies, human-in-the-loop review over unstructured student data.
- **DeepMentor** (MentorBox.ai) — agentic learning platform: FastAPI/Django, PostgreSQL, Redis, SSE/WebSocket streaming, RAG.
- **Pathology scanner software** (Morphle Labs) — Python/Django + Java/Spring Boot services interfacing C++ scanner layers; OpenCV slide detection, synchronised strobe/camera triggering; realtime collaboration for pathology workflows.

## Proof of work

- [logistics-ndr-voice-agent](https://github.com/soni0021/logistics-ndr-voice-agent) — Pipecat + Twilio voice agent with tool-backed actions and Prometheus/Grafana metrics
- [hft-cpp-orderbook](https://github.com/soni0021/hft-cpp-orderbook) — C++20 price-time-priority matching engine with benchmark harness
- [Two_way_integartion_system](https://github.com/soni0021/Two_way_integartion_system) — PostgreSQL ↔ Stripe bidirectional sync, Kafka, idempotent ingestion
- [neet-paper-render-review](https://github.com/soni0021/neet-paper-render-review) — Claude Code skill auditing exam-paper rendering, 62 checks in CI

## Stack

Go · Python · TypeScript · Rust · C++ · FastAPI · Django · Next.js · PostgreSQL · DynamoDB · Redis · Kafka · LangGraph · AWS (ECS Fargate, CDK) · Docker · Prometheus/Grafana · load & chaos testing

## Contact

[LinkedIn](https://linkedin.com/in/manish-s-a44949250) · manishsoniiiitn.dev@gmail.com

Open to founding/backend/AI-infrastructure roles — remote or Bengaluru/Noida.
