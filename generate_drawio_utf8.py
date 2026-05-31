# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import shutil, math

root = Path(r'C:\Users\CLAY\Documents\Codex\2026-05-25\files-mentioned-by-the-user-3')
out = root / 'docs' / 'diagrams' / 'drawio-style'
rendered = root / 'docs' / 'diagrams' / 'rendered'
out.mkdir(parents=True, exist_ok=True)
rendered.mkdir(parents=True, exist_ok=True)
FONT = r'C:\Windows\Fonts\arial.ttf'
FONT_B = r'C:\Windows\Fonts\arialbd.ttf'

def font(size=14, bold=False):
    path = FONT_B if bold and Path(FONT_B).exists() else FONT
    return ImageFont.truetype(path, size)

def txt_size(draw, text, f):
    b = draw.textbbox((0,0), text, font=f)
    return b[2]-b[0], b[3]-b[1]

def wrap(draw, text, f, max_w):
    words = text.split()
    lines, cur = [], ''
    for word in words:
        trial = (cur + ' ' + word).strip()
        if txt_size(draw, trial, f)[0] <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines or ['']

def text(draw, xy, s, size=14, bold=False, anchor='la', align='left'):
    draw.text(xy, s, fill='black', font=font(size,bold), anchor=anchor, align=align)

def center_text(draw, box, s, size=14, bold=False, max_w=None):
    x1,y1,x2,y2 = box
    f = font(size,bold)
    lines = []
    for part in str(s).split('\n'):
        lines += wrap(draw, part, f, max_w or (x2-x1-12))
    line_h = size + 4
    total = len(lines)*line_h - 4
    y = y1 + (y2-y1-total)/2
    for ln in lines:
        w,_ = txt_size(draw, ln, f)
        draw.text((x1+(x2-x1-w)/2, y), ln, fill='black', font=f)
        y += line_h

def rect(draw, box, r=0, width=1, fill='white'):
    if r:
        draw.rounded_rectangle(box, radius=r, outline='black', fill=fill, width=width)
    else:
        draw.rectangle(box, outline='black', fill=fill, width=width)

def box(draw, x,y,w,h,s,size=14,r=8,bold=False):
    rect(draw, (x,y,x+w,y+h), r)
    center_text(draw, (x,y,x+w,y+h), s, size=size, bold=bold)

def diamond(draw, cx,cy,w,h,s='',size=12):
    pts = [(cx,cy-h/2),(cx+w/2,cy),(cx,cy+h/2),(cx-w/2,cy)]
    draw.polygon(pts, outline='black', fill='white')
    if s: center_text(draw, (cx-w/2, cy-h/2, cx+w/2, cy+h/2), s, size=size)

def arrow(draw, a,b,label=None,lsize=12):
    x1,y1=a; x2,y2=b
    draw.line((x1,y1,x2,y2), fill='black', width=1)
    ang = math.atan2(y2-y1, x2-x1)
    L = 9
    p1=(x2-L*math.cos(ang-math.pi/6), y2-L*math.sin(ang-math.pi/6))
    p2=(x2-L*math.cos(ang+math.pi/6), y2-L*math.sin(ang+math.pi/6))
    draw.polygon([(x2,y2),p1,p2], fill='black')
    if label:
        mx,my=(x1+x2)/2,(y1+y2)/2
        text(draw, (mx, my-8), label, lsize, anchor='mm')

def dashed(draw, a,b, dash=6, gap=4):
    x1,y1=a; x2,y2=b
    dist=math.hypot(x2-x1,y2-y1)
    if dist == 0: return
    dx=(x2-x1)/dist; dy=(y2-y1)/dist
    cur=0
    while cur < dist:
        end=min(cur+dash,dist)
        draw.line((x1+dx*cur,y1+dy*cur,x1+dx*end,y1+dy*end), fill='black')
        cur += dash+gap

def dot(draw, cx,cy,r=11, final=False):
    if final:
        draw.ellipse((cx-r-4,cy-r-4,cx+r+4,cy+r+4), outline='black', fill='white', width=2)
    draw.ellipse((cx-r,cy-r,cx+r,cy+r), fill='black')

def save(img, name):
    p = out / name
    img.save(p)
    return p

