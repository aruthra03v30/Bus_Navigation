# College Bus Navigation

A small runnable Python route-finder added alongside the original React/TypeScript concept in this repository. It searches the sample bus schedule for routes between two stops.

> **Important:** The included routes and timings are demonstration data. This project does not connect to a live GPS device, vehicle tracking API, or verified college transport schedule.

## Features
- Lists available sample stops.
- Finds routes when the destination appears after the origin.
- Handles stop names without case sensitivity.
- Includes automated unit tests and GitHub Actions checks.

## Run locally
Requires Python 3.10 or newer. No third-party packages are required.

```bash
git clone https://github.com/aruthra03v30/Bus_Navigation.git
cd Bus_Navigation
python bus_routes.py
python bus_routes.py "Karur Bus Stand" "Trichy Central"
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Project files
- `bus_routes.py` — route search logic and command-line interface.
- `data/routes.json` — sample routes and stops.
- `tests/test_bus_routes.py` — automated tests.
- `.github/workflows/python-tests.yml` — CI checks.
- `Code` — original React/TypeScript concept source file.

## Future improvements
- Connect a verified route and timetable data source.
- Add a map interface and real GPS tracking with appropriate permissions.
- Add secure user authentication if accounts are required.

## Author
**Aruthra V S** · [GitHub](https://github.com/aruthra03v30)
