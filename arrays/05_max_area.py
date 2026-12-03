def max_area(nums: list) -> int:
    area = 0
    for i in range(0, len(nums)):
        for j in range(i + 1, len(nums)):
            area = max(area, min(nums[i], nums[j]) * (j - i))
    return area


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    print("Barcha testlar o'tdi.")