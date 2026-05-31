const db = {
  patient: {
    id: 1,
    name: "Иванов Иван Иванович",
    birthDate: "12.04.1985",
    policy: "1234 5678 9012 3456",
    nextCheckup: "15.06.2026",
  },
  doctors: [
    { id: 1, name: "Петрова Анна Сергеевна", specialty: "Терапевт", level: "высшая категория" },
    { id: 2, name: "Смирнов Олег Игоревич", specialty: "Кардиолог", level: "первая категория" },
    { id: 3, name: "Орлова Мария Денисовна", specialty: "Эндокринолог", level: "кандидат медицинских наук" },
    { id: 4, name: "Кузнецов Андрей Павлович", specialty: "Клинический фармаколог", level: "экспертный консультант" },
  ],
  tests: {
    hemoglobin: metric("Гемоглобин", "г/л", [130, 170], [142, 139, 128, 133, 136], "Обратить внимание на анемический профиль и ферритин.", "Белковые продукты, железосодержащие продукты; чай и кофе лучше не совмещать с приёмом пищи, богатой железом.", "Препараты железа и фолаты только после подтверждения дефицита и назначения врача."),
    ferritin: metric("Ферритин", "нг/мл", [30, 300], [42, 35, 28, 24, 22], "Возможны сниженные запасы железа. Рекомендуется консультация терапевта или гематолога.", "Добавить источники железа и витамина C; ограничить бесконтрольные диеты.", "Железо принимать только после назначения, с контролем ферритина и ОАК."),
    glucose: metric("Глюкоза", "ммоль/л", [3.9, 5.5], [4.8, 5.1, 5.7, 5.3, 5.9], "Есть эпизоды повышения. Желательна консультация эндокринолога и контроль HbA1c.", "Снизить частоту сладких напитков, быстрых углеводов, больших ночных перекусов.", "Сахароснижающие препараты не начинать самостоятельно."),
    hba1c: metric("HbA1c", "%", [4.0, 5.7], [5.4, 5.5, 5.8, 5.9, 6.0], "Показатель выше целевого диапазона. Нужно обсудить риск предиабета.", "Регулярные приёмы пищи, контроль порций, клетчатка, умеренная физическая активность.", "Лекарственные назначения только после очного или дистанционного решения врача."),
    cholesterol: metric("Общий холестерин", "ммоль/л", [0, 5.2], [5.8, 5.6, 5.4, 5.1, 5.6], "Повышение требует оценки липидного профиля и сердечно-сосудистого риска.", "Ограничить трансжиры, избыток насыщенных жиров; добавить рыбу, овощи, цельнозерновые.", "Статины и другие гиполипидемические препараты назначаются врачом."),
    ldl: metric("ЛПНП", "ммоль/л", [0, 3.0], [3.8, 3.6, 3.4, 3.2, 3.5], "ЛПНП выше оптимального уровня. Рекомендуется консультация кардиолога.", "Средиземноморский тип питания, меньше переработанного мяса и фастфуда.", "Омега-3 и препараты для липидов обсуждать с врачом."),
    vitaminD: metric("Витамин D", "нг/мл", [30, 60], [22, 24, 28, 33, 26], "Снова ниже оптимального диапазона. Обсудить коррекцию с врачом.", "Рыба, яйца, обогащённые продукты; учитывать сезонность и солнце.", "Витамин D принимать в дозировке, назначенной врачом, с повторным контролем."),
    tsh: metric("ТТГ", "мМЕ/л", [0.4, 4.0], [2.1, 2.6, 3.9, 4.4, 4.8], "ТТГ выше референса. Желательна консультация эндокринолога.", "Йодированная соль допустима при отсутствии противопоказаний; избегать самостоятельного йода при узлах ЩЖ.", "Левотироксин и йодсодержащие препараты не принимать без врача."),
    alt: metric("АЛТ", "Ед/л", [0, 41], [28, 34, 45, 50, 44], "Печёночный фермент повышен. Нужна оценка лекарств, алкоголя, питания и УЗИ по назначению.", "Ограничить алкоголь, избыток жирной пищи, бесконтрольные добавки.", "Гепатопротекторы не выбирать самостоятельно."),
    creatinine: metric("Креатинин", "мкмоль/л", [62, 115], [88, 92, 118, 121, 116], "Пограничное повышение. Обсудить функцию почек и расчёт СКФ.", "Контроль воды, соли и белка по рекомендации врача.", "НПВС и нефротоксичные препараты принимать только по назначению."),
    crp: metric("С-реактивный белок", "мг/л", [0, 5], [2, 4, 9, 7, 3], "Были признаки воспаления. При симптомах нужна консультация врача.", "Питание не лечит острое воспаление; важно найти причину.", "Антибиотики не принимать без назначения."),
    b12: metric("Витамин B12", "пг/мл", [200, 900], [410, 360, 280, 230, 190], "B12 ниже референса. Рекомендуется уточнить причину дефицита.", "Источники: мясо, рыба, яйца, молочные продукты; при веганском питании нужен план контроля.", "Форму B12 и схему коррекции выбирает врач."),
  },
  institutions: [
    { id: 1, name: "Городская поликлиника №4", type: "Государственная", address: "ул. Центральная, 18" },
    { id: 2, name: "Клиника профилактической медицины", type: "Частная", address: "пр. Науки, 7" },
    { id: 3, name: "Диагностический центр сердца", type: "Смешанная", address: "ул. Медиков, 12" },
  ],
  services: [
    { id: 1, title: "Приём терапевта", institutionId: 1, doctorId: 1, payment: "ОМС", price: 0, slots: ["03.06.2026 09:30", "04.06.2026 12:00"] },
    { id: 2, title: "Консультация кардиолога", institutionId: 3, doctorId: 2, payment: "Платно", price: 2500, slots: ["03.06.2026 16:00", "05.06.2026 11:30"] },
    { id: 3, title: "Консультация эндокринолога", institutionId: 2, doctorId: 3, payment: "Платно", price: 2200, slots: ["06.06.2026 10:15", "08.06.2026 14:45"] },
    { id: 4, title: "Общий анализ крови", institutionId: 1, doctorId: 1, payment: "ОМС", price: 0, slots: ["02.06.2026 08:00", "03.06.2026 08:20"] },
  ],
  appointments: [
    { service: "Приём терапевта", date: "03.06.2026 09:30", institution: "Городская поликлиника №4", status: "Запланировано" },
  ],
  visits: [
    { date: "14.03.2026", institution: "Городская клиническая больница №2", department: "Кардиологическое отделение", reason: "Плановое обследование после жалоб на перебои сердечного ритма", result: "Состояние стабильное, рекомендовано наблюдение у кардиолога" },
    { date: "18.05.2026", institution: "Клиника профилактической медицины", department: "Отделение диспансеризации", reason: "Плановая диспансеризация", result: "Рекомендован контроль липидного профиля через 6 месяцев" },
  ],
  epicrises: [
    {
      title: "Выписной эпикриз из кардиологического отделения",
      date: "14.03.2026",
      institution: "Городская клиническая больница №2",
      diagnosis: "Функциональные нарушения ритма сердца без признаков острой патологии",
      admission: "10.03.2026",
      discharge: "14.03.2026",
      complaints: "Периодическое сердцебиение, слабость после нагрузки.",
      studies: "ЭКГ, общий анализ крови, биохимический анализ крови, УЗИ сердца.",
      treatment: "Наблюдение, коррекция режима сна, контроль давления, консультация кардиолога.",
      recommendations: "Повторный приём кардиолога, контроль холестерина, умеренная физическая активность.",
    },
  ],
  recipes: [
    {
      name: "Витамин D3",
      dosage: "по назначению врача",
      status: "Активен",
      until: "20.06.2026",
      activeSubstance: "Колекальциферол",
      generics: ["Аквадетрим", "Вигантол", "Колекальциферол"],
      purchases: [
        { date: "21.05.2026", pharmacy: "Аптека №12, ул. Центральная, 4", product: "Витамин D3 2000 МЕ", price: "14.50 BYN" },
      ],
    },
    {
      name: "Магний",
      dosage: "вечером после еды",
      status: "Завершён",
      until: "01.04.2026",
      activeSubstance: "Магния цитрат",
      generics: ["Магний B6", "Магнерот", "Магния цитрат"],
      purchases: [
        { date: "02.03.2026", pharmacy: "Аптека Здоровье, пр. Науки, 9", product: "Магний B6", price: "22.10 BYN" },
      ],
    },
  ],
  diary: [
    { date: "29.05.2026 08:10", author: "Пациент", type: "АД", value: "128/82, пульс 74", note: "Самочувствие удовлетворительное" },
    { date: "29.05.2026 21:20", author: "Пациент", type: "Глюкоза", value: "6.4 ммоль/л", note: "Через 2 часа после ужина" },
    { date: "30.05.2026 10:00", author: "Врач", type: "Комментарий", value: "Контроль питания", note: "Вести дневник сахара натощак и после еды 7 дней" },
  ],
  deviceReadings: [
    { date: "29.05.2026 07:50", device: "Тонометр", metric: "АД", value: "126/80", source: "ручной ввод" },
    { date: "29.05.2026 21:20", device: "Глюкометр", metric: "Глюкоза", value: "6.4 ммоль/л", source: "память прибора" },
  ],
  orders: [
    { date: "30.05.2026", doctor: "Петрова А.С.", type: "Анализы", title: "ОАК, ферритин, B12, HbA1c", status: "Назначено дистанционно" },
    { date: "30.05.2026", doctor: "Орлова М.Д.", type: "Препарат", title: "Коррекция витамина D после повторного контроля", status: "Требует подтверждения" },
  ],
  referrals: [
    { date: "30.05.2026", from: "Петрова А.С.", to: "Орлова М.Д.", reason: "Уточнить тактику при ТТГ и HbA1c", status: "Отправлено старшему специалисту" },
  ],
  patientQueue: [
    { day: "Понедельник", time: "09:00", patient: "Иванов Иван Иванович", reason: "Контроль HbA1c и дневника глюкозы", format: "очно", status: "ожидает" },
    { day: "Понедельник", time: "09:40", patient: "Соколова Марина Игоревна", reason: "Повышенный ферритин, разбор анализов", format: "онлайн", status: "подтверждён" },
    { day: "Вторник", time: "11:20", patient: "Андреев Павел Олегович", reason: "Диспансеризация, липидный профиль", format: "очно", status: "ожидает" },
    { day: "Среда", time: "14:00", patient: "Кузьмина Елена Викторовна", reason: "Контроль АД и рецептов", format: "онлайн", status: "подтверждён" },
    { day: "Четверг", time: "10:30", patient: "Николаев Артём Сергеевич", reason: "Повторный ОАК после лечения", format: "очно", status: "перенос" },
    { day: "Пятница", time: "12:10", patient: "Морозова Анна Петровна", reason: "Консультация по ТТГ и витамину D", format: "очно", status: "ожидает" },
  ],
  doctorCalendar: [
    { date: "03.06.2026", weekday: "Среда", slots: ["09:00 Иванов И.И.", "10:00 Соколова М.И.", "13:30 окно для онлайн-приёма"] },
    { date: "04.06.2026", weekday: "Четверг", slots: ["08:30 обход", "10:30 Николаев А.С.", "15:00 консилиум"] },
    { date: "05.06.2026", weekday: "Пятница", slots: ["09:20 диспансеризация", "12:10 Морозова А.П.", "16:00 разбор анализов"] },
  ],
};

