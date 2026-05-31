# UML-диаграммы проекта «МедКарта Онлайн»

Диаграммы записаны в формате Mermaid. Их можно вставить в отчёт, GitHub README
или редактор, который поддерживает Mermaid.

## 1. Диаграмма вариантов использования

```mermaid
flowchart LR
    Patient["Пациент"]
    Doctor["Врач"]
    Admin["Администратор"]

    Login["Авторизоваться"]
    ViewTests["Просмотреть анализы"]
    BuildCharts["Построить диаграммы показателей"]
    ViewArticles["Просмотреть рекомендованные статьи"]
    BookAppointment["Записаться на приём или процедуру"]
    ChoosePaidFree["Выбрать платную или бесплатную услугу"]
    ViewVisits["Просмотреть посещения больниц"]
    ViewEpicrisis["Просмотреть выписной эпикриз"]
    ViewRecipes["Просмотреть рецепты"]
    ViewCheckup["Просмотреть диспансеризацию"]

    SearchPatient["Найти пациента"]
    OpenCard["Открыть карту пациента"]
    AddEpicrisis["Добавить эпикриз"]
    AddPrescription["Выписать рецепт"]
    ViewAppointments["Просмотреть онлайн-записи"]

    ManageUsers["Управлять пользователями"]
    ManageInstitutions["Управлять учреждениями"]
    ManageServices["Управлять услугами"]

    Patient --> Login
    Patient --> ViewTests
    Patient --> BuildCharts
    Patient --> ViewArticles
    Patient --> BookAppointment
    Patient --> ChoosePaidFree
    Patient --> ViewVisits
    Patient --> ViewEpicrisis
    Patient --> ViewRecipes
    Patient --> ViewCheckup

    Doctor --> Login
    Doctor --> SearchPatient
    Doctor --> OpenCard
    Doctor --> AddEpicrisis
    Doctor --> AddPrescription
    Doctor --> ViewAppointments

    Admin --> Login
    Admin --> ManageUsers
    Admin --> ManageInstitutions
    Admin --> ManageServices

    BookAppointment --> ChoosePaidFree
    ViewTests --> BuildCharts
    BuildCharts --> ViewArticles
```

## 2. Диаграмма классов

```mermaid
classDiagram
    class User {
        +int id
        +string fullName
        +string email
        +string passwordHash
        +string role
        +login()
        +logout()
    }

    class Patient {
        +date birthDate
        +string policyNumber
        +viewMedicalCard()
        +bookAppointment()
    }

    class Doctor {
        +string specialty
        +string licenseNumber
        +openPatientCard()
        +createEpicrisis()
        +createPrescription()
    }

    class MedicalInstitution {
        +int id
        +string name
        +string institutionType
        +string address
    }

    class MedicalService {
        +int id
        +string title
        +string paymentType
        +number price
        +getAvailableSlots()
    }

    class Appointment {
        +int id
        +datetime startsAt
        +string status
        +confirm()
        +cancel()
    }

    class LabTest {
        +int id
        +string testName
        +number resultValue
        +string unit
        +number normalMin
        +number normalMax
        +date takenAt
        +isNormal()
    }

    class HospitalVisit {
        +int id
        +date visitDate
        +string department
        +string reason
        +string result
    }

    class Epicrisis {
        +int id
        +string title
        +string diagnosis
        +date admissionDate
        +date dischargeDate
        +string complaints
        +string studies
        +string treatment
        +string recommendations
    }

    class Prescription {
        +int id
        +string medicineName
        +string dosage
        +date validUntil
        +string status
    }

    class Article {
        +int id
        +string topic
        +string title
        +string text
        +string source
    }

    User <|-- Patient
    User <|-- Doctor

    Patient "1" --> "*" LabTest
    Patient "1" --> "*" Appointment
    Patient "1" --> "*" HospitalVisit
    Patient "1" --> "*" Epicrisis
    Patient "1" --> "*" Prescription

    Doctor "1" --> "*" Appointment
    Doctor "1" --> "*" Epicrisis
    Doctor "1" --> "*" Prescription

    MedicalInstitution "1" --> "*" MedicalService
    MedicalInstitution "1" --> "*" HospitalVisit
    MedicalService "1" --> "*" Appointment
    LabTest "*" --> "*" Article
```

