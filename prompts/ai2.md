# AI 2

- AI: Gemini (Google)
- Загвар: Gemini (Google-ийн үнэгүй хувилбар; ашигласан нарийн загварын нэрийг тэмдэглээгүй)
- Огноо: 2026-12-15

## Prompt (1-р удаа)

Хавсаргасан: calc.py (спецификаци нь файлын толгойн docstring-д бий).

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

## Prompt (2-р удаа, давталт)

> Hamralt Line 100%, Branch 100% bolson, Missing baganad mur alga. Spec-iin daraah edge case-uudiig nemj, ulduulj baigaa test-uudiig bich

Эх бичвэрийг оюутан 2026-12-20-нд баталгаажуулсан. Анхны тайлангийн дагуу давталтад олон оронтой бутархай GPA, нэгээс олон хүчингүй талбар, нийт онооны 0–100 нөхцөл зэрэг edge case-үүдийг шалгуулсан.

## Үр дүн

- Үүссэн файл: tests_ai2/test_calc.py
- Өмнөх хэмжилт: 72 passed, 3 failed (75 тест); GPA 3.0 гэсэн AI-ийн тооцооны алдаа, лаб 41 болон 50 гэсэн кодын алдаа.
- Давталтын дараа: 79 passed, 2 failed (81 тест).
- Эцсийн дахин шалгалт: 80 passed, 2 xfailed (82 тест; өмнөх lab=50 кейсийг буцаан нэмсэн).
- Line ба Branch coverage: өмнө, дараа болон эцэст 100%.
- Нотолгоо: results/pytest-ai2-before.txt, results/pytest-ai2-after.txt, results/pytest-ai2-final.txt, results/cov-ai2-before.json, results/cov-ai2-after.json, results/cov-ai2-final.json.