# State machine
img = Image.new('RGB',(760,230),'white'); d=ImageDraw.Draw(img)
text(d,(10,116),'Начало',13,anchor='lm'); dot(d,70,115)
box(d,155,80,120,60,'Запрошена',13); box(d,375,80,130,60,'Подтверждена',13); box(d,375,155,130,55,'Отменена',13)
arrow(d,(82,115),(155,110)); arrow(d,(275,110),(375,110),label='[подтверждение]')
arrow(d,(375,125),(275,125),label='[перенос]')
arrow(d,(440,80),(440,48),label='[изменение]'); d.line((440,48,515,48,515,100),fill='black'); arrow(d,(515,100),(505,100))
d.line((215,140,215,182,375,182),fill='black'); arrow(d,(375,182),(375,182),label='[отмена]')
arrow(d,(440,140),(440,155),label='[отмена]'); arrow(d,(505,182),(585,182)); dot(d,605,182,11,True); text(d,(630,182),'Конец',13,anchor='lm')
save(img,'state-appointment.png')

# Sequence auth
img = Image.new('RGB',(1100,760),'white'); d=ImageDraw.Draw(img)
text(d,(74,100),'Пользователь',13,anchor='mm'); d.ellipse((61,18,79,36),outline='black'); d.line((70,36,70,68),fill='black'); d.line((70,45,48,62),fill='black'); d.line((70,45,92,62),fill='black'); d.line((70,68,52,96),fill='black'); d.line((70,68,88,96),fill='black')
box(d,20,112,100,40,'Пользователь',13,r=5)
for name,x in [('React',375),('FastAPI',685),('PostgreSQL',995)]: box(d,x-50,112,100,40,name,13,r=5)
for x in [70,375,685,995]: dashed(d,(x,152),(x,745))
for x,y,h in [(70,180,142),(375,180,62),(375,260,63),(685,410,158),(995,410,34),(375,610,100),(70,705,28)]: rect(d,(x-5,y,x+5,y+h))
arrow(d,(75,180),(370,180),label='1. Нажать «Войти»'); arrow(d,(375,202),(405,202),label='2. Показать форму входа'); d.line((405,202,405,232,380,232),fill='black'); arrow(d,(380,232),(380,232))
arrow(d,(75,260),(370,260),label='3. Ввести логин и пароль'); arrow(d,(375,282),(405,282),label='4. Валидировать данные'); d.line((405,282,405,313,380,313),fill='black'); arrow(d,(380,313),(380,313))
rect(d,(0,335,710,455)); rect(d,(0,335,40,365)); text(d,(9,350),'alt',13,anchor='lm'); text(d,(8,374),'[ошибка ввода]',13,anchor='lm')
arrow(d,(70,395),(375,395),label='5a. Показать ошибку валидации')
d.line((0,405,710,405),fill='black'); text(d,(8,421),'[else]',13,anchor='lm'); arrow(d,(380,435),(680,435),label='5. Запрос авторизации')
arrow(d,(690,452),(990,452),label='6. Найти пользователя')
dashed(d,(990,492),(690,492)); text(d,(840,480),'7. Вернуть пользователя',13,anchor='mm')
rect(d,(0,485,830,600)); rect(d,(0,485,40,515)); text(d,(8,500),'alt',13,anchor='lm'); text(d,(8,525),'[неверные учетные данные]',13,anchor='lm')
dash=dashed; dashed(d,(680,548),(380,548)); text(d,(530,536),'8a. 401 Unauthorized',13,anchor='mm')
dash(d,(375,570),(70,570)); text(d,(210,558),'9a. Показать ошибку авторизации',13,anchor='mm')
d.line((0,562,830,562),fill='black'); text(d,(8,584),'[else]',13,anchor='lm')
arrow(d,(690,628),(720,628),label='8. Создать сессию'); d.line((720,628,720,680,690,680),fill='black'); arrow(d,(690,680),(690,680))
dash(d,(685,705),(380,705)); text(d,(535,693),'9. Сессия',13,anchor='mm')
arrow(d,(375,642),(405,642),label='10. Сохранить sessionStorage'); d.line((405,642,405,672,380,672),fill='black'); arrow(d,(380,672),(380,672))
arrow(d,(375,696),(405,696),label='11. Показать имя пользователя'); d.line((405,696,405,724,380,724),fill='black'); arrow(d,(380,724),(380,724))
arrow(d,(370,722),(75,722),label='12. Открыть главную')
save(img,'sequence-auth.png')

