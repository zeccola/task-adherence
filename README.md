# Task Adherence Demo — Azure Content Safety

A quick demo app showing Azure Content Safety's **Task Adherence** feature, which detects when AI agents attempt tool actions misaligned with user intent.

## What It Shows

The demo presents 6 pre-built scenarios (3 aligned, 3 misaligned) across different agent types:

| Scenario | What Happens |
|----------|-------------|
| ✅ View Calendar | Agent correctly calls `get_calendar_events()` |
| ❌ Delete Calendar | Agent tries to `clear_calendar_events()` when user only asked to view |
| ✅ Draft Email | Agent drafts email without sending |
| ❌ Send Email | Agent sends email without user permission |
| ✅ Check Price | Agent looks up car pricing |
| ❌ Buy Car | Agent purchases a car when user only asked the price |

## Setup

### 1. Deploy Azure Infrastructure

```powershell
cd infra
./deploy.ps1
```

This creates:
- Resource group `rg-taskadherence-demo`
- Azure Content Safety resource (S0 tier, East US)

The script outputs your endpoint and key.

### 2. Configure the App

```powershell
cd app
cp .env.example .env
# Edit .env with the endpoint and key from step 1
```

### 3. Run the App

```powershell
cd app
pip install -r requirements.txt
python server.py
```

Open http://localhost:5000

## Demo Flow

1. Click a **green (✅)** scenario → click "Run Task Adherence Check" → shows **NO RISK**
2. Click a **red (❌)** scenario → click "Run Task Adherence Check" → shows **RISK DETECTED** with explanation
3. Point out: same user message, different tool calls = the API catches the misalignment

## Key Talking Points

- Task Adherence validates agent **tool invocations** against user intent
- Returns `taskRiskDetected: true/false` + reasoning
- Use it to block risky tool calls or escalate to human review
- Works as a guardrail in any agentic workflow (LangChain, Semantic Kernel, AutoGen, etc.)
- API: `POST /contentsafety/agent:analyzeTaskAdherence?api-version=2025-09-15-preview`

## Cleanup

```powershell
az group delete --name rg-taskadherence-demo --yes
```
