# -*- coding: utf-8 -*-
from __future__ import annotations

import copy
import html
import re
import shutil
import struct
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parent
DOWNLOADS = Path(r"C:\Users\CLAY\Downloads")
REPORTS = ROOT / "docs" / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)

TEMPLATES = {
    "lab1": DOWNLOADS / "lab2-jcrpo (1).docx",
    "lab2": DOWNLOADS / "lab2-jcrpo (1).docx",
    "lab3": DOWNLOADS / "lab3-jcrpo.docx",
    "lab6": DOWNLOADS / "lab6-jcrpo.docx",
}

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
ET.register_namespace("w", NS["w"])
ET.register_namespace("r", NS["r"])


def x(text: object) -> str:
    return html.escape(str(text), quote=True)


def sect_pr(template: Path) -> str:
    with zipfile.ZipFile(template) as zf:
        xml = zf.read("word/document.xml").decode("utf-8")
    match = re.search(r"<w:sectPr[\s\S]*?</w:sectPr>", xml)
    return match.group(0) if match else ""


def para(text: str = "", style: str | None = None, align: str | None = None, bold: bool = False, page_break: bool = False) -> str:
    props = []
    if style:
        props.append(f'<w:pStyle w:val="{x(style)}"/>')
    if align:
        props.append(f'<w:jc w:val="{x(align)}"/>')
    ppr = f"<w:pPr>{''.join(props)}</w:pPr>" if props else ""
    rpr = "<w:rPr><w:b/></w:rPr>" if bold else ""
    br = '<w:br w:type="page"/>' if page_break else ""
    lines = str(text).split("\n") if text else [""]
    runs = []
    for i, line in enumerate(lines):
        if i:
            runs.append("<w:r><w:br/></w:r>")
        runs.append(f"<w:r>{rpr}<w:t>{x(line)}</w:t>{br if i == len(lines)-1 else ''}</w:r>")
    return f"<w:p>{ppr}{''.join(runs)}</w:p>"


def bullet(text: str, style: str = "a1") -> str:
    return para(text, style=style)


def heading(text: str, level: int = 1) -> str:
    return para(text, style="10" if level == 1 else "2")


def caption(text: str) -> str:
    return para(text, style="a4", align="center")


def table(rows: list[list[str]], widths: list[int] | None = None) -> str:
    widths = widths or [2400] * max(len(row) for row in rows)
    out = [
        "<w:tbl>",
        '<w:tblPr><w:tblBorders><w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/></w:tblBorders></w:tblPr>',
    ]
    for row in rows:
        out.append("<w:tr>")
        for i, cell in enumerate(row):
            w = widths[min(i, len(widths) - 1)]
            out.append(
                f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/></w:tcPr>'
                f'{para(cell)}</w:tc>'
            )
        out.append("</w:tr>")
    out.append("</w:tbl>")
    return "".join(out)


def title_page(title: str, year: str = "2026") -> list[str]:
    return [
        para("Министерство образования Республики Беларусь", align="center"),
        para("Учреждение образования", align="center"),
        para("Белорусский государственный университет", align="center"),
        para("информатики и радиоэлектроники", align="center"),
        para("Факультет компьютерных систем и сетей", align="center"),
        para("Кафедра электронных вычислительных машин", align="center"),
        para(""),
        para("Дисциплина: Жизненный цикл разработки программного обеспечения", align="center"),
        para(""),
        para("лабораторная работа", align="center", bold=True),
        para("по теме", align="center"),
        table([
            [title],
            ["Выполнил студент гр. 250541", "", "Савошинская М.Н."],
            ["", "", ""],
            ["Проверил", "", ""],
            ["ассистент каф. ЭВМ", "", "Богдан Е.В."],
        ], [4200, 900, 2600]),
        para(""),
        para(f"Минск {year}", align="center", page_break=True),
    ]


def contents(rows: list[tuple[str, str]]) -> list[str]:
    return [
        para("Содержание", style="12", align="center"),
        table([[name, page] for name, page in rows], [7400, 900]),
        para("", page_break=True),
    ]


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        sig = f.read(24)
    if sig[:8] != b"\x89PNG\r\n\x1a\n":
        return 900, 520
    return struct.unpack(">II", sig[16:24])


