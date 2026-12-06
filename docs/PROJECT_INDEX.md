# NetPulse AI — Project Index

**Project:** AI-Powered Telecom Network Fault Diagnosis System  
**Version:** 0.1.0  
**Status:** Planning and foundation  
**Language:** Python 3.13  
**Development model:** Solo developer

---

## 1. Project Overview

NetPulse AI is a simulated telecom network monitoring and fault diagnosis platform.

The system generates network telemetry, detects abnormal behaviour, correlates alarms, investigates probable root causes, retrieves relevant technical documentation, and produces evidence-backed resolution recommendations.

The system is designed as a decision-support tool. It does not connect to live telecom infrastructure or automatically modify network configurations.

## 2. Problem Statement

Telecom networks generate large volumes of device telemetry and alarms. Investigating these events requires engineers to correlate measurements, identify related alarms, examine network topology, and consult technical documentation.

NetPulse AI aims to demonstrate how deterministic monitoring, data processing, retrieval-augmented generation (RAG), and AI agent orchestration can support this investigation process.

## 3. Project Objectives

1. Simulate telecom network devices and their topology.
2. Generate normal and faulty network telemetry.
3. Validate and process incoming telemetry events.
4. Detect abnormal network behaviour.
5. Generate and correlate alarms into incidents.
6. Investigate probable root causes using available evidence.
7. Retrieve relevant technical documentation using RAG.
8. Orchestrate investigation using LangGraph.
9. Generate structured diagnosis and resolution reports.
10. Expose system functionality through FastAPI and a dashboard.

## 4. System Architecture

### High-level data flow

```text
Network Simulator
       |
       v
Telemetry Generation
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
Monitoring and Anomaly Detection
       |
       v
Alarm Generation and Correlation
       |
       v
Incident Investigation
       |
       v
LangGraph Agent Workflow
       |
       +------ Diagnosis Agent
       |
       +------ Knowledge Agent (RAG)
       |
       +------ Resolution Agent
       |
       +------ Supervisor Agent
       |
       v
Evidence-backed Incident Report
       |
       v
Dashboard and API
```

The Monitoring Agent coordinates monitoring-related operations. Deterministic monitoring and detection logic remain responsible for actual threshold and anomaly decisions.

### Core architectural principles

- Deterministic detection before LLM-based interpretation.
- Structured data instead of unvalidated free-form agent outputs.
- Evidence-backed root-cause hypotheses.
- Source attribution for retrieved technical documents.
- Human approval before simulated remediation.
- Recovery verification before incident closure.
- PostgreSQL as the durable source of truth.
- Redis for caching and temporary state.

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

## 6. Main Application Modules

| Module | Responsibility |
|---|---|
| `api` | REST endpoints |
| `core` | Configuration, logging and shared utilities |
| `db` | Database connections and persistence |
| `simulator` | Network devices, topology and fault injection |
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

Agents must communicate through a shared, structured workflow state.

An agent's hypothesis is not automatically a confirmed root cause. The system must preserve supporting evidence, uncertainty and contradictory evidence.

## 8. Development Roadmap

### Phase 0 — Workspace and Git Setup
- [x] Create project workspace.
- [x] Install Python 3.13.
- [x] Configure virtual environment.
- [x] Install project in editable mode.
- [x] Install Pytest and Ruff.
- [x] Initialize Git repository.
- [x] Connect GitHub remote.
- [ ] Create project master index.

### Phase 1 — Network Simulation
- Create device data models.
- Define network topology.
- Generate normal telemetry.
- Implement repeatable fault scenarios.
- Store ground-truth fault labels.

### Phase 2 — Data Ingestion and Storage
- Define Pydantic schemas.
- Implement telemetry ingestion API.
- Validate incoming events.
- Configure PostgreSQL.
- Persist telemetry and device records.

### Phase 3 — Monitoring and Detection
- Implement threshold-based detection.
- Implement persistence and hysteresis.
- Generate alarms.
- Correlate related alarms.
- Create incident records.

### Phase 4 — Root-Cause Diagnosis
- Build incident correlation logic.
- Examine historical telemetry.
- Incorporate network topology.
- Rank possible root causes.
- Evaluate diagnosis against ground-truth labels.

### Phase 5 — RAG Knowledge System
- Collect technical documents.
- Extract PDF text.
- Clean and chunk documents.
- Generate embeddings.
- Store vectors.
- Retrieve relevant technical passages.
- Include source references in responses.

### Phase 6 — AI Agent Orchestration
- Configure Ollama.
- Build LangGraph state.
- Implement five agent nodes.
- Connect agents to deterministic services and RAG.
- Validate structured outputs.
- Implement supervisor and escalation logic.

### Phase 7 — Dashboard and Integration
- Build network overview.
- Display device telemetry.
- Display alarms and incidents.
- Show investigation results.
- Display knowledge sources.
- Generate incident reports.

### Phase 8 — Testing and Deployment
- Unit testing.
- Integration testing.
- Agent workflow testing.
- RAG retrieval evaluation.
- End-to-end testing.
- Docker Compose deployment.
- Demonstration and documentation.

## 9. MVP Acceptance Criteria

The following are project targets, not completed achievements.

| Area | Target |
|---|---|
| Network simulation | At least 20 simulated devices |
| Fault scenarios | At least 5 repeatable scenarios |
| Telemetry | Validated and timestamped events |
| Detection | Measured precision, recall and false alarm rate |
| Diagnosis | Ranked hypotheses with supporting evidence |
| RAG | Relevant passages with source attribution |
| Agent workflow | Five tested LangGraph nodes |
| API | Working incident and device endpoints |
| Dashboard | Incident investigation visibility |
| Deployment | Reproducible Docker Compose setup |

## 10. Evaluation Metrics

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

All metrics must be measured using documented test scenarios and datasets.

## 11. Development Rules

1. Build and test one module at a time.
2. Understand each component before integrating it.
3. Prefer simple deterministic implementations before adding AI.
4. Do not introduce unnecessary dependencies.
5. Keep configuration and secrets outside source code.
6. Write tests alongside functionality.
7. Use Git commits at meaningful milestones.
8. Document architectural decisions.
9. Do not claim performance metrics without testing.
10. Keep all network data simulated unless explicitly authorized otherwise.

## 12. Current Project Status

**Current milestone:** Foundation setup.

**Completed:**
- Python 3.13 development environment.
- Virtual environment.
- Editable package installation.
- Pytest and Ruff installation.
- Git initialization and GitHub remote configuration.

**Next milestone:** Network simulation — device models, topology, telemetry and fault scenarios.

---

**Project principle:** Build a reliable network monitoring and event-processing system first. Add AI to improve investigation and technical decision support, not to replace deterministic engineering logic.