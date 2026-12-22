# subarray-product-less-than-k

Counting contiguous subarrays whose product of elements is
strictly less than a given limit, built entirely from scratch via
a sliding window in O(n) time.

## Decisions worth knowing

- **All elements must be strictly positive** - this is what makes
  the window's product strictly monotonic as either endpoint
  moves (growing as the window expands, shrinking as it
  contracts), which is the precondition that makes the
  sliding-window approach valid at all. A negative or zero element
  is rejected outright with `SubarrayProductError` rather than
  silently producing a meaningless result.
- **The key counting trick: once window `[left, right]` has a
  product less than `k`, every subarray ending at `right` and
  starting anywhere from `left` to `right` also qualifies** - since
  all elements are positive, a shorter subarray within an
  already-valid window has an even smaller product. This means
  `right - left + 1` new valid subarrays can be counted at each
  step without enumerating them individually, which is what gives
  the O(n) running time.
- **`k <= 0` is handled as an immediate zero** rather than falling
  through to the main loop - since every product of positive
  integers is itself positive, no subarray could ever have a
  product strictly less than a non-positive `k`.

## Usage

```python
from subarray_product_less_than_k import count_subarrays_with_product_less_than_k

count_subarrays_with_product_less_than_k([10, 5, 2, 6], 100)  # 8
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: an hourly-growth-
multiplier risk-threshold scenario, edge cases for `k`, an empty
list, validation, and 150 random lists matched against an
independent brute-force O(n²) reference.

- `test_many_random_lists_match_an_o_n_squared_reference` is the
  strongest available correctness check - confirming the
  sliding-window counting trick is exactly equivalent to directly
  enumerating and checking every contiguous subarray.

## Known limitations

- Restricted to strictly positive integer elements; a caller
  needing to count subarrays with zero or negative values (where
  the product is not monotonic as the window changes) would need
  a fundamentally different algorithm, not an extension of this
  one.
- `k` itself is not restricted to integers, but the comparison
  `product < k` behaves exactly as Python's own numeric comparison
  does for whatever type `k` is - no special handling is added
  beyond that.
