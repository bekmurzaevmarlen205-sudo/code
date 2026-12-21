# import sys, os, math, time, wave, subprocess
# import numpy as np
# from PIL import Image, ImageDraw, ImageFont

# W, H = 854, 480
# FPS = int(os.environ.get("FPS", 15))
# CH_LEN, N_CH = 90, 10
# TOTAL = CH_LEN * N_CH
# GROUND = 340
# FD = "/usr/share/fonts/opentype/inter/"


# def font(n, s):
#     return ImageFont.truetype(FD + n, s)


# F_BIG = font("Inter-Bold.otf", 38)
# F_MED = font("Inter-Bold.otf", 18)
# F_SM = font("Inter-Regular.otf", 13)
# F_SUB = font("Inter-Regular.otf", 21)
# F_TITLE = font("Inter-Bold.otf", 52)
# F_TAG = font("Inter-Bold.otf", 15)

# CHAPTERS = [
#     ("Дно", "Месяц 1", [
#         "Артём, 24 года. В кармане — 12 долларов, на счету — долги.",
#         "Съёмная комната, холодный чай на ужин и ощущение, что жизнь прошла мимо.",
#         "Каждое утро начинается с одной мысли: «Как дожить до зарплаты?»",
#         "Но в тот вечер он впервые не включил телевизор. Он достал тетрадь.",
#         "И написал: «Я хочу не просто выживать. Я хочу выбирать».",
#         "Это была самая дешёвая инвестиция в его жизни — и самая важная."]),
#     ("Первая работа", "Год 1", [
#         "Днём — склад. Вечером — курьер. Сон — по четыре часа.",
#         "Артём откладывал по 20% с каждой выплаты, даже когда это казалось смешным.",
#         "Первые сто долларов он спрятал в конверт. Коснулся — и поверил: это работает.",
#         "Он перестал покупать лишнее и начал считать каждую мелочь.",
#         "Друзья смеялись: «Ты что, копишь на остров?»",
#         "Он улыбался. Он знал: остров начинается с первого конверта."]),
#     ("Подушка безопасности", "Год 2", [
#         "Через год в конверте было уже пятьсот долларов — и ни одного долга.",
#         "Он закрыл кредитку и впервые за три года спал спокойно.",
#         "Правило номер один: сначала заплати себе, потом всем остальным.",
#         "Он открыл накопительный счёт и настроил автоматический перевод.",
#         "Деньги начали работать, пока он спал. Пусть по копейке — но работать.",
#         "Дисциплина оказалась сильнее таланта. И куда скучнее."]),
#     ("Первая ошибка", "Год 3", [
#         "Тут появился «гениальный» знакомый и предложил вложиться в быстрый проект.",
#         "«Удвоишь за месяц!» — сказал он. Артём поверил и отдал почти всё.",
#         "Через месяц знакомый перестал отвечать. Деньги исчезли.",
#         "Это было больнее бедности — потому что виноват был он сам.",
#         "Но он не сдался, а разобрал ошибку по пунктам.",
#         "Урок: когда обещают лёгкие деньги, легко теряешь только свои."]),
#     ("Учёба", "Год 4", [
#         "Он решил вложиться туда, где нельзя обмануть: в самого себя.",
#         "Ночами — книги по финансам, курсы по продажам, разбор чужих бизнесов.",
#         "Он научился читать отчёты, торговаться и слушать клиентов.",
#         "Однажды заметил: люди платят за решение маленькой, но надоевшей проблемы.",
#         "Идея родилась на кухне, на обороте старого чека.",
#         "Через неделю у него был план. Ещё через месяц — первый клиент."]),
#     ("Первый бизнес", "Год 5", [
#         "Маленький сервис без офиса и команды — только ноутбук и телефон.",
#         "Первый заказ принёс 300 долларов. Он смотрел на них, как на чудо.",
#         "Каждый клиент приводил двух новых. Сарафанное радио заработало.",
#         "Артём вкладывал почти всю прибыль обратно в дело.",
#         "К концу года у него появился первый сотрудник.",
#         "«Я больше не работаю за деньги. Деньги работают вместе со мной.»"]),
#     ("Рост", "Год 7", [
#         "Сервис вышел за пределы города. Потом — за пределы страны.",
#         "Появились партнёры, склад и команда из девяти человек.",
#         "Он научился делегировать и перестал делать всё сам.",
#         "Выручка росла, но вместе с ней росли и риски.",
#         "Он держал резерв на полгода работы — на всякий случай.",
#         "Тот «всякий случай» наступил очень скоро."]),
#     ("Кризис", "Год 8", [
#         "Рынок рухнул за одну неделю. Клиенты отменяли заказы один за другим.",
#         "Доходы упали вдвое. Команде нечем было платить.",
#         "Артём сидел в пустом офисе и вспоминал ту комнату с холодным чаем.",
#         "Он честно поговорил с командой и урезал собственную зарплату до нуля.",
#         "Резерв спас компанию. Дисциплина, которую он строил годами, сработала.",
#         "Кто пережил кризис — выходит из него сильнее."]),
#     ("Прорыв", "Год 9", [
#         "Пока конкуренты закрывались, Артём выкупил их клиентов и технологии.",
#         "Он запустил новый продукт — проще, дешевле и удобнее прежнего.",
#         "Заказы пошли лавиной. За три месяца выручка превысила докризисную.",
#         "К нему пришёл инвестор с предложением, от которого не отказываются.",
#         "Артём продал долю и впервые увидел на счёте шестизначную цифру.",
#         "Но настоящая цифра ждала его впереди."]),
#     ("Миллион", "Год 12", [
#         "Спустя несколько лет компания стала лидером своей ниши.",
#         "В один обычный вторник он открыл банковское приложение.",
#         "Одна цифра. Семь знаков. Миллион долларов.",
#         "Он не закричал. Просто тихо улыбнулся и вспомнил про тетрадь.",
#         "Богатство — это не цифра. Это свобода выбирать, как прожить свою жизнь.",
#         "Хочешь начать свой путь? Открой тетрадь и напиши первую строчку. Прямо сейчас."]),
# ]

