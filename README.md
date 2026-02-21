# Project 3: Operational OCR Monitoring & Feedback Loop System

## 1. Overview

This project extends the OCR operational pipeline (Project 2) into a monitoring and continuous improvement system.

While Project 2 focused on online OCR processing and decision logic,  
Project 3 introduces:

- Operational data accumulation
- Monitoring metrics
- Human-in-the-loop review workflow
- Feedback-based status updates

This completes the full lifecycle:

**Experiment → Deploy → Monitor → Improve**

---

## 2. System Architecture

Project 3 operates as an independent FastAPI service.

Project 2 → JSON OCR Result  
↓  
POST `/ingest`  
↓  
SQLite Storage  
↓  
Monitoring APIs  
↓  
Manual Review  
↓  
Status Update  
↓  
Metrics Update  

This separation simulates a production-like monitoring layer.

---

## 3. Database Design

SQLite was selected for lightweight deployment and portability.

### Tables

### requests
- request_id
- file_name
- created_at
- avg_conf

### items
- request_id (FK)
- text
- conf
- status
- error_tags

### reviews
- item_id (FK)
- corrected_text
- reviewer
- reviewed_at
- reason_tag

This schema enables operational tracking at request-level and field-level granularity.

---

## 4. Monitoring Metrics

### GET `/metrics/summary`
Returns:
- total_requests
- avg_conf
- auto_ratio
- manual_ratio

### GET `/metrics/error-tags`
Returns:
- error tag distribution

### GET `/issues/manual-review`
Returns:
- manual review queue

---

## 5. Human-in-the-Loop Workflow

Manual review process:

1. Items flagged as `manual_review`
2. Reviewer submits correction via `/review`
3. System updates status to `auto_approve`
4. Metrics automatically reflect improvement

This simulates a semi-automated operational AI system.

---

## 6. Key Technical Highlights

- Independent monitoring service
- SQLite persistence layer
- SQLAlchemy ORM
- Operational metric computation
- Feedback-driven status update
- API-based review queue

---

## 7. Project Positioning

Project 1 → OCR Evaluation  
Project 2 → Operational API Pipeline  
Project 3 → Monitoring & Continuous Improvement  

Together, these projects demonstrate a full Document AI lifecycle.

---

## 8. Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn

---

## 9. Demonstration

Recommended demonstration flow:

1. Submit OCR result via `/ingest`
2. Verify monitoring metrics
3. Retrieve manual review queue
4. Submit review
5. Observe metric change

This showcases operational AI quality management in action.