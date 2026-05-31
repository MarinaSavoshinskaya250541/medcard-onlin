# -*- coding: utf-8 -*-
"""Dependency-free REST backend for the MedCard Online project.

The project is a static frontend for laboratory work, so this backend uses only
the Python standard library. It still has the real backend pieces the report
needs: SQLite storage, sessions, role-based access control, validation, audit
events and REST endpoints for patient, doctor and administrator workflows.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import secrets
import sqlite3
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "backend" / "data"
DEFAULT_DB_PATH = DATA_DIR / "medcard.sqlite3"
PASSWORD_SALT = "medcard-online-demo"


SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  full_name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('patient', 'doctor', 'admin')),
  is_active INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS sessions (
  token TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS patients (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  birth_date TEXT NOT NULL,
  policy_number TEXT NOT NULL UNIQUE,
  sex TEXT NOT NULL,
  problem TEXT NOT NULL,
  risk_level TEXT NOT NULL,
  next_checkup TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS doctors (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  specialty TEXT NOT NULL,
  level TEXT NOT NULL,
  license_number TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS institutions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  institution_type TEXT NOT NULL,
  address TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS services (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  institution_id INTEGER NOT NULL REFERENCES institutions(id),
  doctor_id INTEGER REFERENCES doctors(id),
  title TEXT NOT NULL,
  payment_type TEXT NOT NULL,
  price REAL NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS service_slots (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  service_id INTEGER NOT NULL REFERENCES services(id) ON DELETE CASCADE,
  starts_at TEXT NOT NULL,
  is_available INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS appointments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  service_id INTEGER NOT NULL REFERENCES services(id),
  slot_id INTEGER NOT NULL REFERENCES service_slots(id),
  complaint TEXT,
  status TEXT NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS lab_metrics (
  key TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  unit TEXT NOT NULL,
  normal_min REAL,
  normal_max REAL,
  attention TEXT NOT NULL,
  food TEXT NOT NULL,
  supplement TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS lab_results (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  metric_key TEXT NOT NULL REFERENCES lab_metrics(key),
  result_value REAL NOT NULL,
  taken_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS diary_entries (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  author_user_id INTEGER NOT NULL REFERENCES users(id),
  entry_type TEXT NOT NULL,
  value TEXT NOT NULL,
  note TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS device_readings (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  device_type TEXT NOT NULL,
  metric TEXT NOT NULL,
  value TEXT NOT NULL,
  measured_at TEXT NOT NULL,
  source TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS doctor_orders (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  order_type TEXT NOT NULL,
  title TEXT NOT NULL,
  instruction TEXT,
  due_date TEXT,
  status TEXT NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS hospital_visits (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  institution TEXT NOT NULL,
  department TEXT NOT NULL,
  visit_date TEXT NOT NULL,
  reason TEXT NOT NULL,
  result TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS epicrises (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  doctor_id INTEGER REFERENCES doctors(id),
  institution TEXT NOT NULL,
  title TEXT NOT NULL,
  diagnosis TEXT NOT NULL,
  admission_date TEXT,
  discharge_date TEXT,
  complaints TEXT,
  studies TEXT,
  treatment TEXT,
  recommendations TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS prescriptions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  medicine_name TEXT NOT NULL,
  dosage TEXT NOT NULL,
  active_substance TEXT NOT NULL,
  valid_until TEXT NOT NULL,
  status TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS medicine_purchases (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  prescription_id INTEGER NOT NULL REFERENCES prescriptions(id) ON DELETE CASCADE,
  product_name TEXT NOT NULL,
  pharmacy_name TEXT NOT NULL,
  pharmacy_address TEXT NOT NULL,
  purchased_at TEXT NOT NULL,
  price REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS articles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  topic TEXT NOT NULL,
  title TEXT NOT NULL,
  request TEXT NOT NULL,
  summary TEXT NOT NULL,
  tags TEXT NOT NULL,
  audience TEXT NOT NULL,
  source_url TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS reference_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  section TEXT NOT NULL,
  title TEXT NOT NULL,
  description TEXT NOT NULL,
  source_url TEXT
);

CREATE TABLE IF NOT EXISTS referrals (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  sender_doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  receiver_doctor_id INTEGER NOT NULL REFERENCES doctors(id),
  card_section TEXT NOT NULL,
  reason TEXT NOT NULL,
  status TEXT NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS project_artifacts (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  artifact_type TEXT NOT NULL,
  title TEXT NOT NULL,
  file_path TEXT NOT NULL,
  lab_number TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS requirement_traceability (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  requirement_id TEXT NOT NULL,
  requirement_title TEXT NOT NULL,
  screen_name TEXT NOT NULL,
  artifacts TEXT NOT NULL,
  test_case_id TEXT NOT NULL,
  coverage_status TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER REFERENCES users(id),
  action TEXT NOT NULL,
  entity_type TEXT NOT NULL,
  entity_id TEXT,
  details TEXT,
  created_at TEXT NOT NULL
);
"""


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def password_hash(password: str) -> str:
    return hashlib.sha256(f"{PASSWORD_SALT}:{password}".encode("utf-8")).hexdigest()


def row_to_dict(row: sqlite3.Row | None) -> dict[str, Any] | None:
    return None if row is None else dict(row)


