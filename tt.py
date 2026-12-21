






# import turtle

# t = turtle.Turtle()
# t.color("red")
# t.begin_fill()
# t.left(140)
# t.forward(180)
# t.circle(-90, 200)
# t.left(120)
# t.circle(-90, 200)
# t.forward(180)
# t.end_fill()
# t.hideturtle()
# turtle.done()





# try:
#     import cv2  # type: ignore[import-not-found]
# except ImportError as exc:
#     raise SystemExit(
#         "Ошибка: библиотека OpenCV (cv2) не установлена. "
#         "Установите её командой: pip install opencv-python"
#     ) from exc

# # Путь к вашему фото
# image_path = "фото_.jpg"

# # Читаем изображение. Для кириллических имён файлов в Python 3
# # достаточно передать путь как Unicode-строку.
# img = cv2.imread(image_path, cv2.IMREAD_COLOR)
# if img is None:
#     raise FileNotFoundError(f"Не удалось открыть изображение: {image_path}")

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# # Встроенный детектор лиц OpenCV
# face_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
# )

# faces = face_cascade.detectMultiScale(
#     gray, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40)
# )

# # Рисуем рамку вокруг каждого найденного лица
# for (x, y, w, h) in faces:
#     cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

# print(f"Найдено лиц: {len(faces)}")

# # Сохраняем результат
# cv2.imencode(".jpg", img)[1].tofile("результат.jpg")

# # Показываем в окне
# cv2.imshow("Лицо в рамке", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()









# import turtle
# import math
# import random

# screen = turtle.Screen()
# screen.bgcolor("black")

# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
# t.pensize(1)

# colors = ["red", "blue", "lime", "yellow", "cyan", "magenta", "orange", "pink"]

# for i in range(120):
#     t.penup()
#     t.goto(0, 40)
#     angle = i * (math.pi * 2) / 120
#     x = 16 * (math.sin(angle) ** 3) * 15
#     y = (13 * math.cos(angle) - 5 * math.cos(2 * angle)
#          - 2 * math.cos(3 * angle) - math.cos(4 * angle)) * 15
#     c = random.choice(colors)
#     t.color(c)
#     t.pendown()
#     t.goto(x, y)
#     for _ in range(8):
#         t.forward(6)
#         t.backward(6)
#         t.right(45)

# turtle.done()




# import pygame
# import cv2
# import numpy as np
# import random
# import math

# pygame.init()
# W, H = 720, 1000
# screen = pygame.display.set_mode((W, H))
# pygame.display.set_caption("coded.by.adri | Love in Code")
# clock = pygame.time.Clock()

# BG = (8, 5, 15)
# FPS = 60
# WAIT = 3    # пауза в начале (сек)
# DRAW = 10   # время рисования картинки (сек)
# TEXT = 3    # время появления надписи (сек)
# FINAL = 3   # финальная пауза (сек)
# random.seed(42)

# COLORS = [
#     (255, 165, 205),
#     (205, 165, 255),
#     (145, 210, 255),
#     (255, 215, 175),
#     (255, 190, 225),
# ]

# img = cv2.imread("love.jpg")
# if img is None:
#     raise FileNotFoundError("Картинка love.jpg не найдена")

# ih, iw = img.shape[:2]
# scale = min(610 / iw, 920 / ih)
# nw, nh = int(iw * scale), int(ih * scale)
# img = cv2.resize(img, (nw, nh))

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# gray = cv2.GaussianBlur(gray, (3, 3), 0)
# edges = cv2.Canny(gray, 65, 150)

# ox = (W - nw) // 2
# oy = 205

# ys, xs = np.where(edges > 0)
# points = list(zip(xs.tolist(), ys.tolist()))
# random.shuffle(points)
# total_pts = len(points)

# canvas = pygame.Surface((W, H), pygame.SRCALPHA)
# font = pygame.font.SysFont("georgia", 35, italic=True)
# QUOTE = "May Your Love Never End."


# def sparkle(surface, x, y, color, size):
#     pygame.draw.line(surface, color, (x - size, y), (x + size, y))
#     pygame.draw.line(surface, color, (x, y - size), (x, y + size))


# text_surf = font.render(QUOTE, True, (255, 220, 240))
# text_rect = text_surf.get_rect(center=(W // 2, 110))

# start = pygame.time.get_ticks()
# drawn = 0
# running = True

# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     t = (pygame.time.get_ticks() - start) / 1000

#     # после финала начинаем заново
#     if t > WAIT + DRAW + TEXT + FINAL:
#         canvas.fill((0, 0, 0, 0))
#         drawn = 0
#         start = pygame.time.get_ticks()
#         t = 0

