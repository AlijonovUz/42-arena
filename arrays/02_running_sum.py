def running_sum(nums: list) -> list:
    if len(nums) == 0:
        return []

    result = []
    current_sum = 0
    for i in nums:
        current_sum += i
        result.append(current_sum)

    return result


if __name__ == "__main__":
    assert running_sum([]) == []
    assert running_sum([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert running_sum([3, 1, 2, 10, 1]) == [3, 4, 6, 16, 17]
    print("Barcha testlar o'tdi.")