def parse_tags(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


class ApiError(Exception):
    def __init__(self, status: HTTPStatus, message: str, details: Any = None):
        super().__init__(message)
        self.status = status
        self.message = message
        self.details = details


class Database:
    def __init__(self, path: Path = DEFAULT_DB_PATH):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.init()

    def connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def init(self) -> None:
        with self.connect() as conn:
            conn.executescript(SCHEMA)
            count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            if count == 0:
                self.seed(conn)

    def seed(self, conn: sqlite3.Connection) -> None:
        now = utc_now()
        users = [
            ("Иванов Иван Иванович", "patient@example.ru", "patient"),
            ("Петрова Анна Сергеевна", "doctor@example.ru", "doctor"),
            ("Администратор системы", "admin@example.ru", "admin"),
            ("Соколова Марина Игоревна", "sokolova@example.ru", "patient"),
            ("Смирнов Олег Игоревич", "cardio@example.ru", "doctor"),
        ]
        for full_name, email, role in users:
            conn.execute(
                "INSERT INTO users(full_name,email,password_hash,role,created_at) VALUES(?,?,?,?,?)",
                (full_name, email, password_hash("demo1234"), role, now),
            )

        conn.execute(
            "INSERT INTO patients(user_id,birth_date,policy_number,sex,problem,risk_level,next_checkup) VALUES(?,?,?,?,?,?,?)",
            (1, "1985-04-12", "1234 5678 9012 3456", "мужской", "Контроль HbA1c, липидного профиля и ферритина", "средний", "2026-06-15"),
        )
        conn.execute(
            "INSERT INTO patients(user_id,birth_date,policy_number,sex,problem,risk_level,next_checkup) VALUES(?,?,?,?,?,?,?)",
            (4, "1992-09-03", "2234 5678 9012 3456", "женский", "Сниженный ферритин, слабость, выпадение волос", "повышенный", "2026-06-18"),
        )
        conn.execute(
            "INSERT INTO doctors(user_id,specialty,level,license_number) VALUES(?,?,?,?)",
            (2, "Терапевт", "высшая категория", "DOC-2026-001"),
        )
        conn.execute(
            "INSERT INTO doctors(user_id,specialty,level,license_number) VALUES(?,?,?,?)",
            (5, "Кардиолог", "первая категория", "DOC-2026-002"),
        )

        institutions = [
            ("Городская поликлиника №4", "Государственная", "ул. Центральная, 18"),
            ("Клиника профилактической медицины", "Частная", "пр. Науки, 7"),
            ("Диагностический центр сердца", "Смешанная", "ул. Медиков, 12"),
        ]
        conn.executemany(
            "INSERT INTO institutions(name,institution_type,address) VALUES(?,?,?)",
            institutions,
        )

        services = [
            (1, 1, "Приём терапевта", "ОМС", 0),
            (3, 2, "Консультация кардиолога", "Платно", 2500),
            (2, 1, "Общий анализ крови", "ОМС", 0),
            (2, 1, "Консультация эндокринолога", "Платно", 2200),
        ]
        conn.executemany(
            "INSERT INTO services(institution_id,doctor_id,title,payment_type,price) VALUES(?,?,?,?,?)",
            services,
        )
        slots = [
            (1, "2026-06-03T09:30:00", 1),
            (1, "2026-06-04T12:00:00", 1),
            (2, "2026-06-03T16:00:00", 1),
            (2, "2026-06-05T11:30:00", 1),
            (3, "2026-06-04T08:10:00", 1),
            (4, "2026-06-06T10:15:00", 1),
        ]
        conn.executemany(
            "INSERT INTO service_slots(service_id,starts_at,is_available) VALUES(?,?,?)",
            slots,
        )

        metrics = [
            ("hemoglobin", "Гемоглобин", "г/л", 130, 170, "Обратить внимание на анемический профиль и ферритин.", "Белковые продукты и источники железа.", "Препараты железа только после назначения врача."),
            ("ferritin", "Ферритин", "нг/мл", 30, 300, "Возможны сниженные запасы железа.", "Источники железа и витамин C.", "Железо принимать только после назначения."),
            ("glucose", "Глюкоза", "ммоль/л", 3.9, 5.5, "Есть эпизоды повышения.", "Снизить быстрые углеводы.", "Не начинать препараты самостоятельно."),
            ("hba1c", "HbA1c", "%", 4.0, 5.7, "Показатель выше целевого диапазона.", "Регулярное питание и клетчатка.", "Назначения только врачом."),
            ("ldl", "ЛПНП", "ммоль/л", 0, 3.0, "ЛПНП выше оптимального уровня.", "Средиземноморский тип питания.", "Обсудить терапию с врачом."),
        ]
        conn.executemany(
            "INSERT INTO lab_metrics(key,title,unit,normal_min,normal_max,attention,food,supplement) VALUES(?,?,?,?,?,?,?,?)",
            metrics,
        )
        for patient_id in (1, 2):
            for key, values in {
                "hemoglobin": [142, 139, 128, 133, 136],
                "ferritin": [42, 35, 28, 24, 22],
                "glucose": [4.8, 5.1, 5.7, 5.3, 5.9],
                "hba1c": [5.4, 5.5, 5.8, 5.9, 6.0],
                "ldl": [3.8, 3.6, 3.4, 3.2, 3.5],
            }.items():
                for date, value in zip(["2026-01-10", "2026-02-12", "2026-03-18", "2026-04-21", "2026-05-29"], values):
                    conn.execute(
                        "INSERT INTO lab_results(patient_id,metric_key,result_value,taken_at) VALUES(?,?,?,?)",
                        (patient_id, key, value + (patient_id - 1) * 0.4, date),
                    )

        conn.executemany(
            "INSERT INTO diary_entries(patient_id,author_user_id,entry_type,value,note,created_at) VALUES(?,?,?,?,?,?)",
            [
                (1, 1, "АД", "128/82, пульс 74", "Самочувствие удовлетворительное", "2026-05-29T08:10:00"),
                (1, 1, "Глюкоза", "6.4 ммоль/л", "Через 2 часа после ужина", "2026-05-29T21:20:00"),
                (1, 2, "Комментарий врача", "Контроль питания", "Вести дневник сахара 7 дней", "2026-05-30T10:00:00"),
            ],
        )
        conn.executemany(
            "INSERT INTO device_readings(patient_id,device_type,metric,value,measured_at,source) VALUES(?,?,?,?,?,?)",
            [
                (1, "Тонометр", "АД", "126/80", "2026-05-29T07:50:00", "ручной ввод"),
                (1, "Глюкометр", "Глюкоза", "6.4 ммоль/л", "2026-05-29T21:20:00", "память прибора"),
            ],
        )
        conn.execute(
            "INSERT INTO doctor_orders(patient_id,doctor_id,order_type,title,instruction,due_date,status,created_at) VALUES(?,?,?,?,?,?,?,?)",
            (1, 1, "Анализы", "ОАК, ферритин, витамин B12, HbA1c", "Сдать утром натощак", "2026-06-10", "активно", now),
        )
        conn.execute(
            "INSERT INTO appointments(patient_id,service_id,slot_id,complaint,status,created_at) VALUES(?,?,?,?,?,?)",
            (1, 1, 1, "Контроль HbA1c", "запланировано", now),
        )
        conn.execute("UPDATE service_slots SET is_available = 0 WHERE id = 1")
        conn.execute(
            "INSERT INTO hospital_visits(patient_id,institution,department,visit_date,reason,result) VALUES(?,?,?,?,?,?)",
            (1, "Городская клиническая больница №2", "Кардиологическое отделение", "2026-03-14", "Плановое обследование после жалоб на перебои сердечного ритма", "Состояние стабильное, рекомендовано наблюдение у кардиолога"),
        )
        conn.execute(
            """INSERT INTO epicrises(patient_id,doctor_id,institution,title,diagnosis,admission_date,discharge_date,complaints,studies,treatment,recommendations,created_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
            (1, 2, "Городская клиническая больница №2", "Выписной эпикриз из кардиологического отделения", "Функциональные нарушения ритма сердца без признаков острой патологии", "2026-03-10", "2026-03-14", "Периодическое сердцебиение, слабость после нагрузки.", "ЭКГ, ОАК, биохимия, УЗИ сердца.", "Наблюдение, коррекция режима сна, контроль давления.", "Повторный прием кардиолога, контроль холестерина.", now),
        )
        conn.execute(
            "INSERT INTO prescriptions(patient_id,doctor_id,medicine_name,dosage,active_substance,valid_until,status) VALUES(?,?,?,?,?,?,?)",
            (1, 1, "Витамин D3", "по назначению врача", "Колекальциферол", "2026-06-20", "активен"),
        )
        conn.execute(
            "INSERT INTO medicine_purchases(prescription_id,product_name,pharmacy_name,pharmacy_address,purchased_at,price) VALUES(?,?,?,?,?,?)",
            (1, "Витамин D3 2000 МЕ", "Аптека №12", "ул. Центральная, 4", "2026-05-21", 14.50),
        )

        articles = [
            ("diet", "Питание при низком ферритине", "дефицит железа", "Белок, источники железа и витамин C помогают рациону.", "ferritin,hemoglobin", "patient", "https://www.msdmanuals.com/ru/home/blood-disorders/anemia/iron-deficiency-anemia"),
            ("diet", "Рацион при повышенной глюкозе", "глюкоза и HbA1c", "Материал о снижении быстрых углеводов и дневнике сахара.", "glucose,hba1c", "patient", "https://www.who.int/news-room/fact-sheets/detail/diabetes"),
            ("doctor", "Инновации в кардиологии", "для врачей", "Телемониторинг и носимые датчики помогают персонализировать наблюдение.", "doctor,ldl", "doctor", "https://pubmed.ncbi.nlm.nih.gov/?term=remote+patient+monitoring+cardiology"),
            ("pharma", "Клиническая фармакология и безопасность", "фармакология", "Проверка взаимодействий, дублирования и рисков у пациентов.", "pharma,creatinine,alt", "doctor", "https://grls.rosminzdrav.ru/Default.aspx"),
        ]
        conn.executemany(
            "INSERT INTO articles(topic,title,request,summary,tags,audience,source_url) VALUES(?,?,?,?,?,?,?)",
            articles,
        )
        refs = [
            ("Фармакология", "Действующее вещество и дженерики", "Поиск аналогов, форм выпуска и противопоказаний.", "https://www.vidal.ru/drugs"),
            ("Атлас", "Эндокринная система", "Связь инсулинорезистентности и сосудистого риска.", "https://www.msdmanuals.com/professional"),
            ("Безопасность", "Почки и дозировки", "Коррекция доз при снижении функции почек.", "https://pubmed.ncbi.nlm.nih.gov/?term=renal+dose+adjustment"),
        ]
        conn.executemany(
            "INSERT INTO reference_items(section,title,description,source_url) VALUES(?,?,?,?)",
            refs,
        )

        artifacts = [
            ("srs", "SRS", "docs/specs/SRS.md", "ЛР2"),
            ("diagram", "Use Case", "docs/diagrams/use-case.mmd", "ЛР3-4"),
            ("diagram", "Activity booking", "docs/diagrams/rendered/activity-booking.png", "ЛР3-4"),
            ("mockup", "Главный экран", "docs/mockups/main-page.svg", "ЛР5"),
            ("mockup", "Архитектура", "docs/mockups/architecture-overview.svg", "ЛР5"),
            ("mockup", "Карта API", "docs/mockups/api-map.svg", "ЛР5"),
            ("test", "Тест-план", "docs/lab6/TEST_PLAN.md", "ЛР6"),
        ]
        conn.executemany(
            "INSERT INTO project_artifacts(artifact_type,title,file_path,lab_number) VALUES(?,?,?,?)",
            artifacts,
        )
        traceability = [
            ("FR-01", "Авторизация по ролям", "Главная, кабинет", "sequence-auth.png; main-page.svg", "TC-01/TC-02", "покрыто"),
            ("FR-03", "Анализы и риски", "Анализы", "er-medcard.png; lab-tests.svg", "TC-04", "покрыто"),
            ("FR-06", "Запись к врачу", "Запись", "activity-booking.png; booking.svg", "TC-06/TC-07", "покрыто"),
            ("FR-11", "Администрирование", "Админ-панель", "component-architecture.png; admin-panel.svg", "TC-12", "покрыто"),
            ("FR-12", "Трассировка", "Документация", "traceability.svg; TEST_PLAN.md", "TC-13", "покрыто"),
        ]
        conn.executemany(
            "INSERT INTO requirement_traceability(requirement_id,requirement_title,screen_name,artifacts,test_case_id,coverage_status) VALUES(?,?,?,?,?,?)",
            traceability,
        )
        self.audit_conn(conn, None, "seed", "database", None, "Initial demo data")

    def audit_conn(self, conn: sqlite3.Connection, user_id: int | None, action: str, entity_type: str, entity_id: Any, details: Any) -> None:
        conn.execute(
            "INSERT INTO audit_log(user_id,action,entity_type,entity_id,details,created_at) VALUES(?,?,?,?,?,?)",
            (user_id, action, entity_type, None if entity_id is None else str(entity_id), json.dumps(details, ensure_ascii=False), utc_now()),
        )

    def audit(self, user_id: int | None, action: str, entity_type: str, entity_id: Any, details: Any) -> None:
        with self.connect() as conn:
            self.audit_conn(conn, user_id, action, entity_type, entity_id, details)

    def one(self, query: str, params: tuple[Any, ...] = ()) -> dict[str, Any] | None:
        with self.connect() as conn:
            return row_to_dict(conn.execute(query, params).fetchone())

    def all(self, query: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
        with self.connect() as conn:
            return [dict(row) for row in conn.execute(query, params).fetchall()]


db = Database()


class MedCardHandler(BaseHTTPRequestHandler):
    server_version = "MedCardBackend/1.0"

    def log_message(self, fmt: str, *args: Any) -> None:
        return

    def do_OPTIONS(self) -> None:
        self.send_response(HTTPStatus.NO_CONTENT)
        self.add_common_headers()
        self.end_headers()

    def do_GET(self) -> None:
        self.dispatch("GET")

    def do_POST(self) -> None:
        self.dispatch("POST")

    def do_PATCH(self) -> None:
        self.dispatch("PATCH")

    def do_DELETE(self) -> None:
        self.dispatch("DELETE")

    def add_common_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,PATCH,DELETE,OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Session-Token")
        self.send_header("Content-Type", "application/json; charset=utf-8")

    def respond(self, status: HTTPStatus, payload: Any) -> None:
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.add_common_headers()
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def dispatch(self, method: str) -> None:
        try:
            parsed = urlparse(self.path)
            path = parsed.path.rstrip("/") or "/"
            query = {key: values[-1] for key, values in parse_qs(parsed.query).items()}
            payload = self.read_json() if method in {"POST", "PATCH"} else {}
            result = self.route(method, path, query, payload)
            self.respond(HTTPStatus.OK, {"ok": True, "data": result})
        except ApiError as exc:
            self.respond(exc.status, {"ok": False, "error": exc.message, "details": exc.details})
        except Exception as exc:  # keep demo backend transparent during labs
            self.respond(HTTPStatus.INTERNAL_SERVER_ERROR, {"ok": False, "error": "Internal backend error", "details": str(exc)})

    def read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        if length == 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ApiError(HTTPStatus.BAD_REQUEST, "Invalid JSON body", str(exc)) from exc
        if not isinstance(data, dict):
            raise ApiError(HTTPStatus.BAD_REQUEST, "JSON body must be an object")
        return data

    def current_user(self, required: bool = True) -> dict[str, Any] | None:
        auth = self.headers.get("Authorization", "")
        token = self.headers.get("X-Session-Token", "")
        if auth.startswith("Bearer "):
            token = auth.removeprefix("Bearer ").strip()
        if not token:
            if required:
                raise ApiError(HTTPStatus.UNAUTHORIZED, "Authorization token is required")
            return None
        user = db.one(
            """SELECT u.* FROM sessions s
               JOIN users u ON u.id = s.user_id
               WHERE s.token = ? AND u.is_active = 1""",
            (token,),
        )
        if not user:
            raise ApiError(HTTPStatus.UNAUTHORIZED, "Session is invalid or expired")
        user["token"] = token
        return user

    def require_role(self, *roles: str) -> dict[str, Any]:
        user = self.current_user(True)
        if user["role"] not in roles:
            raise ApiError(HTTPStatus.FORBIDDEN, f"Role {user['role']} cannot access this endpoint")
        return user

    def patient_for_user(self, user_id: int) -> dict[str, Any] | None:
        return db.one("SELECT * FROM patients WHERE user_id = ?", (user_id,))

    def doctor_for_user(self, user_id: int) -> dict[str, Any] | None:
        return db.one("SELECT * FROM doctors WHERE user_id = ?", (user_id,))

    def can_access_patient(self, user: dict[str, Any], patient_id: int) -> bool:
        if user["role"] in {"doctor", "admin"}:
            return True
        patient = self.patient_for_user(user["id"])
        return bool(patient and patient["id"] == patient_id)

    def require_patient_access(self, user: dict[str, Any], patient_id: int) -> None:
        if not self.can_access_patient(user, patient_id):
            raise ApiError(HTTPStatus.FORBIDDEN, "Patient card is not available for this user")

    def route(self, method: str, path: str, query: dict[str, str], payload: dict[str, Any]) -> Any:
        if path == "/api/health" and method == "GET":
            return {"status": "ok", "service": "medcard-backend", "time": utc_now()}
        if path == "/api/auth/login" and method == "POST":
            return self.login(payload)
        if path == "/api/auth/logout" and method == "POST":
            return self.logout()
        if path == "/api/auth/me" and method == "GET":
            return self.me()

        user = self.current_user(True)
        parts = [part for part in path.split("/") if part]

        if path == "/api/dashboard/summary" and method == "GET":
            return self.dashboard_summary(user)
        if path == "/api/patients" and method == "GET":
            self.require_role("doctor", "admin")
            return self.patients(query)
        if len(parts) >= 3 and parts[:2] == ["api", "patients"]:
            return self.patient_routes(user, method, parts, query, payload)
        if path == "/api/institutions":
            return self.collection(method, "institutions", payload, admin_only=method != "GET")
        if path == "/api/services":
            return self.services(method, query, payload)
        if len(parts) == 4 and parts[:2] == ["api", "services"] and parts[3] == "slots" and method == "GET":
            return self.service_slots(int(parts[2]))
        if path == "/api/appointments" and method in {"GET", "POST"}:
            return self.appointments(user, method, query, payload)
        if len(parts) == 4 and parts[:3] == ["api", "appointments", parts[2]] and parts[3] == "status" and method == "PATCH":
            return self.update_appointment_status(user, int(parts[2]), payload)
        if path == "/api/doctor/queue" and method == "GET":
            self.require_role("doctor", "admin")
            return self.doctor_queue()
        if path == "/api/doctor/calendar" and method == "GET":
            self.require_role("doctor", "admin")
            return self.doctor_calendar()
        if path == "/api/referrals" and method in {"GET", "POST"}:
            self.require_role("doctor", "admin")
            return self.referrals(user, method, payload)
        if path == "/api/articles" and method == "GET":
            return self.articles(query)
        if len(parts) == 3 and parts[:2] == ["api", "articles"] and method == "GET":
            return self.article_detail(int(parts[2]))
        if path == "/api/references" and method == "GET":
            self.require_role("doctor", "admin")
            return db.all("SELECT * FROM reference_items ORDER BY section, title")
        if path == "/api/admin/users" and method == "GET":
            self.require_role("admin")
            return db.all("SELECT id,full_name,email,role,is_active,created_at FROM users ORDER BY role, full_name")
        if len(parts) == 4 and parts[:3] == ["api", "admin", "users"] and method == "PATCH":
            self.require_role("admin")
            return self.update_user(int(parts[3]), payload, user)
        if path == "/api/admin/institutions":
            self.require_role("admin")
            return self.collection(method, "institutions", payload, admin_only=False)
        if path == "/api/admin/services":
            self.require_role("admin")
            return self.services(method, query, payload)
        if path == "/api/admin/audit" and method == "GET":
            self.require_role("admin")
            return db.all("SELECT * FROM audit_log ORDER BY id DESC LIMIT 100")
        if path == "/api/docs/artifacts" and method == "GET":
            return db.all("SELECT * FROM project_artifacts ORDER BY artifact_type, id")
        if path == "/api/docs/traceability" and method == "GET":
            return db.all("SELECT * FROM requirement_traceability ORDER BY requirement_id")

        raise ApiError(HTTPStatus.NOT_FOUND, f"Endpoint {method} {path} is not implemented")

    def login(self, payload: dict[str, Any]) -> dict[str, Any]:
        email = str(payload.get("email") or payload.get("login") or "").strip().lower()
        password = str(payload.get("password") or "")
        role = payload.get("role")
        code = str(payload.get("code") or "")
        if not email or not password or not code:
            raise ApiError(HTTPStatus.BAD_REQUEST, "Email, password and code are required")
        user = db.one("SELECT * FROM users WHERE lower(email)=? AND is_active=1", (email,))
        if not user or not hmac.compare_digest(user["password_hash"], password_hash(password)):
            raise ApiError(HTTPStatus.UNAUTHORIZED, "Invalid credentials")
        if role and role != user["role"]:
            raise ApiError(HTTPStatus.FORBIDDEN, "Requested role does not match user role")
        token = secrets.token_urlsafe(32)
        with db.connect() as conn:
            conn.execute("INSERT INTO sessions(token,user_id,created_at) VALUES(?,?,?)", (token, user["id"], utc_now()))
            db.audit_conn(conn, user["id"], "login", "session", token[:8], {"email": email})
        return {"token": token, "user": self.public_user(user)}

    def logout(self) -> dict[str, Any]:
        user = self.current_user(True)
        with db.connect() as conn:
            conn.execute("DELETE FROM sessions WHERE token=?", (user["token"],))
            db.audit_conn(conn, user["id"], "logout", "session", user["token"][:8], {})
        return {"message": "Session closed"}

    def me(self) -> dict[str, Any]:
        user = self.current_user(True)
        data = self.public_user(user)
        if user["role"] == "patient":
            data["patient"] = self.patient_for_user(user["id"])
        if user["role"] == "doctor":
            data["doctor"] = self.doctor_for_user(user["id"])
        return data

    def public_user(self, user: dict[str, Any]) -> dict[str, Any]:
        return {key: user[key] for key in ["id", "full_name", "email", "role", "is_active", "created_at"] if key in user}

    def dashboard_summary(self, user: dict[str, Any]) -> dict[str, Any]:
        if user["role"] == "patient":
            patient = self.patient_for_user(user["id"])
            if not patient:
                raise ApiError(HTTPStatus.NOT_FOUND, "Patient profile not found")
            patient_id = patient["id"]
            return {
                "role": "patient",
                "patient": patient,
                "metrics": {
                    "lab_metrics": db.one("SELECT COUNT(DISTINCT metric_key) AS count FROM lab_results WHERE patient_id=?", (patient_id,))["count"],
                    "diary_entries": db.one("SELECT COUNT(*) AS count FROM diary_entries WHERE patient_id=?", (patient_id,))["count"],
                    "device_readings": db.one("SELECT COUNT(*) AS count FROM device_readings WHERE patient_id=?", (patient_id,))["count"],
                    "active_prescriptions": db.one("SELECT COUNT(*) AS count FROM prescriptions WHERE patient_id=? AND status='активен'", (patient_id,))["count"],
                },
                "next_appointments": self.patient_appointments(patient_id),
            }
        if user["role"] == "doctor":
            return {
                "role": "doctor",
                "metrics": {
                    "patients": db.one("SELECT COUNT(*) AS count FROM patients")["count"],
                    "orders": db.one("SELECT COUNT(*) AS count FROM doctor_orders")["count"],
                    "referrals": db.one("SELECT COUNT(*) AS count FROM referrals")["count"],
                },
                "queue": self.doctor_queue(),
            }
        return {
            "role": "admin",
            "metrics": {
                "users": db.one("SELECT COUNT(*) AS count FROM users")["count"],
                "institutions": db.one("SELECT COUNT(*) AS count FROM institutions")["count"],
                "services": db.one("SELECT COUNT(*) AS count FROM services")["count"],
                "artifacts": db.one("SELECT COUNT(*) AS count FROM project_artifacts")["count"],
            },
        }

    def patients(self, query: dict[str, str]) -> list[dict[str, Any]]:
        search = f"%{query.get('search', '').lower()}%"
        risk = query.get("risk")
        sql = """SELECT p.*, u.full_name, u.email
                 FROM patients p JOIN users u ON u.id=p.user_id
                 WHERE lower(u.full_name) LIKE ?"""
        params: list[Any] = [search]
        if risk:
            sql += " AND p.risk_level=?"
            params.append(risk)
        sql += " ORDER BY p.risk_level DESC, u.full_name"
        return db.all(sql, tuple(params))

    def patient_routes(self, user: dict[str, Any], method: str, parts: list[str], query: dict[str, str], payload: dict[str, Any]) -> Any:
        patient_id = int(parts[2])
        self.require_patient_access(user, patient_id)
        if len(parts) == 3 and method == "GET":
            patient = db.one(
                """SELECT p.*, u.full_name, u.email FROM patients p
                   JOIN users u ON u.id=p.user_id WHERE p.id=?""",
                (patient_id,),
            )
            if not patient:
                raise ApiError(HTTPStatus.NOT_FOUND, "Patient not found")
            return patient
        if len(parts) != 4:
            raise ApiError(HTTPStatus.NOT_FOUND, "Unknown patient endpoint")
        section = parts[3]
        if section == "tests" and method == "GET":
            return self.patient_tests(patient_id)
        if section == "diary":
            return self.patient_collection(user, patient_id, method, payload, "diary_entries")
        if section == "devices":
            return self.patient_collection(user, patient_id, method, payload, "device_readings")
        if section == "orders":
            return self.patient_collection(user, patient_id, method, payload, "doctor_orders")
        if section == "visits" and method == "GET":
            return db.all("SELECT * FROM hospital_visits WHERE patient_id=? ORDER BY visit_date DESC", (patient_id,))
        if section == "epicrises" and method == "GET":
            return db.all("SELECT * FROM epicrises WHERE patient_id=? ORDER BY created_at DESC", (patient_id,))
        if section == "prescriptions" and method == "GET":
            return self.prescriptions(patient_id)
        raise ApiError(HTTPStatus.NOT_FOUND, f"Unknown patient section {section}")

    def patient_tests(self, patient_id: int) -> list[dict[str, Any]]:
        rows = db.all(
            """SELECT m.*, r.result_value, r.taken_at
               FROM lab_results r JOIN lab_metrics m ON m.key=r.metric_key
               WHERE r.patient_id=?
               ORDER BY m.key, r.taken_at""",
            (patient_id,),
        )
        grouped: dict[str, dict[str, Any]] = {}
        for row in rows:
            item = grouped.setdefault(
                row["key"],
                {key: row[key] for key in ["key", "title", "unit", "normal_min", "normal_max", "attention", "food", "supplement"]},
            )
            item.setdefault("values", []).append({"date": row["taken_at"], "value": row["result_value"]})
        return list(grouped.values())

    def patient_collection(self, user: dict[str, Any], patient_id: int, method: str, payload: dict[str, Any], table: str) -> Any:
        if method == "GET":
            return db.all(f"SELECT * FROM {table} WHERE patient_id=? ORDER BY id DESC", (patient_id,))
        if method != "POST":
            raise ApiError(HTTPStatus.METHOD_NOT_ALLOWED, "Method is not allowed")
        with db.connect() as conn:
            if table == "diary_entries":
                required(payload, "entry_type", "value")
                cur = conn.execute(
                    "INSERT INTO diary_entries(patient_id,author_user_id,entry_type,value,note,created_at) VALUES(?,?,?,?,?,?)",
                    (patient_id, user["id"], payload["entry_type"], payload["value"], payload.get("note"), utc_now()),
                )
            elif table == "device_readings":
                required(payload, "device_type", "metric", "value")
                cur = conn.execute(
                    "INSERT INTO device_readings(patient_id,device_type,metric,value,measured_at,source) VALUES(?,?,?,?,?,?)",
                    (patient_id, payload["device_type"], payload["metric"], payload["value"], payload.get("measured_at", utc_now()), payload.get("source", "manual")),
                )
            elif table == "doctor_orders":
                if user["role"] not in {"doctor", "admin"}:
                    raise ApiError(HTTPStatus.FORBIDDEN, "Only doctor or admin can create orders")
                doctor = self.doctor_for_user(user["id"]) or db.one("SELECT * FROM doctors LIMIT 1")
                required(payload, "order_type", "title")
                cur = conn.execute(
                    "INSERT INTO doctor_orders(patient_id,doctor_id,order_type,title,instruction,due_date,status,created_at) VALUES(?,?,?,?,?,?,?,?)",
                    (patient_id, doctor["id"], payload["order_type"], payload["title"], payload.get("instruction"), payload.get("due_date"), payload.get("status", "активно"), utc_now()),
                )
            else:
                raise ApiError(HTTPStatus.BAD_REQUEST, "Unsupported collection")
            db.audit_conn(conn, user["id"], "create", table, cur.lastrowid, payload)
            return {"id": cur.lastrowid}

    def prescriptions(self, patient_id: int) -> list[dict[str, Any]]:
        items = db.all("SELECT * FROM prescriptions WHERE patient_id=? ORDER BY valid_until DESC", (patient_id,))
        for item in items:
            item["purchases"] = db.all("SELECT * FROM medicine_purchases WHERE prescription_id=? ORDER BY purchased_at DESC", (item["id"],))
        return items

    def collection(self, method: str, table: str, payload: dict[str, Any], admin_only: bool) -> Any:
        if admin_only:
            self.require_role("admin")
        if method == "GET":
            return db.all(f"SELECT * FROM {table} ORDER BY id")
        if method == "POST" and table == "institutions":
            required(payload, "name", "institution_type", "address")
            with db.connect() as conn:
                cur = conn.execute(
                    "INSERT INTO institutions(name,institution_type,address) VALUES(?,?,?)",
                    (payload["name"], payload["institution_type"], payload["address"]),
                )
            return {"id": cur.lastrowid}
        raise ApiError(HTTPStatus.METHOD_NOT_ALLOWED, "Unsupported collection operation")

    def services(self, method: str, query: dict[str, str], payload: dict[str, Any]) -> Any:
        if method == "GET":
            params: list[Any] = []
            sql = """SELECT s.*, i.name AS institution_name, u.full_name AS doctor_name, d.specialty
                     FROM services s
                     JOIN institutions i ON i.id=s.institution_id
                     LEFT JOIN doctors d ON d.id=s.doctor_id
                     LEFT JOIN users u ON u.id=d.user_id
                     WHERE 1=1"""
            if query.get("institution_id"):
                sql += " AND s.institution_id=?"
                params.append(int(query["institution_id"]))
            if query.get("doctor_id"):
                sql += " AND s.doctor_id=?"
                params.append(int(query["doctor_id"]))
            return db.all(sql + " ORDER BY s.title", tuple(params))
        self.require_role("admin")
        required(payload, "institution_id", "title", "payment_type")
        with db.connect() as conn:
            cur = conn.execute(
                "INSERT INTO services(institution_id,doctor_id,title,payment_type,price) VALUES(?,?,?,?,?)",
                (payload["institution_id"], payload.get("doctor_id"), payload["title"], payload["payment_type"], payload.get("price", 0)),
            )
            for slot in payload.get("slots", []):
                conn.execute("INSERT INTO service_slots(service_id,starts_at,is_available) VALUES(?,?,1)", (cur.lastrowid, slot))
        return {"id": cur.lastrowid}

    def service_slots(self, service_id: int) -> list[dict[str, Any]]:
        return db.all("SELECT * FROM service_slots WHERE service_id=? ORDER BY starts_at", (service_id,))

    def appointments(self, user: dict[str, Any], method: str, query: dict[str, str], payload: dict[str, Any]) -> Any:
        if method == "GET":
            if user["role"] == "patient":
                patient = self.patient_for_user(user["id"])
                return self.patient_appointments(patient["id"])
            return self.patient_appointments(int(query["patient_id"])) if query.get("patient_id") else db.all(self.appointment_sql() + " ORDER BY a.created_at DESC")
        required(payload, "patient_id", "service_id", "slot_id")
        patient_id = int(payload["patient_id"])
        self.require_patient_access(user, patient_id)
        with db.connect() as conn:
            slot = conn.execute("SELECT * FROM service_slots WHERE id=? AND service_id=?", (payload["slot_id"], payload["service_id"])).fetchone()
            if not slot:
                raise ApiError(HTTPStatus.NOT_FOUND, "Slot not found for service")
            if not slot["is_available"]:
                raise ApiError(HTTPStatus.CONFLICT, "Slot is not available")
            cur = conn.execute(
                "INSERT INTO appointments(patient_id,service_id,slot_id,complaint,status,created_at) VALUES(?,?,?,?,?,?)",
                (patient_id, payload["service_id"], payload["slot_id"], payload.get("complaint"), "запланировано", utc_now()),
            )
            conn.execute("UPDATE service_slots SET is_available=0 WHERE id=?", (payload["slot_id"],))
            db.audit_conn(conn, user["id"], "create", "appointment", cur.lastrowid, payload)
            return {"id": cur.lastrowid, "status": "запланировано"}

    def appointment_sql(self) -> str:
        return """SELECT a.*, s.title AS service_title, ss.starts_at, i.name AS institution_name,
                         u.full_name AS patient_name
                  FROM appointments a
                  JOIN patients p ON p.id=a.patient_id
                  JOIN users u ON u.id=p.user_id
                  JOIN services s ON s.id=a.service_id
                  JOIN service_slots ss ON ss.id=a.slot_id
                  JOIN institutions i ON i.id=s.institution_id"""

    def patient_appointments(self, patient_id: int) -> list[dict[str, Any]]:
        return db.all(self.appointment_sql() + " WHERE a.patient_id=? ORDER BY ss.starts_at DESC", (patient_id,))

    def update_appointment_status(self, user: dict[str, Any], appointment_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        self.require_role("doctor", "admin")
        required(payload, "status")
        with db.connect() as conn:
            conn.execute("UPDATE appointments SET status=? WHERE id=?", (payload["status"], appointment_id))
            db.audit_conn(conn, user["id"], "update_status", "appointment", appointment_id, payload)
        return {"id": appointment_id, "status": payload["status"]}

    def doctor_queue(self) -> list[dict[str, Any]]:
        return db.all(self.appointment_sql() + " ORDER BY ss.starts_at LIMIT 20")

    def doctor_calendar(self) -> list[dict[str, Any]]:
        return db.all(
            """SELECT d.id AS doctor_id, u.full_name AS doctor_name, d.specialty, ss.starts_at,
                      s.title AS service_title, ss.is_available
               FROM service_slots ss
               JOIN services s ON s.id=ss.service_id
               LEFT JOIN doctors d ON d.id=s.doctor_id
               LEFT JOIN users u ON u.id=d.user_id
               ORDER BY ss.starts_at"""
        )

    def referrals(self, user: dict[str, Any], method: str, payload: dict[str, Any]) -> Any:
        if method == "GET":
            return db.all(
                """SELECT r.*, su.full_name AS sender_name, ru.full_name AS receiver_name
                   FROM referrals r
                   JOIN doctors sd ON sd.id=r.sender_doctor_id
                   JOIN users su ON su.id=sd.user_id
                   JOIN doctors rd ON rd.id=r.receiver_doctor_id
                   JOIN users ru ON ru.id=rd.user_id
                   ORDER BY r.created_at DESC"""
            )
        required(payload, "patient_id", "receiver_doctor_id", "card_section", "reason")
        doctor = self.doctor_for_user(user["id"]) or db.one("SELECT * FROM doctors LIMIT 1")
        with db.connect() as conn:
            cur = conn.execute(
                "INSERT INTO referrals(patient_id,sender_doctor_id,receiver_doctor_id,card_section,reason,status,created_at) VALUES(?,?,?,?,?,?,?)",
                (payload["patient_id"], doctor["id"], payload["receiver_doctor_id"], payload["card_section"], payload["reason"], "ожидает ответа", utc_now()),
            )
            db.audit_conn(conn, user["id"], "create", "referral", cur.lastrowid, payload)
        return {"id": cur.lastrowid}

    def articles(self, query: dict[str, str]) -> list[dict[str, Any]]:
        topic = query.get("topic", "all")
        metric = query.get("metric")
        params: list[Any] = []
        sql = "SELECT * FROM articles WHERE 1=1"
        if topic and topic != "all":
            sql += " AND topic=?"
            params.append(topic)
        if metric:
            sql += " AND tags LIKE ?"
            params.append(f"%{metric}%")
        rows = db.all(sql + " ORDER BY id", tuple(params))
        for row in rows:
            row["tags"] = parse_tags(row["tags"])
        return rows

    def article_detail(self, article_id: int) -> dict[str, Any]:
        item = db.one("SELECT * FROM articles WHERE id=?", (article_id,))
        if not item:
            raise ApiError(HTTPStatus.NOT_FOUND, "Article not found")
        item["tags"] = parse_tags(item["tags"])
        return item

    def update_user(self, user_id: int, payload: dict[str, Any], actor: dict[str, Any]) -> dict[str, Any]:
        fields = []
        params: list[Any] = []
        for key in ("full_name", "email", "role", "is_active"):
            if key in payload:
                fields.append(f"{key}=?")
                params.append(payload[key])
        if not fields:
            raise ApiError(HTTPStatus.BAD_REQUEST, "No fields to update")
        params.append(user_id)
        with db.connect() as conn:
            conn.execute(f"UPDATE users SET {', '.join(fields)} WHERE id=?", tuple(params))
            db.audit_conn(conn, actor["id"], "update", "user", user_id, payload)
        return db.one("SELECT id,full_name,email,role,is_active,created_at FROM users WHERE id=?", (user_id,))


def required(payload: dict[str, Any], *keys: str) -> None:
    missing = [key for key in keys if payload.get(key) in (None, "")]
    if missing:
        raise ApiError(HTTPStatus.BAD_REQUEST, "Required fields are missing", missing)


def create_server(host: str = "127.0.0.1", port: int = 8000) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), MedCardHandler)


def main() -> None:
    server = create_server()
    print("MedCard backend: http://127.0.0.1:8000/api/health")
    print("Demo users: patient@example.ru / doctor@example.ru / admin@example.ru, password demo1234, code 0000")
    server.serve_forever()


if __name__ == "__main__":
    main()

