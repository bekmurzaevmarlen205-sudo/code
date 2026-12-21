





# import tkinter as tk
# import random

# CELL = 20
# COLS, ROWS = 24, 20
# SPEED = 120  # мс между шагами (меньше = быстрее)


# class Snake:
#     def __init__(self, root):
#         self.root = root
#         root.title("Змейка")
#         root.resizable(False, False)

#         self.label = tk.Label(root, font=("Arial", 14))
#         self.label.pack()

#         self.canvas = tk.Canvas(
#             root, width=COLS * CELL, height=ROWS * CELL, bg="#1e1e1e", highlightthickness=0
#         )
#         self.canvas.pack()

#         root.bind("<Key>", self.on_key)
#         self.start()

#     def start(self):
#         self.snake = [(COLS // 2, ROWS // 2), (COLS // 2 - 1, ROWS // 2)]
#         self.direction = (1, 0)
#         self.next_direction = self.direction
#         self.score = 0
#         self.alive = True
#         self.place_food()
#         self.tick()

#     def place_food(self):
#         free = [(x, y) for x in range(COLS) for y in range(ROWS) if (x, y) not in self.snake]
#         self.food = random.choice(free)

#     def on_key(self, event):
#         keys = {
#             "Up": (0, -1), "w": (0, -1),
#             "Down": (0, 1), "s": (0, 1),
#             "Left": (-1, 0), "a": (-1, 0),
#             "Right": (1, 0), "d": (1, 0),
#         }
#         if event.keysym in keys:
#             dx, dy = keys[event.keysym]
#             # нельзя разворачиваться на 180°
#             if (dx, dy) != (-self.direction[0], -self.direction[1]):
#                 self.next_direction = (dx, dy)
#         elif event.keysym in ("r", "space") and not self.alive:
#             self.start()

#     def tick(self):
#         if not self.alive:
#             return
#         self.direction = self.next_direction
#         hx, hy = self.snake[0]
#         new_head = (hx + self.direction[0], hy + self.direction[1])

#         # столкновение со стеной или собой
#         if (
#             not (0 <= new_head[0] < COLS and 0 <= new_head[1] < ROWS)
#             or new_head in self.snake
#         ):
#             self.alive = False
#             self.draw()
#             return

#         self.snake.insert(0, new_head)
#         if new_head == self.food:
#             self.score += 1
#             self.place_food()
#         else:
#             self.snake.pop()

#         self.draw()
#         self.root.after(SPEED, self.tick)

#     def draw(self):
#         c = self.canvas
#         c.delete("all")
#         self.label.config(text=f"Счёт: {self.score}")

#         fx, fy = self.food
#         c.create_oval(fx * CELL + 2, fy * CELL + 2, (fx + 1) * CELL - 2, (fy + 1) * CELL - 2,
#                       fill="#ff4d4d", outline="")

#         for i, (x, y) in enumerate(self.snake):
#             color = "#7CFC00" if i == 0 else "#32a852"
#             c.create_rectangle(x * CELL + 1, y * CELL + 1, (x + 1) * CELL - 1, (y + 1) * CELL - 1,
#                                fill=color, outline="")

#         if not self.alive:
#             c.create_text(COLS * CELL / 2, ROWS * CELL / 2 - 15, text="Игра окончена",
#                           fill="white", font=("Arial", 24, "bold"))
#             c.create_text(COLS * CELL / 2, ROWS * CELL / 2 + 20,
#                           text="Нажмите R или Пробел, чтобы начать заново",
#                           fill="#cccccc", font=("Arial", 12))


# if __name__ == "__main__":
#     root = tk.Tk()
#     Snake(root)
#     root.mainloop()





# import tkinter as tk
# import random

# W, H = 480, 640
# FPS_DELAY = 16          # ~60 кадров в секунду
# PLAYER_SPEED = 6
# BULLET_SPEED = 10
# SHOOT_COOLDOWN = 12     # кадров между выстрелами


