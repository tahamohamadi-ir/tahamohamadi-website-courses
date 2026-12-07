# Laboratories / آزمایشگاه‌ها

Shared lab metadata and reference implementations live here; existing course-local labs remain in courses/<slug>/labs/. Browser execution is an opt-in future capability, not a CMS field today.

- [Pyodide decision and integration plan](runtime/ADR-001-PYODIDE.md)
- [Lab contract](contracts/LAB-CONTRACT.md)
- [Pilot lab catalog](catalog.json)
- [Pilot source](examples/least-squares/main.py)

Each lab requires deterministic data, explicit assumptions, reference result, package list, resource limits, static explanation and native Python regression tests. No arbitrary Python execution in the server or admin origin.
