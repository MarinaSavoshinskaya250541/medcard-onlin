# -*- coding: utf-8 -*-
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs" / "qase-report"
OUT.mkdir(parents=True, exist_ok=True)


CASES = [
    {
        "id": "TC-001",
        "suite": "Авторизация",
        "title": "Вход пациента",
        "status": "passed",
        "severity": "critical",
        "duration": 1.2,
        "automation": "manual",
        "requirements": ["FR-01"],
        "steps": [
            ["Открыть главную страницу", "Главная страница отображается"],
            ["Выбрать роль Пациент", "В форме выбран пациент"],
            ["Ввести логин, пароль и код", "Поля заполнены"],
            ["Нажать Войти", "Открывается кабинет пациента"],
        ],
    },
    {
        "id": "TC-002",
        "suite": "Авторизация",
        "title": "Вход врача",
        "status": "passed",
        "severity": "critical",
        "duration": 1.0,
        "automation": "manual",
        "requirements": ["FR-01", "FR-07"],
        "steps": [
            ["Выбрать роль Врач", "Форма переключается на врача"],
            ["Отправить корректные данные", "Открывается рабочее место врача"],
        ],
    },
    {
        "id": "TC-003",
        "suite": "Авторизация",
        "title": "Вход администратора",
        "status": "passed",
        "severity": "critical",
        "duration": 1.1,
        "automation": "manual",
        "requirements": ["FR-01", "FR-09"],
        "steps": [["Войти как администратор", "Открывается админ-панель"]],
    },
    {
        "id": "TC-004",
        "suite": "Авторизация",
        "title": "Ошибка при пустом логине",
        "status": "passed",
        "severity": "major",
        "duration": 0.8,
        "automation": "manual",
        "requirements": ["FR-01"],
        "steps": [["Очистить логин и отправить форму", "Показывается сообщение о необходимости заполнить поля"]],
    },
    {
        "id": "TC-005",
        "suite": "Кабинет пациента",
        "title": "Просмотр сводки медицинской карты",
        "status": "passed",
        "severity": "major",
        "duration": 1.3,
        "automation": "manual",
        "requirements": ["FR-02"],
        "steps": [["Войти как пациент", "Видны показатели, записи, приборы и рецепты"]],
    },
    {
        "id": "TC-006",
        "suite": "Анализы",
        "title": "Просмотр анализов и графика",
        "status": "passed",
        "severity": "critical",
        "duration": 1.7,
        "automation": "manual",
        "requirements": ["FR-03"],
        "steps": [["Открыть Анализы и риски", "Отображаются метрики, нормы, график и рекомендации"]],
    },
    {
        "id": "TC-007",
        "suite": "Анализы",
        "title": "Смена показателя анализа",
        "status": "passed",
        "severity": "major",
        "duration": 1.4,
        "automation": "manual",
        "requirements": ["FR-03", "FR-04"],
        "steps": [["Выбрать HbA1c вместо гемоглобина", "График и связанные статьи перестраиваются"]],
    },
    {
        "id": "TC-008",
        "suite": "Дневник",
        "title": "Добавление записи дневника",
        "status": "passed",
        "severity": "major",
        "duration": 1.5,
        "automation": "manual",
        "requirements": ["FR-02"],
        "steps": [["Заполнить тип, значение и комментарий", "Запись появляется в дневнике пациента"]],
    },
    {
        "id": "TC-009",
        "suite": "Приборы",
        "title": "Импорт демонстрационных показаний",
        "status": "passed",
        "severity": "minor",
        "duration": 1.1,
        "automation": "manual",
        "requirements": ["FR-02"],
        "steps": [["Нажать Загрузить пример из памяти", "Добавляются показания глюкометра и тонометра"]],
    },
    {
        "id": "TC-010",
        "suite": "Запись",
        "title": "Создание записи на услугу ОМС",
        "status": "passed",
        "severity": "critical",
        "duration": 2.0,
        "automation": "manual",
        "requirements": ["FR-05"],
        "steps": [["Выбрать услугу ОМС и свободное время", "Запись появляется в списке активных посещений"]],
    },
    {
        "id": "TC-011",
        "suite": "Запись",
        "title": "Создание платной записи",
        "status": "passed",
        "severity": "major",
        "duration": 1.9,
        "automation": "manual",
        "requirements": ["FR-05"],
        "steps": [["Выбрать платную консультацию", "Запись сохраняется со сведениями об учреждении и цене"]],
    },
    {
        "id": "TC-012",
        "suite": "Медицинские документы",
        "title": "Просмотр посещений больниц",
        "status": "passed",
        "severity": "major",
        "duration": 1.0,
        "automation": "manual",
        "requirements": ["FR-06"],
        "steps": [["Открыть Посещения больниц", "Видны учреждение, отделение, причина и результат"]],
    },
    {
        "id": "TC-013",
        "suite": "Медицинские документы",
        "title": "Просмотр полного эпикриза",
        "status": "passed",
        "severity": "major",
        "duration": 1.2,
        "automation": "manual",
        "requirements": ["FR-06"],
        "steps": [["Открыть Эпикризы и выписки", "Показываются диагноз, жалобы, исследования, лечение и рекомендации"]],
    },
    {
        "id": "TC-014",
        "suite": "Рецепты",
        "title": "Просмотр рецептов и покупок",
        "status": "passed",
        "severity": "major",
        "duration": 1.3,
        "automation": "manual",
        "requirements": ["FR-06"],
        "steps": [["Открыть Рецепты и покупки", "Показываются активные рецепты, действующее вещество и покупки"]],
    },
    {
        "id": "TC-015",
        "suite": "Статьи",
        "title": "Фильтрация статей по теме",
        "status": "passed",
        "severity": "minor",
        "duration": 0.9,
        "automation": "manual",
        "requirements": ["FR-04"],
        "steps": [["Выбрать тему Сердце", "В списке остаются статьи по сердцу"]],
    },
    {
        "id": "TC-016",
        "suite": "Кабинет врача",
        "title": "Просмотр очереди пациентов",
        "status": "passed",
        "severity": "critical",
        "duration": 1.4,
        "automation": "manual",
        "requirements": ["FR-07"],
        "steps": [["Войти врачом и открыть пациентов по дням", "Видны время, пациент, причина, формат и статус"]],
    },
    {
        "id": "TC-017",
        "suite": "Кабинет врача",
        "title": "Создание врачебного назначения",
        "status": "passed",
        "severity": "critical",
        "duration": 0.6,
        "automation": "automated",
        "requirements": ["FR-07"],
        "steps": [["POST /api/patients/1/orders", "Backend возвращает id созданного назначения"]],
    },
    {
        "id": "TC-018",
        "suite": "Кабинет врача",
        "title": "Создание запроса на консилиум",
        "status": "passed",
        "severity": "major",
        "duration": 1.2,
        "automation": "manual",
        "requirements": ["FR-08"],
        "steps": [["Заполнить специалиста, раздел карты и причину", "Запрос появляется в списке консилиумов"]],
    },
    {
        "id": "TC-019",
        "suite": "Администрирование",
        "title": "Просмотр пользователей и ролей",
        "status": "passed",
        "severity": "critical",
        "duration": 1.0,
        "automation": "manual",
        "requirements": ["FR-09"],
        "steps": [["Открыть Пользователи и роли", "Администратор видит список и фильтры"]],
    },
    {
        "id": "TC-020",
        "suite": "Администрирование",
        "title": "Просмотр каталога учреждений и услуг",
        "status": "passed",
        "severity": "major",
        "duration": 1.1,
        "automation": "manual",
        "requirements": ["FR-09"],
        "steps": [["Открыть Учреждения и услуги", "Показываются учреждения, услуги, врачи, цена и слоты"]],
    },
    {
        "id": "TC-021",
        "suite": "Документация",
        "title": "Просмотр артефактов проекта",
        "status": "passed",
        "severity": "major",
        "duration": 0.5,
        "automation": "automated",
        "requirements": ["FR-10"],
        "steps": [["GET /api/docs/artifacts", "Backend возвращает список SRS, диаграмм, мокапов и тестов"]],
    },
    {
        "id": "TC-022",
        "suite": "Документация",
        "title": "Матрица трассировки требований",
        "status": "passed",
        "severity": "major",
        "duration": 0.5,
        "automation": "automated",
        "requirements": ["FR-10"],
        "steps": [["GET /api/docs/traceability", "Backend возвращает связи требований, экранов и тестов"]],
    },
    {
        "id": "TC-023",
        "suite": "Безопасность",
        "title": "Пациент не может открыть чужую карту",
        "status": "passed",
        "severity": "critical",
        "duration": 0.7,
        "automation": "automated",
        "requirements": ["NFR-SEC"],
        "steps": [["GET /api/patients/2/tests с токеном пациента 1", "Backend возвращает 403 Forbidden"]],
    },
    {
        "id": "TC-024",
        "suite": "Ограничения",
        "title": "Проверка реальной интеграции с МИС",
        "status": "skipped",
        "severity": "minor",
        "duration": 0.0,
        "automation": "manual",
        "requirements": ["OUT-OF-SCOPE"],
        "steps": [["Проверить обмен с внешней медицинской системой", "Не выполняется: не входит в учебный объем"]],
    },
]

