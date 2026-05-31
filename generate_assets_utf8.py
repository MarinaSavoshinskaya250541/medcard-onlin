# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import textwrap, math, shutil

root = Path(r'C:\Users\CLAY\Documents\Codex\2026-05-25\files-mentioned-by-the-user-3')
mockups = root / 'docs' / 'mockups'
diag_dir = root / 'docs' / 'diagrams' / 'drawio-style'
rendered = root / 'docs' / 'diagrams' / 'rendered'
mockups.mkdir(parents=True, exist_ok=True)
diag_dir.mkdir(parents=True, exist_ok=True)

FONT = 'Arial, sans-serif'
C = {'bg':'#eef6f8','surface':'#ffffff','soft':'#f4fbfc','line':'#c6d8de','text':'#183039','muted':'#617780','primary':'#087d86','accent':'#e27a4f','green':'#2e8a63','blue':'#dff4f7','peach':'#fff0e8','mint':'#e8f7ef','lav':'#eef1ff'}

def wrap_text(text, width):
    return textwrap.wrap(text, width=width, break_long_words=False) or ['']

def t(x,y,text,size=16,weight='400',fill=None,max_chars=None,line_h=None):
    fill = fill or C['text']
    if max_chars:
        return '\n'.join([f'<text x="{x}" y="{y+i*(line_h or size+7)}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}">{p}</text>' for i,p in enumerate(wrap_text(text,max_chars))])
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}">{text}</text>'

