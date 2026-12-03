"""
Savol:
Berilgan tanga qiymatlari ro'yxati (`coins`, manfiy bo'lmagan butun sonlar)
uchun, ushbu tangalardan foydalanib hosil qilib bo'lmaydigan eng kichik
musbat butun summani (`>= 1`) toping. Har bir tangadan faqat bir marta
foydalanish mumkin.

Javob / G'oya:
Avval `coins` ni o'sish tartibida saralaymiz va `1` dan boshlab uzluksiz
hosil qila oladigan maksimal summani (`current_change`) kuzatib boramiz.
Agar hozircha `0..current_change` oralig'idagi barcha summani hosil qila
olsak, navbatdagi `coin` ni qo'shib `0..current_change + coin` gacha
bo'lgan barcha summani ham hosil qila olamiz — faqat `coin <= current_change + 1`
bo'lsa. Agar `coin > current_change + 1` bo'lsa, `current_change + 1` ni
hech qanday tanga bilan yig'ib bo'lmaydi (`O(n log n)` vaqt, saralash
hisobiga).

Kod qanday ishlaydi:
- `coins.sort()` ro'yxatni kichikdan kattaga saralaydi; `current_change = 0`
  deb olinadi.
- Har bir `coin` uchun tekshiriladi:
  - Agar `coin > current_change + 1` bo'lsa, uzilish yuz bergan — darhol
    `current_change + 1` qaytariladi.
  - Aks holda, `current_change += coin` qilinadi (hosil qilinadigan
    uzluksiz summa diapazoni kengayadi).
- Sikl oxirigacha uzilish bo'lmasa, `current_change + 1` qaytariladi.
"""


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