db.doctors.push(
  { id: 5, name: "Васильева Ирина Павловна", specialty: "Невролог", level: "высшая категория" },
  { id: 6, name: "Громов Денис Аркадьевич", specialty: "Гастроэнтеролог", level: "первая категория" },
  { id: 7, name: "Белова Наталья Юрьевна", specialty: "Нефролог", level: "кандидат медицинских наук" },
  { id: 8, name: "Лебедев Кирилл Максимович", specialty: "Пульмонолог", level: "высшая категория" },
  { id: 9, name: "Романова Светлана Олеговна", specialty: "Гинеколог", level: "первая категория" },
  { id: 10, name: "Фёдоров Максим Сергеевич", specialty: "Уролог", level: "первая категория" },
  { id: 11, name: "Назарова Ольга Андреевна", specialty: "Гематолог", level: "экспертный консультант" },
  { id: 12, name: "Тихонов Артём Викторович", specialty: "Диетолог", level: "нутрициологический профиль" },
);

db.institutions.push(
  { id: 4, name: "Республиканский эндокринологический центр", type: "Государственная", address: "ул. Медицинская, 24" },
  { id: 5, name: "Центр восстановительной медицины", type: "Частная", address: "пр. Победы, 31" },
  { id: 6, name: "Клиника семейного здоровья", type: "Смешанная", address: "ул. Парковая, 6" },
);

db.services.push(
  { id: 5, title: "Консультация невролога", institutionId: 6, doctorId: 5, payment: "Платно", price: 2100, slots: ["04.06.2026 15:30", "09.06.2026 10:00"] },
  { id: 6, title: "Консультация гастроэнтеролога", institutionId: 5, doctorId: 6, payment: "Платно", price: 2300, slots: ["05.06.2026 09:00", "10.06.2026 13:30"] },
  { id: 7, title: "Консультация нефролога", institutionId: 4, doctorId: 7, payment: "ОМС", price: 0, slots: ["06.06.2026 12:20", "11.06.2026 08:40"] },
  { id: 8, title: "Консультация пульмонолога", institutionId: 1, doctorId: 8, payment: "ОМС", price: 0, slots: ["06.06.2026 16:00", "12.06.2026 11:00"] },
  { id: 9, title: "Консультация гинеколога", institutionId: 6, doctorId: 9, payment: "ОМС", price: 0, slots: ["07.06.2026 10:30", "13.06.2026 15:10"] },
  { id: 10, title: "Консультация уролога", institutionId: 3, doctorId: 10, payment: "Платно", price: 1900, slots: ["08.06.2026 09:40", "14.06.2026 12:30"] },
  { id: 11, title: "Консультация гематолога", institutionId: 4, doctorId: 11, payment: "Платно", price: 2600, slots: ["09.06.2026 17:00", "15.06.2026 10:45"] },
  { id: 12, title: "План питания по анализам", institutionId: 5, doctorId: 12, payment: "Платно", price: 1700, slots: ["10.06.2026 18:00", "16.06.2026 13:00"] },
  { id: 13, title: "Биохимический анализ крови", institutionId: 1, doctorId: 1, payment: "ОМС", price: 0, slots: ["04.06.2026 08:10", "05.06.2026 08:10"] },
  { id: 14, title: "Липидный профиль", institutionId: 3, doctorId: 2, payment: "Платно", price: 480, slots: ["04.06.2026 08:50", "06.06.2026 08:30"] },
);

db.patients = [
  patientRecord(1, "Иванов Иван Иванович", "12.04.1985", "1234 5678 9012 3456", "мужской", "Контроль HbA1c, липидного профиля и ферритина", "средний", 0),
  patientRecord(2, "Соколова Марина Игоревна", "03.09.1992", "2234 5678 9012 3456", "женский", "Сниженный ферритин, слабость, выпадение волос", "повышенный", 1),
  patientRecord(3, "Андреев Павел Олегович", "21.02.1978", "3234 5678 9012 3456", "мужской", "Диспансеризация, холестерин, давление", "высокий", 2),
  patientRecord(4, "Кузьмина Елена Викторовна", "17.11.1969", "4234 5678 9012 3456", "женский", "Контроль АД и функции почек", "высокий", 3),
  patientRecord(5, "Николаев Артём Сергеевич", "08.07.2001", "5234 5678 9012 3456", "мужской", "Повторный ОАК после инфекции", "низкий", 4),
  patientRecord(6, "Морозова Анна Петровна", "30.01.1988", "6234 5678 9012 3456", "женский", "ТТГ, витамин D, профилактический осмотр", "средний", 5),
  patientRecord(7, "Ларионов Михаил Денисович", "14.05.1958", "7234 5678 9012 3456", "мужской", "Ишемический риск, контроль рецептов", "высокий", 6),
  patientRecord(8, "Гусева Полина Романовна", "26.10.2004", "8234 5678 9012 3456", "женский", "B12, питание, дневник самочувствия", "средний", 7),
  patientRecord(9, "Терехов Сергей Владимирович", "02.03.1982", "9234 5678 9012 3456", "мужской", "АЛТ, лекарственная безопасность", "повышенный", 8),
  patientRecord(10, "Волкова Дарья Александровна", "19.06.1997", "1034 5678 9012 3456", "женский", "Планирование обследований, женское здоровье", "низкий", 9),
  patientRecord(11, "Орлов Константин Ильич", "11.12.1949", "1134 5678 9012 3456", "мужской", "Почки, давление, полипрагмазия", "высокий", 10),
  patientRecord(12, "Мельникова Ирина Сергеевна", "25.08.1975", "1234 6678 9012 3456", "женский", "Гастроэнтерология, дефициты, питание", "средний", 11),
];

db.patientQueue = db.patients.map((patient, index) => ({
  day: ["Понедельник", "Понедельник", "Вторник", "Вторник", "Среда", "Среда", "Четверг", "Четверг", "Пятница", "Пятница", "Суббота", "Суббота"][index],
  time: ["09:00", "09:40", "10:20", "11:00", "12:00", "12:40", "14:00", "14:40", "15:20", "16:00", "10:00", "10:40"][index],
  patientId: patient.id,
  patient: patient.name,
  reason: patient.problem,
  format: index % 3 === 0 ? "онлайн" : "очно",
  status: index % 5 === 0 ? "перенос" : index % 2 === 0 ? "ожидает" : "подтверждён",
}));

db.doctorCalendar = [
  { date: "03.06.2026", weekday: "Среда", slots: ["09:00 Иванов И.И.", "09:40 Соколова М.И.", "10:20 окно для записи", "12:00 консилиум"] },
  { date: "04.06.2026", weekday: "Четверг", slots: ["08:30 обход", "10:30 Андреев П.О.", "12:10 Кузьмина Е.В.", "15:00 онлайн-приём"] },
  { date: "05.06.2026", weekday: "Пятница", slots: ["09:20 Николаев А.С.", "12:10 Морозова А.П.", "14:30 Ларионов М.Д.", "16:00 разбор анализов"] },
  { date: "06.06.2026", weekday: "Суббота", slots: ["10:00 Гусева П.Р.", "10:40 Терехов С.В.", "11:20 Волкова Д.А.", "12:00 Мельникова И.С."] },
  { date: "08.06.2026", weekday: "Понедельник", slots: ["09:00 повторный приём", "11:00 телемедицина", "13:30 направление к специалисту", "16:00 работа с рецептами"] },
  { date: "09.06.2026", weekday: "Вторник", slots: ["08:40 диспансеризация", "10:00 Орлов К.И.", "14:00 консультация нефролога", "17:00 консилиум"] },
];

const articles = [
  article("diet", "Питание при низком ферритине", "дефицит железа", "Белок, источники железа и витамин C помогают рациону, но препараты железа назначаются только врачом.", ["ferritin", "hemoglobin"], "https://www.msdmanuals.com/ru/home/blood-disorders/anemia/iron-deficiency-anemia"),
  article("diet", "Рацион при повышенной глюкозе", "глюкоза и HbA1c", "Материал о снижении быстрых углеводов, регулярности питания и дневнике сахара.", ["glucose", "hba1c"], "https://www.who.int/news-room/fact-sheets/detail/diabetes"),
  article("diet", "Липидный профиль и питание", "холестерин и ЛПНП", "Средиземноморский тип питания, клетчатка и ограничение трансжиров как часть профилактики.", ["cholesterol", "ldl"], "https://www.heart.org/en/health-topics/cholesterol/prevention-and-treatment-of-high-cholesterol"),
  article("vitamins", "Витамин D: когда нужен контроль", "низкий витамин D", "Почему важно контролировать уровень и не подбирать дозировку самостоятельно.", ["vitaminD"], "https://ods.od.nih.gov/factsheets/VitaminD-Consumer/"),
  article("vitamins", "B12 и неврологические симптомы", "дефицит B12", "Справочная статья о причинах дефицита и необходимости уточнения диагноза.", ["b12"], "https://ods.od.nih.gov/factsheets/VitaminB12-Consumer/"),
  article("heart", "Здоровье сердца и дневник давления", "артериальное давление", "Как домашний тонометр помогает врачу видеть динамику между визитами.", ["cholesterol", "ldl"], "https://www.cdc.gov/high-blood-pressure/about/index.html"),
  article("doctor", "Инновации в кардиологии", "для врачей", "Телемониторинг, носимые датчики и алгоритмы оценки риска помогают персонализировать наблюдение.", ["doctor"], "https://pubmed.ncbi.nlm.nih.gov/?term=remote+patient+monitoring+cardiology"),
  article("doctor", "ИИ в лучевой диагностике", "для врачей", "Системы поддержки решений помогают сортировать исследования и искать подозрительные зоны.", ["doctor"], "https://pubmed.ncbi.nlm.nih.gov/?term=artificial+intelligence+radiology+diagnosis"),
  article("doctor", "Разработки в эндокринологии", "для врачей", "Непрерывный мониторинг глюкозы и цифровые дневники повышают качество контроля.", ["doctor", "glucose"], "https://pubmed.ncbi.nlm.nih.gov/?term=continuous+glucose+monitoring+digital+health"),
  article("pharma", "Лекарственный справочник: действующее вещество и дженерики", "фармакология", "Демо-аналог электронного справочника: действующее вещество, аналоги, противопоказания и взаимодействия.", ["pharma"], "https://www.vidal.ru/drugs"),
  article("pharma", "Клиническая фармакология и безопасность", "фармакология", "Проверка взаимодействий, дублирования действующих веществ и рисков у пациентов с заболеваниями почек и печени.", ["pharma", "creatinine", "alt"], "https://grls.rosminzdrav.ru/Default.aspx"),
  article("doctor", "Интерактивный атлас: анатомия, физиология, патанатомия", "атлас врача", "Связь органов, функций и патологических процессов помогает объяснить, как одно заболевание запускает другое.", ["atlas"], "https://www.msdmanuals.com/professional"),
];

const state = {
  role: null,
  view: "summary",
  selectedMetric: "hemoglobin",
  selectedPatientId: 1,
};

const articleGrid = document.querySelector("#articleGrid");
const dashboard = document.querySelector("#dashboard");
const workspaceContent = document.querySelector("#workspaceContent");
const cabinetRole = document.querySelector("#cabinetRole");
const cabinetTitle = document.querySelector("#cabinetTitle");
const logoutButton = document.querySelector("#logoutButton");

function metric(title, unit, normal, values, attention, food, supplement) {
  return {
    title,
    unit,
    normal,
    values: values.map((value, index) => ({ date: ["10.01", "12.02", "18.03", "21.04", "29.05"][index], value })),
    attention,
    food,
    supplement,
  };
}