# KEYS = [12, 30, 800, 5000, 1200, 3000, 18000, 95000, 40000, 350000, 1000000]
# DK = [0.8, 1, 1, 0.85, 1, 1, 1, 0.65, 1, 1]
# RAIN = {0, 3, 7}
# COINS = {1, 2, 5, 6, 8, 9}


# def ss(x):
#     x = max(0.0, min(1.0, x))
#     return x * x * (3 - 2 * x)


# def nw_at(t):
#     t = max(0, min(TOTAL, t))
#     k = min(int(t // CH_LEN), N_CH - 1)
#     u = (t - k * CH_LEN) / CH_LEN
#     if k == 9:
#         u = min(1.0, u / 0.4)
#     s = ss(u)
#     return math.exp(math.log(KEYS[k]) * (1 - s) + math.log(KEYS[k + 1]) * s)


# NWS = [nw_at(s) for s in range(0, TOTAL + 1)]


# def wealth(nw):
#     return max(0.0, min(1.0, math.log10(max(nw, 10) / 10) / 5))


# def lerp(a, b, u):
#     return tuple(a[i] + (b[i] - a[i]) * u for i in range(len(a)))


# def ci(c):
#     return tuple(int(max(0, min(255, v))) for v in c)


# def mul(c, k):
#     return tuple(v * k for v in c)


# def make_layer(seed, total, wmin, wmax, hmin, hmax):
#     rng = np.random.RandomState(seed)
#     x, items = 0, []
#     while x < total:
#         bw = int(rng.randint(wmin, wmax))
#         items.append((x, bw, float(rng.uniform(hmin, hmax)), int(rng.randint(0, 1000))))
#         x += bw + int(rng.randint(0, 8))
#     return items, x