DEFECTS = [
    {
        "id": "BUG-001",
        "title": "Промышленная криптографическая авторизация не реализована",
        "severity": "medium",
        "status": "known limitation",
        "linked": ["TC-001", "TC-002", "TC-003"],
    },
    {
        "id": "BUG-002",
        "title": "Интеграция с реальными медицинскими системами отсутствует",
        "severity": "low",
        "status": "out of scope",
        "linked": ["TC-024"],
    },
]

RUN = {
    "title": "MedCard Online Full Regression Run",
    "project": "МедКарта Онлайн",
    "author": "Савошинская М.Н.",
    "environment": "Windows, local frontend, Python backend, SQLite",
    "started_at": "2026-05-31 17:45",
    "finished_at": "2026-05-31 18:04",
    "duration": "19m 12s",
    "browser": "Desktop browser",
    "backend": "http://127.0.0.1:8000/api",
    "frontend": "index.html / локальный сервер",
    "version": "MCO-2026.05",
}


def status_counts():
    values = {"passed": 0, "failed": 0, "skipped": 0, "blocked": 0}
    for case in CASES:
        values[case["status"]] = values.get(case["status"], 0) + 1
    return values


def pct(value: int, total: int) -> str:
    return f"{round(value / total * 100)}%" if total else "0%"