#     # рисуем контур по точкам
#     if t > WAIT:
#         p = min((t - WAIT) / DRAW, 1)
#         target = int(p * total_pts)
#         for i in range(drawn, target):
#             x, y = points[i]
#             color = random.choice(COLORS)
#             sparkle(canvas, ox + x, oy + y, color, random.choice([1, 2]))
#         drawn = target

#     screen.fill(BG)
#     screen.blit(canvas, (0, 0))

#     # плавное появление надписи
#     if t > WAIT + DRAW:
#         alpha = int(min((t - WAIT - DRAW) / TEXT, 1) * 255)
#         text_surf.set_alpha(alpha)
#         screen.blit(text_surf, text_rect)

#     pygame.display.flip()
#     clock.tick(FPS)

# pygame.quit()








# import turtle

# screen = turtle.Screen()
# screen.title("Дом в рамке")
# screen.bgcolor("white")

# t = turtle.Turtle()
# t.hideturtle()
# t.speed(0)


# def move(x, y):
#     t.penup()
#     t.goto(x, y)
#     t.pendown()


# def rect(x, y, w, h, fill=None):
#     move(x, y)
#     if fill:
#         t.fillcolor(fill)
#         t.begin_fill()
#     for side in (w, h, w, h):
#         t.forward(side)
#         t.left(90)
#     if fill:
#         t.end_fill()


# # Рамка
# t.pensize(6)
# t.pencolor("saddlebrown")
# rect(-250, -200, 500, 400)

# # Дом
# t.pensize(2)
# t.pencolor("black")
# rect(-100, -120, 200, 130, "wheat")          # стена
# rect(-20, -120, 40, 70, "sienna")            # дверь
# rect(40, -80, 40, 40, "lightblue")           # окно
# rect(-80, -80, 40, 40, "lightblue")          # второе окно

# # Крыша
# move(-120, 10)
# t.fillcolor("firebrick")
# t.begin_fill()
# t.goto(120, 10)
# t.goto(0, 100)
# t.goto(-120, 10)
# t.end_fill()

# # Труба
# rect(50, 50, 20, 35, "gray")

# turtle.done()







# def salam(name , age , city):
#     print ("Салам,", name , "мен менин жашым", age, "жашта", city , "дан болом")
# salam("Али", 20, "Ош")
# salam ("Айжан", 25, "Бишкек")
# salam ("Бек", 30, "Джалал-Абад")





# def student_info(name, age):
#
#     print("ATbl:", name)
#     print ("Жашы:", аде)
#
# student info("Али", 18)
# student_info("Айжан", 19)


# def add(a, b):
#
#     return a + b
# result = add(10, 20)
# print(result)


# def multiply(a, b):
#
#  ....  return a * b

# x=multiply(5, 4)
#.y .=. multiply(3, 6)

# print(x + y)








# import turtle as t, math as m, random as r, time

# s = t.Screen(); s.setup(700, 700); s.bgcolor("black"); s.tracer(0)
# p = t.Turtle(); p.hideturtle()

# def heart(a, scale):
#     x = 16 * (m.sin(a)**3) * scale
#     y = (13*m.cos(a) - 5*m.cos(2*a) - 2*m.cos(3*a) - m.cos(4*a)) * scale
#     return x, y

# for i in range(10000):
#     a = r.uniform(0, 2 * m.pi)
#     sc = r.uniform(0.5, 15.5)
#     x, y = heart(a, sc)

#     ang = m.atan2(y, x) + r.uniform(-0.5, 0.5)
#     length = r.uniform(4, 14)

#     p.pencolor(1.0, r.uniform(0.25, 0.55), r.uniform(0.65, 0.85))
#     p.width(r.uniform(0.5, 1.2))
#     p.penup(); p.goto(x, y)
#     p.pendown(); p.goto(x + length * m.cos(ang), y + length * m.sin(ang))

#     if i % 200 == 0: s.update(); time.sleep(0.002)

# for i in range(3500):
#     a = r.uniform(0, 2 * m.pi)
#     x, y = heart(a, 16.0)

#     ang = m.atan2(y, x) + r.uniform(-0.35, 0.35)
#     length = r.uniform(10, 32)

#     p.pencolor(1.0, r.uniform(0.45, 0.75), r.uniform(0.75, 0.95))
#     p.width(r.uniform(0.4, 0.9))
#     p.penup(); p.goto(x + r.uniform(-2, 2), y + r.uniform(-2, 2))
#     p.pendown(); p.goto(x + length * m.cos(ang), y + length * m.sin(ang))

#     if i % 150 == 0: s.update(); time.sleep(0.002)

# s.update()
# t.done()