# LAYERS = [
#     (*make_layer(1, 1800, 40, 80, 0.3, 1.0), 10, 170, ((70, 78, 92), (120, 150, 200))),
#     (*make_layer(2, 1900, 45, 90, 0.3, 1.0), 25, 210, ((58, 63, 76), (90, 110, 170))),
#     (*make_layer(3, 2000, 60, 110, 0.25, 1.0), 50, 250, ((44, 47, 58), (60, 70, 115))),
# ]

# CLOUDS = [(100, 60, 1.0), (330, 95, 0.8), (560, 50, 1.2), (760, 110, 0.9), (940, 70, 1.1)]

# # history chart points
# CX0, CY0, CW, CH_ = W - 250, 58, 235, 70
# HIST = []
# for s in range(0, TOTAL + 1, 3):
#     lv = (math.log10(NWS[s]) - 1) / 5
#     HIST.append((CX0 + 8 + s / TOTAL * (CW - 16), CY0 + CH_ - 8 - lv * (CH_ - 16)))

# _wrap_cache = {}


# def wrap(text, fnt, maxw):
#     key = (text, maxw)
#     if key in _wrap_cache:
#         return _wrap_cache[key]
#     words, lines, cur = text.split(" "), [], ""
#     for w in words:
#         trial = (cur + " " + w).strip()
#         if fnt.getlength(trial) <= maxw:
#             cur = trial
#         else:
#             lines.append(cur)
#             cur = w
#     lines.append(cur)
#     _wrap_cache[key] = lines
#     return lines


# def draw_char(d, cx, gy, t, wl, idx):
#     s = 1.5
#     ph = t * 7
#     sw = math.sin(ph) * 0.55
#     bob = abs(math.sin(ph)) * 2.5
#     if wl < 0.5:
#         cloth = lerp((100, 100, 105), (50, 95, 170), wl * 2)
#     else:
#         cloth = lerp((50, 95, 170), (28, 28, 44), (wl - 0.5) * 2)
#     pants = lerp((70, 70, 75), (40, 40, 60), wl)
#     L = 34 * s
#     hip = (cx, gy - L - bob)
#     neck = (cx, hip[1] - 34 * s)
#     for a in (sw, -sw):
#         fx, fy = hip[0] + math.sin(a) * L, hip[1] + math.cos(a) * L
#         d.line([hip, (fx, fy)], fill=ci(pants), width=7)
#         d.line([(fx - 2, fy), (fx + 9, fy)], fill=(25, 25, 25), width=5)
#     sh = (cx, neck[1] + 7)
#     for a, front in ((-sw, False), (sw, True)):
#         La = 26 * s
#         hx, hy = sh[0] + math.sin(a) * La, sh[1] + math.cos(a) * La * 0.95
#         d.line([sh, (hx, hy)], fill=ci(mul(cloth, 0.85 if not front else 1)), width=6)
#         d.ellipse([hx - 3, hy - 3, hx + 3, hy + 3], fill=(240, 200, 160))
#         if front and idx >= 4:
#             d.rectangle([hx - 11, hy + 2, hx + 11, hy + 17], fill=(115, 72, 32))
#             d.rectangle([hx - 3, hy - 1, hx + 3, hy + 2], fill=(70, 40, 15))
#     d.line([hip, neck], fill=ci(cloth), width=13)
#     if wl > 0.5:
#         d.polygon([(cx, neck[1] + 3), (cx + 4, neck[1] + 10), (cx, neck[1] + 28), (cx - 4, neck[1] + 10)],
#                   fill=(240, 190, 50))
#     hy = neck[1] - 15
#     d.ellipse([cx - 14, hy - 14, cx + 14, hy + 14], fill=(240, 200, 160))
#     d.pieslice([cx - 15, hy - 16, cx + 15, hy + 13], 180, 360, fill=(45, 30, 20))
#     d.ellipse([cx + 5, hy - 2, cx + 8, hy + 1], fill=(30, 30, 30))
#     happy = idx in (5, 6, 8, 9) or idx == 4
#     if happy:
#         d.arc([cx + 1, hy + 2, cx + 11, hy + 9], 20, 160, fill=(120, 50, 40), width=2)
#     else:
#         d.arc([cx + 1, hy + 6, cx + 11, hy + 13], 200, 340, fill=(120, 50, 40), width=2)