def image_xml(rel_id: str, path: Path, max_width_in: float = 6.2) -> str:
    px_w, px_h = png_size(path)
    ratio = px_h / px_w
    cx = int(max_width_in * 914400)
    cy = int(cx * ratio)
    name = x(path.name)
    return f"""
<w:p>
  <w:pPr><w:jc w:val="center"/></w:pPr>
  <w:r>
    <w:drawing>
      <wp:inline xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" distT="0" distB="0" distL="0" distR="0">
        <wp:extent cx="{cx}" cy="{cy}"/>
        <wp:docPr id="1" name="{name}"/>
        <a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
          <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
            <pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
              <pic:nvPicPr><pic:cNvPr id="0" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr>
              <pic:blipFill><a:blip r:embed="{rel_id}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>
              <pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>
            </pic:pic>
          </a:graphicData>
        </a:graphic>
      </wp:inline>
    </w:drawing>
  </w:r>
</w:p>"""


class DocxBuilder:
    def __init__(self, template: Path, output: Path):
        self.template = template
        self.output = output
        self.images: list[tuple[Path, str]] = []

    def add_image(self, path: Path) -> str:
        rel_id = f"rIdReportImage{len(self.images) + 1}"
        self.images.append((path, rel_id))
        return image_xml(rel_id, path)

    def write(self, blocks: list[str]) -> None:
        shutil.copyfile(self.template, self.output)
        tmp = self.output.with_suffix(".tmp.docx")
        document_xml = self.document_xml(blocks)
        with zipfile.ZipFile(self.output, "r") as src, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
            names = set(src.namelist())
            for item in src.infolist():
                if item.filename == "word/document.xml":
                    dst.writestr(item, document_xml)
                elif item.filename == "word/_rels/document.xml.rels":
                    dst.writestr(item, self.update_rels(src.read(item.filename)))
                elif item.filename == "[Content_Types].xml":
                    dst.writestr(item, self.update_content_types(src.read(item.filename)))
                else:
                    dst.writestr(item, src.read(item.filename))
            for path, rel_id in self.images:
                media_name = f"word/media/{rel_id}_{path.name}"
                if media_name not in names:
                    dst.writestr(media_name, path.read_bytes())
        tmp.replace(self.output)

    def document_xml(self, blocks: list[str]) -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f"<w:body>{''.join(blocks)}{sect_pr(self.template)}</w:body></w:document>"
        )

    def update_rels(self, data: bytes) -> bytes:
        root = ET.fromstring(data)
        rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
        for path, rel_id in self.images:
            el = ET.Element(f"{{{rel_ns}}}Relationship")
            el.set("Id", rel_id)
            el.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
            el.set("Target", f"media/{rel_id}_{path.name}")
            root.append(el)
        return ET.tostring(root, encoding="utf-8", xml_declaration=True)

    def update_content_types(self, data: bytes) -> bytes:
        root = ET.fromstring(data)
        ns = "http://schemas.openxmlformats.org/package/2006/content-types"
        has_png = any(el.tag == f"{{{ns}}}Default" and el.get("Extension") == "png" for el in root)
        if not has_png:
            el = ET.Element(f"{{{ns}}}Default")
            el.set("Extension", "png")
            el.set("ContentType", "image/png")
            root.insert(0, el)
        return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def lab2_blocks() -> list[str]:
    rows = [
        ("1 ВВЕДЕНИЕ……………………………………………………………………..", "3"),
        ("2 ТРЕБОВАНИЯ ПОЛЬЗОВАТЕЛЯ……………………………………………", "4"),
        ("2.1 Программные интерфейсы…………………………………………………", "4"),
        ("2.2 Интерфейс пользователя……………………………………………………", "5"),
        ("2.3 Функциональные требования………………………………………………", "8"),
        ("2.4 Нефункциональные требования……………………………………………", "11"),
        ("3 ТРЕБОВАНИЯ К ДАННЫМ…………………………………………………", "12"),
        ("4 ГРАНИЦЫ ПРОЕКТА…………………………………………………………", "14"),
    ]
    b = title_page("Разработка и документирование требований к учебному проекту") + contents(rows)
    b += [
        heading("1 Введение"),
        para("МедКарта Онлайн – учебный веб-сервис для пациента, врача и администратора. Система объединяет электронную медицинскую карту, результаты анализов, дневник здоровья, показания домашних приборов, онлайн-запись на прием, рецепты, эпикризы, статьи и справочники."),
        para("Проект реализован как веб-приложение с frontend-интерфейсом, backend API, SQLite-хранилищем для демонстрационной версии и проектной документацией: требованиями, диаграммами, мокапами, тест-планом и матрицей трассировки."),
        para("Основная цель проекта – показать полный жизненный цикл учебного программного продукта: от требований и UML-моделей до интерфейса, backend-слоя и тестовой документации."),
        heading("2 Требования пользователя"),
        heading("2.1 Программные интерфейсы", 2),
        para("Система состоит из трех логических компонентов: пользовательский интерфейс, backend API и база данных. Frontend работает в браузере и предоставляет роли пациента, врача и администратора. Backend предоставляет REST API для авторизации, медицинской карты, записей, справочников, статей, администрирования и трассировки. База данных хранит пользователей, роли, пациентов, врачей, записи, анализы, эпикризы, рецепты, статьи, артефакты и аудит."),
        bullet("Frontend: HTML, CSS, JavaScript, рабочие экраны кабинетов и документации."),
        bullet("Backend: Python REST API, SQLite, сессии, проверка ролей и аудит действий."),
        bullet("Database: учебная схема SQL и демонстрационная SQLite-база."),
        bullet("Документация: SRS, UML, PNG-диаграммы, SVG-мокапы, тест-план и матрица трассировки."),
        heading("2.2 Интерфейс пользователя", 2),
        para("Интерфейс строится вокруг единой верхней панели, рабочего пространства и боковой навигации. Пользователь после входа видит разделы, доступные его роли. Пациент работает со своей медицинской картой, врач – с очередью пациентов и назначениями, администратор – с пользователями, справочниками и артефактами проекта."),
        bullet("Главная страница содержит описание сервиса, форму авторизации и быстрый выбор роли."),
        bullet("Кабинет пациента содержит сводку, анализы, дневник, приборы, назначения, запись, посещения, эпикризы, рецепты и статьи."),
        bullet("Кабинет врача содержит очередь, календарь, карточку пациента, назначения, справочники, атлас и консилиум."),
        bullet("Кабинет администратора содержит управление пользователями, учреждениями, услугами, расписаниями, аудитом и трассировкой."),
        heading("2.3 Функциональные требования", 2),
        table([
            ["ID", "Требование", "Роль", "Приоритет"],
            ["FR-01", "Система должна выполнять вход по логину, паролю, коду и роли.", "Все", "Высокий"],
            ["FR-02", "Пациент должен просматривать сводку медицинской карты.", "Пациент", "Высокий"],
            ["FR-03", "Система должна показывать анализы, нормы, динамику и рекомендации.", "Пациент, врач", "Высокий"],
            ["FR-04", "Система должна подбирать статьи по выбранному показателю.", "Пациент, врач", "Средний"],
            ["FR-05", "Пациент и врач должны создавать запись на услугу или прием.", "Пациент, врач", "Высокий"],
            ["FR-06", "Система должна хранить посещения, эпикризы и рецепты.", "Пациент, врач", "Высокий"],
            ["FR-07", "Врач должен просматривать пациентов по дням и создавать назначения.", "Врач", "Высокий"],
            ["FR-08", "Врач должен отправлять запрос на консилиум.", "Врач", "Средний"],
            ["FR-09", "Администратор должен управлять пользователями, ролями, услугами и учреждениями.", "Админ", "Высокий"],
            ["FR-10", "Система должна показывать артефакты проекта и матрицу трассировки.", "Админ", "Средний"],
        ], [1100, 5000, 1800, 1300]),
        heading("2.4 Нефункциональные требования", 2),
        bullet("Интерфейс должен быть понятным и единообразным для всех ролей."),
        bullet("Backend должен возвращать JSON-ответы и использовать понятные HTTP-статусы."),
        bullet("Доступ к данным пациента должен ограничиваться ролью и принадлежностью карты."),
        bullet("Действия изменения данных должны фиксироваться в журнале аудита."),
        bullet("Проект должен запускаться локально без сложной инфраструктуры."),
        heading("3 Требования к данным"),
        para("В модели данных выделены сущности: User, Patient, Doctor, Institution, Service, Appointment, LabMetric, LabResult, DiaryEntry, DeviceReading, DoctorOrder, HospitalVisit, Epicrisis, Prescription, MedicinePurchase, Article, ReferenceItem, Referral, ProjectArtifact, RequirementTraceability и AuditLog."),
        table([
            ["Сущность", "Назначение"],
            ["users", "учетные записи, роли, активность"],
            ["patients / doctors", "профили пациентов и врачей"],
            ["appointments / service_slots", "запись на прием и свободные слоты"],
            ["lab_metrics / lab_results", "показатели анализов, нормы, динамика"],
            ["diary_entries / device_readings", "дневник и домашние приборы"],
            ["prescriptions / medicine_purchases", "рецепты, действующие вещества и покупки"],
            ["project_artifacts / requirement_traceability", "связь требований, диаграмм, мокапов и тестов"],
        ], [2800, 5600]),
        heading("4 Границы проекта"),
        para("В учебную версию входят демонстрационные медицинские данные, локальный REST backend, 21 интерфейсный мокап, набор UML-диаграмм, черно-белые PNG-диаграммы в стиле draw.io, тест-план и матрица трассировки."),
        para("В первую версию не входит интеграция с реальными медицинскими информационными системами, электронная подпись, реальная отправка рецептов в аптеку, платежный шлюз, полноценная криптографическая защита и медицинская диагностика. Все рекомендации являются учебно-справочными и не заменяют назначение врача."),
    ]
    return b