def h(text):
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render():
    counts = status_counts()
    total = len(CASES)
    passed_pct = pct(counts["passed"], total)
    suites = sorted(set(c["suite"] for c in CASES))
    automated = sum(1 for c in CASES if c["automation"] == "automated")
    duration = round(sum(c["duration"] for c in CASES), 1)
    data_json = json.dumps({"run": RUN, "cases": CASES, "defects": DEFECTS}, ensure_ascii=False)
    rows = []
    cards = []
    for case in CASES:
        steps = "".join(
            f"<li><b>{h(step)}</b><span>{h(result)}</span></li>" for step, result in case["steps"]
        )
        reqs = "".join(f"<em>{h(req)}</em>" for req in case["requirements"])
        rows.append(
            f"""
            <article class="case" data-status="{case['status']}" data-suite="{h(case['suite'])}" data-text="{h(case['id'] + ' ' + case['title'])}">
              <button class="case-head" type="button">
                <span class="status {case['status']}">{case['status'].upper()}</span>
                <strong>{h(case['id'])}</strong>
                <span class="case-title">{h(case['title'])}</span>
                <small>{h(case['suite'])} · {h(case['severity'])} · {case['duration']}s</small>
              </button>
              <div class="case-body">
                <div class="reqs">{reqs}</div>
                <ol>{steps}</ol>
              </div>
            </article>"""
        )
    for label, value, sub, cls in [
        ("Total", total, "test cases", ""),
        ("Passed", counts["passed"], passed_pct, "good"),
        ("Skipped", counts["skipped"], "out of scope", "warn"),
        ("Failed", counts["failed"], "no blockers", "bad"),
        ("Automated", automated, "backend smoke", ""),
        ("Duration", f"{duration}s", "case time", ""),
    ]:
        cards.append(f'<div class="metric {cls}"><span>{label}</span><strong>{value}</strong><small>{sub}</small></div>')
    suite_options = "".join(f'<option value="{h(s)}">{h(s)}</option>' for s in suites)
    defects = "".join(
        f"""
        <tr>
          <td>{h(d['id'])}</td>
          <td>{h(d['title'])}</td>
          <td><span class="pill">{h(d['severity'])}</span></td>
          <td>{h(d['status'])}</td>
          <td>{', '.join(h(x) for x in d['linked'])}</td>
        </tr>"""
        for d in DEFECTS
    )
    trace = "".join(
        f"<tr><td>{h(req)}</td><td>{sum(1 for c in CASES if req in c['requirements'])}</td><td>{', '.join(c['id'] for c in CASES if req in c['requirements'])}</td></tr>"
        for req in sorted({r for c in CASES for r in c["requirements"] if not r.startswith("OUT")})
    )
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{h(RUN['project'])} · Qase-like public report</title>
  <style>
    :root {{
      --bg: #f5f7fb; --surface: #fff; --line: #dbe2ea; --text: #111827; --muted: #657083;
      --blue: #2563eb; --green: #16a34a; --red: #dc2626; --amber: #d97706; --purple: #7c3aed;
      --shadow: 0 18px 44px rgba(15, 23, 42, .10);
    }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; background: var(--bg); color: var(--text); font: 14px/1.5 Arial, Helvetica, sans-serif; }}
    header {{ background: #0f172a; color: white; padding: 26px 36px; }}
    header .top {{ display:flex; justify-content:space-between; gap:24px; align-items:flex-start; }}
    h1 {{ margin: 8px 0 6px; font-size: 30px; }}
    h2 {{ margin: 0 0 16px; font-size: 20px; }}
    .logo {{ font-weight: 800; letter-spacing: .02em; color: #c7d2fe; }}
    .run-meta {{ display:grid; gap:4px; color:#cbd5e1; text-align:right; }}
    main {{ max-width: 1240px; margin: 0 auto; padding: 26px 28px 60px; }}
    .summary {{ display:grid; grid-template-columns: 290px 1fr; gap:20px; margin-top:-46px; align-items:stretch; }}
    .donut, .panel, .metric, .case, .filters {{ background:var(--surface); border:1px solid var(--line); border-radius:12px; box-shadow: var(--shadow); }}
    .donut {{ padding:22px; display:grid; place-items:center; text-align:center; }}
    .ring {{ width:160px; height:160px; border-radius:50%; background:conic-gradient(var(--green) 0 {passed_pct}, var(--amber) {passed_pct} 100%); display:grid; place-items:center; }}
    .ring div {{ width:104px; height:104px; border-radius:50%; background:white; display:grid; place-items:center; }}
    .ring strong {{ font-size:28px; }}
    .metrics {{ display:grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap:14px; }}
    .metric {{ padding:18px; box-shadow:none; }}
    .metric span {{ display:block; color:var(--muted); font-size:12px; text-transform:uppercase; font-weight:700; }}
    .metric strong {{ display:block; margin-top:5px; font-size:28px; }}
    .metric small {{ color:var(--muted); }}
    .metric.good strong {{ color:var(--green); }} .metric.bad strong {{ color:var(--red); }} .metric.warn strong {{ color:var(--amber); }}
    .panel {{ margin-top:22px; padding:22px; box-shadow:none; }}
    .filters {{ margin-top:22px; padding:16px; display:flex; gap:12px; flex-wrap:wrap; align-items:center; box-shadow:none; }}
    input, select {{ min-height:38px; border:1px solid var(--line); border-radius:8px; padding:8px 10px; background:white; }}
    input {{ flex:1; min-width:260px; }}
    .tabs {{ display:flex; gap:8px; flex-wrap:wrap; }}
    .tab {{ border:1px solid var(--line); background:white; border-radius:999px; padding:8px 12px; cursor:pointer; font-weight:700; }}
    .tab.active {{ background:#eff6ff; color:var(--blue); border-color:#bfdbfe; }}
    .case {{ margin-top:12px; overflow:hidden; box-shadow:none; }}
    .case-head {{ width:100%; border:0; background:white; display:grid; grid-template-columns:100px 82px 1fr 250px; gap:12px; align-items:center; padding:14px 16px; text-align:left; cursor:pointer; }}
    .case-title {{ font-weight:700; }}
    .case-head small {{ color:var(--muted); text-align:right; }}
    .status {{ display:inline-flex; justify-content:center; border-radius:999px; padding:5px 8px; font-size:11px; font-weight:800; }}
    .status.passed {{ color:#166534; background:#dcfce7; }}
    .status.failed {{ color:#991b1b; background:#fee2e2; }}
    .status.skipped {{ color:#92400e; background:#fef3c7; }}
    .status.blocked {{ color:#581c87; background:#f3e8ff; }}
    .case-body {{ display:none; border-top:1px solid var(--line); padding:0 20px 18px 128px; }}
    .case.open .case-body {{ display:block; }}
    .case-body ol {{ margin: 12px 0 0; padding-left: 20px; }}
    .case-body li {{ margin:10px 0; }}
    .case-body li span {{ display:block; color:var(--muted); }}
    .reqs {{ margin-top:14px; display:flex; gap:8px; flex-wrap:wrap; }}
    .reqs em, .pill {{ font-style:normal; background:#eef2ff; color:#3730a3; padding:4px 8px; border-radius:999px; font-size:12px; font-weight:700; }}
    table {{ width:100%; border-collapse:collapse; }}
    th, td {{ border-bottom:1px solid var(--line); padding:10px; text-align:left; vertical-align:top; }}
    th {{ color:var(--muted); font-size:12px; text-transform:uppercase; }}
    .grid2 {{ display:grid; grid-template-columns: 1fr 1fr; gap:18px; }}
    .env {{ display:grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap:10px; }}
    .env div {{ background:#f8fafc; border:1px solid var(--line); border-radius:8px; padding:10px; }}
    .env span {{ display:block; color:var(--muted); font-size:12px; }}
    footer {{ color:var(--muted); text-align:center; padding:28px; }}
    @media (max-width: 850px) {{
      header .top, .summary, .grid2 {{ display:block; }}
      .run-meta {{ text-align:left; margin-top:16px; }}
      .metrics {{ grid-template-columns: repeat(2, minmax(0,1fr)); margin-top:14px; }}
      .case-head {{ grid-template-columns: 1fr; }}
      .case-head small {{ text-align:left; }}
      .case-body {{ padding: 0 16px 16px; }}
    }}
  </style>
</head>
<body>
  <header>
    <div class="top">
      <div>
        <div class="logo">QASE-STYLE PUBLIC REPORT</div>
        <h1>{h(RUN['title'])}</h1>
        <div>{h(RUN['project'])} · исполнитель {h(RUN['author'])}</div>
      </div>
      <div class="run-meta">
        <span>Version: {h(RUN['version'])}</span>
        <span>Started: {h(RUN['started_at'])}</span>
        <span>Finished: {h(RUN['finished_at'])}</span>
        <span>Duration: {h(RUN['duration'])}</span>
      </div>
    </div>
  </header>
  <main>
    <section class="summary">
      <div class="donut">
        <div class="ring"><div><strong>{passed_pct}</strong><span>passed</span></div></div>
        <p>{counts['passed']} of {total} test cases passed</p>
      </div>
      <div class="metrics">{''.join(cards)}</div>
    </section>

    <section class="panel">
      <h2>Run Environment</h2>
      <div class="env">
        <div><span>Environment</span>{h(RUN['environment'])}</div>
        <div><span>Frontend</span>{h(RUN['frontend'])}</div>
        <div><span>Backend</span>{h(RUN['backend'])}</div>
        <div><span>Browser</span>{h(RUN['browser'])}</div>
      </div>
    </section>

    <section class="filters">
      <input id="search" placeholder="Search by ID or title">
      <select id="suite"><option value="all">All suites</option>{suite_options}</select>
      <div class="tabs">
        <button class="tab active" data-status="all">All</button>
        <button class="tab" data-status="passed">Passed</button>
        <button class="tab" data-status="failed">Failed</button>
        <button class="tab" data-status="skipped">Skipped</button>
      </div>
    </section>

    <section id="cases">{''.join(rows)}</section>

    <section class="panel grid2">
      <div>
        <h2>Defects and limitations</h2>
        <table><thead><tr><th>ID</th><th>Title</th><th>Severity</th><th>Status</th><th>Linked tests</th></tr></thead><tbody>{defects}</tbody></table>
      </div>
      <div>
        <h2>Requirement coverage</h2>
        <table><thead><tr><th>Requirement</th><th>Tests</th><th>Case IDs</th></tr></thead><tbody>{trace}</tbody></table>
      </div>
    </section>
  </main>
  <footer>Generated {datetime.now().strftime('%Y-%m-%d %H:%M')} · local public report for MedCard Online</footer>
  <script id="report-data" type="application/json">{h(data_json)}</script>
  <script>
    const cases = Array.from(document.querySelectorAll('.case'));
    const search = document.querySelector('#search');
    const suite = document.querySelector('#suite');
    const tabs = Array.from(document.querySelectorAll('.tab'));
    let status = 'all';
    function applyFilters() {{
      const q = search.value.trim().toLowerCase();
      for (const item of cases) {{
        const okStatus = status === 'all' || item.dataset.status === status;
        const okSuite = suite.value === 'all' || item.dataset.suite === suite.value;
        const okText = !q || item.dataset.text.toLowerCase().includes(q);
        item.style.display = okStatus && okSuite && okText ? '' : 'none';
      }}
    }}
    search.addEventListener('input', applyFilters);
    suite.addEventListener('change', applyFilters);
    tabs.forEach(btn => btn.addEventListener('click', () => {{
      tabs.forEach(x => x.classList.remove('active'));
      btn.classList.add('active');
      status = btn.dataset.status;
      applyFilters();
    }}));
    document.querySelectorAll('.case-head').forEach(btn => btn.addEventListener('click', () => {{
      btn.closest('.case').classList.toggle('open');
    }}));
    cases.slice(0, 3).forEach(c => c.classList.add('open'));
  </script>
</body>
</html>"""


def main():
    payload = {"run": RUN, "cases": CASES, "defects": DEFECTS}
    (OUT / "qase-results.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "medcard-public-report.html").write_text(render(), encoding="utf-8")
    (OUT / "README.md").write_text(
        "# Qase-like public report\n\n"
        "Откройте `medcard-public-report.html` в браузере. Это автономный HTML-отчет в стиле публичного Qase report: "
        "дашборд, фильтры, тест-кейсы, шаги, дефекты, окружение и покрытие требований.\n",
        encoding="utf-8",
    )
    print(OUT / "medcard-public-report.html")


if __name__ == "__main__":
    main()