# def dim(a, x0, y0, x1, y1, f):
#     a[y0:y1, x0:x1] = (a[y0:y1, x0:x1] * f).astype(np.uint8)


# def text_c(d, x, y, s, fnt, col, anchor="ma"):
#     d.text((x, y), s, font=fnt, fill=ci(col), anchor=anchor)


# def render(t):
#     idx = min(int(t // CH_LEN), N_CH - 1)
#     tin = t - idx * CH_LEN
#     p = tin / CH_LEN
#     nw = NWS[min(int(t), TOTAL)]
#     nw_f = nw_at(t)
#     wl = wealth(nw_f)
#     dk = DK[idx]

#     top = mul(lerp((38, 44, 60), (70, 130, 220), wl), dk)
#     bot = mul(lerp((95, 100, 110), (255, 190, 120), wl), dk)
#     arr = np.empty((H, W, 3), np.uint8)
#     ys = np.linspace(0, 1, GROUND)[:, None]
#     col = np.array(top)[None, :] + (np.array(bot) - np.array(top))[None, :] * ys
#     arr[:GROUND] = col[:, None, :].astype(np.uint8)
#     gcol = ci(mul(lerp((50, 50, 55), (80, 80, 92), wl), dk))
#     arr[GROUND:] = gcol
#     img = Image.fromarray(arr)
#     d = ImageDraw.Draw(img)

#     # sun
#     sky_mid = lerp(top, bot, 0.6)
#     sc = lerp((205, 205, 195), (255, 215, 95), wl)
#     sx = 80 + (W - 160) * p
#     sy = GROUND - 20 - math.sin(math.pi * p) * 210
#     for r, a in ((60, 0.15), (44, 0.3), (30, 1.0)):
#         d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=ci(lerp(sky_mid, mul(sc, dk), a)))

#     # clouds
#     ccol = ci(mul(lerp((105, 110, 120), (255, 255, 255), wl), dk))
#     for (cx0, cy0, sz) in CLOUDS:
#         cx = (cx0 + t * 6 * sz) % (W + 300) - 150
#         for dx, dy, rw, rh in ((0, 0, 60, 18), (-30, 6, 40, 14), (30, 7, 42, 13)):
#             d.ellipse([cx + dx - rw * sz, cy0 + dy - rh * sz, cx + dx + rw * sz, cy0 + dy + rh * sz], fill=ccol)

#     # skyline
#     for li, (items, tot, spd, hmax, (cpoor, crich)) in enumerate(LAYERS):
#         off = (t * spd) % tot
#         bc = ci(mul(lerp(cpoor, crich, wl), dk))
#         for (x, bw, bh, sd) in items:
#             for shift in (0, tot):
#                 xx = x - off + shift
#                 if xx + bw < 0 or xx > W:
#                     continue
#                 h = min(bh * hmax * (0.45 + 0.85 * wl), 255)
#                 d.rectangle([xx, GROUND - h, xx + bw, GROUND], fill=bc)
#                 if li >= 1:
#                     wc = (255, 214, 110) if wl > 0.2 or dk < 1 else (200, 190, 130)
#                     rows = int((h - 12) / 15)
#                     cols = max(1, int((bw - 8) / 12))
#                     for r in range(rows):
#                         for c in range(cols):
#                             if (r * 7 + c * 13 + sd) % 5 < 2:
#                                 wx, wy = xx + 6 + c * 12, GROUND - h + 8 + r * 15
#                                 d.rectangle([wx, wy, wx + 5, wy + 7], fill=wc)

