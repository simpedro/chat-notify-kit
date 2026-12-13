<!-- SIMPLY ENGINEERED / PROJECT 02 -->
<p align="center"><img src="assets/banner.svg" width="100%" alt="Signals. Made clear. Operational metrics become structured notification cards."></p>

# chat-notify-kit

**Python 3.10+ · MESSAGE ENGINEERING · Educational portfolio prototype**

[Simply Engineered](https://github.com/simpedro) · [Source](app.py) · [Tests](test_app.py) · [CI](.github/workflows/tests.yml)

Generates Cards v2 JSON offline using answer rate, not service level. It does not send messages or store webhook secrets.

<p align="center"><img src="assets/flow.svg" width="100%" alt="100 received, 92 answered, 86% target: answer rate 92.0%, At target."></p>

## How it works

| Stage | Implementation |
| --- | --- |
| **01 · Metrics** | Validate counts |
| **02 · Build card** | Compute answer rate |
| **03 · JSON output** | Cards v2 payload |

## Architecture

<p align="center"><img src="assets/architecture.svg" width="100%" alt="Metrics → Build card → JSON output; Python standard library · JSON"></p>

## Run the demo

Python 3.10 or later; no third-party dependencies.

```bash
git clone https://github.com/simpedro/chat-notify-kit.git
cd chat-notify-kit
python app.py
python -m unittest -v
```

**Expected behavior:** 100 received, 92 answered, 86% target: answer rate 92.0%, At target.

## Repository structure

- `app.py` — Implementation and sample scenario
- `test_app.py` — Regression tests
- `assets/` — Original animated SVG illustrations
- `.github/workflows/` — Continuous integration

## Scope and privacy

An educational portfolio prototype inspired by common operational automation challenges. All examples are fictional and the implementation is newly written; this is not a production system or a copy of employer-owned software. No corporate data, endpoints, credentials, internal names or production source code are included. Visuals illustrate the local sample; they are not live dashboards.

---

<p align="center"><strong>simpedro.</strong> · Made with curiosity. Built with purpose.<br><sub>SIMPLY ENGINEERED / 02</sub></p>