function patientRecord(id, name, birthDate, policy, sex, problem, risk, seed) {
  return {
    id,
    name,
    birthDate,
    policy,
    sex,
    problem,
    risk,
    nextCheckup: ["15.06.2026", "18.06.2026", "21.06.2026", "25.06.2026"][seed % 4],
    tests: makePatientTests(seed),
    appointments: [
      { service: "Первичный приём", date: `${String(3 + seed).padStart(2, "0")}.06.2026 ${seed % 2 ? "10:30" : "09:30"}`, institution: "Городская поликлиника №4", status: "Запланировано" },
    ],
    visits: [
      { date: "18.05.2026", institution: "Клиника профилактической медицины", department: "Диспансеризация", reason: problem, result: "Рекомендован контроль показателей и повторный приём" },
      { date: "12.04.2026", institution: "Городская поликлиника №4", department: "Терапевтическое отделение", reason: "Плановое наблюдение", result: "Состояние стабильное, карта обновлена" },
    ],
    epicrises: [
      {
        title: "Амбулаторная выписка по последнему обращению",
        date: "18.05.2026",
        institution: "Клиника профилактической медицины",
        diagnosis: problem,
        admission: "18.05.2026",
        discharge: "18.05.2026",
        complaints: seed % 2 ? "Слабость, снижение работоспособности, вопросы по питанию." : "Периодические жалобы, требующие динамического контроля.",
        studies: "ОАК, биохимия крови, ЭКГ, оценка дневника пациента.",
        treatment: "Коррекция наблюдения, контроль анализов, рекомендации по образу жизни.",
        recommendations: "Повторная консультация профильного врача и контроль отклонённых показателей.",
      },
    ],
    recipes: [
      {
        name: seed % 2 ? "Витамин D3" : "Препарат по профилю наблюдения",
        dosage: "по назначению врача",
        status: seed % 3 === 0 ? "Завершён" : "Активен",
        until: "20.06.2026",
        activeSubstance: seed % 2 ? "Колекальциферол" : "подбирается врачом",
        generics: seed % 2 ? ["Аквадетрим", "Вигантол", "Колекальциферол"] : ["оригинальный препарат", "дженерик 1", "дженерик 2"],
        purchases: [
          { date: "21.05.2026", pharmacy: "Аптека №12, ул. Центральная, 4", product: seed % 2 ? "Витамин D3 2000 МЕ" : "Препарат из рецепта", price: `${14 + seed}.50 BYN` },
        ],
      },
    ],
    diary: [
      { date: "29.05.2026 08:10", author: "Пациент", type: "АД", value: `${122 + seed}/${76 + (seed % 8)}, пульс ${68 + seed}`, note: "Утренняя запись перед завтраком" },
      { date: "29.05.2026 21:20", author: "Пациент", type: "Самочувствие", value: seed % 2 ? "усталость 4/10" : "без выраженных жалоб", note: problem },
      { date: "30.05.2026 10:00", author: "Врач", type: "Комментарий", value: "План наблюдения", note: "Вести дневник и принести результаты на повторный приём" },
    ],
    deviceReadings: [
      { date: "29.05.2026 07:50", device: "Тонометр", metric: "АД", value: `${124 + seed}/${78 + (seed % 6)}`, source: "ручной ввод" },
      { date: "29.05.2026 21:20", device: "Глюкометр", metric: "Глюкоза", value: `${(5.1 + seed * 0.12).toFixed(1)} ммоль/л`, source: "память прибора" },
    ],
    orders: [
      { date: "30.05.2026", doctor: "Петрова А.С.", type: "Анализы", title: seed % 2 ? "ОАК, ферритин, B12" : "Биохимия, липидный профиль, HbA1c", status: "Назначено дистанционно" },
    ],
  };
}

function makePatientTests(seed) {
  const shift = (value, step = 1) => Number((value + seed * step).toFixed(1));
  return {
    hemoglobin: metric("Гемоглобин", "г/л", [130, 170], [142, 139, shift(128, 0.8), shift(133, 0.7), shift(136, 0.6)], "Обратить внимание на анемический профиль и ферритин.", "Белковые продукты, железосодержащие продукты; чай и кофе лучше не совмещать с приёмом пищи, богатой железом.", "Препараты железа и фолаты только после подтверждения дефицита и назначения врача."),
    ferritin: metric("Ферритин", "нг/мл", [30, 300], [42, 35, shift(28, -0.4), shift(24, -0.2), shift(22, 0.9)], "Возможны сниженные запасы железа. Рекомендуется консультация терапевта или гематолога.", "Добавить источники железа и витамина C; ограничить бесконтрольные диеты.", "Железо принимать только после назначения, с контролем ферритина и ОАК."),
    glucose: metric("Глюкоза", "ммоль/л", [3.9, 5.5], [4.8, 5.1, shift(5.7, 0.04), shift(5.3, 0.05), shift(5.9, 0.07)], "Есть эпизоды повышения. Желательна консультация эндокринолога и контроль HbA1c.", "Снизить частоту сладких напитков, быстрых углеводов, больших ночных перекусов.", "Сахароснижающие препараты не начинать самостоятельно."),
    hba1c: metric("HbA1c", "%", [4.0, 5.7], [5.4, 5.5, shift(5.8, 0.03), shift(5.9, 0.03), shift(6.0, 0.02)], "Показатель выше целевого диапазона. Нужно обсудить риск предиабета.", "Регулярные приёмы пищи, контроль порций, клетчатка, умеренная физическая активность.", "Лекарственные назначения только после очного или дистанционного решения врача."),
    cholesterol: metric("Общий холестерин", "ммоль/л", [0, 5.2], [5.8, 5.6, shift(5.4, 0.03), 5.1, shift(5.6, 0.04)], "Повышение требует оценки липидного профиля и сердечно-сосудистого риска.", "Ограничить трансжиры, избыток насыщенных жиров; добавить рыбу, овощи, цельнозерновые.", "Статины и другие гиполипидемические препараты назначаются врачом."),
    ldl: metric("ЛПНП", "ммоль/л", [0, 3.0], [3.8, 3.6, shift(3.4, 0.04), shift(3.2, 0.02), shift(3.5, 0.03)], "ЛПНП выше оптимального уровня. Рекомендуется консультация кардиолога.", "Средиземноморский тип питания, меньше переработанного мяса и фастфуда.", "Омега-3 и препараты для липидов обсуждать с врачом."),
    vitaminD: metric("Витамин D", "нг/мл", [30, 60], [22, 24, shift(28, 0.4), 33, shift(26, 0.5)], "Снова ниже оптимального диапазона. Обсудить коррекцию с врачом.", "Рыба, яйца, обогащённые продукты; учитывать сезонность и солнце.", "Витамин D принимать в дозировке, назначенной врачом, с повторным контролем."),
    tsh: metric("ТТГ", "мМЕ/л", [0.4, 4.0], [2.1, 2.6, shift(3.9, 0.03), shift(4.4, 0.02), shift(4.8, 0.01)], "ТТГ выше референса. Желательна консультация эндокринолога.", "Йодированная соль допустима при отсутствии противопоказаний; избегать самостоятельного йода при узлах ЩЖ.", "Левотироксин и йодсодержащие препараты не принимать без врача."),
    alt: metric("АЛТ", "Ед/л", [0, 41], [28, 34, shift(45, 0.6), shift(50, 0.5), shift(44, 0.4)], "Печёночный фермент повышен. Нужна оценка лекарств, алкоголя, питания и УЗИ по назначению.", "Ограничить алкоголь, избыток жирной пищи, бесконтрольные добавки.", "Гепатопротекторы не выбирать самостоятельно."),
    creatinine: metric("Креатинин", "мкмоль/л", [62, 115], [88, 92, shift(118, 0.5), shift(121, 0.4), shift(116, 0.3)], "Пограничное повышение. Обсудить функцию почек и расчёт СКФ.", "Контроль воды, соли и белка по рекомендации врача.", "НПВС и нефротоксичные препараты принимать только по назначению."),
    crp: metric("С-реактивный белок", "мг/л", [0, 5], [2, 4, shift(9, -0.2), shift(7, -0.1), 3], "Были признаки воспаления. При симптомах нужна консультация врача.", "Питание не лечит острое воспаление; важно найти причину.", "Антибиотики не принимать без назначения."),
    b12: metric("Витамин B12", "пг/мл", [200, 900], [410, 360, shift(280, -2), shift(230, -1), shift(190, 3)], "B12 ниже референса. Рекомендуется уточнить причину дефицита.", "Источники: мясо, рыба, яйца, молочные продукты; при веганском питании нужен план контроля.", "Форму B12 и схему коррекции выбирает врач."),
  };
}

function selectedPatient() {
  return db.patients.find((patient) => patient.id === state.selectedPatientId) || db.patients[0];
}

function selectedTests() {
  return selectedPatient().tests || db.tests;
}

function article(topic, title, request, text, tags, source) {
  return { topic, title, request: `актуально: ${request}`, text, source, tags };
}

function renderArticles(topic = "all", target = articleGrid, relatedMetric = null) {
  const filtered = articles.filter((item) => {
    const matchesTopic = topic === "all" || item.topic === topic;
    const matchesMetric = !relatedMetric || item.tags.includes(relatedMetric);
    const doctorOnly = item.topic === "doctor" || item.topic === "pharma";
    return matchesTopic && matchesMetric && (state.role === "doctor" || !doctorOnly || target === articleGrid);
  });

  target.innerHTML = filtered.map((item) => `
    <article class="article-card">
      <span>${item.request}</span>
      <h3>${item.title}</h3>
      <p>${item.text}</p>
      <div class="link-row">
        <button class="text-button" data-article-title="${item.title}">Подробнее</button>
        <a href="${item.source}" target="_blank" rel="noreferrer">Открыть источник</a>
      </div>
    </article>
  `).join("");
  target.querySelectorAll("[data-article-title]").forEach((button) => {
    button.addEventListener("click", () => renderArticleDetails(button.dataset.articleTitle));
  });
}

function renderArticleDetails(title) {
  const item = articles.find((articleItem) => articleItem.title === title);
  if (!item) return;
  const detailMarkup = `
    <article class="article-detail">
      <span>${item.request}</span>
      <h3>${item.title}</h3>
      <p>${item.text}</p>
      <p>
        В учебном проекте эта статья используется как карточка навигации: пациент получает
        понятную памятку, а врач может перейти к внешнему справочному материалу или научной базе.
        Медицинские решения по препаратам, БАДам, витаминам и ограничениям питания принимает врач.
      </p>
      <div class="link-row">
        <a class="primary-link" href="${item.source}" target="_blank" rel="noreferrer">Перейти на внешний ресурс</a>
        <button class="secondary-button" data-back-to-articles>Вернуться к ленте</button>
      </div>
    </article>
  `;
  if (!state.role) {
    articleGrid.innerHTML = detailMarkup;
    articleGrid.querySelector("[data-back-to-articles]").addEventListener("click", () => renderArticles());
    document.querySelector("#articles").scrollIntoView({ behavior: "smooth" });
    return;
  }
  workspaceContent.innerHTML = detailMarkup;
  state.view = "articles";
  updateSidebar();
  workspaceContent.querySelector("[data-back-to-articles]").addEventListener("click", renderPatientArticles);
}

function login(role) {
  state.role = role;
  state.view = "summary";
  dashboard.hidden = false;
  logoutButton.hidden = false;
  const roleMeta = {
    patient: {
      label: "Кабинет пациента",
      title: `${selectedPatient().name}, ваши медицинские данные`,
    },
    doctor: {
      label: "Кабинет врача",
      title: "Рабочее место врача: назначения, справочники, атлас и консультации",
    },
    admin: {
      label: "Кабинет администратора",
      title: "Управление пользователями, справочниками, расписанием и лабораторными артефактами",
    },
  };
  cabinetRole.textContent = roleMeta[role].label;
  cabinetTitle.textContent = roleMeta[role].title;
  setRoleMenu(role);
  dashboard.scrollIntoView({ behavior: "smooth" });
  updateSidebar();
  renderWorkspace();
}

