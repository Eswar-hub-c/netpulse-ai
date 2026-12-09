# NetPulse AI — Project Index

**Project:** AI-Powered Telecom Network Fault Diagnosis System  
**Version:** 0.1.0  
**Status:** Active Development — Simulator Foundation Completed  
**Language:** Python 3.13  
**Development model:** Solo Developer  
**Sprint duration:** 7 days  
**Version control:** GitHub

---

## 1. Project Overview

NetPulse AI is a simulated telecom network monitoring and fault diagnosis platform.

The system generates network telemetry, detects abnormal behaviour, correlates alarms, investigates probable root causes, retrieves relevant technical documentation, and produces evidence-backed resolution recommendations.

The system is designed as a decision-support tool. It does not connect to live telecom infrastructure or automatically modify network configurations.

**Primary delivery objective:** Build a working, testable and deployable MVP before expanding into advanced multi-agent AI capabilities.

## 2. Problem Statement

Telecom networks generate large volumes of device telemetry and alarms. Investigating these events requires engineers to correlate measurements, identify related alarms, examine network topology, and consult technical documentation.

NetPulse AI demonstrates how deterministic monitoring, event processing, topology-aware diagnosis, retrieval-augmented generation (RAG), and AI orchestration can support network troubleshooting.

## 3. Project Objectives

1. Simulate telecom network devices and their topology.
2. Generate normal and faulty network telemetry.
3. Validate and process incoming telemetry events.
4. Detect abnormal network behaviour.
5. Generate and correlate alarms into incidents.
6. Investigate probable root causes using available evidence.
7. Retrieve technical documentation using RAG.
8. Orchestrate investigation using LangGraph.
9. Generate structured diagnosis and resolution reports.
10. Expose system functionality through FastAPI and a dashboard.
11. Deploy a reproducible application using Docker.

## 4. System Architecture

### High-level data flow

```text
Network Simulator
       |
       v
Telemetry Generation
       |
       v
Fault Injection
       |
       v
FastAPI Ingestion
       |
       v
Event Validation and Processing
       |
       v
PostgreSQL Storage
       |
       v
Monitoring and Fault Detection
       |
       v
Alarm Generation and Correlation
       |
       v
Incident Investigation
       |
       v
Root Cause Analysis
       |
       v
RAG Knowledge Retrieval
       |
       v
LangGraph AI Workflow
       |
       v
Evidence-backed Incident Report
       |
       v
Dashboard and API
```

The AI workflow will be integrated after the deterministic processing and diagnosis pipeline is functional.

### Core architectural principles

- Deterministic detection before LLM-based interpretation.
- Structured data instead of unvalidated free-form agent outputs.
- Evidence-backed root-cause hypotheses.
- Source attribution for retrieved technical documents.
- Human approval before simulated remediation.
- Recovery verification before incident closure.
- PostgreSQL as the durable source of truth.
- Redis for caching and temporary state.
- Ground-truth fault labels for measurable evaluation.

## 5. Technology Stack

| Technology | Responsibility |
|---|---|
| Python 3.13 | Core programming language |
| FastAPI | REST API |
| Pydantic | Data validation and schemas |
| PostgreSQL | Persistent application data |
| Redis | Cache and temporary state |
| LangGraph | Agent workflow orchestration |
| Ollama | Local LLM inference |
| Sentence Transformers | Text embeddings |
| pgvector | Vector similarity search |
| PyMuPDF | PDF text extraction |
| Pytest | Automated testing |
| Ruff | Linting and code quality |
| Docker | Containerization |
| Git and GitHub | Version control |

Dependencies will be introduced when their corresponding implementation milestone begins.

## 6. Main Application Modules

| Module | Responsibility |
|---|---|
| `api` | REST endpoints |
| `core` | Configuration, logging and shared utilities |
| `db` | Database connections and persistence |
| `simulator` | Network devices, topology, telemetry and fault injection |
| `ingestion` | Telemetry validation and event processing |
| `detection` | Thresholds, anomaly detection and alarm generation |
| `diagnosis` | Incident correlation and root-cause analysis |
| `agents` | LangGraph workflow and agent nodes |
| `rag` | Document ingestion, embeddings and retrieval |
| `services` | Application-level business logic |

## 7. Five-Agent Architecture

| Agent | Responsibility | Expected output |
|---|---|---|
| Monitoring | Coordinate telemetry monitoring | Monitoring findings |
| Diagnosis | Investigate incident evidence | Ranked root-cause hypotheses |
| Knowledge | Retrieve technical documentation | Relevant passages and citations |
| Resolution | Recommend corrective actions | Structured recommendations |
| Supervisor | Coordinate and validate workflow | Final investigation report |

Agents will communicate through a shared structured workflow state.

The initial MVP may use a simpler investigation workflow. The complete five-agent implementation is an advanced milestone, not a prerequisite for the first working application.

## 8. Development Roadmap

### Phase 0 — Workspace and Git Setup

- [x] Create project workspace.
- [x] Install Python 3.13.
- [x] Configure virtual environment.
- [x] Install project in editable mode.
- [x] Install Pytest and Ruff.
- [x] Initialize Git repository.
- [x] Connect GitHub remote.
- [x] Create project master index.

### Phase 1 — Network Simulation

- [x] Create device data models.
- [x] Define network topology.
- [x] Generate normal telemetry.
- [ ] Implement time-series telemetry.
- [ ] Implement repeatable fault scenarios.
- [ ] Store ground-truth fault labels.

### Phase 2 — Data Ingestion and Storage

- [ ] Define Pydantic API schemas.
- [ ] Implement telemetry ingestion API.
- [ ] Validate incoming events.
- [ ] Configure PostgreSQL.
- [ ] Persist telemetry and device records.