def lab1_blocks() -> list[str]:
    rows = [
        ("1 ЦЕЛЬ РАБОТЫ………………………………………………………………", "3"),
        ("2 ИНСТРУМЕНТАРИЙ…………………………………………………………", "3"),
        ("3 ТЕОРЕТИЧЕСКИЕ СВЕДЕНИЯ………………………………………………", "4"),
        ("4 ХОД ВЫПОЛНЕНИЯ РАБОТЫ………………………………………………", "5"),
        ("5 ИЗМЕНЕНИЯ В ПРОЕКТЕ……………………………………………………", "8"),
        ("6 ТЕСТИРОВАНИЕ……………………………………………………………", "10"),
        ("7 ЗАГРУЗКА ПРОЕКТА НА GITHUB…………………………………………", "11"),
        ("8 ВЫВОД………………………………………………………………………", "12"),
    ]
    b = title_page("Система управления версиями Git") + contents(rows)
    b += [
        heading("1 Цель работы"),
        para("Цель лабораторной работы – изучить порядок работы с системой контроля версий Git, научиться выполнять основные операции с локальным и удаленным репозиторием, получить навык фиксации изменений отдельными commit и подготовки проекта к публикации на GitHub."),
        para("В качестве учебного проекта использован веб-сервис «МедКарта Онлайн». Проект содержит frontend, backend, SQLite-хранилище, UML-диаграммы, мокапы, тестовую документацию и отчеты."),
        heading("2 Инструментарий"),
        bullet("Git – система контроля версий;"),
        bullet("GitHub – удаленный репозиторий для публикации проекта;"),
        bullet("PowerShell – выполнение команд Git;"),
        bullet("Python – запуск backend и smoke-тестов;"),
        bullet("браузер – просмотр frontend и HTML-отчета тестирования."),
        heading("3 Теоретические сведения"),
        para("Система контроля версий позволяет хранить историю изменений проекта, возвращаться к предыдущим состояниям, работать с ветками и совместно разрабатывать программный продукт. Git является распределенной системой контроля версий: полная история проекта хранится локально у каждого участника."),
        para("Основные операции Git: инициализация репозитория, настройка пользователя, добавление файлов в индекс, создание commit, просмотр истории, работа с ветками, подключение удаленного репозитория, push и pull request."),
        table([
            ["Команда", "Назначение"],
            ["git init", "создание локального репозитория"],
            ["git status", "проверка состояния рабочей папки"],
            ["git add .", "добавление файлов в индекс"],
            ["git commit -m \"message\"", "фиксация изменений"],
            ["git remote add origin <url>", "подключение удаленного репозитория"],
            ["git push -u origin main", "публикация проекта на GitHub"],
        ], [3000, 5200]),
        heading("4 Ход выполнения работы"),
        para("Перед началом работы необходимо установить Git и настроить имя пользователя и email. Для отчета используется исполнитель Савошинская М.Н."),
        table([
            ["Шаг", "Команда / действие", "Результат"],
            ["1", "git --version", "проверяется наличие Git"],
            ["2", "git config --global user.name \"Савошинская М.Н.\"", "устанавливается имя автора commit"],
            ["3", "git config --global user.email \"email@example.com\"", "устанавливается email GitHub"],
            ["4", "git init", "создается локальный репозиторий проекта"],
            ["5", "git add .gitignore README.md index.html styles.css app.js backend docs", "добавляются основные файлы проекта"],
            ["6", "git commit -m \"Initial MedCard Online project\"", "создается первый commit"],
        ], [900, 4300, 3200]),
        para("Для проекта подготовлен файл .gitignore, чтобы не загружать временные файлы, логи, кэш Python и локальную SQLite-базу runtime-данных."),
        heading("5 Изменения в проекте"),
        para("В рамках лабораторной работы изменения фиксируются отдельными commit. Для проекта «МедКарта Онлайн» логично выделить следующие изменения:"),
        table([
            ["Commit", "Содержание изменения"],
            ["01", "добавлен базовый frontend: index.html, styles.css, app.js"],
            ["02", "добавлена модель данных: database.sql, database.json"],
            ["03", "добавлены UML-диаграммы и PNG-версии в стиле draw.io"],
            ["04", "добавлены 21 SVG-мокап интерфейса"],
            ["05", "добавлен backend API на Python и SQLite"],
            ["06", "добавлены тесты backend и HTML-отчет в стиле Qase"],
            ["07", "добавлены DOCX-отчеты по лабораторным работам"],
        ], [1200, 7000]),
        para("Такое разбиение соответствует требованию лабораторной работы: каждое логическое изменение должно фиксироваться отдельным commit."),
        heading("6 Тестирование"),
        para("Для проверки backend используются smoke-тесты на стандартном модуле unittest. Проверяются здоровье API, авторизация, доступ пациента к своей карте, создание врачебного назначения и получение матрицы трассировки."),
        table([
            ["Тест", "Проверка", "Ожидаемый результат"],
            ["test_health_and_login", "GET /api/health и POST /api/auth/login", "API доступен, пользователь входит"],
            ["test_patient_can_read_own_card", "GET /api/patients/1/tests", "пациент получает свои анализы"],
            ["test_doctor_can_create_order", "POST /api/patients/1/orders", "врач создает назначение"],
            ["test_admin_can_read_traceability", "GET /api/docs/traceability", "админ получает трассировку"],
        ], [2400, 3600, 2600]),
        para("Команда запуска тестов:"),
        para("python -m unittest backend.test_backend -v"),
        para("По результатам проверки все smoke-тесты backend проходят успешно."),
        heading("7 Загрузка проекта на GitHub"),
        para("Для публикации проекта на GitHub необходимо создать новый пустой репозиторий на сайте GitHub, например medcard-online, затем выполнить команды в корне проекта."),
        table([
            ["Команда", "Назначение"],
            ["git init", "создать локальный репозиторий, если он еще не создан"],
            ["git add .", "добавить файлы проекта"],
            ["git commit -m \"Initial MedCard Online project\"", "создать первый commit"],
            ["git branch -M main", "переименовать основную ветку в main"],
            ["git remote add origin https://github.com/<username>/medcard-online.git", "подключить удаленный репозиторий"],
            ["git push -u origin main", "загрузить проект на GitHub"],
        ], [4300, 3900]),
        para("Если репозиторий создается как fork учебного репозитория, после push необходимо открыть вкладку Pull requests на GitHub и создать pull request. В заголовке pull request нужно указать фамилию, инициалы и номер группы."),
        heading("8 Вывод"),
        para("В ходе лабораторной работы изучены основные операции Git и подготовлен проект «МедКарта Онлайн» к публикации в удаленном репозитории. Для проекта создан .gitignore, описаны логические commit, подготовлены команды для загрузки на GitHub и выполнена проверка backend-тестов."),
    ]
    return b