function setRoleMenu(role) {
  const sidebar = document.querySelector("#sidebar");
  sidebar.querySelectorAll("[data-doctor-only]").forEach((item) => item.remove());
  sidebar.querySelectorAll("[data-admin-only]").forEach((item) => item.remove());
  const devicesButton = sidebar.querySelector('[data-view="devices"]');
  if (devicesButton) devicesButton.hidden = role !== "patient";
  if (role === "admin") {
    sidebar.insertAdjacentHTML("beforeend", `
      <button class="sidebar__item" data-view="adminUsers" data-admin-only="true">Пользователи и роли</button>
      <button class="sidebar__item" data-view="adminCatalogs" data-admin-only="true">Учреждения и услуги</button>
      <button class="sidebar__item" data-view="adminTraceability" data-admin-only="true">Трассировка требований</button>
    `);
    sidebar.querySelectorAll(".sidebar__item").forEach(bindSidebarButton);
    return;
  }
  if (role !== "doctor") return;
  sidebar.insertAdjacentHTML("beforeend", `
    <button class="sidebar__item" data-view="doctorPatients" data-doctor-only="true">Пациенты по дням</button>
    <button class="sidebar__item" data-view="doctorSchedule" data-doctor-only="true">Календарь приёмов</button>
    <button class="sidebar__item" data-view="doctorKnowledge" data-doctor-only="true">Справочники и атлас</button>
    <button class="sidebar__item" data-view="doctorReferral" data-doctor-only="true">Консилиум</button>
  `);
  sidebar.querySelectorAll(".sidebar__item").forEach(bindSidebarButton);
}

function logout() {
  state.role = null;
  dashboard.hidden = true;
  logoutButton.hidden = true;
  document.querySelector("#home").scrollIntoView({ behavior: "smooth" });
}

function updateSidebar() {
  document.querySelectorAll(".sidebar__item").forEach((button) => {
    button.classList.toggle("is-active", button.dataset.view === state.view);
  });
}

function renderWorkspace() {
  const renderers = {
    summary: state.role === "doctor" ? renderDoctorSummary : renderPatientSummary,
    tests: renderPatientTests,
    diary: renderDiary,
    devices: renderDevices,
    orders: state.role === "doctor" ? renderDoctorOrders : renderOrders,
    booking: renderBooking,
    visits: renderVisits,
    documents: renderEpicrises,
    recipes: renderRecipes,
    articles: renderPatientArticles,
    documentation: renderDocumentation,
    doctorPatients: renderDoctorPatients,
    doctorSchedule: renderDoctorSchedule,
    doctorKnowledge: renderDoctorKnowledge,
    doctorReferral: renderDoctorReferral,
    adminUsers: renderAdminUsers,
    adminCatalogs: renderAdminCatalogs,
    adminTraceability: renderAdminTraceability,
  };
  if (state.role === "admin" && state.view === "summary") {
    renderAdminSummary();
  } else {
    (renderers[state.view] || renderers.summary)();
  }
  if (state.role === "doctor" && !["doctorPatients", "doctorSchedule", "doctorKnowledge", "documentation"].includes(state.view)) {
    prependDoctorPatientSelector();
  }
}

function prependDoctorPatientSelector() {
  const patient = selectedPatient();
  workspaceContent.insertAdjacentHTML("afterbegin", `
    <section class="patient-context">
      <div>
        <span>Открыта карта пациента</span>
        <h3>${patient.name}</h3>
        <p>${patient.birthDate} · ${patient.sex} · полис ${patient.policy} · риск: ${patient.risk}</p>
      </div>
      <label>
        Выбрать пациента
        <select id="doctorPatientSelect">
          ${db.patients.map((item) => `<option value="${item.id}" ${item.id === state.selectedPatientId ? "selected" : ""}>${item.name} · ${item.problem}</option>`).join("")}
        </select>
      </label>
    </section>
  `);
  document.querySelector("#doctorPatientSelect").addEventListener("change", (event) => {
    state.selectedPatientId = Number(event.target.value);
    state.selectedMetric = "hemoglobin";
    renderWorkspace();
  });
}

function renderPatientSummary() {
  const patient = selectedPatient();
  const risks = getAllMetricAlerts().filter((item) => item.level !== "normal");
  workspaceContent.innerHTML = `
    <div class="metric-grid">
      <article class="metric-card"><span>Показателей под наблюдением</span><strong>${risks.length}</strong></article>
      <article class="metric-card"><span>Дневник здоровья</span><strong>${patient.diary.length}</strong></article>
      <article class="metric-card"><span>Домашние приборы</span><strong>${patient.deviceReadings.length}</strong></article>
    </div>
    <div class="notice">
      <strong>Важно:</strong> система подсвечивает показатели и предлагает вопросы к врачу. Это не диагноз и не назначение лечения.
    </div>
    <h3>На что обратить внимание</h3>
    <div class="document-grid">${risks.slice(0, 6).map(renderAlertCard).join("")}</div>
  `;
}

function renderDoctorSummary() {
  const patient = selectedPatient();
  workspaceContent.innerHTML = `
    <div class="metric-grid">
      <article class="metric-card"><span>Пациентов в базе</span><strong>${db.patients.length}</strong></article>
      <article class="metric-card"><span>Дистанционные назначения</span><strong>${patient.orders.length}</strong></article>
      <article class="metric-card"><span>Запросы консилиума</span><strong>${db.referrals.length}</strong></article>
    </div>
    <div class="booking-layout">
      <article class="document-card">
        <span>Выбранный пациент</span>
        <h3>${patient.name}</h3>
        <p>${patient.problem}. Открыта карта: анализы, дневник, рецепты, покупки препаратов и выписки.</p>
        <button class="primary-button" data-open-view="tests">Открыть анализы</button>
      </article>
      <article class="document-card">
        <span>Расписание</span>
        <h3>Пациенты по дням и календарь</h3>
        <p>Список пациентов на приём, формат визита, статус и ближайшие окна расписания врача.</p>
        <button class="secondary-button" data-open-view="doctorPatients">Открыть список</button>
      </article>
      <article class="document-card">
        <span>Клиническая поддержка</span>
        <h3>Справочник, фармакология, атлас</h3>
        <p>Демо-раздел для врачебных статей, лекарственного справочника и патофизиологических подсказок.</p>
        <button class="secondary-button" data-open-view="doctorKnowledge">Открыть справочники</button>
      </article>
    </div>
    <h3>Карта выбранного пациента</h3>
    <div class="patient-map-grid">
      <button data-open-view="tests"><strong>Анализы</strong><span>${Object.keys(patient.tests).length} показателей, графики и риски</span></button>
      <button data-open-view="diary"><strong>Дневник</strong><span>${patient.diary.length} записей пациента и врача</span></button>
      <button data-open-view="orders"><strong>Назначения</strong><span>${patient.orders.length} дистанционных назначений</span></button>
      <button data-open-view="booking"><strong>Записать</strong><span>к любому врачу или на процедуру</span></button>
      <button data-open-view="documents"><strong>Эпикризы</strong><span>${patient.epicrises.length} выписок и амбулаторных записей</span></button>
      <button data-open-view="recipes"><strong>Рецепты</strong><span>${patient.recipes.length} рецептов, покупки и дженерики</span></button>
    </div>
  `;
  bindOpenViewButtons();
}

function renderDoctorPatients() {
  const days = [...new Set(db.patientQueue.map((item) => item.day))];
  workspaceContent.innerHTML = `
    <div class="select-row">
      <label>
        День приёма
        <select id="doctorDaySelect">
          <option value="all">Все дни</option>
          ${days.map((day) => `<option>${day}</option>`).join("")}
        </select>
      </label>
      <label>
        Поиск пациента
        <input id="patientSearch" type="search" placeholder="ФИО, проблема, риск" />
      </label>
      <button class="secondary-button" data-open-view="doctorSchedule">Открыть календарь</button>
    </div>
    <div class="metric-grid">
      <article class="metric-card"><span>Всего пациентов</span><strong>${db.patients.length}</strong></article>
      <article class="metric-card"><span>Высокий риск</span><strong>${db.patients.filter((item) => item.risk === "высокий").length}</strong></article>
      <article class="metric-card"><span>Онлайн-приёмы</span><strong>${db.patientQueue.filter((item) => item.format === "онлайн").length}</strong></article>
    </div>
    <div class="document-grid document-grid--wide" id="doctorPatientList"></div>
  `;
  document.querySelector("#doctorDaySelect").addEventListener("change", renderDoctorPatientList);
  document.querySelector("#patientSearch").addEventListener("input", renderDoctorPatientList);
  bindOpenViewButtons();
  renderDoctorPatientList();
}

function renderDoctorPatientList() {
  const selectedDay = document.querySelector("#doctorDaySelect").value;
  const query = document.querySelector("#patientSearch").value.trim().toLowerCase();
  const patients = db.patientQueue.filter((item) => {
    const patient = db.patients.find((record) => record.id === item.patientId);
    const matchesDay = selectedDay === "all" || item.day === selectedDay;
    const searchable = `${item.patient} ${item.reason} ${patient?.risk || ""}`.toLowerCase();
    return matchesDay && (!query || searchable.includes(query));
  });
  document.querySelector("#doctorPatientList").innerHTML = patients.map((item) => {
    const patient = db.patients.find((record) => record.id === item.patientId);
    return `
    <article class="document-card patient-row">
      <div>
        <span>${item.day} · ${item.time} · ${item.format}</span>
        <h3>${item.patient}</h3>
        <p>${item.reason}</p>
        <p><strong>Дата рождения:</strong> ${patient.birthDate}; <strong>риск:</strong> ${patient.risk}; <strong>следующая диспансеризация:</strong> ${patient.nextCheckup}</p>
      </div>
      <div class="patient-row__actions">
        <span class="status ${item.status === "перенос" ? "status--warning" : ""}">${item.status}</span>
        <button class="secondary-button" data-select-patient="${item.patientId}" data-next-view="summary">Открыть карту</button>
        <button class="secondary-button" data-select-patient="${item.patientId}" data-next-view="booking">Записать</button>
      </div>
    </article>
  `;
  }).join("") || `<p class="section-text">На выбранный день пациентов нет.</p>`;
  bindPatientSelectionButtons();
}

function bindPatientSelectionButtons() {
  document.querySelectorAll("[data-select-patient]").forEach((button) => {
    button.addEventListener("click", () => {
      state.selectedPatientId = Number(button.dataset.selectPatient);
      state.selectedMetric = "hemoglobin";
      state.view = button.dataset.nextView || "summary";
      updateSidebar();
      renderWorkspace();
    });
  });
}

function renderDoctorSchedule() {
  workspaceContent.innerHTML = `
    <div class="calendar-grid">
      ${db.doctorCalendar.map((day) => `
        <article class="calendar-day">
          <span>${day.weekday}</span>
          <h3>${day.date}</h3>
          <ul>
            ${day.slots.map((slot) => `<li>${slot}</li>`).join("")}
          </ul>
        </article>
      `).join("")}
    </div>
    <div class="notice">
      <strong>Календарь врача:</strong> в реальной системе этот раздел синхронизируется с расписанием учреждения,
      онлайн-приёмами, свободными окнами и листом ожидания.
    </div>
  `;
}