# class Shooter:
#     def __init__(self, root):
#         self.root = root
#         root.title("Космический шутер")
#         root.resizable(False, False)

#         self.canvas = tk.Canvas(root, width=W, height=H, bg="#05050f", highlightthickness=0)
#         self.canvas.pack()

#         self.keys = set()
#         root.bind("<KeyPress>", self.on_press)
#         root.bind("<KeyRelease>", lambda e: self.keys.discard(e.keysym.lower()))

#         # звёзды для фона
#         self.stars = [[random.randint(0, W), random.randint(0, H), random.choice([1, 2, 3])]
#                       for _ in range(60)]
#         self.start()

#     def start(self):
#         self.px = W / 2
#         self.bullets = []
#         self.enemies = []
#         self.score = 0
#         self.lives = 3
#         self.cooldown = 0
#         self.frame = 0
#         self.alive = True
#         self.loop()

#     def on_press(self, event):
#         self.keys.add(event.keysym.lower())
#         if not self.alive and event.keysym.lower() == "r":
#             self.start()

#     def loop(self):
#         if not self.alive:
#             return
#         self.update()
#         self.draw()
#         self.root.after(FPS_DELAY, self.loop)

#     def update(self):
#         self.frame += 1

#         # движение игрока
#         if self.keys & {"left", "a", "cyrillic_ef"}:
#             self.px -= PLAYER_SPEED
#         if self.keys & {"right", "d", "cyrillic_ve"}:
#             self.px += PLAYER_SPEED
#         self.px = max(20, min(W - 20, self.px))

#         # стрельба
#         if self.cooldown > 0:
#             self.cooldown -= 1
#         if "space" in self.keys and self.cooldown == 0:
#             self.bullets.append([self.px, H - 50])
#             self.cooldown = SHOOT_COOLDOWN

#         # пули
#         for b in self.bullets:
#             b[1] -= BULLET_SPEED
#         self.bullets = [b for b in self.bullets if b[1] > -10]

#         # появление врагов (чем больше счёт, тем чаще)
#         spawn_rate = min(0.06, 0.02 + self.score * 0.0008)
#         if random.random() < spawn_rate:
#             speed = random.uniform(1.5, 3) + self.score * 0.03
#             self.enemies.append([random.randint(25, W - 25), -20, speed])

#         # движение врагов
#         for e in self.enemies:
#             e[1] += e[2]

#         # попадания пуль во врагов
#         for e in self.enemies[:]:
#             for b in self.bullets[:]:
#                 if abs(b[0] - e[0]) < 22 and abs(b[1] - e[1]) < 20:
#                     self.enemies.remove(e)
#                     self.bullets.remove(b)
#                     self.score += 1
#                     break

#         # враг долетел до низа или врезался в игрока
#         for e in self.enemies[:]:
#             hit_player = abs(e[0] - self.px) < 30 and e[1] > H - 60
#             if e[1] > H + 10 or hit_player:
#                 self.enemies.remove(e)
#                 self.lives -= 1
#                 if self.lives <= 0:
#                     self.alive = False

#         # звёзды
#         for s in self.stars:
#             s[1] += s[2] * 0.5
#             if s[1] > H:
#                 s[0], s[1] = random.randint(0, W), 0

#     def draw(self):
#         c = self.canvas
#         c.delete("all")

#         for x, y, size in self.stars:
#             c.create_oval(x, y, x + size, y + size, fill="#8888aa", outline="")

#         # игрок (треугольный корабль)
#         if self.alive:
#             c.create_polygon(self.px, H - 60, self.px - 20, H - 25, self.px + 20, H - 25,
#                              fill="#4dd2ff", outline="white")

#         for x, y in self.bullets:
#             c.create_rectangle(x - 2, y - 8, x + 2, y + 8, fill="#ffe14d", outline="")