## 3. ER-диаграмма базы данных

```mermaid
erDiagram
    USERS ||--o| PATIENTS : "has profile"
    USERS ||--o| DOCTORS : "has profile"
    PATIENTS ||--o{ LAB_TESTS : "has"
    PATIENTS ||--o{ APPOINTMENTS : "books"
    PATIENTS ||--o{ HOSPITAL_VISITS : "has"
    PATIENTS ||--o{ EPICRISES : "has"
    PATIENTS ||--o{ PRESCRIPTIONS : "has"
    DOCTORS ||--o{ MEDICAL_SERVICES : "provides"
    DOCTORS ||--o{ EPICRISES : "creates"
    DOCTORS ||--o{ PRESCRIPTIONS : "creates"
    MEDICAL_INSTITUTIONS ||--o{ MEDICAL_SERVICES : "offers"
    MEDICAL_INSTITUTIONS ||--o{ HOSPITAL_VISITS : "registers"
    MEDICAL_INSTITUTIONS ||--o{ EPICRISES : "issues"
    MEDICAL_SERVICES ||--o{ APPOINTMENT_SLOTS : "has"
    APPOINTMENT_SLOTS ||--o| APPOINTMENTS : "reserved by"

    USERS {
        int id PK
        string full_name
        string email
        string password_hash
        string role
    }

    PATIENTS {
        int id PK
        int user_id FK
        date birth_date
        string policy_number
    }

    DOCTORS {
        int id PK
        int user_id FK
        string specialty
        string license_number
    }

    MEDICAL_INSTITUTIONS {
        int id PK
        string name
        string institution_type
        string address
    }

    MEDICAL_SERVICES {
        int id PK
        int institution_id FK
        int doctor_id FK
        string title
        string payment_type
        decimal price
    }

    APPOINTMENT_SLOTS {
        int id PK
        int service_id FK
        datetime starts_at
        boolean is_available
    }

    APPOINTMENTS {
        int id PK
        int patient_id FK
        int service_id FK
        int slot_id FK
        string status
    }

    LAB_TESTS {
        int id PK
        int patient_id FK
        string test_name
        decimal result_value
        string unit
        decimal normal_min
        decimal normal_max
        date taken_at
    }

    HOSPITAL_VISITS {
        int id PK
        int patient_id FK
        int institution_id FK
        string department
        date visit_date
        string reason
        string result
    }

    EPICRISES {
        int id PK
        int patient_id FK
        int doctor_id FK
        int institution_id FK
        string title
        string diagnosis
        date admission_date
        date discharge_date
    }

    PRESCRIPTIONS {
        int id PK
        int patient_id FK
        int doctor_id FK
        string medicine_name
        string dosage
        date valid_until
        string status
    }
```

## 4. Диаграмма активности: авторизация и работа пациента

```mermaid
flowchart TD
    Start(["Начало"]) --> OpenSite["Пользователь открывает сайт"]
    OpenSite --> ChooseRole["Выбирает роль пациента или врача"]
    ChooseRole --> EnterData["Вводит логин, пароль и код"]
    EnterData --> Validate{"Данные заполнены?"}
    Validate -->|Нет| ShowError["Показать ошибку авторизации"]
    ShowError --> EnterData
    Validate -->|Да| DetectRole{"Какая роль?"}
    DetectRole -->|Пациент| PatientCabinet["Открыть кабинет пациента"]
    DetectRole -->|Врач| DoctorCabinet["Открыть кабинет врача"]
    PatientCabinet --> SelectSection["Пациент выбирает раздел"]
    SelectSection --> PatientAction{"Выбранный раздел"}
    PatientAction -->|Анализы| ShowCharts["Показать графики анализов"]
    PatientAction -->|Запись| BookProcedure["Записать на услугу"]
    PatientAction -->|Эпикризы| ShowEpicrisis["Показать выписные эпикризы"]
    PatientAction -->|Посещения| ShowVisits["Показать посещения больниц"]
    DoctorCabinet --> OpenPatientCard["Врач открывает карту пациента"]
    ShowCharts --> End(["Конец"])
    BookProcedure --> End
    ShowEpicrisis --> End
    ShowVisits --> End
    OpenPatientCard --> End
```