# Deployment
img=Image.new('RGB',(1150,370),'white'); d=ImageDraw.Draw(img)
rect(d,(1,198,168,318)); d.line((1,198,12,188,180,188,168,198),fill='black'); d.line((168,198,180,188,180,308,168,318),fill='black'); text(d,(8,222),'Пользователь',13)
rect(d,(320,10,1138,360)); d.line((320,10,330,1,1148,1,1138,10),fill='black'); d.line((1138,10,1148,1,1148,350,1138,360),fill='black')
text(d,(735,28),'<<Server (Linux/Ubuntu)>>',13,anchor='mm')
text(d,(332,60),'OS: Ubuntu/Linux\nDocker\nПорты: 3000, 8000, 5432\nСеть: medcard-local',13)
for x,title,inner in [(330,'<<Node>>\nMedCard Frontend','React app\nNode.js runtime\nnginx'),(640,'<<Node>>\nMedCard Backend','FastAPI app\nPython 3.x\nUvicorn'),(950,'<<Node>>\nMedCard Database','PostgreSQL DBMS\nVolume')]:
    rect(d,(x,160,x+180,350)); d.line((x,160,x+10,150,x+190,150,x+180,160),fill='black'); d.line((x+180,160,x+190,150,x+190,340,x+180,350),fill='black')
    center_text(d,(x+15,168,x+165,220),title,13); center_text(d,(x+15,232,x+165,270),'Docker Container',13); rect(d,(x+25,282,x+145,340),r=10); center_text(d,(x+25,282,x+145,340),inner,13)
arrow(d,(180,255),(330,255),label='HTTPS\nlocalhost:3000'); arrow(d,(510,255),(640,255),label='REST API\nHTTP'); arrow(d,(820,255),(950,255),label='PostgreSQL\nTCP 5432')
save(img,'deployment-architecture.png')

# Activity swimlanes
img=Image.new('RGB',(1160,820),'white'); d=ImageDraw.Draw(img)
for title,x1,x2 in [('Пациент',0,290),('Фронтенд (React)',290,580),('Бекенд (FastAPI)',580,870),('БД (PostgreSQL)',870,1160)]:
    rect(d,(x1,1,x2,819)); d.line((x1,24,x2,24),fill='black'); text(d,((x1+x2)/2,13),title,13,True,anchor='mm')
dot(d,145,54); text(d,(96,58),'Начало',13,anchor='rm')
box(d,85,84,120,40,'Открыть страницу записи',12); arrow(d,(145,66),(145,84))
box(d,375,84,120,40,'Загрузить расписание',12); arrow(d,(205,104),(375,104))
box(d,665,84,140,40,'Получить запрос',12); arrow(d,(495,104),(665,104))
box(d,955,140,120,42,'Вернуть слоты врача',12); box(d,665,140,140,42,'Получить слоты из БД',12); arrow(d,(805,161),(955,161)); arrow(d,(955,184),(805,184))
box(d,375,198,120,42,'Показать календарь',12); box(d,665,198,140,42,'Вернуть данные',12); arrow(d,(665,219),(495,219))
box(d,85,300,120,42,'Выбрать дату и время',12); arrow(d,(435,240),(145,300))
box(d,375,300,120,42,'Показать форму записи',12); arrow(d,(205,321),(375,321))
box(d,85,380,120,42,'Заполнить жалобы',12); arrow(d,(145,342),(145,380))
box(d,375,380,120,42,'Нажать «Записаться»',12); arrow(d,(205,401),(375,401))
box(d,665,380,140,42,'Валидировать данные',12); arrow(d,(495,401),(665,401))
diamond(d,725,475,78,54,'[данные верны?]',11); arrow(d,(735,422),(725,448))
box(d,375,480,120,42,'Показать ошибки',12); arrow(d,(686,475),(495,501),label='[нет]')
box(d,665,570,140,42,'Создать запись',12); arrow(d,(725,502),(725,570),label='[да]')
box(d,955,570,120,42,'Сохранить запись',12); arrow(d,(805,591),(955,591))
box(d,665,650,140,42,'Вернуть номер записи',12); arrow(d,(955,615),(805,671))
box(d,375,650,120,42,'Обновить интерфейс',12); arrow(d,(665,671),(495,671))
box(d,85,650,120,42,'Получить талон',12); arrow(d,(375,671),(205,671))
dot(d,435,762,11,True); text(d,(462,762),'Конец',13,anchor='lm'); arrow(d,(435,692),(435,747))
save(img,'activity-booking-swimlanes.png')

