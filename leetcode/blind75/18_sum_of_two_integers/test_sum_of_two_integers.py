import pytest
from sum_of_two_integers import Solution


class TestSolution:
    def setup_method(self) -> None:
        self.solution = Solution()

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (1, 2, 3),
            (2, 3, 5),
            (-1, 1, 0),
            (-2, 3, 1),
            (-12, -8, -20),
            (20, 30, 50),
            (-1000, 1000, 0),
            (0, 0, 0),
            (-5, 0, -5),
        ],
    )
    def test_sum_of_two_integers(
        self,
        a: int,
        b: int,
        expected: int,
    ) -> None:
        result = self.solution.sum_of_two_integers(a, b)
        assert result == expected
