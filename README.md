# Практическая работа № 3 · Вариант 23

ИКБО-18-25, конфигурационное управление.

Программа представляет собой YAML-список. Каждая строка имеет вид
`- [мнемоника, B, C]`. Адреса и константы — целые неотрицательные числа.

| Команда | Действие |
| --- | --- |
| load | M[B] = C |
| read | M[B] = M[C] |
| write | M[M[C]] = M[B] |
| sqrt | M[C] = √M[B] |

Для Python 3.11+ установите зависимости командой
`python -m pip install -r requirements.txt`.
Запуск первого этапа: `python src/assembler.py examples/spec.yaml spec.bin --test`.
Тесты: `python -m unittest discover -s tests -v`.
