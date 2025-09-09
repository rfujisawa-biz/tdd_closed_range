import sys
sys.path.append("/Users/kanon.tokubuchi/workspace/tddbc/tdd_closed_range/short")

import pytest

from closed_range import ClosedRange

class TestPython:
    def test_lower_bound_is_3(self):
        cr = ClosedRange()
        actual = cr.lower_bound
        assert actual == 3