function renderPatientTests() {
  const tests = selectedTests();
  if (!tests[state.selectedMetric]) state.selectedMetric = "hemoglobin";
  const metricData = tests[state.selectedMetric];
  const alert = getMetricAlert(state.selectedMetric, metricData);
  workspaceContent.innerHTML = `
    <div class="select-row">
      <label>
        Показатель
        <select id="metricSelect">
          ${Object.entries(tests).map(([key, item]) => `<option value="${key}" ${key === state.selectedMetric ? "selected" : ""}>${item.title}</option>`).join("")}
        </select>
      </label>
      <span class="${alert.className}">${alert.text}</span>
    </div>
    <div class="chart-grid">
      <section class="chart-panel">
        <h3>${metricData.title}, ${metricData.unit}</h3>
        <canvas id="analysisChart" width="760" height="320"></canvas>
      </section>
      <section class="chart-panel">
        <h3>Анализ уровня и рекомендации</h3>
        ${renderMetricRecommendation(state.selectedMetric, metricData)}
      </section>
    </div>
    <h3>Все показатели под контролем</h3>
    <div class="lab-grid">${Object.entries(tests).map(([key, item]) => renderLabRow(key, item)).join("")}</div>
  `;
  document.querySelector("#metricSelect").addEventListener("change", (event) => {
    state.selectedMetric = event.target.value;
    renderPatientTests();
  });
  document.querySelectorAll("[data-metric]").forEach((button) => {
    button.addEventListener("click", () => {
      state.selectedMetric = button.dataset.metric;
      renderPatientTests();
    });
  });
  drawChart(metricData);
}

function getAllMetricAlerts() {
  return Object.entries(selectedTests()).map(([key, item]) => ({ key, item, ...getMetricAlert(key, item) }));
}

function getMetricAlert(key, item) {
  const last = item.values.at(-1).value;
  const [min, max] = item.normal;
  if (last < min) return { level: "low", text: "Ниже референса", className: "status status--warning" };
  if (last > max) return { level: "high", text: "Выше референса", className: "status status--danger" };
  return { level: "normal", text: "В референсе", className: "status" };
}

function renderAlertCard(alert) {
  return `
    <article class="document-card">
      <span>${alert.item.title}: ${alert.text}</span>
      <h3>${alert.item.values.at(-1).value} ${alert.item.unit}</h3>
      <p>${alert.item.attention}</p>
      <button class="secondary-button" data-metric="${alert.key}">Открыть график</button>
    </article>
  `;
}

function renderLabRow(key, item) {
  const alert = getMetricAlert(key, item);
  return `
    <button class="lab-row" data-metric="${key}">
      <span>${item.title}</span>
      <strong>${item.values.at(-1).value} ${item.unit}</strong>
      <em class="${alert.className}">${alert.text}</em>
    </button>
  `;
}

function renderMetricRecommendation(key, item) {
  const related = articles.filter((articleItem) => articleItem.tags.includes(key)).slice(0, 3);
  return `
    <div class="recommendation-list">
      <li><strong>Обратиться к врачу:</strong><p>${item.attention}</p></li>
      <li><strong>Питание и ограничения:</strong><p>${item.food}</p></li>
      <li><strong>Добавки и препараты:</strong><p>${item.supplement}</p></li>
      <li><strong>Материалы по теме:</strong><p>${related.map((a) => a.title).join("; ") || "Нет специальных статей."}</p></li>
    </div>
  `;
}

function drawChart(metricData) {
  const canvas = document.querySelector("#analysisChart");
  const context = canvas.getContext("2d");
  const padding = 44;
  const width = canvas.width;
  const height = canvas.height;
  const values = metricData.values.map((item) => item.value);
  const minValue = Math.min(...values, metricData.normal[0]) * 0.9;
  const maxValue = Math.max(...values, metricData.normal[1]) * 1.1;
  context.clearRect(0, 0, width, height);
  context.strokeStyle = "#d8e4e8";
  context.lineWidth = 1;
  context.beginPath();
  context.moveTo(padding, padding);
  context.lineTo(padding, height - padding);
  context.lineTo(width - padding, height - padding);
  context.stroke();
  drawReferenceLine(context, metricData.normal[0], minValue, maxValue, width, height, padding);
  drawReferenceLine(context, metricData.normal[1], minValue, maxValue, width, height, padding);
  const points = metricData.values.map((item, index) => {
    const x = padding + (index * (width - padding * 2)) / (metricData.values.length - 1);
    const y = height - padding - ((item.value - minValue) / (maxValue - minValue)) * (height - padding * 2);
    return { ...item, x, y };
  });
  context.strokeStyle = "#0b7f86";
  context.lineWidth = 3;
  context.beginPath();
  points.forEach((point, index) => (index === 0 ? context.moveTo(point.x, point.y) : context.lineTo(point.x, point.y)));
  context.stroke();
  points.forEach((point) => {
    context.fillStyle = "#d9663d";
    context.beginPath();
    context.arc(point.x, point.y, 5, 0, Math.PI * 2);
    context.fill();
    context.fillStyle = "#17252b";
    context.fillText(point.date, point.x - 14, height - 18);
    context.fillText(String(point.value), point.x - 10, point.y - 12);
  });
}

function drawReferenceLine(context, value, minValue, maxValue, width, height, padding) {
  const y = height - padding - ((value - minValue) / (maxValue - minValue)) * (height - padding * 2);
  context.strokeStyle = "#9bc7cd";
  context.setLineDash([6, 6]);
  context.beginPath();
  context.moveTo(padding, y);
  context.lineTo(width - padding, y);
  context.stroke();
  context.setLineDash([]);
}

function renderDiary() {
  const patient = selectedPatient();
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>Новая запись дневника</h3>
        <form id="diaryForm">
          <label>Тип записи<input id="diaryType" value="Самочувствие" /></label>
          <label>Показатель<input id="diaryValue" value="АД 124/78, пульс 72" /></label>
          <label>Комментарий<input id="diaryNote" value="После прогулки, без жалоб" /></label>
          <button class="primary-button primary-button--wide" type="submit">Добавить в дневник</button>
        </form>
      </section>
      <section class="chart-panel">
        <h3>Что можно вести</h3>
        <p>АД, пульс, глюкоза, температура, сатурация, вес, боль, сон, питание, самочувствие и комментарии врача.</p>
      </section>
    </div>
    <div class="document-grid document-grid--wide" id="diaryGrid"></div>
  `;
  document.querySelector("#diaryForm").addEventListener("submit", (event) => {
    event.preventDefault();
    patient.diary.unshift({
      date: new Date().toLocaleString("ru-RU"),
      author: state.role === "doctor" ? "Врач" : "Пациент",
      type: document.querySelector("#diaryType").value,
      value: document.querySelector("#diaryValue").value,
      note: document.querySelector("#diaryNote").value,
    });
    renderDiaryGrid();
  });
  renderDiaryGrid();
}

function renderDiaryGrid() {
  document.querySelector("#diaryGrid").innerHTML = selectedPatient().diary.map((entry) => `
    <article class="document-card">
      <span>${entry.date} · ${entry.author}</span>
      <h3>${entry.type}: ${entry.value}</h3>
      <p>${entry.note}</p>
    </article>
  `).join("");
}

function renderDevices() {
  const patient = selectedPatient();
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>Загрузка памяти прибора</h3>
        <p>Демо-импорт CSV/TXT из глюкометра или тонометра: дата;прибор;показатель;значение.</p>
        <input id="deviceFile" type="file" accept=".csv,.txt" />
        <button class="primary-button primary-button--wide" id="simulateDeviceImport">Загрузить пример из памяти</button>
        <p class="form-note" id="deviceMessage">Файл не отправляется на сервер, импорт демонстрационный.</p>
      </section>
      <section class="chart-panel">
        <h3>Поддерживаемые приборы</h3>
        <div class="stacked-list">
          <article><strong>Глюкометр</strong><span>Глюкоза натощак и после еды</span></article>
          <article><strong>Тонометр</strong><span>АД, пульс, дата измерения</span></article>
          <article><strong>Пульсоксиметр</strong><span>Сатурация и пульс</span></article>
        </div>
      </section>
    </div>
    <div class="document-grid" id="deviceGrid"></div>
  `;
  document.querySelector("#simulateDeviceImport").addEventListener("click", () => {
    patient.deviceReadings.unshift(
      { date: "30.05.2026 07:45", device: "Глюкометр", metric: "Глюкоза", value: "5.8 ммоль/л", source: "импорт CSV" },
      { date: "30.05.2026 08:00", device: "Тонометр", metric: "АД", value: "130/84", source: "импорт CSV" },
    );
    document.querySelector("#deviceMessage").textContent = "Пример данных загружен из памяти приборов.";
    renderDeviceGrid();
  });
  document.querySelector("#deviceFile").addEventListener("change", (event) => {
    const file = event.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const rows = String(reader.result).split(/\r?\n/).filter(Boolean);
      rows.forEach((row) => {
        const [date, device, metricName, value] = row.split(";");
        if (date && device && metricName && value) patient.deviceReadings.unshift({ date, device, metric: metricName, value, source: file.name });
      });
      document.querySelector("#deviceMessage").textContent = `Импортировано строк: ${rows.length}`;
      renderDeviceGrid();
    };
    reader.readAsText(file);
  });
  renderDeviceGrid();
}

function renderDeviceGrid() {
  document.querySelector("#deviceGrid").innerHTML = selectedPatient().deviceReadings.map((item) => `
    <article class="document-card">
      <span>${item.date} · ${item.source}</span>
      <h3>${item.device}: ${item.metric}</h3>
      <p>${item.value}</p>
    </article>
  `).join("");
}

function renderOrders() {
  workspaceContent.innerHTML = `
    <div class="document-grid">
      ${selectedPatient().orders.map((order) => `
        <article class="document-card">
          <span>${order.date} · ${order.doctor}</span>
          <h3>${order.type}: ${order.title}</h3>
          <p>${order.status}</p>
        </article>
      `).join("")}
    </div>
  `;
}

