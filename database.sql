-- Учебная схема базы данных для проекта "МедКарта Онлайн".
-- Диалект близок к PostgreSQL / SQLite и нужен для отчёта по лабораторной №5.

CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  full_name VARCHAR(160) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role VARCHAR(20) NOT NULL CHECK (role IN ('patient', 'doctor', 'admin'))
);

CREATE TABLE patients (
  id INTEGER PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  birth_date DATE NOT NULL,
  policy_number VARCHAR(32) NOT NULL UNIQUE
);

CREATE TABLE doctors (
  id INTEGER PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  specialty VARCHAR(120) NOT NULL,
  license_number VARCHAR(64) NOT NULL UNIQUE
);

CREATE TABLE medical_institutions (
  id INTEGER PRIMARY KEY,
  name VARCHAR(180) NOT NULL,
  institution_type VARCHAR(40) NOT NULL,
  address VARCHAR(220) NOT NULL
);

CREATE TABLE medical_services (
  id INTEGER PRIMARY KEY,
  institution_id INTEGER NOT NULL REFERENCES medical_institutions(id),
  doctor_id INTEGER REFERENCES doctors(id),
  title VARCHAR(160) NOT NULL,
  payment_type VARCHAR(20) NOT NULL CHECK (payment_type IN ('OMS', 'Paid')),
  price NUMERIC(10, 2) DEFAULT 0
);

