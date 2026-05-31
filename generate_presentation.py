from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
from xml.sax.saxutils import escape
import math

OUT = Path("spectral_analysis_20_slides.pptx")
CX, CY = 12192000, 6858000
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

SLIDES = [
    {
        "title": "Спектральный анализ цифровых сигналов",
        "subtitle": "Презентация по материалам реферата\nДисциплина: цифровая обработка сигналов и изображений",
        "bullets": [
            "Переход от временного описания сигнала к частотному",
            "Методы Фурье, ДПФ, БПФ и современные подходы",
            "Практические применения в технике, медицине и ИИ",
        ],
        "visual": "wave",
    },
    {
        "title": "Актуальность темы",
        "bullets": [
            "Современные системы генерируют огромные объёмы цифровых сигналов: звук, речь, изображения, ЭКГ, радиосигналы.",
            "Спектральный анализ позволяет увидеть частотный состав, скрытый во временной форме.",
            "Метод лежит в основе фильтрации, распознавания, диагностики, связи и сжатия данных.",
        ],
        "visual": "cards",
    },
    {
        "title": "Что такое спектральный анализ",
        "bullets": [
            "Сигнал рассматривается как сумма гармонических составляющих с разными частотами, амплитудами и фазами.",
            "Спектр показывает, какие частоты присутствуют в сигнале и насколько они выражены.",
            "Частотное представление часто делает сложный сигнал проще для анализа и обработки.",
        ],
        "visual": "spectrum",
    },
    {
        "title": "Временная и частотная области",
        "bullets": [
            "Во временной области сигнал описывает изменение амплитуды во времени.",
            "В частотной области сигнал описывает распределение энергии по частотам.",
            "Оба представления эквивалентны, но удобны для разных инженерных задач.",
        ],
        "visual": "timefreq",
    },
    {
        "title": "Параметры спектра",
        "bullets": [
            "Амплитудный спектр показывает вклад каждой частоты.",
            "Фазовый спектр описывает начальные фазы гармоник.",
            "Энергетический спектр помогает оценить мощность и распределение энергии сигнала.",
        ],
        "visual": "bars",
    },
    {
        "title": "Ряд Фурье",
        "bullets": [
            "Периодический сигнал можно представить суммой синусов и косинусов.",
            "Коэффициенты ряда Фурье определяют амплитуды гармоник.",
            "Чем сложнее форма сигнала, тем больше гармоник требуется для её точного описания.",
        ],
        "visual": "formula",
    },
    {
        "title": "Интеграл и преобразование Фурье",
        "bullets": [
            "Для непериодических сигналов используется непрерывное преобразование Фурье.",
            "Оно связывает функцию времени s(t) со спектральной функцией S(f).",
            "Преобразование позволяет анализировать сигналы с непрерывным диапазоном частот.",
        ],
        "visual": "transform",
    },
    {
        "title": "Дискретное преобразование Фурье",
        "bullets": [
            "В цифровой обработке сигнал представлен конечным набором отсчётов.",
            "ДПФ переводит N отсчётов сигнала в N частотных компонент.",
            "Результат ДПФ является комплексным: содержит амплитудную и фазовую информацию.",
        ],
        "visual": "dft",
    },
    {
        "title": "Быстрое преобразование Фурье",
        "bullets": [
            "БПФ — эффективный алгоритм вычисления ДПФ.",
            "Сложность уменьшается с O(N²) до O(N log N).",
            "Именно БПФ сделало спектральный анализ практичным для реального времени.",
        ],
        "visual": "complexity",
    },
    {
        "title": "Оконные функции",
        "bullets": [
            "Оконные функции уменьшают спектральные искажения при анализе конечных фрагментов сигнала.",
            "На практике часто применяются окна Ханна, Хэмминга и Блэкмана.",
            "Выбор окна влияет на компромисс между частотным разрешением и уровнем боковых лепестков.",
        ],
        "visual": "windows",
    },
    {
        "title": "Спектрограмма и STFT",
        "bullets": [
            "Для нестационарных сигналов важно видеть, как спектр меняется во времени.",
            "Оконное преобразование Фурье строит последовательность локальных спектров.",
            "Спектрограмма удобна для анализа речи, музыки, вибраций и биомедицинских сигналов.",
        ],
        "visual": "spectrogram",
    },
    {
        "title": "Z-преобразование",
        "bullets": [
            "Z-преобразование обобщает дискретное преобразование Фурье.",
            "Оно используется для анализа цифровых фильтров и устойчивости систем.",
            "Связь с ДПФ проявляется при рассмотрении значений на единичной окружности.",
        ],
        "visual": "zplane",
    },
    {
        "title": "Практическая реализация",
        "bullets": [
            "В MATLAB, NumPy и SciPy спектр часто вычисляется одной функцией FFT.",
            "Типовой алгоритм: дискретизация, выбор окна, FFT, нормировка, визуализация.",
            "Важно правильно выбрать частоту дискретизации и интерпретировать шкалу частот.",
        ],
        "visual": "pipeline",
    },
    {
        "title": "Фильтрация шума",
        "bullets": [
            "Шум часто занимает определённые частотные диапазоны.",
            "Спектральный анализ позволяет выделить полезный сигнал и подавить лишние компоненты.",
            "Методы используются в аудиообработке, связи, медицине и измерительных системах.",
        ],
        "visual": "filter",
    },
    {
        "title": "Сжатие аудио и изображений",
        "bullets": [
            "Многие сигналы имеют разреженное спектральное представление.",
            "Сжатие удаляет или ослабляет малозаметные частотные компоненты.",
            "Этот принцип лежит в основе MP3, JPEG и ряда методов передачи данных.",
        ],
        "visual": "compress",
    },
    {
        "title": "Радиолокация, сонар и связь",
        "bullets": [
            "В радиолокации спектр помогает измерять скорость, дальность и доплеровские сдвиги.",
            "В связи спектральный анализ используется для модуляции, демодуляции и контроля полосы.",
            "Для реального времени важны аппаратные реализации на FPGA, ASIC и DSP.",
        ],
        "visual": "radar",
    },
    {
        "title": "Биомедицинские применения",
        "bullets": [
            "ЭКГ, ЭЭГ, дыхательные и голосовые сигналы можно анализировать по спектру.",
            "Частотные признаки помогают выявлять ритмы, аритмии, шумы и патологические изменения.",
            "Метод важен для диагностики, мониторинга и носимых медицинских устройств.",
        ],
        "visual": "medical",
    },
    {
        "title": "Современные методы",
        "bullets": [
            "Вейвлет-преобразование даёт мультиразрешающий анализ нестационарных сигналов.",
            "EMD выделяет естественные моды сигнала без заранее заданного базиса.",
            "MUSIC и ESPRIT обеспечивают высокое частотное разрешение при коротких записях.",
        ],
        "visual": "modern",
    },
    {
        "title": "ИИ и новые тренды",
        "bullets": [
            "Спектрограмма может рассматриваться как изображение и подаваться в нейросеть.",
            "CNN и трансформеры применяются для распознавания речи, диагностики, поиска дефектов и дипфейков.",
            "Перспективы связаны с квантовыми, фотонными и энергоэффективными спектральными вычислениями.",
        ],
        "visual": "ai",
    },
    {
        "title": "Выводы",
        "bullets": [
            "Спектральный анализ — базовый инструмент цифровой обработки сигналов.",
            "Методы Фурье позволяют перейти от временной формы к частотной структуре.",
            "Современное развитие связано с реальным временем, нестационарными сигналами и машинным обучением.",
            "Технология остаётся ключевой для науки, медицины, связи, промышленности и ИИ.",
        ],
        "visual": "summary",
    },
]