#         for x, y, _ in self.enemies:
#             c.create_polygon(x - 22, y - 15, x + 22, y - 15, x, y + 18,
#                              fill="#ff4d4d", outline="#ffaaaa")

#         c.create_text(10, 10, anchor="nw", fill="white", font=("Arial", 14, "bold"),
#                       text=f"Счёт: {self.score}")
#         c.create_text(W - 10, 10, anchor="ne", fill="#ff6b6b", font=("Arial", 14, "bold"),
#                       text="♥ " * self.lives)

#         if not self.alive:
#             c.create_text(W / 2, H / 2 - 20, text="ИГРА ОКОНЧЕНА", fill="white",
#                           font=("Arial", 30, "bold"))
#             c.create_text(W / 2, H / 2 + 20, text=f"Ваш счёт: {self.score}", fill="#ffe14d",
#                           font=("Arial", 18))
#             c.create_text(W / 2, H / 2 + 55, text="Нажмите R, чтобы сыграть снова",
#                           fill="#cccccc", font=("Arial", 12))


# if __name__ == "__main__":
#     root = tk.Tk()
#     Shooter(root)
#     root.mainloop()







# import random

# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController

# app = Ursina()
# window.title = "3D шутер от первого лица"
# window.exit_button.visible = False

# # ---------- Мир ----------
# Sky()
# ground = Entity(model="plane", scale=120, texture="white_cube", texture_scale=(60, 60),
#                 color=color.dark_gray, collider="box")

# # стены-границы арены
# for pos, scl in [((0, 2, 60), (120, 4, 1)), ((0, 2, -60), (120, 4, 1)),
#                  ((60, 2, 0), (1, 4, 120)), ((-60, 2, 0), (1, 4, 120))]:
#     Entity(model="cube", position=pos, scale=scl, color=color.gray, collider="box")

# # случайные ящики-укрытия
# for _ in range(25):
#     s = random.uniform(2, 5)
#     Entity(model="cube", position=(random.uniform(-50, 50), s / 2, random.uniform(-50, 50)),
#            scale=(s, s, s), color=color.hsv(random.randint(0, 360), 0.3, 0.6), collider="box")

# # ---------- Игрок ----------
# player = FirstPersonController(position=(0, 2, 0))
# player.speed = 8

# gun = Entity(parent=camera, model="cube", color=color.black, scale=(0.12, 0.15, 0.7),
#              position=(0.4, -0.35, 0.8))
# crosshair = Entity(parent=camera.ui, model="quad", color=color.white, scale=0.008)

# health = 100
# score = 0
# game_over = False
# spawn_timer = 0.0
# enemies = []

# hud = Text(text="", position=(-0.85, 0.47), scale=1.6, color=color.white)
# message = Text(text="", origin=(0, 0), scale=3, color=color.red)


# def update_hud():
#     hud.text = f"Здоровье: {max(health, 0)}   Счёт: {score}"


# # ---------- Враги ----------
# class Enemy(Entity):
#     def __init__(self, position):
#         super().__init__(model="cube", color=color.red, scale=(1.2, 2.2, 1.2),
#                          position=position, collider="box")
#         self.hp = 3
#         self.cooldown = 0.0
#         self.speed = random.uniform(2.5, 4) + score * 0.05

#     def update(self):
#         if game_over:
#             return
#         self.look_at_2d(player.position, "y")
#         dist = distance(self.position, player.position)
#         if dist > 2:
#             self.position += self.forward * time.dt * self.speed
#         self.y = 1.1

#         self.cooldown -= time.dt
#         if dist <= 2.2 and self.cooldown <= 0:
#             self.cooldown = 1
#             hurt(10)


# def hurt(amount):
#     global health, game_over
#     health -= amount
#     camera.shake(duration=0.15, magnitude=1)
#     if health <= 0:
#         health = 0
#         game_over = True
#         mouse.locked = False
#         message.text = "ИГРА ОКОНЧЕНА\n\nНажмите R"
#     update_hud()


