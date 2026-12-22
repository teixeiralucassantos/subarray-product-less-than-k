"""Counting contiguous subarrays whose product of elements is
strictly less than a given limit, built from scratch via a
sliding window in O(n) time - requires every element to be
positive, which is what makes the window's product strictly
monotonic as either endpoint moves and is the precondition that
makes the sliding-window approach valid at all."""

from __future__ import annotations

__all__ = ["count_subarrays_with_product_less_than_k", "SubarrayProductError"]


class SubarrayProductError(ValueError):
    pass


def count_subarrays_with_product_less_than_k(numbers: list[int], k: int) -> int:
    """Returns the number of contiguous subarrays of `numbers`
    whose product of elements is strictly less than `k`. All
    elements must be positive integers.

    A right-expanding, left-shrinking window maintains a running
    product: expanding the window to include `numbers[right]`
    multiplies the product by that value, and the window is
    shrunk from the left (dividing the product back out) for as
    long as the product is not less than `k`. The key insight that
    makes counting easy: once the window `[left, right]` has a
    product less than `k`, every subarray ending at `right` and
    starting anywhere from `left` to `right` also has a product
    less than `k` (since all elements are positive, a shorter
    subarray within an already-valid window has an even smaller
    product) - so `right - left + 1` new valid subarrays are
    counted at each step, without enumerating them individually.
    """
    if k <= 0:
        return 0
    if any(n <= 0 for n in numbers):
        raise SubarrayProductError("all elements must be positive")

    count = 0
    product = 1
    left = 0

    for right, value in enumerate(numbers):
        product *= value
        while product >= k and left <= right:
            product //= numbers[left]
            left += 1
        count += right - left + 1

    return count