#     # road
#     d.rectangle([0, GROUND, W, GROUND + 4], fill=ci(mul((120, 120, 130), dk)))
#     off = (t * 120) % 80
#     for i in range(-1, W // 80 + 2):
#         x = i * 80 - off
#         d.rectangle([x, GROUND + 22, x + 40, GROUND + 25], fill=ci(mul((200, 190, 120), dk)))

#     # character
#     charx = 300
#     draw_char(d, charx, GROUND + 14, t, wl, idx)

#     # coins
#     if idx in COINS:
#         n = 8 + int(wl * 8)
#         for i in range(n):
#             ph = (t * 0.45 + i / n) % 1
#             x = charx + 30 + math.sin(i * 2.3 + t * 1.5) * 55
#             y = GROUND - 90 - ph * 150
#             r = 6 + wl * 3
#             d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 200, 40), outline=(200, 140, 10))
#             d.ellipse([x - r / 2, y - r / 2, x + r / 2, y + r / 2], outline=(220, 160, 20))

#     # rain
#     if idx in RAIN:
#         for i in range(90):
#             x0 = (i * 131) % (W + 100)
#             y = (t * 420 + i * 53) % H
#             x = x0 - y * 0.3
#             d.line([(x, y), (x - 4, y + 12)], fill=(170, 190, 225), width=1)

#     # fireworks
#     if idx == 9 and tin > 36:
#         for b in range(4):
#             bt_all = tin - 36 - b * 1.7
#             if bt_all < 0:
#                 continue
#             cyc = int(bt_all // 7)
#             bt = bt_all % 7
#             if bt < 3.2:
#                 cx = 150 + (b * 190 + cyc * 77) % 560
#                 cy = 110 + (b * 53 + cyc * 31) % 80
#                 pc = [(255, 90, 90), (255, 220, 80), (90, 220, 255), (200, 120, 255)][b]
#                 f = bt / 3.2
#                 for k in range(28):
#                     ang = 2 * math.pi * k / 28
#                     r = bt * 60
#                     px = cx + math.cos(ang) * r
#                     py = cy + math.sin(ang) * r + 18 * bt * bt
#                     c = ci(lerp(pc, (30, 30, 50), f))
#                     sz = 3 - 2 * f
#                     d.ellipse([px - sz, py - sz, px + sz, py + sz], fill=c)

#     # ---- numpy pass: HUD dims, fades
#     a = np.array(img)
#     dim(a, 10, 8, 300, 84, 0.45)
#     dim(a, CX0, CY0 - 18, CX0 + CW, CY0 + CH_, 0.45)
#     dim(a, 0, 366, W, H - 6, 0.35)
#     black = 0.0
#     if tin < 0.6:
#         black = 1 - tin / 0.6
#     if tin > CH_LEN - 1.0:
#         black = max(black, (tin - (CH_LEN - 1.0)) / 1.0)
#     if idx == 0 and tin < 0.6:
#         black = 1 - tin / 0.6
#     tcard = 0.0
#     if tin < 5.2:
#         tcard = 0.75 if tin < 4 else 0.75 * (1 - (tin - 4) / 1.2)
#     fct = (1 - tcard) * (1 - black)
#     if fct < 0.999:
#         a = (a * fct).astype(np.uint8)
#     img = Image.fromarray(a)
#     d = ImageDraw.Draw(img)

