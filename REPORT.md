# Отчёт о проделанной работе (сводный)

В эту сборку включён SRS1 (файл студента) и реализована основная часть требований SRS2.
Файл SRS1 приложен отдельно: `/SRS_1_Original.docx` (исходный документ студента).

Реализовано:
- Модули: Auth, Booking, Services, Master, Review, Admin, Notification (mock).
- База данных: схемы и seed-скрипты (sql/init.sql, sql/seed.sql).
- Docker + docker-compose (web + postgres).
- README с инструкцией.
- Минимальные тесты (pytest).
- OpenAPI доступен через FastAPI автогенерацию.

Не реализовано / упрощено:
- Полная система ролей/permissions (реализована базовая роль в модели `User.role`).
- Полноценная интеграция с реальным SMTP/SMS (Notifications — mock).
- Полное покрытие тестами и CI.

