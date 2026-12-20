# AI 1

- AI: Claude (Anthropic), claude.ai chat
- Загвар: Claude Sonnet 5.5
- Огноо: 2026-12-15

## Prompt (1-р удаа)

Хавсаргасан: calc.py (спецификаци нь файлын толгойн docstring-д бий).

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

## Prompt (2-р удаа, давталт)

> Hamralt Line 100%, Branch 100% bolson, Missing baganad mur alga. Spec-iin daraah edge case-uudiig nemj, ulduulj baigaa test-uudiig bich

Эх бичвэрийг оюутан 2026-12-20-нд баталгаажуулсан. Анхны тайлангийн дагуу давталтад олон оронтой бутархай GPA, нэгээс олон хүчингүй талбар, нийт онооны 0–100 нөхцөл зэрэг edge case-үүдийг шалгуулсан.

## Үр дүн

- Үүссэн файл: tests_ai1/test_calc.py
- Өмнөх хадгалсан хэмжилт: 53 passed, 4 xfailed (57 тест; lab=40.01, 41, 45, 50).
- Давталтын дараах хэмжилт: 78 passed, 5 failed (83 тест).
- Эцсийн дахин шалгалт: 78 passed, 5 xfailed.
- Line ба Branch coverage: өмнө, дараа аль аль нь 100%.
- Нотолгоо: results/pytest-ai1-before.txt, results/pytest-ai1-after.txt, results/pytest-ai1-recheck.txt, results/cov-ai1-before.json, results/cov-ai1-after.json.