def tx_box(idx, x, y, cx, cy, text, size=2200, color="17252B", bold=False, name="Text", bullet=False):
    paras = text.split("\n") if isinstance(text, str) else text
    ps = []
    for p in paras:
        if bullet:
            ppr = f'<a:pPr lvl="0" marL="342900" indent="-171450"><a:buChar char="•"/><a:defRPr sz="{size}"/></a:pPr>'
        else:
            ppr = "<a:pPr><a:buNone/></a:pPr>"
        ps.append(
            f'<a:p>{ppr}<a:r><a:rPr lang="ru-RU" sz="{size}"{" b=\"1\"" if bold else ""}>'
            f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill></a:rPr><a:t>{escape(p)}</a:t></a:r></a:p>'
        )
    return (
        f'<p:sp><p:nvSpPr><p:cNvPr id="{idx}" name="{name}{idx}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>'
        f'<p:txBody><a:bodyPr wrap="square"/><a:lstStyle/>{"".join(ps)}</p:txBody></p:sp>'
    )


def shape(idx, x, y, cx, cy, fill, line_color="none", prst="rect"):
    ln = "<a:ln><a:noFill/></a:ln>" if line_color == "none" else (
        f'<a:ln w="18000"><a:solidFill><a:srgbClr val="{line_color}"/></a:solidFill></a:ln>'
    )
    return (
        f'<p:sp><p:nvSpPr><p:cNvPr id="{idx}" name="Shape{idx}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'<a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>{ln}</p:spPr>'
        '<p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>'
    )