function renderDoctorOrders() {
  const patient = selectedPatient();
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>Дистанционно назначить анализ или препарат</h3>
        <form id="orderForm">
          <label>Тип<select id="orderType"><option>Анализы</option><option>Препарат</option><option>Консультация</option></select></label>
          <label>Назначение<input id="orderTitle" value="ОАК, ферритин, витамин B12, HbA1c" /></label>
          <button class="primary-button primary-button--wide" type="submit">Назначить выбранному пациенту</button>
          <p class="form-note">Назначение в макете требует клинического подтверждения врачом.</p>
        </form>
      </section>
      <section class="chart-panel">
        <h3>Текущие назначения</h3>
        <div class="stacked-list" id="doctorOrders"></div>
      </section>
    </div>
  `;
  document.querySelector("#orderForm").addEventListener("submit", (event) => {
    event.preventDefault();
    patient.orders.unshift({
      date: new Date().toLocaleDateString("ru-RU"),
      doctor: "Петрова А.С.",
      type: document.querySelector("#orderType").value,
      title: document.querySelector("#orderTitle").value,
      status: "Назначено дистанционно",
    });
    renderDoctorOrderList();
  });
  renderDoctorOrderList();
}

function renderDoctorOrderList() {
  document.querySelector("#doctorOrders").innerHTML = selectedPatient().orders.map((order) => `
    <article><strong>${order.type}: ${order.title}</strong><span>${order.date} · ${order.status}</span></article>
  `).join("");
}

function renderBooking() {
  const patient = selectedPatient();
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>${state.role === "doctor" ? "Записать выбранного пациента к врачу" : "Оформить запись"}</h3>
        <form id="appointmentForm">
          ${state.role === "doctor" ? `<label>Пациент<select id="bookingPatientSelect">${db.patients.map((item) => `<option value="${item.id}" ${item.id === state.selectedPatientId ? "selected" : ""}>${item.name}</option>`).join("")}</select></label>` : ""}
          <label>Услуга и врач<select id="serviceSelect">${db.services.map((service) => {
            const doctor = findDoctor(service.doctorId);
            return `<option value="${service.id}">${service.title} · ${doctor.name} · ${doctor.specialty} · ${service.payment}${service.price ? ` · ${service.price} BYN` : ""}</option>`;
          }).join("")}</select></label>
          <label>Время<select id="slotSelect"></select></label>
          <button class="primary-button primary-button--wide" type="submit">Записаться</button>
          <p class="form-note" id="appointmentMessage">После записи услуга появится в списке активных посещений.</p>
        </form>
      </section>
      <section class="chart-panel">
        <h3>Доступные учреждения</h3>
        <div class="stacked-list">${db.institutions.map((item) => `<article><strong>${item.name}</strong><span>${item.type} · ${item.address}</span></article>`).join("")}</div>
      </section>
    </div>
    <h3>Текущие записи</h3>
    <div class="document-grid" id="appointmentGrid"></div>
  `;
  const serviceSelect = document.querySelector("#serviceSelect");
  const slotSelect = document.querySelector("#slotSelect");
  const bookingPatientSelect = document.querySelector("#bookingPatientSelect");
  if (bookingPatientSelect) {
    bookingPatientSelect.addEventListener("change", (event) => {
      state.selectedPatientId = Number(event.target.value);
      renderWorkspace();
    });
  }
  const fillSlots = () => {
    const service = findService(Number(serviceSelect.value));
    slotSelect.innerHTML = service.slots.map((slot) => `<option value="${slot}">${slot}</option>`).join("");
  };
  serviceSelect.addEventListener("change", fillSlots);
  document.querySelector("#appointmentForm").addEventListener("submit", (event) => {
    event.preventDefault();
    const service = findService(Number(serviceSelect.value));
    const institution = findInstitution(service.institutionId);
    const targetPatient = selectedPatient();
    const doctor = findDoctor(service.doctorId);
    targetPatient.appointments.push({ service: `${service.title} · ${doctor.name}`, date: slotSelect.value, institution: institution.name, status: "Запланировано" });
    document.querySelector("#appointmentMessage").textContent = "Запись добавлена в демонстрационную базу данных.";
    renderAppointmentGrid();
  });
  fillSlots();
  renderAppointmentGrid();
}

function renderAppointmentGrid() {
  document.querySelector("#appointmentGrid").innerHTML = selectedPatient().appointments.map((item) => `
    <article class="document-card"><span>${item.date}</span><h3>${item.service}</h3><p>${item.institution}</p><span class="status">${item.status}</span></article>
  `).join("");
}

function renderVisits() {
  workspaceContent.innerHTML = `<div class="document-grid">${selectedPatient().visits.map((visit) => `
    <article class="document-card">
      <span>${visit.date} · ${visit.department}</span>
      <h3>${visit.institution}</h3>
      <p><strong>Причина:</strong> ${visit.reason}</p>
      <p><strong>Итог:</strong> ${visit.result}</p>
    </article>
  `).join("")}</div>`;
}

function renderEpicrises() {
  workspaceContent.innerHTML = `<div class="document-grid document-grid--wide">${selectedPatient().epicrises.map((epicrisis) => `
    <article class="document-card epicrisis-card">
      <span>${epicrisis.date} · ${epicrisis.institution}</span>
      <h3>${epicrisis.title}</h3>
      <p><strong>Диагноз:</strong> ${epicrisis.diagnosis}</p>
      <p><strong>Срок пребывания:</strong> ${epicrisis.admission} - ${epicrisis.discharge}</p>
      <p><strong>Жалобы:</strong> ${epicrisis.complaints}</p>
      <p><strong>Обследования:</strong> ${epicrisis.studies}</p>
      <p><strong>Лечение:</strong> ${epicrisis.treatment}</p>
      <p><strong>Рекомендации:</strong> ${epicrisis.recommendations}</p>
    </article>
  `).join("")}</div>`;
}

function renderRecipes() {
  workspaceContent.innerHTML = `
    <div class="document-grid">
      ${selectedPatient().recipes.map((recipe) => `
        <article class="document-card">
          <span>Действует до ${recipe.until}</span>
          <h3>${recipe.name}</h3>
          <p>${recipe.dosage}</p>
          <p><strong>Действующее вещество:</strong> ${recipe.activeSubstance}</p>
          <p><strong>Дженерики:</strong> ${recipe.generics.join(", ")}</p>
          <span class="${recipe.status === "Активен" ? "status" : "status status--warning"}">${recipe.status}</span>
        </article>
      `).join("")}
    </div>
    <h3>Приобретённые препараты</h3>
    <div class="document-grid">
      ${selectedPatient().recipes.flatMap((recipe) => recipe.purchases.map((purchase) => `
        <article class="document-card">
          <span>${purchase.date} · ${purchase.pharmacy}</span>
          <h3>${purchase.product}</h3>
          <p>${recipe.activeSubstance}; стоимость ${purchase.price}</p>
        </article>
      `)).join("")}
    </div>
  `;
}

function renderPatientArticles() {
  workspaceContent.innerHTML = `<div class="article-grid" id="patientArticleGrid"></div>`;
  renderArticles("all", document.querySelector("#patientArticleGrid"));
}

function renderAdminSummary() {
  workspaceContent.innerHTML = `
    <div class="metric-grid">
      <article class="metric-card"><span>Пользователей</span><strong>${db.patients.length + db.doctors.length + 1}</strong></article>
      <article class="metric-card"><span>Учреждений</span><strong>${db.institutions.length}</strong></article>
      <article class="metric-card"><span>Услуг и расписаний</span><strong>${db.services.length}</strong></article>
    </div>
    <div class="booking-layout">
      <article class="document-card">
        <span>RBAC</span>
        <h3>Пациент, врач, администратор</h3>
        <p>Три роли открывают разные сценарии: личная карта, рабочее место врача и управление справочниками.</p>
        <button class="primary-button" data-open-view="adminUsers">Открыть пользователей</button>
      </article>
      <article class="document-card">
        <span>Справочники</span>
        <h3>Учреждения, услуги, врачи, слоты</h3>
        <p>Услуга связана с учреждением, врачом, типом оплаты и свободным временем записи.</p>
        <button class="secondary-button" data-open-view="adminCatalogs">Открыть каталоги</button>
      </article>
      <article class="document-card">
        <span>Лабораторные</span>
        <h3>SRS, UML, мокапы, тесты</h3>
        <p>Трассировка показывает, какой экран и документ закрывают каждое требование.</p>
        <button class="secondary-button" data-open-view="adminTraceability">Проверить трассировку</button>
      </article>
    </div>
  `;
  bindOpenViewButtons();
}

function renderAdminUsers() {
  const users = [
    { role: "Администратор", name: "Администратор системы", access: "Пользователи, роли, справочники, расписание, документация" },
    ...db.doctors.map((doctor) => ({ role: "Врач", name: doctor.name, access: `${doctor.specialty}; карта пациентов, назначения, консилиум` })),
    ...db.patients.map((patient) => ({ role: "Пациент", name: patient.name, access: `Личная карта; риск: ${patient.risk}; ${patient.problem}` })),
  ];
  workspaceContent.innerHTML = `
    <div class="select-row">
      <label>
        Фильтр роли
        <select id="adminRoleFilter">
          <option value="all">Все роли</option>
          <option>Администратор</option>
          <option>Врач</option>
          <option>Пациент</option>
        </select>
      </label>
      <label>
        Поиск
        <input id="adminUserSearch" type="search" placeholder="ФИО, роль, доступ" />
      </label>
    </div>
    <div class="document-grid document-grid--wide" id="adminUserGrid"></div>
  `;
  const render = () => {
    const role = document.querySelector("#adminRoleFilter").value;
    const query = document.querySelector("#adminUserSearch").value.trim().toLowerCase();
    const filtered = users.filter((user) => {
      const matchesRole = role === "all" || user.role === role;
      const matchesQuery = !query || `${user.role} ${user.name} ${user.access}`.toLowerCase().includes(query);
      return matchesRole && matchesQuery;
    });
    document.querySelector("#adminUserGrid").innerHTML = filtered.map((user) => `
      <article class="document-card">
        <span>${user.role}</span>
        <h3>${user.name}</h3>
        <p>${user.access}</p>
      </article>
    `).join("") || `<p class="section-text">Пользователи не найдены.</p>`;
  };
  document.querySelector("#adminRoleFilter").addEventListener("change", render);
  document.querySelector("#adminUserSearch").addEventListener("input", render);
  render();
}

function renderAdminCatalogs() {
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>Учреждения</h3>
        <div class="stacked-list">
          ${db.institutions.map((item) => `
            <article><strong>${item.name}</strong><span>${item.type} · ${item.address}</span></article>
          `).join("")}
        </div>
      </section>
      <section class="chart-panel">
        <h3>Связанные услуги</h3>
        <div class="stacked-list">
          ${db.services.map((service) => {
            const institution = findInstitution(service.institutionId);
            const doctor = findDoctor(service.doctorId);
            return `<article><strong>${service.title}</strong><span>${institution.name} · ${doctor.specialty}: ${doctor.name} · ${service.payment}${service.price ? ` · ${service.price} BYN` : ""} · ${service.slots.join(", ")}</span></article>`;
          }).join("")}
        </div>
      </section>
    </div>
    <div class="notice">
      <strong>Связность данных:</strong> запись пациента создаётся из одной услуги, а услуга всегда связана с учреждением, врачом, оплатой и доступными слотами.
    </div>
  `;
}

function renderAdminTraceability() {
  const rows = getTraceabilityRows();
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>Покрытие требований</h3>
        <p>Матрица связывает лабораторную работу №2 (требования), №3-4 (модели и мокапы), №5 (реализация) и №6 (тестирование).</p>
      </section>
      <section class="chart-panel">
        <h3>Готовность</h3>
        <div class="metric-grid">
          <article class="metric-card"><span>FR</span><strong>${rows.length}</strong></article>
          <article class="metric-card"><span>Диаграмм .mmd</span><strong>19</strong></article>
          <article class="metric-card"><span>Мокапов SVG</span><strong>21</strong></article>
        </div>
      </section>
    </div>
    <table class="traceability-table">
      <thead><tr><th>ID</th><th>Требование</th><th>Экран</th><th>Диаграммы и тесты</th></tr></thead>
      <tbody>
        ${rows.map((row) => `<tr><td>${row.id}</td><td>${row.requirement}</td><td>${row.screen}</td><td>${row.artifacts}</td></tr>`).join("")}
      </tbody>
    </table>
  `;
}