#     # HUD text
#     prev = NWS[max(0, min(int(t) - 2, TOTAL))]
#     if idx == 9 and tin > 36:
#         ncol = (255, 215, 80)
#     elif nw < prev:
#         ncol = (255, 120, 120)
#     elif nw > prev:
#         ncol = (140, 255, 165)
#     else:
#         ncol = (255, 255, 255)
#     d.text((22, 14), "КАПИТАЛ", font=F_SM, fill=(190, 195, 210))
#     d.text((22, 32), ("$" + f"{int(round(nw_f)):,}".replace(",", " ")), font=F_BIG, fill=ncol)
#     d.text((CX0 + 8, CY0 - 14), "РОСТ КАПИТАЛА (лог. шкала)", font=F_SM, fill=(190, 195, 210))
#     ni = int(t // 3) + 1
#     pts = HIST[:ni] + [(CX0 + 8 + t / TOTAL * (CW - 16),
#                         CY0 + CH_ - 8 - (math.log10(nw_f) - 1) / 5 * (CH_ - 16))]
#     if len(pts) > 1:
#         d.line(pts, fill=(255, 205, 70), width=2)
#     ex, ey = pts[-1]
#     d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(255, 255, 255))
#     mm, ss_ = int(t // 60), int(t % 60)
#     text_c(d, 455, 12, f"ГЛАВА {idx + 1} · {CHAPTERS[idx][0]}", F_TAG, (235, 235, 245))
#     text_c(d, 455, 34, f"{CHAPTERS[idx][1]}   |   {mm:02d}:{ss_:02d} / 15:00", F_SM, (190, 195, 210))

#     # subtitles
#     if 6 <= tin < 87:
#         li = min(5, int((tin - 6) / 13.5))
#         loc = tin - 6 - li * 13.5
#         txt = CHAPTERS[idx][2][li]
#         n = int(len(txt) * min(1.0, loc / 5.0))
#         alpha = 1.0 if loc < 13.0 else max(0.0, (13.5 - loc) / 0.5)
#         lines = wrap(txt, F_SUB, 790)
#         y = 368 + (90 - len(lines) * 28) // 2
#         rem = n
#         for ln in lines:
#             part = ln[:max(0, rem)]
#             rem -= len(ln) + 1
#             if part:
#                 d.text((W // 2, y), part, font=F_SUB, fill=ci(mul((255, 255, 255), alpha)), anchor="ma")
#             y += 28

#     # title card
#     if tin < 5.2:
#         ta = ss(tin / 0.8) if tin < 4 else 1 - ss((tin - 4) / 1.2)
#         text_c(d, W // 2, 175, f"ГЛАВА {idx + 1}", F_MED, mul((255, 205, 70), ta))
#         text_c(d, W // 2, 205, CHAPTERS[idx][0], F_TITLE, mul((255, 255, 255), ta))
#         text_c(d, W // 2, 275, CHAPTERS[idx][1], F_MED, mul((200, 205, 220), ta))

#     # progress bar
#     d.rectangle([0, H - 6, W, H], fill=(20, 20, 30))
#     d.rectangle([0, H - 6, int(W * t / TOTAL), H], fill=(255, 205, 70))
#     for k in range(1, N_CH):
#         x = int(W * k / N_CH)
#         d.line([(x, H - 6), (x, H)], fill=(255, 255, 255), width=1)
#     return img.tobytes()


# def make_audio(path, dur):
#     sr = 22050
#     n = int(dur * sr)
#     out = np.zeros(n, np.float32)

#     def mid(m):
#         return 440 * 2 ** ((m - 69) / 12)

