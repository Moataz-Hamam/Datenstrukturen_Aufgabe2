import numpy as np
import sys
import time

def insertion_sort(arr: np.ndarray) -> np.ndarray:
	for i in range(1, len(arr)):
		key = arr[i]
		j = i - 1

		while j >= 0 and arr[j] > key:
			arr[j + 1] = arr[j]
			j -= 1

		arr[j + 1] = key

	return arr


def selection_sort(arr: np.ndarray) -> np.ndarray:
	n = len(arr)
	# Outer loop only needs to run to n-1; the last element is already in place
	for i in range(n - 1):
		min_idx = i
		for j in range(i + 1, n):
			if arr[j] < arr[min_idx]:
				min_idx = j
		# Skip the swap if the minimum is already in the correct position
		if min_idx != i:
			arr[i], arr[min_idx] = arr[min_idx], arr[i]

	return arr


def _merge_sort_helper(arr: np.ndarray) -> np.ndarray:
	if len(arr) <= 1:
		return arr.copy()

	mid = len(arr) // 2
	left = _merge_sort_helper(arr[:mid])
	right = _merge_sort_helper(arr[mid:])

	result = np.empty(len(arr), dtype=arr.dtype)
	i = j = k = 0

	while i < len(left) and j < len(right):
		if left[i] <= right[j]:
			result[k] = left[i]
			i += 1
		else:
			result[k] = right[j]
			j += 1
		k += 1

	# Copy remaining elements using numpy slice assignment (more efficient than a loop)
	if i < len(left):
		result[k:] = left[i:]
	elif j < len(right):
		result[k:] = right[j:]

	return result


def merge_sort(arr: np.ndarray) -> np.ndarray:
	arr[:] = _merge_sort_helper(arr)
	return arr


def quick_sort(arr: np.ndarray) -> np.ndarray:
	def _partition(low: int, high: int) -> int:
		# Median-of-three pivot selection to avoid worst-case on sorted/reverse-sorted input
		mid = (low + high) // 2

		# Sort low, mid, high so that arr[mid] is the median
		if arr[low] > arr[mid]:
			arr[low], arr[mid] = arr[mid], arr[low]
		if arr[low] > arr[high]:
			arr[low], arr[high] = arr[high], arr[low]
		if arr[mid] > arr[high]:
			arr[mid], arr[high] = arr[high], arr[mid]

		# Pivot is now the median; move it to the end temporarily
		pivot = arr[mid]
		arr[mid], arr[high] = arr[high], arr[mid]

		i = low - 1
		for j in range(low, high):
			if arr[j] <= pivot:
				i += 1
				arr[i], arr[j] = arr[j], arr[i]

		# Place pivot in its final sorted position
		arr[i + 1], arr[high] = arr[high], arr[i + 1]
		return i + 1

	def _quick_sort_recursive(low: int, high: int) -> None:
		if low < high:
			pi = _partition(low, high)
			_quick_sort_recursive(low, pi - 1)
			_quick_sort_recursive(pi + 1, high)

	if len(arr) > 1:
		_quick_sort_recursive(0, len(arr) - 1)

	return arr


def _is_non_decreasing(arr: np.ndarray) -> bool:
	if len(arr) < 2:
		return True
	return bool(np.all(arr[:-1] <= arr[1:]))


def run_basic_verification_tests() -> None:
	tests = [
		[5, 2, 4, 6, 1, 3],
		[1, 2, 3],
		[3, 2, 1],
		[2, 2, 1, 1],
		[],
		[7],
	]

	sort_fns = [insertion_sort, selection_sort, merge_sort, quick_sort]

	for sort_fn in sort_fns:
		for test in tests:
			arr = np.array(test)
			out = sort_fn(arr)
			if out is not arr:
				raise AssertionError(f"{sort_fn.__name__} should return the same array object")
			if not _is_non_decreasing(arr):
				raise AssertionError(f"{sort_fn.__name__}: array is not sorted: {arr}")

	print("basic verification tests: PASSED")


if __name__ == "__main__":
	run_basic_verification_tests()

	rng = np.random.default_rng(42)
	lengths = [10, 100, 1000, 10000, 50000, 200000]
	quadratic_max_length = 10000
	sort_fns = [insertion_sort, selection_sort, merge_sort, quick_sort]

	for length in lengths:
		increasing = np.arange(length)
		decreasing = np.arange(length, 0, -1)
		random = np.arange(length)
		rng.shuffle(random)

		print(f"length={length}")
		for sort_fn in sort_fns:
			if sort_fn in (insertion_sort, selection_sort) and length > quadratic_max_length:
				continue
			for name, base_arr in [("increasing", increasing), ("decreasing", decreasing), ("random", random)]:
				arr = base_arr.copy()
				start = time.perf_counter()
				sort_fn(arr)
				elapsed = time.perf_counter() - start
				is_sorted = _is_non_decreasing(arr)

				print(
					f"sort={sort_fn.__name__} | name={name} | runtime={elapsed:.8f} s | sorted={is_sorted}"
				)