# def spawn_enemy():
#     angle = random.uniform(0, 360)
#     d = random.uniform(25, 40)
#     pos = player.position + Vec3(math.sin(math.radians(angle)) * d, 0, math.cos(math.radians(angle)) * d)
#     pos.x = clamp(pos.x, -55, 55)
#     pos.z = clamp(pos.z, -55, 55)
#     enemies.append(Enemy(pos))


# def restart():
#     global health, score, game_over
#     for e in enemies:
#         destroy(e)
#     enemies.clear()
#     health, score, game_over = 100, 0, False
#     player.position = (0, 2, 0)
#     mouse.locked = True
#     message.text = ""
#     update_hud()


# # ---------- Стрельба ----------
# def shoot():
#     global score
#     # отдача оружия
#     gun.rotation_x = -12
#     invoke(setattr, gun, "rotation_x", 0, delay=0.06)

#     hit = raycast(camera.world_position, camera.forward, distance=100, ignore=(player,))
#     if hit.hit and isinstance(hit.entity, Enemy):
#         e = hit.entity
#         e.hp -= 1
#         if e.hp <= 0:
#             enemies.remove(e)
#             destroy(e)
#             score += 1
#             update_hud()
#         else:
#             e.color = color.orange
#             invoke(setattr, e, "color", color.red, delay=0.1)


# def input(key):
#     if key == "left mouse down" and not game_over:
#         shoot()
#     if key == "r":
#         restart()
#     if key == "escape":
#         application.quit()


# def update():
#     global spawn_timer
#     if game_over:
#         return
#     spawn_timer += time.dt
#     interval = max(0.8, 3 - score * 0.1)   # враги появляются всё чаще
#     if spawn_timer >= interval and len(enemies) < 15:
#         spawn_timer = 0
#         spawn_enemy()


# update_hud()
# app.run()





# import math
# import random

# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController

# app = Ursina()
# window.title = "3D шутер от первого лица"
# window.exit_button.visible = False

# # ---------- Мир ----------
# Sky()
# ground = Entity(model="plane", scale=120, texture="white_cube", texture_scale=(60, 60),
#                 color=color.dark_gray, collider="box")

# # стены-границы арены
# for pos, scl in [((0, 2, 60), (120, 4, 1)), ((0, 2, -60), (120, 4, 1)),
#                  ((60, 2, 0), (1, 4, 120)), ((-60, 2, 0), (1, 4, 120))]:
#     Entity(model="cube", position=pos, scale=scl, color=color.gray, collider="box")

# # случайные ящики-укрытия
# for _ in range(25):
#     s = random.uniform(2, 5)
#     Entity(model="cube", position=(random.uniform(-50, 50), s / 2, random.uniform(-50, 50)),
#            scale=(s, s, s), color=color.hsv(random.randint(0, 360), 0.3, 0.6), collider="box")

# # ---------- Игрок ----------
# player = FirstPersonController(position=(0, 2, 0))
# player.speed = 8

# gun = Entity(parent=camera, model="cube", color=color.black, scale=(0.12, 0.15, 0.7),
#              position=(0.4, -0.35, 0.8))
# crosshair = Entity(parent=camera.ui, model="quad", color=color.white, scale=0.008)

# health = 100
# score = 0
# game_over = False
# spawn_timer = 0.0
# enemies = []

# hud = Text(text="", position=(-0.85, 0.47), scale=1.6, color=color.white)
# message = Text(text="", origin=(0, 0), scale=3, color=color.red)


# def update_hud():
#     hud.text = f"Здоровье: {max(health, 0)}   Счёт: {score}"


# # ---------- Враги ----------
# class Enemy(Entity):
#     def __init__(self, position):
#         super().__init__(model="cube", color=color.red, scale=(1.2, 2.2, 1.2),
#                          position=position, collider="box")
#         self.hp = 3
#         self.cooldown = 0.0
#         self.speed = random.uniform(2.5, 4) + score * 0.05