CREATE TABLE appointment_slots (
  id INTEGER PRIMARY KEY,
  service_id INTEGER NOT NULL REFERENCES medical_services(id),
  starts_at TIMESTAMP NOT NULL,
  is_available BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE appointments (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  service_id INTEGER NOT NULL REFERENCES medical_services(id),
  slot_id INTEGER NOT NULL REFERENCES appointment_slots(id),
  status VARCHAR(30) NOT NULL
);

CREATE TABLE lab_tests (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  test_name VARCHAR(120) NOT NULL,
  result_value NUMERIC(10, 2) NOT NULL,
  unit VARCHAR(40) NOT NULL,
  normal_min NUMERIC(10, 2),
  normal_max NUMERIC(10, 2),
  taken_at DATE NOT NULL
);

CREATE TABLE hospital_visits (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  institution_id INTEGER NOT NULL REFERENCES medical_institutions(id),
  department VARCHAR(160) NOT NULL,
  visit_date DATE NOT NULL,
  reason TEXT NOT NULL,
  result TEXT NOT NULL
);

CREATE TABLE epicrises (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  doctor_id INTEGER REFERENCES doctors(id),
  institution_id INTEGER NOT NULL REFERENCES medical_institutions(id),
  title VARCHAR(180) NOT NULL,
  diagnosis TEXT NOT NULL,
  admission_date DATE,
  discharge_date DATE,
  complaints TEXT,
  studies TEXT,
  treatment TEXT,
  recommendations TEXT,
  created_at TIMESTAMP NOT NULL
);

CREATE TABLE prescriptions (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  medicine_name VARCHAR(160) NOT NULL,
  dosage TEXT NOT NULL,
  valid_until DATE NOT NULL,
  status VARCHAR(30) NOT NULL
);

INSERT INTO users VALUES
  (1, 'Иванов Иван Иванович', 'patient@example.ru', 'demo_hash', 'patient'),
  (2, 'Петрова Анна Сергеевна', 'doctor@example.ru', 'demo_hash', 'doctor'),
  (3, 'Администратор системы', 'admin@example.ru', 'demo_hash', 'admin');

INSERT INTO patients VALUES
  (1, 1, '1985-04-12', '1234 5678 9012 3456');

INSERT INTO doctors VALUES
  (1, 2, 'Терапевт', 'DOC-2026-001');

INSERT INTO medical_institutions VALUES
  (1, 'Городская поликлиника №4', 'Государственная', 'ул. Центральная, 18'),
  (2, 'Клиника профилактической медицины', 'Частная', 'пр. Науки, 7'),
  (3, 'Диагностический центр сердца', 'Смешанная', 'ул. Медиков, 12');

-- Расширение схемы для новой версии макета.

CREATE TABLE patient_diary_entries (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  author_user_id INTEGER NOT NULL REFERENCES users(id),
  entry_date DATE NOT NULL,
  pressure VARCHAR(20),
  pulse INTEGER,
  glucose NUMERIC(5, 2),
  temperature NUMERIC(4, 1),
  weight NUMERIC(5, 1),
  wellbeing TEXT,
  clinical_note TEXT
);

CREATE TABLE device_readings (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  device_type VARCHAR(40) NOT NULL CHECK (device_type IN ('glucometer', 'tonometer')),
  measured_at TIMESTAMP NOT NULL,
  value_primary NUMERIC(10, 2) NOT NULL,
  value_secondary NUMERIC(10, 2),
  unit VARCHAR(40) NOT NULL,
  source_file VARCHAR(180)
);

CREATE TABLE doctor_orders (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  order_type VARCHAR(30) NOT NULL CHECK (order_type IN ('lab_test', 'medicine', 'procedure')),
  title VARCHAR(180) NOT NULL,
  dosage_or_instruction TEXT,
  due_date DATE,
  status VARCHAR(30) NOT NULL
);

CREATE TABLE specialist_referrals (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  sender_doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  receiver_doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  card_section VARCHAR(120) NOT NULL,
  reason TEXT NOT NULL,
  status VARCHAR(30) NOT NULL,
  created_at TIMESTAMP NOT NULL
);

CREATE TABLE medicine_purchases (
  id INTEGER PRIMARY KEY,
  prescription_id INTEGER NOT NULL REFERENCES prescriptions(id),
  product_name VARCHAR(180) NOT NULL,
  active_substance VARCHAR(160) NOT NULL,
  generic_name VARCHAR(160),
  purchased_at DATE NOT NULL,
  pharmacy_name VARCHAR(180) NOT NULL,
  pharmacy_address VARCHAR(220) NOT NULL,
  price NUMERIC(10, 2)
);

CREATE TABLE medical_articles (
  id INTEGER PRIMARY KEY,
  title VARCHAR(220) NOT NULL,
  topic VARCHAR(60) NOT NULL,
  audience VARCHAR(20) NOT NULL CHECK (audience IN ('patient', 'doctor', 'both')),
  related_metric VARCHAR(80),
  summary TEXT NOT NULL
);

CREATE TABLE clinical_reference_items (
  id INTEGER PRIMARY KEY,
  section VARCHAR(80) NOT NULL,
  title VARCHAR(180) NOT NULL,
  description TEXT NOT NULL,
  warning TEXT
);

CREATE TABLE doctor_calendar_events (
  id INTEGER PRIMARY KEY,
  doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  patient_id INTEGER REFERENCES patients(id),
  event_date DATE NOT NULL,
  starts_at TIME NOT NULL,
  event_type VARCHAR(60) NOT NULL,
  visit_format VARCHAR(20) NOT NULL CHECK (visit_format IN ('offline', 'online', 'internal')),
  status VARCHAR(30) NOT NULL
);

CREATE TABLE patient_card_access_log (
  id INTEGER PRIMARY KEY,
  doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  opened_at TIMESTAMP NOT NULL,
  purpose TEXT NOT NULL
);

CREATE TABLE project_artifacts (
  id INTEGER PRIMARY KEY,
  artifact_type VARCHAR(40) NOT NULL CHECK (artifact_type IN ('srs', 'diagram', 'mockup', 'test', 'database', 'documentation')),
  title VARCHAR(180) NOT NULL,
  file_path VARCHAR(260) NOT NULL,
  lab_number VARCHAR(20) NOT NULL
);

CREATE TABLE requirement_traceability (
  id INTEGER PRIMARY KEY,
  requirement_id VARCHAR(20) NOT NULL,
  requirement_title VARCHAR(220) NOT NULL,
  screen_name VARCHAR(160) NOT NULL,
  diagram_artifact_id INTEGER REFERENCES project_artifacts(id),
  mockup_artifact_id INTEGER REFERENCES project_artifacts(id),
  test_case_id VARCHAR(30) NOT NULL,
  coverage_status VARCHAR(40) NOT NULL
);

INSERT INTO project_artifacts VALUES
  (1, 'srs', 'SRS: МедКарта Онлайн', 'docs/specs/SRS.md', 'ЛР2'),
  (2, 'diagram', 'Use Case', 'docs/diagrams/use-case.mmd', 'ЛР3-4'),
  (3, 'diagram', 'Алгоритм записи', 'docs/diagrams/processes/appointment-algorithm.mmd', 'ЛР3-4'),
  (4, 'diagram', 'Администрирование справочников', 'docs/diagrams/processes/admin-data-governance.mmd', 'ЛР3-4'),
  (5, 'mockup', 'Кабинет администратора', 'docs/mockups/admin-panel.svg', 'ЛР3-4'),
  (6, 'test', 'Тест-план', 'docs/lab6/TEST_PLAN.md', 'ЛР6');

INSERT INTO requirement_traceability VALUES
  (1, 'FR-01', 'Авторизация по ролям', 'Форма входа', 2, NULL, 'TC-01/TC-02/TC-12', 'Покрыто'),
  (2, 'FR-05', 'Онлайн-запись', 'Запись к врачу', 3, NULL, 'TC-06/TC-07', 'Покрыто'),
  (3, 'FR-11', 'Администрирование справочников', 'Кабинет администратора', 4, 5, 'TC-12', 'Покрыто'),
  (4, 'FR-12', 'Трассировка артефактов', 'Документация', 4, 5, 'TC-13', 'Покрыто');
