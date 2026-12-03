"""
Savol:
Berilgan `nums` ro'yxatidagi har bir `i` indeks uchun, `nums[i]` dan tashqari
barcha elementlarning ko'paytmasidan iborat yangi ro'yxat qaytaring.
Bo'lish (`/` yoki `//`) amalidan foydalanmang.

Javob / G'oya:
Har bir `i` elementdan "o'zidagi sonni chiqarib tashlash" o'rniga, uning
chapdagi sonlar ko'paytmasi (`prefix`) va o'ngdagi sonlar ko'paytmasi (`suffix`)
ni ko'paytiramiz. Buni ikkita ketma-ket o'tishda (`O(n)` vaqt) bajaramiz.

Kod qanday ishlaydi:
- 1-sikl (chapdan o'ngga): har bir `i` ga shu paytgacha to'plangan `prefix`
  qiymatini yozadi va keyin `prefix *= nums[i]` qilib yangilaydi.
- 2-sikl (o'ngdan chapga): har bir `i` dagi natijani o'ng tarafdagi
  sonlar ko'paytmasi (`suffix`) ga ko'paytiradi va keyin `suffix *= nums[i]`
  qilib yangilaydi.
"""


def productExceptSelf(nums: list) -> list:
    prefix = 1
    suffix = 1
    result = []

    for i in range(len(nums)):
        result.append(prefix)
        prefix *= nums[i]

    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


if __name__ == '__main__':
    assert productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert productExceptSelf([0, 4, 0, 2]) == [0, 0, 0, 0]

    print("Barcha testlar o'tdi")