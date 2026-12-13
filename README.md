# Hermes Telegram bot (free-host deploy)

Docker image that runs the Hermes gateway (Telegram long polling) behind a tiny
health endpoint, so a free web host can keep it alive.

## Files
- `Dockerfile` - python:3.11-slim, installs `hermes-agent==0.19.0`, copies config and wrapper.
- `app.py` - serves `GET /` -> `200 ok` on `$PORT` and supervises `hermes gateway run`.
- `config.yaml` - pins the OpenRouter provider and the free model.
- `render.yaml` - Render blueprint (free plan, docker runtime, health check `/`).

## Environment variables
| Name | Notes |
| --- | --- |
| `OPENROUTER_API_KEY` | secret, set in the host dashboard |
| `TELEGRAM_BOT_TOKEN` | secret, set in the host dashboard |
| `TELEGRAM_ALLOWED_USERS` | `138992263` |
| `TELEGRAM_HOME_CHANNEL` | `138992263` |

Free hosts spin an idle service down; point a pinger at the service URL every
10 minutes to keep long polling alive.
