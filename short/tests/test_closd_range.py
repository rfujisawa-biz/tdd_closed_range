import sys
import os
sys.path.append(f"{os.environ["HOME"]}/Projects/tdd_closed_range/short")

import pytest

from closed_range import ClosedRange, ClosedRangeRefactor

class TestClosedRange:
    class TestBounds:
        def test_lower_bound_is_3(self):
            cr = ClosedRange()
            actual = cr.lower_bound
            assert actual == 3

        def test_upper_bound_is_7(self):
            cr = ClosedRange()
            actual = cr.upper_bound
            assert actual == 7

    class TestReturnString:
        def test_return_string(self):
            cr = ClosedRange()
            actual = str(cr)
            assert actual == "[3,7]"

    class TestJudgeInputNumberInlucdes:
        def test_includes_3(self):
            cr = ClosedRange()
            actual = cr.is_included(3)
            assert actual == "Included"

        def test_includes_5(self):
            cr = ClosedRange()
            actual = cr.is_included(5)
            assert actual == "Included"

        def test_includes_7(self):
            cr = ClosedRange()
            actual = cr.is_included(7)
            assert actual == "Included"

        def test_not_includes_2(self):
            cr = ClosedRange()
            actual = cr.is_included(2)
            assert actual == "Not included"

        def test_not_includes_8(self):
            cr = ClosedRange()
            actual = cr.is_included(8)
            assert actual == "Not included"

class TestClosedRangeRefactor:
    class TestBounds:
        def test_lower_bound_is_x(self):
            x = 3
            y = 7
            crr = ClosedRangeRefactor(x, y)
            actual = crr.lower_bound
            assert actual == x

        def test_upper_bound_is_y(self):
            x = 3
            y = 7
            crr = ClosedRangeRefactor(x, y)
            actual = crr.upper_bound
            assert actual == y

    class TestReturnString:
        def test_return_string(self):
            x = 3
            y = 7
            crr = ClosedRangeRefactor(x, y)
            actual = str(crr)
            assert actual == f"[{x},{y}]"

    class TestJudgeInputNumberInlucdes:
        def test_includes_n(self):
            x = 3
            y = 7
            n = 5
            crr = ClosedRangeRefactor(x, y)
            actual = crr.is_included(n)
            assert actual == "Included"

        def test_not_includes_n(self):
            x = 3
            y = 7
            n = 10
            crr = ClosedRangeRefactor(x, y)
            actual = crr.is_included(n)
            assert actual == "Not included"
    class TestPrecondition:
        def test_is_bounds_integer(self):
            x = 3
            y = 7
            crr = ClosedRangeRefactor(x, y)
            actual = isinstance(crr.lower_bound, int) and isinstance(crr.upper_bound, int)
            assert actual == True
