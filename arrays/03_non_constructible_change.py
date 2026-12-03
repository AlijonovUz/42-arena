def non_constructible_change(coins: list) -> int:
    coins.sort()
    current_change = 0

    for coin in coins:
        if coin > current_change + 1:
            return current_change + 1
        current_change += coin

    return current_change + 1


if __name__ == "__main__":
    assert non_constructible_change([]) == 1
    assert non_constructible_change([5, 7, 1, 1, 2, 3, 22]) == 20
    assert non_constructible_change([1, 2, 3, 4, 5, 6, 7]) == 29
    print("Barcha testlar o'tdi.")