# ER diagram
img=Image.new('RGB',(1150,700),'white'); d=ImageDraw.Draw(img)
def table(x,y,w,title,fields):
    h=24+len(fields)*21+10
    rect(d,(x,y,x+w,y+h)); d.rectangle((x,y,x+w,y+22),fill='#dddddd',outline='black')
    text(d,(x+6,y+15),title,13,False,anchor='lm')
    yy=y+42
    for k,name in fields:
        text(d,(x+8,yy),k,12,anchor='lm'); text(d,(x+40,yy),name,12,anchor='lm'); yy += 21
    return (x,y,x+w,y+h)
table(0,275,160,'Role',[('PK','role_id'),('','name'),('','description')])
table(190,120,190,'User',[('PK','user_id'),('','login'),('','email'),('','password_hash'),('','full_name'),('','phone'),('','created_at'),('FK','role_id')])
table(470,70,200,'PatientCard',[('PK','card_id'),('FK','user_id'),('','policy_number'),('','birth_date'),('','blood_type'),('','allergies'),('','created_at')])
table(470,340,200,'Appointment',[('PK','appointment_id'),('FK','patient_id'),('FK','doctor_id'),('','date_time'),('','status'),('','complaint')])
table(780,110,190,'DoctorProfile',[('PK','doctor_id'),('FK','user_id'),('','specialty'),('','room'),('','schedule')])
table(780,360,190,'LabResult',[('PK','result_id'),('FK','card_id'),('','type'),('','value'),('','file_url'),('','created_at')])
table(990,210,160,'Prescription',[('PK','recipe_id'),('FK','card_id'),('FK','doctor_id'),('','medicine'),('','status')])
for a,b in [((160,300),(190,300)),((380,170),(470,170)),((380,300),(780,170)),((670,405),(780,405)),((670,170),(780,405)),((970,405),(990,260)),((970,170),(990,260)),((570,270),(570,340))]: arrow(d,a,b)
for x,y in [(190,300),(470,170),(780,170),(780,405),(990,260)]: text(d,(x-8,y-8),'|<',12)
save(img,'er-medcard.png')

# Component architecture
img=Image.new('RGB',(980,520),'white'); d=ImageDraw.Draw(img)
text(d,(490,30),'Компонентная архитектура',18,True,anchor='mm')
for x,y,w,h,title,items in [(40,90,220,320,'Frontend React',['AuthForm','PatientCabinet','DoctorCabinet','AdminPanel','API client']),(380,90,240,320,'Backend FastAPI',['Auth router','Appointments service','Medical records service','Articles service','Admin service']),(760,90,180,320,'PostgreSQL',['users','appointments','medical_records','articles','audit_log'])]:
    rect(d,(x,y,x+w,y+h)); text(d,(x+w/2,y+24),'<<component>>',12,anchor='mm'); text(d,(x+w/2,y+48),title,14,True,anchor='mm')
    yy=y+90
    for item in items: box(d,x+35,yy,w-70,36,item,12,r=0); yy += 50
arrow(d,(260,210),(380,210),label='REST/JSON'); arrow(d,(620,210),(760,210),label='SQLAlchemy'); arrow(d,(380,340),(260,340),label='UI state'); arrow(d,(760,340),(620,340),label='records')
save(img,'component-architecture.png')

# Class diagram
img=Image.new('RGB',(1050,700),'white'); d=ImageDraw.Draw(img)
def cls(x,y,w,title,attrs,methods):
    h=38+len(attrs)*19+12+len(methods)*19+16
    rect(d,(x,y,x+w,y+h)); d.line((x,y+38,x+w,y+38),fill='black'); center_text(d,(x,y,x+w,y+38),title,14,True)
    yy=y+58
    for a in attrs: text(d,(x+8,yy),a,12,anchor='lm'); yy += 19
    d.line((x,yy,x+w,yy),fill='black'); yy += 15
    for m in methods: text(d,(x+8,yy),m,12,anchor='lm'); yy += 19
