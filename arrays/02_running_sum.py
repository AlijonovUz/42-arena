"""
Savol:
Berilgan sonlar ro'yxati (`nums`) uchun joriy yig'indi (`running sum`)
ro'yxatini qaytaring. Har bir `i` indeksdagi element `nums[0] + ... + nums[i]`
yig'indisiga teng bo'lsin.

Javob / G'oya:
Ro'yxatni boshidan oxirigacha bir marta aylanib o'tib (`O(n)` vaqt, `O(n)`
natija ro'yxati uchun xotira), har bir qadamda joriy yig'indini (`current_sum`)
yangilab boramiz va uni `result` ga qo'shamiz.

Kod qanday ishlaydi:
- Agar `nums` bo'sh (`[]`) bo'lsa, darhol `[]` qaytariladi.
- `result = []` va `current_sum = 0` bilan boshlanadi.
- `for i in nums:` siklida har bir element `i` uchun `current_sum += i`
  bajariladi va yangilangan `current_sum` qiymati `result.append(...)`
  orqali ro'yxatga qo'shiladi.
- Sikl tugagach, `result` qaytariladi.
"""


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