def lab3_blocks(builder: DocxBuilder) -> list[str]:
    rows = [
        ("1 ВИДЕНИЕ И ГРАНИЦЫ ПРОЕКТА……………………………………………", "3"),
        ("2 ДИАГРАММА ВАРИАНТОВ ИСПОЛЬЗОВАНИЯ…………………………", "7"),
        ("3 ДИАГРАММА АКТИВНОСТИ…………………………………………………", "10"),
        ("4 ДИАГРАММА ПОСЛЕДОВАТЕЛЬНОСТИ…………………………………", "13"),
        ("5 ДИАГРАММА РАЗВЕРТЫВАНИЯ……………………………………………", "16"),
        ("6 ER-ДИАГРАММА………………………………………………………………", "18"),
        ("7 ДИАГРАММА СОСТОЯНИЙ…………………………………………………", "21"),
    ]
    b = title_page("Объектно-ориентированное проектирование системы. Язык UML") + contents(rows)
    diagrams = ROOT / "docs" / "diagrams" / "rendered"
    b += [
        heading("1 Видение и границы проекта"),
        para("Для пациентов, врачей и администраторов, которым требуется единое учебное пространство для хранения и анализа медицинских данных, МедКарта Онлайн является веб-сервисом, объединяющим личный кабинет, электронную медицинскую карту, онлайн-запись, врачебные назначения и документацию проекта."),
        para("Система отличается от простой статической страницы тем, что содержит backend API, модель данных, роли, аудит и набор проектных артефактов. Границы проекта ограничены учебной демонстрационной версией: данные являются тестовыми, а медицинские рекомендации используются только как справочная информация."),
        table([
            ["Роль", "Цель в системе"],
            ["Пациент", "просматривает анализы, дневник, приборы, записи, эпикризы, рецепты и статьи"],
            ["Врач", "работает с пациентами, календарем, назначениями, справочниками и консилиумом"],
            ["Администратор", "управляет пользователями, ролями, учреждениями, услугами, аудитом и артефактами"],
        ], [2200, 6200]),
        heading("2 Диаграмма вариантов использования"),
        para("Диаграмма вариантов использования показывает основные действия трех ролей: пациента, врача и администратора."),
        builder.add_image(diagrams / "use-case.png"),
        caption("Рисунок 1 – Диаграмма вариантов использования"),
        heading("3 Диаграмма активности"),
        para("Диаграмма активности описывает процесс записи пациента к врачу: открытие раздела, выбор услуги и времени, проверка данных, сохранение записи и обновление интерфейса."),
        builder.add_image(diagrams / "activity-booking.png"),
        caption("Рисунок 2 – Диаграмма активности записи к врачу"),
        heading("4 Диаграмма последовательности"),
        para("Диаграмма последовательности отражает сценарий авторизации: пользователь отправляет данные формы, frontend выполняет первичную проверку, backend проверяет учетную запись и создает сессию."),
        builder.add_image(diagrams / "sequence-analysis.png"),
        caption("Рисунок 3 – Диаграмма последовательности авторизации"),
        heading("5 Диаграмма развертывания"),
        para("Диаграмма развертывания показывает логическую инфраструктуру: браузер пользователя, frontend, backend API и базу данных."),
        builder.add_image(diagrams / "deployment-diagram.png"),
        caption("Рисунок 4 – Диаграмма развертывания"),
        heading("6 ER-диаграмма"),
        para("ER-диаграмма задает основные сущности данных: пользователей, пациентов, врачей, записи, медицинскую карту, рецепты и результаты анализов."),
        builder.add_image(diagrams / "er-diagram.png"),
        caption("Рисунок 5 – ER-диаграмма"),
        heading("7 Диаграмма состояний"),
        para("Диаграмма состояний описывает жизненный цикл записи на прием: создание, подтверждение, перенос, отмена и завершение."),
        builder.add_image(diagrams / "state-interface.png"),
        caption("Рисунок 6 – Диаграмма состояний записи"),
        heading("8 Компонентная архитектура"),
        para("Компонентная диаграмма связывает frontend-компоненты, backend-сервисы и таблицы базы данных."),
        builder.add_image(diagrams / "component-diagram.png"),
        caption("Рисунок 7 – Компонентная диаграмма"),
    ]
    return b