#     def update(self):
#         if game_over:
#             return
#         self.look_at_2d(player.position, "y")
#         dist = distance(self.position, player.position)
#         if dist > 2:
#             self.position += self.forward * time.dt * self.speed
#         self.y = 1.1

#         self.cooldown -= time.dt
#         if dist <= 2.2 and self.cooldown <= 0:
#             self.cooldown = 1
#             hurt(10)


# def hurt(amount):
#     global health, game_over
#     health -= amount
#     camera.shake(duration=0.15, magnitude=1)
#     if health <= 0:
#         health = 0
#         game_over = True
#         mouse.locked = False
#         message.text = "ИГРА ОКОНЧЕНА\n\nНажмите R"
#     update_hud()


# def spawn_enemy():
#     angle = random.uniform(0, 360)
#     d = random.uniform(25, 40)
#     pos = player.position + Vec3(math.sin(math.radians(angle)) * d, 0, math.cos(math.radians(angle)) * d)
#     pos.x = clamp(pos.x, -55, 55)
#     pos.z = clamp(pos.z, -55, 55)
#     enemies.append(Enemy(pos))


# def restart():
#     global health, score, game_over
#     for e in enemies:
#         destroy(e)
#     enemies.clear()
#     health, score, game_over = 100, 0, False
#     player.position = (0, 2, 0)
#     mouse.locked = True
#     message.text = ""
#     update_hud()


# # ---------- Стрельба ----------
# def shoot():
#     global score
#     # отдача оружия
#     gun.rotation_x = -12
#     invoke(setattr, gun, "rotation_x", 0, delay=0.06)

#     hit = raycast(camera.world_position, camera.forward, distance=100, ignore=(player,))
#     if hit.hit and isinstance(hit.entity, Enemy):
#         e = hit.entity
#         e.hp -= 1
#         if e.hp <= 0:
#             enemies.remove(e)
#             destroy(e)
#             score += 1
#             update_hud()
#         else:
#             e.color = color.orange
#             invoke(setattr, e, "color", color.red, delay=0.1)


# def input(key):
#     if key == "left mouse down" and not game_over:
#         shoot()
#     if key == "r":
#         restart()
#     if key == "escape":
#         application.quit()


# def update():
#     global spawn_timer
#     if game_over:
#         return
#     spawn_timer += time.dt
#     interval = max(0.8, 3 - score * 0.1)   # враги появляются всё чаще
#     if spawn_timer >= interval and len(enemies) < 15:
#         spawn_timer = 0
#         spawn_enemy()


# update_hud()
# app.run()









# import random

# # ---------- Начальные параметры ----------
# health = 100
# ammo = 6
# medkits = 1
# food = 3
# kills = 0
# DAYS_TO_WIN = 7


# def show_status(day):
#     print("\n" + "=" * 40)
#     print(f"День {day} из {DAYS_TO_WIN}")
#     print(f"Здоровье: {health} | Патроны: {ammo} | Аптечки: {medkits} | Еда: {food}")
#     print(f"Убито зомби: {kills}")
#     print("=" * 40)


# def ask(prompt, options):
#     """Спрашивает игрока, пока он не выберет правильный вариант."""
#     while True:
#         answer = input(prompt).strip()
#         if answer in options:
#             return answer
#         print("Выбери один из вариантов:", ", ".join(options))


# def fight_zombies(count):
#     """Бой с зомби. Возвращает False, если игрок погиб."""
#     global health, ammo, kills

#     print(f"\nНа тебя напали зомби: {count} шт.!")

#     while count > 0 and health > 0:
#         print(f"\nЗомби осталось: {count} | Здоровье: {health} | Патроны: {ammo}")
#         print("1 - Выстрелить")
#         print("2 - Ударить битой")
#         print("3 - Убежать")
#         print("4 - Использовать аптечку")
#         choice = ask("Твой выбор: ", ["1", "2", "3", "4"])