## 5. Диаграмма активности: онлайн-запись

```mermaid
flowchart TD
    Start(["Начало"]) --> OpenBooking["Пациент открывает раздел записи"]
    OpenBooking --> SelectService["Выбирает услугу"]
    SelectService --> CheckPayment{"Тип услуги"}
    CheckPayment -->|ОМС| FreeService["Показать бесплатную запись"]
    CheckPayment -->|Платно| PaidService["Показать стоимость"]
    FreeService --> SelectSlot["Выбрать свободное время"]
    PaidService --> SelectSlot
    SelectSlot --> Confirm["Подтвердить запись"]
    Confirm --> Save["Сохранить запись в базе"]
    Save --> ShowAppointment["Показать запись в кабинете"]
    ShowAppointment --> End(["Конец"])
```

## 6. Диаграмма последовательности: вход пациента и просмотр анализов

```mermaid
sequenceDiagram
    actor Patient as Пациент
    participant UI as Веб-интерфейс
    participant Auth as Модуль авторизации
    participant DB as База данных
    participant Chart as Модуль графиков
    participant Articles as Модуль статей

    Patient->>UI: Вводит логин, пароль и код
    UI->>Auth: Передаёт данные авторизации
    Auth->>DB: Проверяет пользователя и роль
    DB-->>Auth: Возвращает профиль пациента
    Auth-->>UI: Авторизация успешна
    UI-->>Patient: Открывает кабинет пациента
    Patient->>UI: Выбирает "Анализы и графики"
    UI->>DB: Запрашивает анализы пациента
    DB-->>UI: Возвращает показатели анализов
    UI->>Chart: Передаёт выбранный показатель
    Chart-->>UI: Строит диаграмму
    UI->>Articles: Запрашивает статьи по показателю
    Articles-->>UI: Возвращает рекомендации
    UI-->>Patient: Показывает график и статьи
```

## 7. Диаграмма последовательности: запись на процедуру

```mermaid
sequenceDiagram
    actor Patient as Пациент
    participant UI as Веб-интерфейс
    participant Booking as Модуль записи
    participant DB as База данных

    Patient->>UI: Открывает раздел "Запись к врачу"
    UI->>Booking: Запрашивает список услуг
    Booking->>DB: Получает учреждения, врачей и слоты
    DB-->>Booking: Возвращает доступные услуги
    Booking-->>UI: Показывает услуги и время
    Patient->>UI: Выбирает услугу и слот
    UI->>Booking: Отправляет выбранную запись
    Booking->>DB: Сохраняет appointment
    DB-->>Booking: Подтверждает сохранение
    Booking-->>UI: Возвращает статус "Запланировано"
    UI-->>Patient: Показывает запись в кабинете
```

## 8. Диаграмма последовательности: врач открывает карту пациента

```mermaid
sequenceDiagram
    actor Doctor as Врач
    participant UI as Кабинет врача
    participant Access as Проверка доступа
    participant DB as База данных
    participant Card as Карта пациента

    Doctor->>UI: Нажимает "Открыть карту пациента"
    UI->>Access: Проверить роль и доступ врача
    Access->>DB: Запросить связь врача с пациентом
    DB-->>Access: Доступ разрешён
    Access-->>UI: Разрешить открытие карты
    UI->>Card: Запросить медицинскую карту
    Card->>DB: Получить анализы, рецепты, эпикризы, посещения
    DB-->>Card: Вернуть медицинские данные
    Card-->>UI: Собрать представление карты
    UI-->>Doctor: Показать карту пациента
```

## 9. Диаграмма состояний интерфейса

```mermaid
stateDiagram-v2
    [*] --> Guest
    Guest --> LoginForm: Нажата кнопка входа
    LoginForm --> LoginError: Данные не заполнены
    LoginError --> LoginForm: Повторный ввод
    LoginForm --> PatientCabinet: Вход пациента
    LoginForm --> DoctorCabinet: Вход врача

    PatientCabinet --> TestsView: Анализы и графики
    PatientCabinet --> BookingView: Запись к врачу
    PatientCabinet --> VisitsView: Посещения больниц
    PatientCabinet --> EpicrisisView: Эпикризы и выписки
    PatientCabinet --> RecipesView: Рецепты
    PatientCabinet --> ArticlesView: Рекомендованные статьи

    DoctorCabinet --> PatientCard: Открыть карту пациента
    DoctorCabinet --> DoctorAppointments: Онлайн-записи

    TestsView --> PatientCabinet: Назад
    BookingView --> PatientCabinet: Назад
    VisitsView --> PatientCabinet: Назад
    EpicrisisView --> PatientCabinet: Назад
    RecipesView --> PatientCabinet: Назад
    ArticlesView --> PatientCabinet: Назад

    PatientCabinet --> Guest: Выход
    DoctorCabinet --> Guest: Выход
```

