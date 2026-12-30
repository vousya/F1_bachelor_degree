# Formula 1 race playback

A software engineering bachelor project for replaying historical Formula 1 races and comparing drivers at the same point in time.

The planned application will align position and vehicle telemetry from FastF1, reconstruct each driver's progress along a shared reference path, and let viewers pause a race to compare selected drivers. The path represents estimated progress around the circuit. It cannot establish the exact racing line each driver took.

## Project status

Start with the [Windows development setup](docs/development.md) for prerequisites, VS Code and local checks.

See [project state](docs/project-state.md) for what exists today, [playback requirements](docs/requirements/playback.md) for the intended experience and [AI environment design](docs/architecture/ai-environment.md) for the development workflow.

## Research foundation

The project builds on *Telemetry Preparation and Progress Reconstruction for Formula 1 Race Playback* by Volodymyr Yanush and Andrii Mykuliak. The study compared five methods using synthetic position gaps from two 2024 races. The application will need separate validation on real telemetry outages.