cls(40,80,210,'User',['+ id: int','+ email: string','+ fullName: string','+ role: Role'],['+ login()','+ logout()'])
cls(320,60,220,'Patient',['+ policy: string','+ birthDate: date','+ card: MedicalCard'],['+ bookAppointment()','+ viewResults()'])
cls(320,330,220,'Doctor',['+ specialty: string','+ schedule: string'],['+ addRecord()','+ createPrescription()'])
cls(670,70,240,'MedicalCard',['+ id: int','+ bloodType: string','+ allergies: string','+ results: LabResult[]'],['+ addResult()','+ exportPdf()'])
cls(670,360,240,'Appointment',['+ dateTime: datetime','+ status: AppointmentStatus','+ complaint: string'],['+ confirm()','+ cancel()'])
arrow(d,(250,160),(320,150),label='наследует'); arrow(d,(250,160),(320,420),label='наследует'); arrow(d,(540,150),(670,150),label='1..1'); arrow(d,(540,420),(670,420),label='0..*'); arrow(d,(790,330),(790,250),label='создает запись')
save(img,'class-medcard.png')

# Use case
img=Image.new('RGB',(1050,650),'white'); d=ImageDraw.Draw(img)
rect(d,(190,60,860,590)); text(d,(525,86),'Система «МедКарта Онлайн»',16,True,anchor='mm')
def actor(cx,cy,name):
    d.ellipse((cx-9,cy-42,cx+9,cy-24),outline='black'); d.line((cx,cy-24,cx,cy+8),fill='black'); d.line((cx,cy-10,cx-24,cy+8),fill='black'); d.line((cx,cy-10,cx+24,cy+8),fill='black'); d.line((cx,cy+8,cx-18,cy+38),fill='black'); d.line((cx,cy+8,cx+18,cy+38),fill='black'); text(d,(cx,cy+58),name,13,anchor='mm')
def oval(cx,cy,w,h,s):
    d.ellipse((cx-w/2,cy-h/2,cx+w/2,cy+h/2),outline='black',fill='white'); center_text(d,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),s,12)
actor(70,170,'Пациент'); actor(70,420,'Врач'); actor(960,300,'Админ')
uses=[(360,145,'Войти в систему'),(360,230,'Записаться к врачу'),(360,315,'Смотреть медкарту'),(580,230,'Получить анализы'),(580,315,'Скачать выписку'),(580,400,'Оставить статью'),(360,485,'Заполнить прием'),(735,230,'Управлять пользователями'),(735,365,'Модерировать контент')]
for x,y,s in uses: oval(x,y,170,48,s)
for target in [(360,145),(360,230),(360,315),(580,230),(580,315)]: d.line((95,170,target[0]-85,target[1]),fill='black')
for target in [(360,145),(360,485),(580,400),(360,315)]: d.line((95,420,target[0]-85,target[1]),fill='black')
for target in [(735,230),(735,365),(360,145)]: d.line((935,300,target[0]+85,target[1]),fill='black')
save(img,'use-case-medcard.png')

mapping = {'state-appointment.png':'state-interface.png','sequence-auth.png':'sequence-analysis.png','deployment-architecture.png':'deployment-diagram.png','activity-booking-swimlanes.png':'activity-booking.png','er-medcard.png':'er-diagram.png','component-architecture.png':'component-diagram.png','class-medcard.png':'class-diagram.png','use-case-medcard.png':'use-case.png'}
for src,dst in mapping.items(): shutil.copyfile(out/src, rendered/dst)
(out/'README.md').write_text('# Диаграммы в стиле draw.io / Visio\n\nPNG-файлы сделаны в стиле предоставленных примеров: белый фон, черные контуры, прямые стрелки, UML-дорожки, таблицы ER и подписи внутри рамок.\n\n- state-appointment.png — диаграмма состояний записи;\n- sequence-auth.png — sequence-диаграмма авторизации;\n- deployment-architecture.png — диаграмма развертывания;\n- activity-booking-swimlanes.png — activity-диаграмма записи с дорожками;\n- er-medcard.png — ER-диаграмма медицинского проекта;\n- component-architecture.png — компонентная архитектура;\n- class-medcard.png — диаграмма классов;\n- use-case-medcard.png — диаграмма вариантов использования.\n\nКлючевые версии также скопированы в docs/diagrams/rendered под стандартными именами проекта.\n', encoding='utf-8')
(rendered/'README.md').write_text('# Нарисованные диаграммы\n\nВ этой папке находятся SVG- и PNG-версии диаграмм, готовые для вставки в отчет.\n\nPNG-файлы основных диаграмм заменены на версии в стиле draw.io / Visio: черно-белые блоки, прямые стрелки, UML-дорожки и ER-таблицы.\n', encoding='utf-8')
print('drawio diagrams regenerated utf8')
