import unittest
import app


class Tests(unittest.TestCase):
    def test_recovery(self):
        self.assertTrue(0 <= app.sample() <= 100)
        active = False
        for reading, expected in [(85,False),(90,True),(85,True),(80,False)]:
            active = app.transition(reading, active)
            self.assertEqual(active, expected)
