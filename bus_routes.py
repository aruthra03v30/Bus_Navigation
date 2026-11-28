"""Simple college bus route finder using sample route data."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

DEFAULT_DATA = Path(__file__).parent / "data" / "routes.json"

def load_routes(path: str | Path = DEFAULT_DATA) -> list[dict]:
    routes = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(routes, list):
        raise ValueError("Route data must be a JSON list")
    for route in routes:
        if not all(key in route for key in ("route_name", "stops", "departure", "arrival")):
            raise ValueError("Each route needs route_name, stops, departure and arrival")
        if not isinstance(route["stops"], list) or len(route["stops"]) < 2:
            raise ValueError(f"Route {route['route_name']} must contain at least two stops")
    return routes

def find_routes(routes: list[dict], origin: str, destination: str) -> list[dict]:
    """Return routes that visit destination after origin (case-insensitive)."""
    matches = []
    for route in routes:
        stops = [stop.casefold() for stop in route["stops"]]
        start, end = origin.casefold(), destination.casefold()
        if start in stops and end in stops and stops.index(start) < stops.index(end):
            matches.append(route)
    return matches

def main() -> int:
    parser = argparse.ArgumentParser(description="Find college bus routes between two stops")
    parser.add_argument("origin", nargs="?", help="Starting bus stop")
    parser.add_argument("destination", nargs="?", help="Destination bus stop")
    parser.add_argument("--data", default=str(DEFAULT_DATA), help="Path to routes JSON")
    args = parser.parse_args()
    routes = load_routes(args.data)
    if not args.origin or not args.destination:
        print("Available stops:")
        for stop in sorted({s for route in routes for s in route["stops"]}):
            print(f"- {stop}")
        parser.print_help()
        return 0
    matches = find_routes(routes, args.origin, args.destination)
    if not matches:
        print(f"No sample route found from {args.origin} to {args.destination}.")
        return 1
    for route in matches:
        print(f"\\n{route['route_name']} | Departure: {route['departure']} | Arrival: {route['arrival']}")
        start = [s.casefold() for s in route["stops"]].index(args.origin.casefold())
        end = [s.casefold() for s in route["stops"]].index(args.destination.casefold())
        print("Route: " + " -> ".join(route["stops"][start:end + 1]))
    print("\\nNote: These are sample schedules, not live GPS or verified college transport timings.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