def line(idx, x1, y1, x2, y2, color="0B7F86", width=25000):
    return (
        f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{idx}" name="Line{idx}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{min(x1, x2)}" y="{min(y1, y2)}"/><a:ext cx="{abs(x2-x1) or 1}" cy="{abs(y2-y1) or 1}"/></a:xfrm>'
        f'<a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="{width}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill></a:ln></p:spPr></p:cxnSp>'
    )


def visual_xml(kind, start_id=80):
    s, i = [], start_id
    if kind in ("wave", "timefreq"):
        x0, y0, w, h = 7150000, 1600000, 4100000, 1800000
        last = None
        for k in range(32):
            x = x0 + int(w * k / 31)
            y = y0 + int(h / 2 + math.sin(k / 31 * math.pi * 4) * h * 0.35)
            if last:
                s.append(line(i, last[0], last[1], x, y, "0B7F86", 30000))
                i += 1
            last = (x, y)
        s.append(tx_box(i, 7300000, 3600000, 3700000, 500000, "сигнал во времени → частоты", 1900, "5D6F78"))
        i += 1
    if kind in ("spectrum", "bars", "dft"):
        base_y, x0 = 4500000, 7200000
        for n, h in enumerate([900000, 1500000, 700000, 2100000, 1100000, 500000]):
            s.append(shape(i, x0 + n * 520000, base_y - h, 260000, h, "0B7F86"))
            i += 1
        s.append(line(i, x0 - 250000, base_y, x0 + 3400000, base_y, "5D6F78", 18000))
        i += 1
    if kind == "cards":
        for n, label in enumerate(["наука", "связь", "медицина", "ИИ"]):
            x, y = 7050000 + (n % 2) * 1900000, 1750000 + (n // 2) * 1250000
            s.append(shape(i, x, y, 1650000, 850000, "FFFFFF", "9BC7CD"))
            i += 1
            s.append(tx_box(i, x + 300000, y + 300000, 1200000, 300000, label, 2100, "0B7F86", True))
            i += 1
    if kind == "formula":
        s.append(shape(i, 7050000, 1900000, 4100000, 1800000, "FFFFFF", "9BC7CD"))
        i += 1
        s.append(tx_box(i, 7250000, 2400000, 3700000, 700000, "s(t) = a₀ + Σ(aₙ cos nωt + bₙ sin nωt)", 2400, "17252B", True))
        i += 1
    if kind == "transform":
        s.append(shape(i, 7250000, 2050000, 1300000, 850000, "E9F8F1"))
        i += 1
        s.append(tx_box(i, 7500000, 2380000, 900000, 300000, "s(t)", 2600, "0B7F86", True))
        i += 1
        s.append(tx_box(i, 8750000, 2380000, 900000, 300000, "→", 3000, "D9663D", True))
        i += 1
        s.append(shape(i, 9500000, 2050000, 1300000, 850000, "E9F8F1"))
        i += 1
        s.append(tx_box(i, 9750000, 2380000, 900000, 300000, "S(f)", 2600, "0B7F86", True))
        i += 1
    if kind == "complexity":
        s.append(tx_box(i, 7250000, 1900000, 3600000, 500000, "O(N²)", 3200, "D9663D", True))
        i += 1
        s.append(tx_box(i, 8350000, 2600000, 800000, 500000, "→", 3400, "5D6F78", True))
        i += 1
        s.append(tx_box(i, 7250000, 3350000, 3600000, 500000, "O(N log N)", 3200, "0B7F86", True))
        i += 1
    if kind == "windows":
        for n, color in enumerate(["0B7F86", "9BC7CD", "D9663D"]):
            x0, y0, last = 7000000 + n * 1300000, 3300000, None
            for k in range(14):
                x = x0 + int(1050000 * k / 13)
                y = y0 - int(math.sin(k / 13 * math.pi) * 900000)
                if last:
                    s.append(line(i, last[0], last[1], x, y, color, 22000))
                    i += 1
                last = (x, y)
    if kind == "spectrogram":
        for r in range(5):
            for c in range(8):
                color = ["E9F8F1", "9BC7CD", "0B7F86", "D9663D"][(r + c) % 4]
                s.append(shape(i, 7100000 + c * 430000, 1800000 + r * 430000, 360000, 320000, color))
                i += 1
    if kind == "zplane":
        s.append(shape(i, 7700000, 1800000, 2200000, 2200000, "FFFFFF", "9BC7CD", "ellipse"))
        i += 1
        s.append(line(i, 7300000, 2900000, 10300000, 2900000, "5D6F78", 16000))
        i += 1
        s.append(line(i, 8800000, 1400000, 8800000, 4400000, "5D6F78", 16000))
        i += 1
        s.append(tx_box(i, 9100000, 2100000, 1000000, 300000, "z", 2500, "0B7F86", True))
        i += 1
    if kind == "pipeline":
        for n, label in enumerate(["отсчёты", "окно", "FFT", "спектр"]):
            s.append(shape(i, 6900000 + n * 1100000, 2300000, 900000, 650000, "FFFFFF", "9BC7CD"))
            i += 1
            s.append(tx_box(i, 7040000 + n * 1100000, 2520000, 650000, 250000, label, 1800, "17252B", True))
            i += 1
            if n < 3:
                s.append(tx_box(i, 7800000 + n * 1100000, 2480000, 300000, 250000, "→", 2300, "D9663D", True))
                i += 1
    if kind == "filter":
        s.append(tx_box(i, 7200000, 2000000, 3500000, 500000, "шум + сигнал", 2400, "D9663D", True))
        i += 1
        s.append(tx_box(i, 8350000, 2750000, 900000, 400000, "↓", 3000, "5D6F78", True))
        i += 1
        s.append(tx_box(i, 7200000, 3500000, 3500000, 500000, "очищенный сигнал", 2400, "0B7F86", True))
        i += 1
    if kind == "compress":
        for n, w in enumerate([3200000, 2200000, 1400000]):
            s.append(shape(i, 7200000, 1900000 + n * 850000, w, 460000, ["0B7F86", "9BC7CD", "D9663D"][n]))
            i += 1
    if kind == "radar":
        s.append(shape(i, 7900000, 2100000, 1300000, 1300000, "E9F8F1", "0B7F86", "ellipse"))
        i += 1
        for angle in [-40, 0, 40]:
            x2 = 8550000 + int(math.cos(math.radians(angle)) * 2500000)
            y2 = 2750000 + int(math.sin(math.radians(angle)) * 1600000)
            s.append(line(i, 8550000, 2750000, x2, y2, "0B7F86", 22000))
            i += 1
    if kind == "medical":
        x0, y0, last = 7000000, 3000000, None
        for k, value in enumerate([0, 0, 1, -1, 0, 0, 2, -2, 0, 0, 1, -1, 0]):
            x = x0 + k * 260000
            y = y0 - value * 320000
            if last:
                s.append(line(i, last[0], last[1], x, y, "D9663D", 26000))
                i += 1
            last = (x, y)
        s.append(tx_box(i, 7600000, 3800000, 2500000, 350000, "ЭКГ / ЭЭГ / речь", 2000, "0B7F86", True))
        i += 1
    if kind == "modern":
        for n, label in enumerate(["Wavelet", "EMD", "MUSIC", "ESPRIT"]):
            x, y = 7100000 + (n % 2) * 1700000, 1900000 + (n // 2) * 1050000
            s.append(shape(i, x, y, 1450000, 720000, "FFFFFF", "9BC7CD"))
            i += 1
            s.append(tx_box(i, x + 230000, y + 260000, 1000000, 250000, label, 2000, "0B7F86", True))
            i += 1
    if kind == "ai":
        s.append(shape(i, 7150000, 1900000, 1500000, 850000, "E9F8F1", "9BC7CD"))
        i += 1
        s.append(tx_box(i, 7390000, 2220000, 1000000, 260000, "спектр", 1900, "0B7F86", True))
        i += 1
        s.append(tx_box(i, 8800000, 2200000, 500000, 260000, "→", 2600, "D9663D", True))
        i += 1
        s.append(shape(i, 9450000, 1900000, 1500000, 850000, "FFFFFF", "9BC7CD"))
        i += 1
        s.append(tx_box(i, 9720000, 2220000, 1000000, 260000, "нейросеть", 1900, "0B7F86", True))
        i += 1
    if kind == "summary":
        for n, color in enumerate(["0B7F86", "9BC7CD", "D9663D", "E9F8F1"]):
            s.append(shape(i, 7100000 + n * 850000, 2200000 + n * 360000, 650000, 650000, color, "none", "ellipse"))
            i += 1
    return "".join(s)


def slide_xml(slide, num):
    shapes = []
    idx = 2
    shapes.append(shape(idx, 0, 0, CX, CY, "F6F9FB"))
    idx += 1
    shapes.append(shape(idx, 0, 0, 250000, CY, "0B7F86"))
    idx += 1
    shapes.append(tx_box(idx, 650000, 520000, 6500000, 900000, slide["title"], 3400, "17252B", True, "Title"))
    idx += 1
    by = 1600000
    if "subtitle" in slide:
        shapes.append(tx_box(idx, 650000, 1480000, 5900000, 700000, slide["subtitle"], 1900, "5D6F78", False, "Subtitle"))
        idx += 1
        by = 2650000
    shapes.append(tx_box(idx, 850000, by, 5600000, 3600000, slide["bullets"], 2050, "17252B", False, "Bullets", True))
    idx += 1
    shapes.append(visual_xml(slide.get("visual", "cards"), 80))
    shapes.append(tx_box(idx, 10800000, 6250000, 900000, 250000, f"{num}/20", 1400, "5D6F78"))
    return (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sld xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">'
        f'<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        f'<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        f'{"".join(shapes)}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
    )


def build_pptx():
    content_types = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
        '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
        '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
        '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
    ]
    for n in range(1, 21):
        content_types.append(f'<Override PartName="/ppt/slides/slide{n}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
    content_types.append("</Types>")

    rels_root = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
        "</Relationships>"
    )

    slide_ids = "".join(f'<p:sldId id="{255 + n}" r:id="rId{n + 1}"/>' for n in range(1, 21))
    presentation = (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:presentation xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">'
        '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
        f"<p:sldIdLst>{slide_ids}</p:sldIdLst><p:sldSz cx=\"{CX}\" cy=\"{CY}\" type=\"screen16x9\"/>"
        '<p:notesSz cx="6858000" cy="9144000"/><p:defaultTextStyle><a:defPPr><a:defRPr lang="ru-RU"/></a:defPPr></p:defaultTextStyle></p:presentation>'
    )

    presentation_rels = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>',
    ]
    for n in range(1, 21):
        presentation_rels.append(f'<Relationship Id="rId{n + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{n}.xml"/>')
    presentation_rels.append("</Relationships>")

    master = (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">'
        '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        '</p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
        '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>'
    )
    master_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/></Relationships>'
    )
    layout = (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}" type="blank" preserve="1">'
        '<p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        '</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'
    )
    layout_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>'
    )
    theme = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Clean">'
        '<a:themeElements><a:clrScheme name="Clean"><a:dk1><a:srgbClr val="17252B"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1>'
        '<a:dk2><a:srgbClr val="0B7F86"/></a:dk2><a:lt2><a:srgbClr val="F6F9FB"/></a:lt2><a:accent1><a:srgbClr val="0B7F86"/></a:accent1>'
        '<a:accent2><a:srgbClr val="D9663D"/></a:accent2><a:accent3><a:srgbClr val="9BC7CD"/></a:accent3><a:accent4><a:srgbClr val="5D6F78"/></a:accent4>'
        '<a:accent5><a:srgbClr val="E9F8F1"/></a:accent5><a:accent6><a:srgbClr val="17252B"/></a:accent6><a:hlink><a:srgbClr val="0B7F86"/></a:hlink><a:folHlink><a:srgbClr val="5D6F78"/></a:folHlink></a:clrScheme>'
        '<a:fontScheme name="Arial"><a:majorFont><a:latin typeface="Arial"/></a:majorFont><a:minorFont><a:latin typeface="Arial"/></a:minorFont></a:fontScheme>'
        '<a:fmtScheme name="Office"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme>'
        '</a:themeElements></a:theme>'
    )

    now = datetime.now(timezone.utc).isoformat()
    core = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f"<dc:title>Спектральный анализ цифровых сигналов</dc:title><dc:creator>Codex</dc:creator><cp:lastModifiedBy>Codex</cp:lastModifiedBy><dcterms:created xsi:type=\"dcterms:W3CDTF\">{now}</dcterms:created><dcterms:modified xsi:type=\"dcterms:W3CDTF\">{now}</dcterms:modified></cp:coreProperties>"
    )
    app = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
        "<Application>Codex</Application><PresentationFormat>On-screen Show (16:9)</PresentationFormat><Slides>20</Slides></Properties>"
    )

    with ZipFile(OUT, "w", ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", "".join(content_types))
        z.writestr("_rels/.rels", rels_root)
        z.writestr("docProps/core.xml", core)
        z.writestr("docProps/app.xml", app)
        z.writestr("ppt/presentation.xml", presentation)
        z.writestr("ppt/_rels/presentation.xml.rels", "".join(presentation_rels))
        z.writestr("ppt/slideMasters/slideMaster1.xml", master)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", master_rels)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", layout)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", layout_rels)
        z.writestr("ppt/theme/theme1.xml", theme)
        for n, slide in enumerate(SLIDES, 1):
            z.writestr(f"ppt/slides/slide{n}.xml", slide_xml(slide, n))
            z.writestr(
                f"ppt/slides/_rels/slide{n}.xml.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/></Relationships>',
            )

    outline = ["# Презентация: Спектральный анализ цифровых сигналов", ""]
    for n, slide in enumerate(SLIDES, 1):
        outline.append(f"## {n}. {slide['title']}")
        for bullet in slide["bullets"]:
            outline.append(f"- {bullet}")
        outline.append("")
    Path("spectral_analysis_20_slides_outline.md").write_text("\n".join(outline), encoding="utf-8")


if __name__ == "__main__":
    build_pptx()
    print(OUT.resolve())
    print(OUT.stat().st_size)