function renderDocumentation() {
  const docs = [
    ["docs/specs/SRS.md", "SRS", "требования лабораторной №2"],
    ["docs/diagrams/use-case.mmd", "Use Case", "варианты использования"],
    ["docs/diagrams/er-diagram.mmd", "ERD", "сущности и связи базы"],
    ["docs/diagrams/processes/appointment-algorithm.mmd", "Алгоритм записи", "процесс выбора услуги и слота"],
    ["docs/mockups/main-page.svg", "Главный экран", "мокап витрины и входа"],
    ["docs/mockups/admin-panel.svg", "Админ-панель", "мокап управления справочниками"],
    ["docs/mockups/architecture-overview.svg", "Архитектура", "связь фронтенда, API и БД"],
    ["docs/mockups/api-map.svg", "Карта API", "эндпоинты, сервисы и таблицы"],
    ["docs/lab6/TEST_PLAN.md", "Тест-план", "проверка лабораторной №6"],
    ["docs/lab6/TRACEABILITY_MATRIX.md", "Матрица трассировки", "связь требований, экранов и тестов"],
  ];
  workspaceContent.innerHTML = `
    <div class="doc-link-grid">
      ${docs.map(([href, title, text]) => `
        <a href="${href}" target="_blank" rel="noreferrer">
          <strong>${title}</strong>
          <span>${text}</span>
        </a>
      `).join("")}
    </div>
    <div class="notice">
      <strong>Без заглушек:</strong> ссылки ведут на реальные файлы проекта, а внешние медицинские источники открываются в карточках статей и справочников.
    </div>
  `;
}

function getTraceabilityRows() {
  return [
    { id: "FR-01", requirement: "Авторизация по ролям", screen: "Форма входа, меню пациента/врача/администратора", artifacts: "auth-process.mmd; TEST_PLAN.md" },
    { id: "FR-02", requirement: "Просмотр анализов пациента", screen: "Анализы и риски", artifacts: "sequence-analysis.mmd; patient-dashboard.svg" },
    { id: "FR-03", requirement: "Графики динамики показателей", screen: "Canvas-график в разделе анализов", artifacts: "analysis-recommendation-algorithm.mmd; TEST_RESULTS_SELF_CHECK.md" },
    { id: "FR-04", requirement: "Статьи по выбранному показателю", screen: "Лента статей и подробная карточка", artifacts: "article-recommendation-flow.mmd; articles.svg" },
    { id: "FR-05", requirement: "Онлайн-запись на услуги", screen: "Запись к врачу", artifacts: "appointment-algorithm.mmd; booking.svg" },
    { id: "FR-06", requirement: "Платные и бесплатные услуги", screen: "Каталог услуг и запись", artifacts: "er-diagram.mmd; admin-panel.svg" },
    { id: "FR-07", requirement: "Посещения больниц", screen: "Посещения больниц", artifacts: "patient-data-flow.mmd; TEST_PLAN.md" },
    { id: "FR-08", requirement: "Полный эпикриз", screen: "Эпикризы и выписки", artifacts: "epicrisis-process.mmd; epicrisis.svg" },
    { id: "FR-09", requirement: "Рецепты и покупки", screen: "Рецепты и покупки", artifacts: "prescription-lifecycle.mmd; mobile-patient.svg" },
    { id: "FR-10", requirement: "Рабочее место врача", screen: "Пациенты, календарь, назначения, консилиум", artifacts: "doctor-workplace-flow.mmd; doctor-cabinet.svg" },
    { id: "FR-11", requirement: "Администрирование справочников", screen: "Пользователи и роли; Учреждения и услуги", artifacts: "admin-data-governance.mmd; admin-panel.svg" },
  ];
}

function getOrganAtlas() {
  return [
    organ("Головной мозг", "ЦНС", "Инсульт, опухоль, воспаление, гипоксия → очаговый дефицит, судороги, когнитивные нарушения", "https://commons.wikimedia.org/wiki/Special:FilePath/Brain_diagram.svg"),
    organ("Сердце", "Сердечно-сосудистая система", "Атеросклероз → ишемия → аритмии → сердечная недостаточность", "https://commons.wikimedia.org/wiki/Special:FilePath/Diagram_of_the_human_heart_(cropped).svg"),
    organ("Лёгкие", "Дыхательная система", "Воспаление, бронхоспазм, фиброз → нарушение газообмена → гипоксия", "https://commons.wikimedia.org/wiki/Special:FilePath/Respiratory_system_complete_en.svg"),
    organ("Печень", "Пищеварение и метаболизм", "Гепатит, стеатоз, токсическое поражение → нарушение метаболизма лекарств и белкового обмена", "https://commons.wikimedia.org/wiki/Special:FilePath/Gray1087-liver.png"),
    organ("Желудок", "Пищеварительная система", "Гастрит, язва, рефлюкс → боль, анемия, нарушение питания", "https://commons.wikimedia.org/wiki/Special:FilePath/Stomach_diagram.svg"),
    organ("Тонкий и толстый кишечник", "Пищеварительная система", "Воспаление, мальабсорбция, дисбиоз → дефициты, анемия, потеря массы", "https://commons.wikimedia.org/wiki/Special:FilePath/Digestive_system_diagram_en.svg"),
    organ("Поджелудочная железа", "Эндокринная и пищеварительная система", "Инсулинорезистентность или повреждение β-клеток → гипергликемия; панкреатит → боль и ферментная недостаточность", "https://commons.wikimedia.org/wiki/Special:FilePath/Illu_pancrease.jpg"),
    organ("Почки", "Мочевыделительная система", "Снижение фильтрации → накопление метаболитов → коррекция дозировок и контроль электролитов", "https://commons.wikimedia.org/wiki/Special:FilePath/Blausen_0592_KidneyAnatomy_01.png"),
    organ("Мочевой пузырь", "Мочевыделительная система", "Инфекция, обструкция, нейрогенная дисфункция → дизурия, задержка мочи, риск поражения почек", "https://commons.wikimedia.org/wiki/Special:FilePath/Urinary_system.svg"),
    organ("Щитовидная железа", "Эндокринная система", "Гипо- или гипертиреоз → изменения веса, пульса, давления, липидов и психоэмоционального состояния", "https://commons.wikimedia.org/wiki/Special:FilePath/Illu_thyroid_parathyroid.jpg"),
    organ("Надпочечники", "Эндокринная система", "Нарушение кортизола и альдостерона → давление, электролиты, глюкоза, стресс-ответ", "https://commons.wikimedia.org/wiki/Special:FilePath/Adrenal_gland.svg"),
    organ("Селезёнка", "Кровь и иммунитет", "Гиперспленизм, инфекции, травма → анемия, тромбоцитопения, иммунные риски", "https://commons.wikimedia.org/wiki/Special:FilePath/Spleen.jpg"),
    organ("Костный мозг", "Кроветворение", "Дефициты, опухоли, воспаление → анемия, лейкопения, тромбоцитопения", "https://commons.wikimedia.org/wiki/Special:FilePath/Bone_marrow_biopsy.jpg"),
    organ("Кости и суставы", "Опорно-двигательная система", "Остеопороз, артрит, травма → боль, деформация, ограничение движения", "https://commons.wikimedia.org/wiki/Special:FilePath/Human_skeleton_front_en.svg"),
    organ("Мышцы", "Опорно-двигательная система", "Воспаление, электролитные нарушения, лекарственная миопатия → слабость и боль", "https://commons.wikimedia.org/wiki/Special:FilePath/Muscles_anterior_labeled.png"),
    organ("Кожа", "Покровная система", "Аллергия, инфекция, аутоиммунные процессы → сыпь, зуд, барьерные нарушения", "https://commons.wikimedia.org/wiki/Special:FilePath/Skin_layers.png"),
    organ("Глаз", "Органы чувств", "Сосудистые, воспалительные и эндокринные нарушения → снижение зрения, ретинопатия, боль", "https://commons.wikimedia.org/wiki/Special:FilePath/Schematic_diagram_of_the_human_eye_en.svg"),
    organ("Ухо", "Органы чувств", "Воспаление, нейросенсорное поражение, сосудистые причины → боль, шум, снижение слуха", "https://commons.wikimedia.org/wiki/Special:FilePath/Anatomy_of_the_Human_Ear.svg"),
    organ("Лимфатическая система", "Иммунитет", "Инфекция, опухолевый процесс, аутоиммунное воспаление → лимфаденопатия и системные симптомы", "https://commons.wikimedia.org/wiki/Special:FilePath/Blausen_0623_LymphaticSystem_Female.png"),
    organ("Репродуктивная система", "Мужское и женское здоровье", "Гормональные, воспалительные и опухолевые процессы → нарушение цикла, фертильности, мочеполовые симптомы", "https://commons.wikimedia.org/wiki/Special:FilePath/Female_reproductive_system_lateral_nolabel.png"),
  ];
}

function organ(title, system, pathology, image) {
  return { title, system, pathology, image };
}

function getPharmacologyGroups() {
  return [
    pharm("Антибиотики", "бактериальные инфекции при подтверждённых показаниях", "курс, кратность и путь введения зависят от возбудителя, очага инфекции и тяжести", "по инструкции к конкретному препарату; корректируется по функции почек/печени", "аллергия, тяжёлые реакции в анамнезе, значимые взаимодействия"),
    pharm("Противовирусные", "грипп, герпесвирусные инфекции, вирусные гепатиты и др.", "начинать в терапевтическое окно, учитывать тип вируса", "строго по препарату и диагнозу", "беременность, почечная недостаточность, лекарственные взаимодействия - по инструкции"),
    pharm("НПВС и анальгетики", "боль, воспаление, лихорадка", "минимальная эффективная доза коротким курсом", "индивидуально; не сочетать несколько НПВС без назначения", "язвенная болезнь, кровотечения, ХБП, высокий сердечно-сосудистый риск"),
    pharm("Антигипертензивные", "артериальная гипертензия, сердечная недостаточность, нефропротекция", "ежедневный приём, контроль АД, пульса, креатинина и калия", "титрация врачом до целевых значений", "беременность для ряда групп, гиперкалиемия, стеноз почечных артерий, брадикардия"),
    pharm("Статины и гиполипидемические", "повышенный ЛПНП, высокий сердечно-сосудистый риск", "приём обычно длительный, контроль липидов, АЛТ и мышечных симптомов", "по риску и целевому ЛПНП", "активное заболевание печени, беременность, выраженная миопатия"),
    pharm("Антикоагулянты и антиагреганты", "тромбозы, фибрилляция предсердий, профилактика сосудистых событий", "контроль кровотечений, взаимодействий и функции почек", "по шкалам риска и препарату", "активное кровотечение, высокий риск травмы, некоторые операции"),
    pharm("Сахароснижающие препараты", "сахарный диабет, предиабет по решению врача", "контроль глюкозы, HbA1c, питания и риска гипогликемии", "подбирается по типу диабета, СКФ и массе тела", "тяжёлая почечная/печёночная недостаточность, кетоацидоз для ряда групп"),
    pharm("Гормоны щитовидной железы", "гипотиреоз, состояние после операций на щитовидной железе", "утром натощак, отдельно от железа/кальция", "титрация по ТТГ и клинике", "некорригированная надпочечниковая недостаточность, тиреотоксикоз"),
    pharm("Глюкокортикостероиды", "аутоиммунные, аллергические, воспалительные состояния", "минимальная эффективная доза, постепенная отмена при длительном курсе", "зависит от заболевания и пути введения", "активные инфекции без контроля, язвенные и метаболические риски"),
    pharm("Бронхолитики и ингаляционные препараты", "астма, ХОБЛ, бронхоспазм", "ингаляционная техника, спейсер, контроль симптомов", "по ступени терапии и функции лёгких", "тахиаритмии, непереносимость, неконтролируемые инфекции"),
    pharm("Гастропротекторы и ИПП", "ГЭРБ, язвенная болезнь, профилактика НПВС-гастропатии", "ограниченный или поддерживающий курс по показаниям", "по препарату и цели терапии", "длительный приём без показаний, дефициты, взаимодействия"),
    pharm("Диуретики", "отеки, гипертензия, сердечная недостаточность", "контроль давления, калия, натрия, креатинина", "подбирается врачом по массе, отёкам и электролитам", "обезвоживание, выраженные электролитные нарушения"),
    pharm("Антигистаминные", "аллергический ринит, крапивница, зуд", "учитывать седативность и влияние на вождение", "обычно 1 раз/сут для многих современных препаратов", "закрытоугольная глаукома, задержка мочи, седативные взаимодействия"),
    pharm("Психотропные и неврологические", "депрессия, тревога, эпилепсия, нейропатическая боль", "постепенный подбор, оценка эффекта и побочных реакций", "только по назначению профильного врача", "суицидальный риск, беременность, взаимодействия, резкая отмена"),
    pharm("Железо, B12, фолаты", "подтверждённые дефициты и анемии", "контроль ОАК, ферритина, B12, причины дефицита", "по степени дефицита и переносимости", "перегрузка железом, неуточнённая анемия, аллергия"),
    pharm("Витамины и минералы", "лабораторно подтверждённые дефициты или группы риска", "не заменяют лечение причины дефицита", "по анализам, возрасту и сопутствующим заболеваниям", "гипервитаминоз, ХБП, взаимодействия с лекарствами"),
  ];
}