#         if choice == "1":
#             if ammo <= 0:
#                 print("Патроны закончились! Ты потерял время.")
#             else:
#                 ammo -= 1
#                 if random.random() < 0.75:
#                     count -= 1
#                     kills += 1
#                     print("Попал! Зомби упал.")
#                 else:
#                     print("Промах!")

#         elif choice == "2":
#             if random.random() < 0.5:
#                 count -= 1
#                 kills += 1
#                 print("Ты сильно ударил, зомби повержен!")
#             else:
#                 print("Зомби увернулся.")

#         elif choice == "3":
#             if random.random() < 0.5:
#                 print("Тебе удалось убежать!")
#                 return True
#             print("Не получилось убежать, зомби схватил тебя!")
#             health -= random.randint(10, 20)

#         elif choice == "4":
#             if medkits > 0:
#                 use_medkit()
#             else:
#                 print("Аптечек нет!")

#         # Оставшиеся зомби кусаются
#         if count > 0:
#             bites = sum(1 for _ in range(count) if random.random() < 0.5)
#             if bites:
#                 damage = bites * random.randint(5, 10)
#                 health -= damage
#                 print(f"Зомби укусили тебя! -{damage} здоровья.")

#     if health <= 0:
#         return False

#     print("\nВсе зомби побеждены!")
#     return True


# def use_medkit():
#     global health, medkits
#     health = min(100, health + 40)
#     medkits -= 1
#     print("Ты использовал аптечку. +40 здоровья.")


# def search_for_loot():
#     global ammo, medkits, food
#     print("\nТы осматриваешь заброшенный магазин...")
#     roll = random.random()
#     if roll < 0.3:
#         found = random.randint(2, 5)
#         ammo += found
#         print(f"Нашёл патроны: +{found}")
#     elif roll < 0.5:
#         medkits += 1
#         print("Нашёл аптечку!")
#     elif roll < 0.8:
#         found = random.randint(1, 2)
#         food += found
#         print(f"Нашёл еду: +{found}")
#     else:
#         print("Ничего не нашёл...")


# def main():
#     global health, food

#     print("ЗОМБИ-АПОКАЛИПСИС")
#     print(f"Твоя цель: продержаться {DAYS_TO_WIN} дней, пока не приедет помощь.")

#     for day in range(1, DAYS_TO_WIN + 1):
#         show_status(day)

#         print("\nЧто будешь делать?")
#         print("1 - Искать припасы (рискованно)")
#         print("2 - Отдохнуть в укрытии")
#         print("3 - Использовать аптечку")
#         choice = ask("Твой выбор: ", ["1", "2", "3"])

#         if choice == "1":
#             if random.random() < 0.6:
#                 zombies = random.randint(1, 2 + day // 3)
#                 if not fight_zombies(zombies):
#                     break
#             search_for_loot()

#         elif choice == "2":
#             health = min(100, health + 15)
#             print("Ты отдохнул. +15 здоровья.")
#             if random.random() < 0.3:
#                 print("Но ночью зомби нашли твоё укрытие!")
#                 if not fight_zombies(random.randint(1, 2)):
#                     break

#         elif choice == "3":
#             if medkits > 0:
#                 use_medkit()
#             else:
#                 print("Аптечек нет!")

#         # Конец дня: нужно есть
#         if food > 0:
#             food -= 1
#             print("\nТы поел. Еды осталось:", food)
#         else:
#             health -= 20
#             print("\nТы голодаешь! -20 здоровья.")

#         if health <= 0:
#             break

#     print("\n" + "=" * 40)
#     if health > 0:
#         print("ПОБЕДА! Приехали спасатели, ты выжил!")
#     else:
#         print("ИГРА ОКОНЧЕНА. Зомби победили...")
#     print(f"Убито зомби: {kills}")


# main()








