## 10. Диаграмма компонентов

```mermaid
flowchart LR
    UI["Веб-интерфейс"]
    Auth["Модуль авторизации"]
    PatientModule["Модуль пациента"]
    DoctorModule["Модуль врача"]
    BookingModule["Модуль онлайн-записи"]
    ChartModule["Модуль графиков анализов"]
    ArticleModule["Модуль статей"]
    DocumentModule["Модуль медицинских документов"]
    Database["База данных"]
    FileStorage["Хранилище файлов PDF"]

    UI --> Auth
    UI --> PatientModule
    UI --> DoctorModule
    PatientModule --> BookingModule
    PatientModule --> ChartModule
    PatientModule --> ArticleModule
    PatientModule --> DocumentModule
    DoctorModule --> DocumentModule
    DoctorModule --> BookingModule
    BookingModule --> Database
    ChartModule --> Database
    ArticleModule --> Database
    DocumentModule --> Database
    DocumentModule --> FileStorage
    Auth --> Database
```

## 11. Диаграмма развёртывания

```mermaid
flowchart TB
    UserDevice["Устройство пользователя\nбраузер"]
    WebServer["Веб-сервер\nHTML CSS JS"]
    AppLayer["Сервер приложения\nавторизация, запись, документы"]
    DBServer["Сервер базы данных\nPostgreSQL или SQLite"]
    Storage["Файловое хранилище\nPDF, сканы, выписки"]
    External["Внешние справочники\nмедучреждения, расписание"]

    UserDevice -->|HTTPS| WebServer
    WebServer -->|API-запросы| AppLayer
    AppLayer -->|SQL| DBServer
    AppLayer -->|файлы| Storage
    AppLayer -->|интеграция| External
```

## 12. Диаграмма пакетов

```mermaid
flowchart LR
    UI["ui\nindex.html styles.css"]
    Controllers["controllers\nобработчики событий"]
    Services["services\nзапись, графики, статьи"]
    Models["models\nпациенты, врачи, анализы"]
    Database["database\ndatabase.sql database.json"]

    UI --> Controllers
    Controllers --> Services
    Services --> Models
    Models --> Database
```

## 13. Диаграмма объектов: пример пациента

```mermaid
flowchart LR
    PatientObj["patient: Patient\nИванов Иван Иванович\nполис 1234 5678 9012 3456"]
    TestObj["test: LabTest\nВитамин D\n36 нг/мл"]
    AppointmentObj["appointment: Appointment\nПриём терапевта\n27.05.2026 09:30"]
    InstitutionObj["institution: MedicalInstitution\nГородская поликлиника №4"]
    EpicrisisObj["epicrisis: Epicrisis\nВыписной эпикриз\n14.03.2026"]
    RecipeObj["recipe: Prescription\nВитамин D3\nАктивен"]

    PatientObj --> TestObj
    PatientObj --> AppointmentObj
    AppointmentObj --> InstitutionObj
    PatientObj --> EpicrisisObj
    PatientObj --> RecipeObj
```

## 14. Диаграмма потока данных

```mermaid
flowchart TD
    User["Пациент или врач"] --> UI["Веб-интерфейс"]
    UI --> Auth["Авторизация"]
    Auth --> DB["База данных"]
    UI --> Query["Запрос медицинских данных"]
    Query --> DB
    DB --> Transform["Подготовка данных"]
    Transform --> Charts["Графики анализов"]
    Transform --> Documents["Документы и эпикризы"]
    Transform --> Articles["Рекомендованные статьи"]
    Charts --> UI
    Documents --> UI
    Articles --> UI
    UI --> User
```