function pharm(group, indications, use, dosage, contraindications) {
  return { group, indications, use, dosage, contraindications };
}

function renderDoctorKnowledge() {
  const organs = getOrganAtlas();
  const pharmacologyGroups = getPharmacologyGroups();
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>Электронный лекарственный справочник</h3>
        <div class="reference-visual reference-visual--photo">
          <img src="https://commons.wikimedia.org/wiki/Special:FilePath/Tablets_pills_medicine_medical_waste.jpg" alt="Таблетки и лекарственные формы" />
        </div>
        <div class="stacked-list">
          <article><strong>Действующее вещество</strong><span>поиск аналогов, дженериков, торговых названий, форм выпуска, дозировок и сроков действия рецепта</span><a href="https://www.vidal.ru/drugs" target="_blank" rel="noreferrer">Vidal</a></article>
          <article><strong>Фармакология</strong><span>механизм действия, фармакокинетика, противопоказания, взаимодействия, ограничения при беременности</span><a href="https://grls.rosminzdrav.ru/Default.aspx" target="_blank" rel="noreferrer">ГРЛС</a></article>
          <article><strong>Безопасность</strong><span>подсказки по печени, почкам, возрасту, полипрагмазии, дублированию действующих веществ</span><a href="https://www.msdmanuals.com/professional/clinical-pharmacology" target="_blank" rel="noreferrer">MSD Manual</a></article>
          <article><strong>Проверка покупки</strong><span>даты приобретения, аптеки, дженерики, цена, активное вещество и соответствие рецепту</span><a href="https://pubmed.ncbi.nlm.nih.gov/?term=medication+safety+drug+interactions" target="_blank" rel="noreferrer">PubMed</a></article>
        </div>
      </section>
      <section class="chart-panel">
        <h3>Интерактивный атлас</h3>
        <div class="anatomy-map">
          <button class="atlas-card atlas-card--endo" data-pathology="Метаболический синдром → инсулинорезистентность → сосудистый риск">
            <img class="atlas-card__image" src="https://commons.wikimedia.org/wiki/Special:FilePath/Illu_endocrine_system_New.png" alt="Эндокринная система" />
            <strong>Эндокринная система</strong>
          </button>
          <button class="atlas-card atlas-card--heart" data-pathology="Атеросклероз → ишемия → сердечная недостаточность">
            <img class="atlas-card__image" src="https://commons.wikimedia.org/wiki/Special:FilePath/Diagram_of_the_human_heart_(cropped).svg" alt="Схема сердца" />
            <strong>Сердце и сосуды</strong>
          </button>
          <button class="atlas-card atlas-card--liver" data-pathology="Поражение печени → нарушение метаболизма лекарств → лекарственная токсичность">
            <img class="atlas-card__image" src="https://commons.wikimedia.org/wiki/Special:FilePath/Gray1087-liver.png" alt="Анатомия печени" />
            <strong>Печень и фармакология</strong>
          </button>
          <button class="atlas-card atlas-card--kidney" data-pathology="Снижение функции почек → накопление метаболитов → коррекция дозировок">
            <img class="atlas-card__image" src="https://commons.wikimedia.org/wiki/Special:FilePath/Blausen_0592_KidneyAnatomy_01.png" alt="Анатомия почки" />
            <strong>Почки и выведение</strong>
          </button>
        </div>
        <p id="pathologyHint">Выберите раздел атласа, чтобы увидеть цепочку патологических процессов.</p>
        <div class="link-row">
          <a href="https://www.msdmanuals.com/professional" target="_blank" rel="noreferrer">MSD Manual для специалистов</a>
          <a href="https://teachmeanatomy.info/" target="_blank" rel="noreferrer">TeachMeAnatomy</a>
        </div>
      </section>
    </div>
    <h3>Фармакологические группы</h3>
    <div class="pharma-grid">
      ${pharmacologyGroups.map((item) => `
        <article class="pharma-card">
          <span>лекарственная группа</span>
          <h4>${item.group}</h4>
          <p><strong>Показания:</strong> ${item.indications}</p>
          <p><strong>Способ применения:</strong> ${item.use}</p>
          <p><strong>Дозировки:</strong> ${item.dosage}</p>
          <p><strong>Противопоказания:</strong> ${item.contraindications}</p>
        </article>
      `).join("")}
    </div>
    <div class="notice">
      <strong>Важно:</strong> справочник показывает учебную структуру данных. Конкретную дозу, препарат,
      длительность курса и отмену определяет врач по инструкции, диагнозу, возрасту, массе тела,
      беременности, функции почек и печени.
    </div>
    <h3>Атлас органов и систем</h3>
    <div class="organ-grid">
      ${organs.map((item) => `
        <button class="organ-card" data-pathology="${item.pathology}">
          <img src="${item.image}" alt="${item.title}" />
          <span>${item.system}</span>
          <strong>${item.title}</strong>
        </button>
      `).join("")}
    </div>
    <h3>Статьи для врачей и фармакология</h3>
    <div class="article-grid" id="doctorArticleGrid"></div>
  `;
  document.querySelectorAll("[data-pathology]").forEach((button) => {
    button.addEventListener("click", () => {
      document.querySelector("#pathologyHint").textContent = button.dataset.pathology;
    });
  });
  const doctorArticleGrid = document.querySelector("#doctorArticleGrid");
  doctorArticleGrid.innerHTML = articles
    .filter((article) => article.topic === "doctor" || article.topic === "pharma")
    .map((article) => `
      <article class="article-card">
        <span>${article.request}</span>
        <h3>${article.title}</h3>
        <p>${article.text}</p>
        <div class="link-row">
          <button class="text-button" data-article-title="${article.title}">Подробнее</button>
          <a href="${article.source}" target="_blank" rel="noreferrer">Открыть источник</a>
        </div>
      </article>
    `)
    .join("");
  doctorArticleGrid.querySelectorAll("[data-article-title]").forEach((button) => {
    button.addEventListener("click", () => renderArticleDetails(button.dataset.articleTitle));
  });
}

function renderDoctorReferral() {
  workspaceContent.innerHTML = `
    <div class="booking-layout">
      <section class="chart-panel">
        <h3>Отправить часть амбулаторной карты</h3>
        <form id="referralForm">
          <label>Старший специалист<select id="referralTo">${db.doctors.filter((doctor) => doctor.id !== 1).map((doctor) => `<option>${doctor.name} · ${doctor.specialty} · ${doctor.level}</option>`).join("")}</select></label>
          <label>Раздел карты<select id="referralSection"><option>Анализы и дневник</option><option>Эпикризы и рецепты</option><option>Полная амбулаторная выписка</option></select></label>
          <label>Причина<input id="referralReason" value="Уточнить диагноз и лекарственную тактику" /></label>
          <button class="primary-button primary-button--wide" type="submit">Отправить на консультацию</button>
        </form>
      </section>
      <section class="chart-panel">
        <h3>История направлений</h3>
        <div class="stacked-list" id="referralGrid"></div>
      </section>
    </div>
  `;
  document.querySelector("#referralForm").addEventListener("submit", (event) => {
    event.preventDefault();
    db.referrals.unshift({
      date: new Date().toLocaleDateString("ru-RU"),
      from: "Петрова А.С.",
      to: document.querySelector("#referralTo").value,
      reason: `${document.querySelector("#referralSection").value}: ${document.querySelector("#referralReason").value}`,
      status: "Отправлено старшему специалисту",
    });
    renderReferralGrid();
  });
  renderReferralGrid();
}

function renderReferralGrid() {
  document.querySelector("#referralGrid").innerHTML = db.referrals.map((referral) => `
    <article><strong>${referral.to}</strong><span>${referral.date} · ${referral.reason} · ${referral.status}</span></article>
  `).join("");
}

function findService(id) {
  return db.services.find((service) => service.id === id);
}

function findInstitution(id) {
  return db.institutions.find((institution) => institution.id === id);
}

function findDoctor(id) {
  return db.doctors.find((doctor) => doctor.id === id) || db.doctors[0];
}

function bindSidebarButton(button) {
  if (button.dataset.bound) return;
  button.dataset.bound = "true";
  button.addEventListener("click", () => {
    state.view = button.dataset.view;
    updateSidebar();
    renderWorkspace();
  });
}

function bindOpenViewButtons() {
  document.querySelectorAll("[data-open-view]").forEach((button) => {
    button.addEventListener("click", () => {
      state.view = button.dataset.openView;
      updateSidebar();
      renderWorkspace();
    });
  });
}

document.querySelector("#loginForm").addEventListener("submit", (event) => {
  event.preventDefault();
  const loginInput = document.querySelector("#loginInput").value.trim();
  const passwordInput = document.querySelector("#passwordInput").value.trim();
  const codeInput = document.querySelector("#codeInput").value.trim();
  if (!loginInput || !passwordInput || !codeInput) {
    document.querySelector("#formMessage").textContent = "Заполните логин, пароль и код подтверждения.";
    return;
  }
  login(document.querySelector("#roleSelect").value);
});

document.querySelectorAll("[data-login-role]").forEach((button) => {
  button.addEventListener("click", () => {
    document.querySelector("#roleSelect").value = button.dataset.loginRole;
    const demoLogins = {
      patient: "patient@example.ru",
      doctor: "doctor@example.ru",
      admin: "admin@example.ru",
    };
    document.querySelector("#loginInput").value = demoLogins[button.dataset.loginRole];
    document.querySelector("#loginTitle").scrollIntoView({ behavior: "smooth" });
  });
});

document.querySelectorAll(".sidebar__item").forEach(bindSidebarButton);

document.querySelectorAll(".filter-button").forEach((button) => {
  button.addEventListener("click", () => {
    document.querySelectorAll(".filter-button").forEach((item) => item.classList.remove("is-active"));
    button.classList.add("is-active");
    renderArticles(button.dataset.topic);
  });
});

document.querySelectorAll(".quick-actions button").forEach((button) => {
  button.addEventListener("click", () => {
    if (button.dataset.section === "documentation" && !state.role) {
      document.querySelector("#documentation").scrollIntoView({ behavior: "smooth" });
      return;
    }
    if (!state.role) {
      document.querySelector("#loginTitle").scrollIntoView({ behavior: "smooth" });
      return;
    }
    state.view = state.role === "admin" && button.dataset.section !== "documentation"
      ? "adminTraceability"
      : state.role === "doctor" && button.dataset.section === "devices"
      ? "doctorSchedule"
      : button.dataset.section;
    updateSidebar();
    renderWorkspace();
    dashboard.scrollIntoView({ behavior: "smooth" });
  });
});

logoutButton.addEventListener("click", logout);
renderArticles();
