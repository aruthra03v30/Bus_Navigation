import unittest
from bus_routes import find_routes

class RouteFinderTests(unittest.TestCase):
    def setUp(self):
        self.routes = [{"route_name":"Morning","departure":"06:30","arrival":"08:15","stops":["Karur","Kulithalai","Trichy"]}]

    def test_finds_forward_route_case_insensitive(self):
        self.assertEqual(len(find_routes(self.routes, "karur", "TRICHY")), 1)

    def test_does_not_return_reverse_direction(self):
        self.assertEqual(find_routes(self.routes, "Trichy", "Karur"), [])

    def test_unknown_stop_returns_empty(self):
        self.assertEqual(find_routes(self.routes, "Madurai", "Trichy"), [])

if __name__ == "__main__":
    unittest.main()