def r(x,y,w,h,fill='surface',stroke='line',rx=8,sw=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{C.get(fill,fill)}" stroke="{C.get(stroke,stroke)}" stroke-width="{sw}"/>'

def btn(x,y,w,text,fill='primary'):
    if fill == 'surface': return r(x,y,w,44,'surface','line',8)+t(x+18,y+28,text,14,'700',C['primary'])
    return r(x,y,w,44,fill,fill,8)+t(x+18,y+28,text,14,'700','#fff')

def write_svg(name,width,height,body):
    (mockups/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">\n{body}\n</svg>\n', encoding='utf-8')

def base_screen(title, subtitle):
    return r(0,0,1200,760,'bg','bg',0)+t(56,70,title,32,'700')+t(56,104,subtitle,16,'400',C['muted'])

def make_main():
    body = r(0,0,1200,760,'bg','bg',0)+r(36,30,1128,700,'surface','line',18)+r(36,30,1128,72,'surface','line',18)
    body += r(68,50,34,34,'primary','primary',7)+t(80,75,'+',26,'700','#fff')+t(118,73,'МедКарта Онлайн',22,'700')
    for x,s in [(742,'Статьи'),(822,'Запись'),(905,'Безопасность'),(1030,'Документация')]: body += t(x,73,s,15,'400',C['muted'])
    body += t(78,176,'УЧЕБНЫЙ МЕДИЦИНСКИЙ СЕРВИС',13,'700',C['primary'])+t(78,238,'Цифровая карта',48,'700')+t(78,294,'пациента и врача',48,'700')
    body += t(78,346,'Анализы, записи, выписки, рецепты и статьи',20,'400',C['muted'])+t(78,376,'связаны в одном личном кабинете.',20,'400',C['muted'])
    body += btn(78,426,170,'Пациент')+btn(264,426,146,'Врач','surface')+btn(426,426,192,'Администратор','surface')
    body += r(770,142,334,470,'surface','line',10)+t(804,194,'Авторизация',24,'700')+t(804,224,'Демо-вход с выбором роли',14,'400',C['muted'])
    for i,(label,val) in enumerate([('Роль','Пациент'),('Логин','patient@example.ru'),('Пароль','••••••••'),('Код','0000')]):
        y=254+i*68; body += r(804,y,260,48,'soft','line',7)+t(822,y+20,label,12,'700',C['primary'])+t(822,y+38,val,14)
    body += btn(804,546,260,'Войти в кабинет')
    write_svg('main-page.svg',1200,760,body)

def make_patient():
    body=base_screen('Кабинет пациента','Сводка, анализы, записи и рекомендации')+r(56,124,1088,590,'surface','line',12)+r(56,124,238,590,'soft','line',12)
    for i,s in enumerate(['Главная','Анализы и риски','Дневник здоровья','Запись к врачу','Эпикризы','Рецепты']):
        y=160+i*42; body += (r(82,y-24,184,34,'primary','primary',7)+t(108,y,s,14,'700','#fff') if i==0 else t(94,y,s,14))
    for x,title,num,sub,col in [(330,'Показатели','12','под наблюдением','blue'),(590,'Дневник','3','записи за неделю','mint'),(850,'Записи','1','активный приём','peach')]:
        body += r(x,156,220,112,col,'line',8)+t(x+22,190,title,14,'700',C['muted'])+t(x+22,232,num,38,'700')+t(x+80,232,sub,13,'400',C['muted'])
    body+=r(330,316,758,310,'surface','line',8)+t(360,358,'Динамика глюкозы',22,'700')+t(360,386,'Референс и последние значения',14,'400',C['muted'])
    body+='<line x1="380" y1="554" x2="1040" y2="554" stroke="#c6d8de"/><line x1="380" y1="414" x2="380" y2="554" stroke="#c6d8de"/><polyline points="400,520 520,486 640,508 760,438 880,458 1020,408" fill="none" stroke="#087d86" stroke-width="4"/>'
    for x,y in [(400,520),(520,486),(640,508),(760,438),(880,458),(1020,408)]: body+=f'<circle cx="{x}" cy="{y}" r="6" fill="#e27a4f"/>'
    body+=t(360,594,'Подсказки помогают подготовить вопросы врачу.',14,'400',C['muted'])
    write_svg('patient-dashboard.svg',1200,760,body)

def make_booking():
    body=base_screen('Запись на услуги','Выбор учреждения, врача, оплаты и свободного времени')+r(56,140,500,520,'surface','line',10)+t(90,186,'Оформить запись',23,'700')+t(90,218,'Форма показывает только связанные данные',14,'400',C['muted'])
    for i,(label,val) in enumerate([('Услуга','Консультация кардиолога'),('Врач','Смирнов О.И. · кардиолог'),('Оплата','Платно · 2500 BYN'),('Время','05.06.2026 · 11:30')]):
        y=250+i*76; body+=r(90,y,400,58,'soft','line',6)+t(110,y+22,label,12,'700',C['primary'])+t(110,y+45,val,15)
    body+=btn(90,570,400,'Записаться')+r(620,140,524,520,'surface','line',10)+t(654,186,'Доступные учреждения',23,'700')
    for i,(name,desc,col) in enumerate([('Городская поликлиника №4','Государственная · услуги по ОМС','mint'),('Диагностический центр сердца','Смешанная оплата · кардиология','blue'),('Клиника профилактической медицины','Платные программы обследования','peach')]):
        y=226+i*114; body+=r(654,y,432,88,col,'line',8)+t(680,y+34,name,17,'700')+t(680,y+62,desc,14,'400',C['muted'])
    write_svg('booking.svg',1200,760,body)

def make_doctor():
    body=base_screen('Кабинет врача','Работа с пациентами, назначениями и документами')
    for x,title,num,col in [(72,'Пациенты сегодня','8','blue'),(450,'Онлайн-приёмы','3','mint'),(828,'Документы','2','peach')]: body+=r(x,138,300,130,col,'line',8)+t(x+32,180,title,15,'700',C['muted'])+t(x+32,232,num,42,'700')
    body+=r(72,318,510,286,'surface','line',8)+t(108,364,'Открыта карта пациента',23,'700')+t(108,404,'Иванов Иван Иванович',16,'700')+t(108,432,'Анализы · рецепты · посещения · выписки',14,'400',C['muted'])+btn(108,478,178,'Открыть карту')+btn(306,478,214,'Создать назначение','surface')
    body+=r(638,318,490,286,'surface','line',8)+t(674,364,'Календарь приёмов',23,'700')+'<line x1="674" y1="394" x2="1088" y2="394" stroke="#c6d8de"/>'
    for i,s in enumerate(['09:00 · Иванов И.И. · очно','10:30 · Соколова М.И. · онлайн','13:30 · окно для записи']): body+=t(674,436+i*40,s,15)
    write_svg('doctor-cabinet.svg',1200,760,body)

def make_admin():
    body=r(0,0,1100,720,'bg','bg',0)+r(32,28,1036,664,'surface','line',16)+r(32,28,1036,68,'surface','line',16)+t(64,70,'Кабинет администратора',24,'700')+t(790,68,'Пользователи · Услуги · Трассировка',14,'400',C['muted'])
    body+=r(60,126,220,520,'surface','line',8)+r(78,150,184,40,'primary','primary',6)+t(104,175,'Главная',14,'700','#fff')
    for i,s in enumerate(['Пользователи','Роли доступа','Учреждения','Услуги и слоты','Трассировка']): body+=t(88,226+i*36,s,14)
    for x,title,num,col in [(312,'Пользователей','25','blue'),(552,'Учреждений','6','mint'),(792,'Активных услуг','14','peach')]: body+=r(x,126,216,116,col,'line',8)+t(x+24,164,title,14,'700',C['muted'])+t(x+24,214,num,42,'700')
    body+=r(312,274,696,276,'surface','line',8)+t(340,316,'Связанные справочники',22,'700')+'<line x1="340" y1="344" x2="980" y2="344" stroke="#c6d8de"/>'
    body+=t(340,386,'Поликлиника №4 → Приём терапевта',15,'700')+t(340,412,'Врач: Петрова А.С. · Оплата: ОМС · Слот: 03.06 09:30',15,'400',C['muted'])+t(340,460,'Диагностический центр → Кардиолог',15,'700')+t(340,486,'Врач: Смирнов О.И. · Оплата: платно · Цена: 2500 BYN',15,'400',C['muted'])
    body+=btn(312,574,340,'Проверить матрицу трассировки')+btn(676,574,332,'Открыть список услуг','surface')
    write_svg('admin-panel.svg',1100,720,body)

def make_epicrisis():
    body=base_screen('Полный выписной эпикриз','')+r(80,118,1040,578,'surface','line',10)+t(120,168,'Выписной эпикриз',26,'700')+t(120,198,'Кардиологическое отделение · 14.03.2026',15,'400',C['muted'])
    for i,(a,b) in enumerate([('Диагноз','Функциональные нарушения ритма сердца без признаков острой патологии.'),('Обследования','ЭКГ, общий анализ крови, биохимия крови, УЗИ сердца.'),('Лечение','Наблюдение, коррекция режима сна, контроль давления.'),('Рекомендации','Повторный приём кардиолога, контроль холестерина, умеренная активность.')]):
        y=248+i*102; body+=r(120,y,920,76,'soft','line',7)+t(145,y+28,a,17,'700')+t(145,y+54,b,15,'400',C['muted'],78)
    write_svg('epicrisis.svg',1200,760,body)

def make_articles():
    body=r(0,0,1100,720,'bg','bg',0)+t(48,68,'Лента статей и источников',30,'700')+r(48,104,1004,58,'surface','line',8)
    for x,s in [(72,'Все'),(150,'Диета'),(250,'Витамины'),(380,'Сердце'),(488,'Для врачей'),(632,'Фармакология')]: body+=t(x,140,s,15,'700',C['primary'] if s=='Все' else C['text'])
    for x,title,sub,col in [(48,'Питание при низком ферритине','Памятка и внешний источник','mint'),(386,'Рацион при повышенной глюкозе','Связь статьи с анализом','blue'),(724,'Лекарственный справочник','Vidal, ГРЛС, PubMed','peach')]:
        body+=r(x,200,300,230,col,'line',8)+t(x+24,238,'актуально',13,'700',C['muted'])+t(x+24,282,title,20,'700',max_chars=21,line_h=25)+t(x+24,365,sub,14,'400',C['muted'],25)+btn(x+24,386,150,'Подробнее','surface')
    body+=r(48,480,1004,96,'peach','line',8)+t(72,518,'Важно',18,'700')+t(72,548,'Статьи являются справочной навигацией. Медицинские решения принимает врач.',15,'400',C['muted'],96)
    write_svg('articles.svg',1100,720,body)

def make_mobile():
    body=r(0,0,430,760,'bg','bg',0)+r(40,28,350,704,'text','text',34)+r(56,62,318,636,'surface','surface',22)+t(80,112,'МедКарта',22,'700')
    body+=r(80,142,270,92,'blue','line',8)+t(98,174,'Следующий приём',13,'700',C['muted'])+t(98,206,'03.06 · 09:30',18,'700')+r(80,258,125,92,'mint','line',8)+r(225,258,125,92,'peach','line',8)+t(98,292,'Анализы',13,'700',C['muted'])+t(98,326,'12',28,'700')+t(242,292,'Рецепты',13,'700',C['muted'])+t(242,326,'2',28,'700')
    body+=r(80,378,270,210,'surface','line',8)+t(98,416,'График глюкозы',18,'700')+'<polyline points="104,540 150,500 196,515 242,465 320,490" fill="none" stroke="#087d86" stroke-width="4"/>'
    for x,y in [(104,540),(150,500),(196,515),(242,465),(320,490)]: body+=f'<circle cx="{x}" cy="{y}" r="5" fill="#e27a4f"/>'
    body+=btn(80,616,270,'Записаться к врачу')
    write_svg('mobile-patient.svg',430,760,body)

def make_traceability():
    body=r(0,0,1100,720,'bg','bg',0)+t(48,68,'Матрица трассировки',30,'700')+r(48,104,1004,460,'surface','line',8)+r(48,104,1004,54,'blue','line',8)
    for x,s in [(72,'ID'),(150,'Требование'),(430,'Экран'),(690,'Артефакты')]: body+=t(x,138,s,15,'700',C['primary'])
    for i,row in enumerate([('FR-01','Авторизация по ролям','Форма входа','auth-process.mmd'),('FR-03','Графики анализов','Canvas-график','sequence-analysis.mmd'),('FR-05','Онлайн-запись','Запись к врачу','booking.svg'),('FR-10','Кабинет врача','Рабочее место','doctor-workplace-flow.mmd'),('FR-11','Администрирование','Каталоги','admin-panel.svg')]):
        y=198+i*62; body+=f'<line x1="48" y1="{y-34}" x2="1052" y2="{y-34}" stroke="#c6d8de"/>'+t(72,y,row[0],15,'700')+t(150,y,row[1],15)+t(430,y,row[2],15)+t(690,y,row[3],15)
    body+=btn(48,600,360,'Все требования связаны')
    write_svg('traceability.svg',1100,720,body)

def make_extra(name,title,subtitle,items):
    body=base_screen(title,subtitle)+r(56,136,1088,540,'surface','line',10)
    for i,(a,b) in enumerate(items):
        y=190+i*122; body+=r(100,y,430,82,['mint','blue','peach'][i],'line',8)+t(126,y+34,a,18,'700')+t(126,y+62,b,15,'400',C['muted'])
    body+=r(620,190,430,326,'surface','line',8)+t(650,232,'Основная область экрана',22,'700')+t(650,268,'Данные выбранного раздела показаны карточками. Текст переносится и остаётся внутри рамок.',15,'400',C['muted'],48)+btn(650,438,210,'Основное действие')
    write_svg(name,1200,760,body)

for fn in [make_main,make_patient,make_booking,make_doctor,make_admin,make_epicrisis,make_articles,make_mobile,make_traceability]: fn()
make_extra('lab-tests.svg','Анализы и риски','График, референсы и рекомендации',[('Гемоглобин','136 г/л · норма'),('Ферритин','22 нг/мл · ниже'),('HbA1c','6.0% · выше')])
make_extra('diary-devices.svg','Дневник и приборы','Импорт показаний тонометра и глюкометра',[('АД','128/82 · пульс 74'),('Глюкоза','6.4 ммоль/л'),('Самочувствие','без жалоб')])
make_extra('prescriptions.svg','Рецепты и покупки','Действующее вещество, дженерики и аптеки',[('Витамин D3','активен до 20.06'),('Магний','курс завершён'),('Покупка','Аптека №12 · 14.50 BYN')])
make_extra('doctor-atlas.svg','Справочник и атлас','Фармакология, органы и внешние источники',[('Vidal / ГРЛС','проверка препарата'),('Почки','коррекция дозировок'),('Печень','метаболизм лекарств')])
make_extra('admin-users.svg','Пользователи и роли','Администратор проверяет доступ и справочники',[('Пациент','личная карта'),('Врач','карты пациентов'),('Админ','роли и услуги')])
print('assets regenerated utf8')