### Phase 3 — Monitoring and Detection

- [ ] Implement threshold-based detection.
- [ ] Implement persistence and hysteresis.
- [ ] Generate alarms.
- [ ] Correlate related alarms.
- [ ] Create incident records.

### Phase 4 — Root-Cause Diagnosis

- [ ] Build incident correlation logic.
- [ ] Examine historical telemetry.
- [ ] Incorporate network topology.
- [ ] Rank possible root causes.
- [ ] Evaluate diagnosis against ground-truth labels.

### Phase 5 — RAG Knowledge System

- [ ] Collect technical documents.
- [ ] Extract PDF text.
- [ ] Clean and chunk documents.
- [ ] Generate embeddings.
- [ ] Store vectors.
- [ ] Retrieve relevant technical passages.
- [ ] Include source references in responses.

### Phase 6 — AI Agent Orchestration

- [ ] Configure Ollama.
- [ ] Build LangGraph state.
- [ ] Implement five agent nodes.
- [ ] Connect agents to deterministic services and RAG.
- [ ] Validate structured outputs.
- [ ] Implement supervisor and escalation logic.

### Phase 7 — Dashboard and Integration

- [ ] Build network overview.
- [ ] Display device telemetry.
- [ ] Display alarms and incidents.
- [ ] Show investigation results.
- [ ] Display knowledge sources.
- [ ] Generate incident reports.

### Phase 8 — Testing and Deployment

- [ ] Unit testing.
- [ ] Integration testing.
- [ ] Agent workflow testing.
- [ ] RAG retrieval evaluation.
- [ ] End-to-end testing.
- [ ] Docker Compose deployment.
- [ ] Demonstration and documentation.

## 9. MVP Acceptance Criteria

These are targets, not completed achievements.

| Area | Acceptance target |
|---|---|
| Network simulation | At least 20 simulated devices |
| Fault scenarios | At least 5 repeatable scenarios |
| Telemetry | Validated and timestamped events |
| Detection | Measured precision, recall and false alarm rate |
| Incident management | Related alarms grouped into incidents |
| Diagnosis | Ranked hypotheses with supporting evidence |
| RAG | Relevant passages with source attribution |
| AI investigation | Working investigation workflow |
| API | Working device, alarm and incident endpoints |
| Dashboard | Incident investigation visibility |
| Deployment | Reproducible Docker Compose setup |

## 10. Delivery Plan — Seven-Day Sprints

| Sprint | Main deliverable |
|---|---|
| Sprint 1 | Project setup, models and topology |
| Sprint 2 | Telemetry engine and simulator foundation |
| Sprint 3 | Fault injection and ground-truth scenarios |
| Sprint 4 | FastAPI ingestion and PostgreSQL |
| Sprint 5 | Fault detection and incident management |
| Sprint 6 | Root-cause analysis and basic RAG |
| Sprint 7 | AI investigation, dashboard and deployment |

Sprint history and completion must be verified against GitHub before reporting sprint completion.

### Delivery priorities

**P0 — Working MVP**

- Simulator and fault injection.
- Event ingestion and persistent storage.
- Detection and incident management.
- Root-cause analysis.
- Basic investigation report.
- Deployable application.

**P1 — AI-enhanced MVP**

- Technical-document retrieval.
- LLM-based explanation.
- Evidence-backed recommendations.
- Dashboard integration.

**P2 — Advanced features**

- Five specialized LangGraph agents.
- Advanced anomaly detection.
- Redis caching.
- Advanced RAG evaluation.
- Simulated remediation and recovery verification.

## 11. Evaluation Metrics

The system will be evaluated using:

- Detection precision.
- Detection recall.
- False alarm rate.
- Detection latency.
- Root-cause top-1 accuracy.
- Root-cause top-3 accuracy.
- RAG retrieval relevance.
- Source attribution correctness.
- Agent workflow completion rate.
- Incident investigation time.

All metrics must be measured using documented scenarios and datasets.

## 12. Current Project Status

**Current phase:** Phase 1 — Network Simulation.

**Completed components:**

- Python 3.13 development environment.
- Project workspace and package configuration.
- Device and telemetry data models.
- Network topology management.
- Normal telemetry generation.
- Batch telemetry generation.
- Reproducible random telemetry generation.
- Device-down telemetry generation.
- UTC timestamp generation.

**Automated test baseline:** 24 tests passing.

**Latest verified Git commit:** `b4e3843` — `feat(simulator): implement telemetry generation`.

**Next milestone:** Fault injection and ground-truth scenario implementation.

**Current pending work:**

1. Implement controlled fault scenarios.
2. Attach scenario IDs to generated telemetry.
3. Test repeatability and expected fault behaviour.
4. Complete Phase 1.
5. Start FastAPI ingestion and database integration.

Project status must be updated after each meaningful implementation milestone. Never mark a component complete without implementation and verification.

## 13. Development Rules

1. Build and test one module at a time.
2. Understand each component before integrating it.
3. Prefer simple deterministic implementations before adding AI.
4. Avoid unnecessary dependencies.
5. Keep configuration and secrets outside source code.
6. Write tests alongside functionality.
7. Use Git commits at meaningful milestones.
8. Document architectural decisions.
9. Do not claim performance metrics without testing.
10. Keep all network data simulated unless explicitly authorized otherwise.
11. Every sprint must deliver a demonstrable feature.
12. Prioritize a working end-to-end MVP over premature architectural complexity.

---

**Project principle:** Build a reliable network monitoring and event-processing system first. Add AI to improve investigation and technical decision support, not to replace deterministic engineering logic.