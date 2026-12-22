import random

import pytest

from subarray_product_less_than_k import (
    SubarrayProductError,
    count_subarrays_with_product_less_than_k,
)


def _brute_force(numbers, k):
    n = len(numbers)
    count = 0
    for i in range(n):
        product = 1
        for j in range(i, n):
            product *= numbers[j]
            if product < k:
                count += 1
            else:
                break
    return count


class TestCountSubarraysWithProductLessThanK:
    def test_a_classic_example(self):
        assert count_subarrays_with_product_less_than_k([10, 5, 2, 6], 100) == 8

    def test_k_at_or_below_the_smallest_possible_product_counts_nothing(self):
        assert count_subarrays_with_product_less_than_k([1, 2, 3], 0) == 0

    def test_an_empty_list(self):
        assert count_subarrays_with_product_less_than_k([], 10) == 0

    def test_every_single_element_subarray_counted_when_k_is_large(self):
        assert count_subarrays_with_product_less_than_k([1, 1, 1], 1000) == 6


class TestValidation:
    def test_a_non_positive_element_is_rejected(self):
        with pytest.raises(SubarrayProductError):
            count_subarrays_with_product_less_than_k([1, -2, 3], 10)

        with pytest.raises(SubarrayProductError):
            count_subarrays_with_product_less_than_k([1, 0, 3], 10)


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_an_o_n_squared_reference(self):
        """The core correctness property: the sliding-window count
        must match an independent brute-force approach that checks
        every contiguous subarray directly - confirming the
        "right - left + 1 new valid subarrays per step" counting
        trick is exactly equivalent to enumerating them all."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 12)
            numbers = [rng.randint(1, 10) for _ in range(n)]
            k = rng.randint(0, 50)
            assert count_subarrays_with_product_less_than_k(numbers, k) == _brute_force(
                numbers, k
            )