#     minor = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
#     major = [[48, 52, 55], [55, 59, 62], [57, 60, 64], [53, 57, 60]]
#     pat = [0, 1, 2, 1, 0, 1, 2, 1, 0, 2, 1, 2, 0, 1, 2, 1]
#     for ci_ in range(int(dur // 8) + 1):
#         st = ci_ * 8.0
#         ch = (minor if st < 360 else major)[ci_ % 4]
#         inten = min(1.0, 0.35 + st / 900 * 0.9)
#         i0 = int(st * sr)
#         if i0 >= n:
#             break
#         seg = int(10 * sr)
#         tt = np.arange(seg) / sr
#         env = np.sin(np.pi * tt / 10) ** 2
#         pad = np.zeros(seg)
#         for m in ch:
#             f = mid(m)
#             pad += np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt) + 0.15 * np.sin(6 * np.pi * f * tt)
#         pad *= env * 0.05 * inten
#         if st >= 90:
#             pad += np.sin(2 * np.pi * mid(ch[0] - 12) * tt) * env * 0.09
#         i1 = min(n, i0 + seg)
#         out[i0:i1] += pad[:i1 - i0]
#         lvl = min(1.0, max(0.0, (st - 60) / 300))
#         if lvl > 0:
#             pl = np.arange(int(1.2 * sr)) / sr
#             for k in range(16):
#                 f = mid(ch[pat[k]] + 12 + (12 if k % 4 == 3 else 0))
#                 sig = (np.sin(2 * np.pi * f * pl) + 0.4 * np.sin(4 * np.pi * f * pl)) * np.exp(-pl * 5) * 0.07 * lvl
#                 j0 = i0 + int(k * 0.5 * sr)
#                 j1 = min(n, j0 + len(sig))
#                 if j0 < n:
#                     out[j0:j1] += sig[:j1 - j0]

#     def bell(at, f, amp):
#         j0 = int(at * sr)
#         if j0 >= n:
#             return
#         bt = np.arange(int(2.0 * sr)) / sr
#         sig = (np.sin(2 * np.pi * f * bt) + 0.3 * np.sin(2 * np.pi * 2.76 * f * bt)) * np.exp(-bt * 2.5) * amp
#         j1 = min(n, j0 + len(sig))
#         out[j0:j1] += sig[:j1 - j0]

#     for k in range(N_CH):
#         bell(k * CH_LEN, 880, 0.18)
#     for f in (1046.5, 1318.5, 1568.0):
#         bell(9 * CH_LEN + 36, f, 0.2)
#     out /= max(1e-6, np.abs(out).max()) * 1.15
#     fi, fo = int(2 * sr), int(3 * sr)
#     out[:fi] *= np.linspace(0, 1, fi)
#     out[-fo:] *= np.linspace(1, 0, fo)
#     pcm = (out * 32767).astype(np.int16)
#     with wave.open(path, "wb") as w:
#         w.setnchannels(1)
#         w.setsampwidth(2)
#         w.setframerate(sr)
#         w.writeframes(pcm.tobytes())


# def main():
#     mode = sys.argv[1]
#     if mode == "bench":
#         os.makedirs("/home/claude/frames", exist_ok=True)
#         ts = [3, 30, 100 + 20, 3 * 90 + 40, 7 * 90 + 40, 8 * 90 + 40, 9 * 90 + 50, 9 * 90 + 85]
#         t0 = time.time()
#         for t in ts:
#             raw = render(float(t))
#             Image.frombytes("RGB", (W, H), raw).save(f"/home/claude/frames/f_{t}.png")
#         print("per frame", (time.time() - t0) / len(ts))
#     elif mode == "full":
#         out = sys.argv[2]
#         dur = float(sys.argv[3]) if len(sys.argv) > 3 else TOTAL
#         make_audio("/home/claude/audio.wav", dur)
#         cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
#                "-r", str(FPS), "-i", "-", "-i", "/home/claude/audio.wav", "-c:v", "libx264", "-preset", "veryfast",
#                "-crf", "25", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-shortest",
#                "-movflags", "+faststart", out]
#         pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
#         nf = int(dur * FPS)
#         t0 = time.time()
#         for i in range(nf):
#             pr.stdin.write(render(i / FPS))
#             if i % (FPS * 30) == 0:
#                 print(f"{i / FPS:.0f}s / {dur:.0f}s  elapsed {time.time() - t0:.0f}s", flush=True)
#         pr.stdin.close()
#         pr.wait()
#         print("DONE", time.time() - t0, flush=True)


# main()
