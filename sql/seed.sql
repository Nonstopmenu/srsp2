-- Minimal seed data
INSERT INTO "user"(email, hashed_password, full_name, role) VALUES
('client1@example.com', 'seedhash', 'Клиент Один', 'client'),
('admin@example.com', 'seedhash', 'Админ', 'admin');

INSERT INTO service(name, category, price, duration_minutes, description) VALUES
('Маникюр классический', 'Маникюр', 4000, 60, 'Классический маникюр'),
('Стрижка', 'Парикмахер', 2500, 45, 'Мужская/женская стрижка');

INSERT INTO master(full_name, specialization, rating) VALUES
('Алия', 'Маникюр', 4.8),
('Бекзат', 'Парикмахер', 4.6);
