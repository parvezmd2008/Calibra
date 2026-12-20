# Architecture

## How it works

```mermaid
flowchart LR
    A["Estimates, actuals, and delay reasons"] --> B["SQLite task history"]
    B --> C["Ratios by assignee and task type"]
    C --> D["Forecast and capacity recommendations"]
    B -. "Optional sync" .-> E["Hindsight Cloud retain, recall, and reflect"]
    E -. "Evidence and team lessons" .-> D
```

FastAPI handles validation and persistence. Python calculates forecasts and capacity deterministically. The interface uses vanilla JavaScript and CSS. Hindsight Cloud adds contextual evidence and team reflections once configured. Groq can optionally explain a task in natural language.

## What the planner calculates

- Task memory stores the submitted name, assignee, type, estimate, priority, actual and reason. A reason is required for a late task.
- Person memory groups finished sprints by assignee and task type. The multiplier is total actual effort divided by total original effort. The estimate times that multiplier is rounded to hundredths of a day. Without history, or with Memory off, the original estimate is used. Closed tasks use the actual time in either mode. The toggle leaves history intact.
- Team lessons count reasons on late tasks. Repeated blockers appear with mitigation advice in task details. The Memory page includes newly logged work. Forecast multipliers update only at sprint boundaries so a plan can be evaluated against its original assumptions.
- Capacity is pooled person-days. Suggested moves use open tasks in increasing priority order. Within a priority level the planner minimizes task count, then excess effort moved (greedy for groups larger than 15). It does not account for dependencies, individual schedules or parallel work.
- History uses a walk-forward evaluation. For each sprint, only earlier sprints inform its forecasts. Accuracy equals 100 times max(0, 1 − sum of absolute task errors / sum of actual days). The chart always shows historical comparisons. The initial four calibrated scores are 62.2%, 81.2%, 89.3% and 95.6%.

## Demo scope

Calibra runs as a single shared workspace for one server process. A reset affects everyone using the same database. Run it locally or behind an authenticated preview for a shared demo. The downloadable source archive includes the synthetic seed generator and excludes the working database.
