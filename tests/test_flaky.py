import random
import time

import app

def test_flaky():
    # Fails about half the time on purpose, for the flaky-test demo.
    assert random.random() < 0.5

# flaky on purpose: fails about 40% of the time
def test_flaky_random():
    assert app.add(random.random(), 0) > 0.4


# flaky on purpose: fails when the current second is a multiple of 3
def test_flaky_timing():
    assert app.power(int(time.time()) % 3, 1) != 0