# ElevateBox SOP Operations Dashboard

Run backend with `uvicorn backend.main:app --reload`, run frontend with `npm install && npm run dev`, then open http://localhost:3000. POST `/debug/simulate-trigger` for the end-to-end SOP action demo.

Includes FastAPI, SQLite cache, APScheduler, React/Recharts dashboard, 25 trigger rules, 7 scraper YAML configs, and 25 one-pager docs.