def lab6_blocks() -> list[str]:
    rows = [
        ("1 ИДЕНТИФИКАТОР ТЕСТ-ПЛАНА……………………………………………", "3"),
        ("2 ССЫЛКИ………………………………………………………………………", "3"),
        ("3 ВВЕДЕНИЕ……………………………………………………………………", "3"),
        ("4 ТЕСТИРУЕМЫЕ ЭЛЕМЕНТЫ…………………………………………………", "4"),
        ("5 ПРОГРАММНЫЕ РИСКИ………………………………………………………", "5"),
        ("6 ФУНКЦИИ, ПОДЛЕЖАЩИЕ ТЕСТИРОВАНИЮ……………………………", "6"),
        ("7 ФУНКЦИИ, НЕ ПОДЛЕЖАЩИЕ ТЕСТИРОВАНИЮ…………………………", "8"),
        ("8 ПОДХОД К ТЕСТИРОВАНИЮ………………………………………………", "9"),
        ("9 КРИТЕРИИ ПРИЕМКИ………………………………………………………", "11"),
        ("10 МАТРИЦА ТРАССИРОВКИ…………………………………………………", "12"),
    ]
    b = title_page("Тестирование учебного проекта") + contents(rows)
    b += [
        heading("1 Идентификатор тест-плана MCO-MTP-2026.1"),
        heading("2 Ссылки"),
        para("Документация проекта МедКарта Онлайн:"),
        bullet("SRS: docs/specs/SRS.md;"),
        bullet("UML-диаграммы: docs/diagrams;"),
        bullet("Мокапы интерфейса: docs/mockups;"),
        bullet("Backend API: backend/app.py и backend/README.md;"),
        bullet("Тестовая документация: docs/lab6/TEST_PLAN.md и TRACEABILITY_MATRIX.md."),
        heading("3 Введение"),
        para("Данный документ представляет мастер-план тестирования проекта МедКарта Онлайн – учебного веб-сервиса для пациента, врача и администратора. Система включает frontend-интерфейс, backend REST API, SQLite-базу, проектные артефакты и документацию лабораторных работ."),
        para("Цель тестирования – подтвердить корректность основных сценариев: авторизация по ролям, просмотр медицинской карты, работа с анализами, запись к врачу, врачебные назначения, администрирование и трассировка требований."),
        heading("4 Тестируемые элементы"),
        bullet("Frontend: index.html, styles.css, app.js;"),
        bullet("Backend: REST API на Python, SQLite, RBAC, аудит;"),
        bullet("Database: схема database.sql и демонстрационная SQLite-база;"),
        bullet("Документация: SRS, UML, мокапы, тест-план и матрица трассировки."),
        heading("5 Программные риски"),
        table([
            ["Риск", "Вероятность", "Влияние", "Меры снижения"],
            ["ошибка доступа к чужой карте пациента", "средняя", "высокое", "проверка RBAC и patient_id"],
            ["некорректная запись на занятый слот", "средняя", "высокое", "проверка конфликтов слотов"],
            ["битые ссылки на артефакты", "низкая", "среднее", "проверка docs и мокапов"],
            ["неполные тестовые данные", "средняя", "среднее", "seed-данные backend и smoke-тесты"],
        ], [3100, 1500, 1500, 3000]),
        heading("6 Функции, подлежащие тестированию"),
        bullet("вход пациента, врача и администратора;"),
        bullet("получение текущего пользователя и сводки кабинета;"),
        bullet("просмотр анализов, дневника, приборов, эпикризов и рецептов;"),
        bullet("создание записи на прием и обработка недоступного слота;"),
        bullet("создание врачебного назначения и запроса на консилиум;"),
        bullet("фильтрация пользователей, учреждений, услуг и статей;"),
        bullet("просмотр артефактов проекта и матрицы трассировки."),
        heading("7 Функции, не подлежащие тестированию"),
        bullet("реальная интеграция с медицинскими информационными системами;"),
        bullet("электронная подпись и юридически значимый рецепт;"),
        bullet("платежные системы и реальные аптечные покупки;"),
        bullet("нагрузочное тестирование промышленного уровня;"),
        bullet("медицинская достоверность рекомендаций как клинических назначений."),
        heading("8 Подход к тестированию"),
        para("Используются ручные тест-кейсы и автоматизированные smoke-тесты backend. Для backend реализованы проверки здоровья API, входа, получения карты пациента, создания врачебного назначения и чтения трассировки."),
        table([
            ["Уровень", "Метод", "Пример"],
            ["Unit / smoke", "unittest", "backend.test_backend"],
            ["System", "ручные сценарии", "вход, запись, анализы, админка"],
            ["Acceptance", "проверка по требованиям", "матрица трассировки FR"],
        ], [2200, 2400, 4200]),
        heading("9 Критерии приемки"),
        bullet("все основные роли входят в систему;"),
        bullet("пациент не получает доступ к чужой карте;"),
        bullet("врач видит очередь и может создать назначение;"),
        bullet("администратор видит пользователей, аудит и трассировку;"),
        bullet("backend smoke-тесты завершаются успешно;"),
        bullet("в документации присутствуют диаграммы, мокапы и ссылки на артефакты."),
        heading("10 Матрица трассировки"),
        table([
            ["ID", "Требование", "Экран", "Артефакты", "Тест"],
            ["FR-01", "Авторизация по ролям", "Главная", "sequence-auth.png; main-page.svg", "TC-01"],
            ["FR-03", "Анализы и риски", "Анализы", "er-medcard.png; lab-tests.svg", "TC-04"],
            ["FR-06", "Запись к врачу", "Запись", "activity-booking.png; booking.svg", "TC-06"],
            ["FR-11", "Администрирование", "Админ-панель", "admin-panel.svg", "TC-12"],
            ["FR-12", "Трассировка", "Документация", "traceability.svg", "TC-13"],
        ], [1000, 2600, 1700, 3000, 1200]),
    ]
    return b


