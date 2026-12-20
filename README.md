# Calibra

**Sprint planning that learns from actual effort.** Built for HackWithHyderabad 4.0.

Calibra compares estimates with completed work to show where a sprint is likely to run over capacity. It explains each adjusted estimate with task history and suggests which work to defer. The bundled demo uses synthetic data for a five-person engineering team.

![Calibra sprint planner showing the capacity gauge, accuracy chart, and task list](docs/sprint-planner.jpg)

[Watch the 81-second captioned walkthrough](static/walkthrough.mp4) · [Download the source code](https://github.com/parvezmd2008/Calibra/archive/refs/heads/main.zip)

## Run locally

Use Python 3.11 or 3.12. Clone this repository or download and extract the source archive, then start the app from its folder.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

Open [Calibra on port 3000](http://127.0.0.1:3000). SQLite loads 40 historical tasks and 10 planned tasks on first run. The core demo works offline after dependencies are installed. API documentation is available at [`/docs`](http://127.0.0.1:3000/docs).

## Try the demo

1. Select **Get started**. Turn **Memory** off. Sprint 5 has **24 estimated person-days** against **25 available**.
2. Turn **Memory** on. The same plan forecasts **34.5 person-days**, or **38% over capacity**.
3. Open **Checkout redesign**. Ravi’s four previous frontend tasks took 32 days against 16 estimated, so Calibra forecasts eight days for this four-day estimate.
4. Choose **Review 2 suggested moves**. Deferring the two tasks frees 10.5 days, leaving 24 days of work in Sprint 5.
5. Open **History** to see how earlier sprints inform later estimates. Drag **Cali** or its chat header to reposition it, then ask “Will we fit?”

To see the learning loop, log a task’s actual time and a delay reason. Complete or defer the remaining work and finish the sprint. The next sprint’s forecasts reflect the new history.

## Repository layout

| Path | Contents |
| --- | --- |
| [`app.py`](app.py) | Local launcher and ASGI entry point |
| [`backend/`](backend/) | FastAPI endpoints, SQLite persistence, forecasting, and integrations |
| [`static/`](static/) | Browser interface, fonts, and walkthrough video |
| [`tests/`](tests/) | Backend tests and integration mocks |
| [`docs/`](docs/) | Architecture, cloud setup, and interface guide |

## Documentation

- [Architecture and forecasting rules](docs/architecture.md)
- [Optional Hindsight Cloud and Groq setup](docs/cloud-setup.md)
- [Interaction guide and design references](docs/interaction-guide.md)

## Tests

Run `python -m unittest -v` from the repository root. GitHub Actions runs the suite on Python 3.11 and 3.12.
