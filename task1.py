def find_min_max(numbers: list[int | float]) -> tuple[int | float, int | float]:
    if not numbers:
        raise ValueError("Array cannot be empty")

    def _find_min_max_rec(left: int, right: int) -> tuple[int | float, int | float]:
        if left == right:
            return numbers[left], numbers[left]

        if right == left + 1:
            if numbers[left] < numbers[right]:
                return numbers[left], numbers[right]
            return numbers[right], numbers[left]

        mid = (left + right) // 2

        left_min, left_max = _find_min_max_rec(left, mid)
        right_min, right_max = _find_min_max_rec(mid + 1, right)

        return (min(left_min, right_min), max(left_max, right_max))

    return _find_min_max_rec(0, len(numbers) - 1)


# Example:
array = [3, 8, 1, 15, -4, 7, 12, 0]
min_val, max_val = find_min_max(array)

print(f"Min: {min_val}, Max: {max_val}")