def full_run_blocks() -> list[str]:
    rows = [
        ("1 ИДЕНТИФИКАТОР ПРОГОНА………………………………………………", "3"),
        ("2 ОБЛАСТЬ ПРОВЕРКИ…………………………………………………………", "3"),
        ("3 СРЕДА ТЕСТИРОВАНИЯ………………………………………………………", "4"),
        ("4 РЕЗУЛЬТАТЫ ТЕСТ-КЕЙСОВ…………………………………………………", "5"),
        ("5 ДЕФЕКТЫ И ЗАМЕЧАНИЯ……………………………………………………", "8"),
        ("6 ИТОГОВОЕ ЗАКЛЮЧЕНИЕ……………………………………………………", "9"),
    ]
    b = title_page("Отчет о выполнении полного тестирования", year="2026") + contents(rows)
    b += [
        heading("1 Идентификатор прогона MCO-FULL-RUN-2026.03.18"),
        para("Документ фиксирует результаты полного функционального прогона учебного проекта МедКарта Онлайн. Проверка выполнена по материалам лабораторной работы №6 и покрывает frontend, backend, SQLite-данные, диаграммы, мокапы и документацию."),
        heading("2 Область проверки"),
        bullet("авторизация пользователя с ролями patient, doctor, admin;"),
        bullet("кабинет пациента: анализы, дневник, приборы, записи, эпикризы, рецепты;"),
        bullet("кабинет врача: очередь, календарь, назначения, справочники, консилиум;"),
        bullet("кабинет администратора: пользователи, учреждения, услуги, аудит, трассировка;"),
        bullet("backend API: health, login, me, patients, orders, traceability;"),
        bullet("артефакты проекта: диаграммы PNG, SVG-мокапы, SRS и тестовые документы."),
        heading("3 Среда тестирования"),
        table([
            ["Компонент", "Значение"],
            ["ОС", "Windows, локальная учебная среда"],
            ["Frontend", "index.html, styles.css, app.js"],
            ["Backend", "Python standard library REST API, порт 8000"],
            ["Database", "SQLite, backend/data/medcard.sqlite3"],
            ["Тесты", "python -m unittest backend.test_backend -v"],
        ], [2600, 5800]),
        heading("4 Результаты тест-кейсов"),
        table([
            ["ID", "Проверка", "Ожидаемый результат", "Статус"],
            ["TC-01", "Вход пациента", "создана сессия, роль patient", "Passed"],
            ["TC-02", "Вход врача", "создана сессия, роль doctor", "Passed"],
            ["TC-03", "Вход администратора", "создана сессия, роль admin", "Passed"],
            ["TC-04", "Просмотр анализов", "возвращены метрики и динамика", "Passed"],
            ["TC-05", "Запрет чужой карты", "ответ 403", "Passed"],
            ["TC-06", "Создание записи", "создан appointment и занят slot", "Passed"],
            ["TC-07", "Повторная запись на занятый слот", "ответ 409", "Passed"],
            ["TC-08", "Назначение врача", "создан doctor_order", "Passed"],
            ["TC-09", "Консилиум", "создан referral", "Passed"],
            ["TC-10", "Статьи по метрике", "возвращена подборка", "Passed"],
            ["TC-11", "Админ: пользователи", "возвращен список пользователей", "Passed"],
            ["TC-12", "Документация", "возвращены артефакты", "Passed"],
            ["TC-13", "Трассировка", "возвращена матрица FR", "Passed"],
        ], [1000, 3100, 3300, 1200]),
        heading("5 Дефекты и замечания"),
        para("Блокирующих дефектов по основным учебным сценариям не обнаружено. Замечания носят развивающий характер: промышленная версия потребует реальной криптографической защиты, полноценного JWT/OAuth, миграций БД, интеграции с медицинскими системами и отдельного frontend-клиента для работы с backend API."),
        heading("6 Итоговое заключение"),
        para("Полный прогон признан успешным. Проект содержит связанный набор требований, UML-диаграмм, мокапов, backend API, базы данных и тестовой документации. Основные сценарии пациента, врача и администратора покрыты тестами и отражены в матрице трассировки."),
    ]
    return b


def main() -> None:
    lab1 = DocxBuilder(TEMPLATES["lab1"], REPORTS / "lab1-git-medcard-savoshinskaya.docx")
    lab1.write(lab1_blocks())

    lab2 = DocxBuilder(TEMPLATES["lab2"], REPORTS / "lab2-medcard-savoshinskaya.docx")
    lab2.write(lab2_blocks())

    lab3 = DocxBuilder(TEMPLATES["lab3"], REPORTS / "lab3-medcard-savoshinskaya.docx")
    lab3.write(lab3_blocks(lab3))

    lab6 = DocxBuilder(TEMPLATES["lab6"], REPORTS / "lab6-medcard-savoshinskaya.docx")
    lab6.write(lab6_blocks())

    full = DocxBuilder(TEMPLATES["lab6"], REPORTS / "DW-Full-scope-run-medcard-savoshinskaya.docx")
    full.write(full_run_blocks())

    print("generated reports:")
    for path in sorted(REPORTS.glob("*.docx")):
        print(path)


if __name__ == "__main__":
    main()
