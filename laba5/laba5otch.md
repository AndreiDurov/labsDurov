# Лабораторная работа 5. 
## Тема: Объектно-ориентированное программирование (ООП) в приложении с оконным интерфейсом

### Выполнил: студент ОмГТУ группы УТС-251т Дуров А.Д. 
### Проверил: доц. к. т. н. Д.В. Ситников

### Цель работы:
Изучить основы объектно-ориентированного программирования в Python (классы,
инкапсуляция, наследование, полиморфизм) и получить практические навыки разработки настольного
приложения с графическим интерфейсом на библиотеке Tkinter для моделирования и контроля
мехатронного объекта.

### Краткие теоретические сведения:

#### Классы и объекты
Класс описывает шаблон объекта: набор данных (атрибутов) и операций над ними (методов). Объект
(экземпляр) создаётся вызовом класса. Метод __init__ вызывается при создании объекта и задаёт
начальное состояние; первый параметр методов (self) — ссылка на текущий объект.

```python
class Motor:
    """Модель двигателя."""

    def __init__(self, name, max_rpm=3000):
        self.name = name # атрибут экземпляра
        self.max_rpm = max_rpm
        self.rpm = 0
    def set_rpm(self, value): # метод
        self.rpm = min(value, self.max_rpm)
m = Motor("M1")
m.set_rpm(5000)
print(m.rpm) # 3000
```
Специальные методы __str__ и __repr__ задают строковое представление объекта (для print() и
отладки).

#### Инкасуляция
Инкапсуляция — сокрытие внутреннего состояния объекта и доступ к нему через контролируемый
интерфейс. Атрибуты с префиксом _ считаются защищёнными (договорённость), с префиксом __ —
приватными (имя искажается интерпретатором). Для проверки значений при присваивании используют
свойства (@property):
```python
class Servo:
    def __init__(self):
        self._angle = 0
    @property
    def angle(self):
        return self._angle

    @angle.setter
    def angle(self, value):
        if not -90 <= value <= 90:
            raise ValueError("Угол вне диапазона -90...90")
        self._angle = value
```
#### Наследование и полиморфизм
Наследование позволяет создать класс-потомок, расширяющий или изменяющий поведение базового
класса. Обращение к базовому классу выполняется через super().
```python
class StepperMotor(Motor):
    def __init__(self, name, steps_per_rev=200):
        super().__init__(name, max_rpm=600)
        self.steps_per_rev = steps_per_rev
```
Полиморфизм — возможность работать с объектами разных классов через единый интерфейс: код
вызывает метод energy_rate(), а конкретная реализация выбирается по типу объекта. Базовый класс,
задающий только интерфейс, можно оформить через модуль abc (ABC, @abstractmethod).

#### Оконный интерфейс на Tkinter
Tkinter входит в стандартную библиотеку Python. Приложение строится из окна (tk.Tk), виджетов и
обработчиков событий. Выполнение программы определяется событиями (нажатие кнопки,
перемещение ползунка, таймер), а не последовательным кодом — главный цикл mainloop() ожидает
события и вызывает обработчики.

| Виджет | Назначение | 
|---|---|
| ttk.Label | текст, индикатор значения (textvariable) |
| ttk.Button | кнопка, обработчик задаётся command= |
| ttk.Entry | поле ввода строки |
| ttk.Scale | ползунок для задания числового параметра |
| ttk.Combobox | выпадающий список |
| ttk.Progressbar | индикатор уровня (заряд, нагрев) |
| ttk.Treeview / tk.Listbox | таблица / список записей |
| tk.Text | многострочный журнал событий |
| tk.Canvas | двумерная графика: create_line, create_oval, create_polygon, create_text |
| ttk.LabelFrame | рамка-группа элементов |

Размещение виджетов: pack(), grid(row, column). Связанные переменные StringVar, DoubleVar,
IntVar автоматически обновляют виджеты при изменении значения (var.set(...)). Периодические
действия (имитация времени) организуются методом after(мс, функция); цикл while с time.sleep()
в обработчике недопустим — он «замораживает» окно. Диалоги ошибок и предупреждений —
messagebox.showerror(), messagebox.showwarning(). Привязка событий: widget.bind("<Button-
1>", handler).

**Принцип проектирования:** логика предметной области (классы модели) не должна зависеть от
виджетов. Окно приложения — отдельный класс-наследник tk.Tk, который хранит ссылку на объект
модели, передаёт ему команды и отображает его состояние. Это позволяет тестировать модель без
интерфейса.

### Пример выполнения задания
**Задача.** Разработать приложение «Панель управления мобильной платформой»: на плоскости
перемещается робот, скорость задаётся ползунком, направление — кнопками поворота. Отображаются 
траектория, положение, скорость, курс и заряд батареи. Предусмотреть два типа роботов: базовый  и грузовой (с повышенным расходом энергии, зависящим от массы груза).

#### Листинг (lab4_example.py)

```python
import math
import tkinter as tk
from tkinter import ttk, messagebox


class Robot:
    """Модель мобильного робота на плоскости."""

    def __init__(self, name, max_speed=1.0):
        self.name = name
        self.max_speed = max_speed
        self.reset()

    def reset(self):
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0        # курс, рад
        self._speed = 0.0
        self._battery = 100.0   # заряд, %

    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, value):
        if not 0.0 <= value <= self.max_speed:
            raise ValueError(f"Скорость должна быть в диапазоне 0...{self.max_speed} м/с")
        self._speed = value

    @property
    def battery(self):
        return self._battery

    def energy_rate(self):
        """Расход заряда, %/с (переопределяется в потомках)."""
        return 0.2 + 1.0 * self._speed

    def turn(self, angle_deg):
        self.theta = (self.theta + math.radians(angle_deg)) % (2 * math.pi)

    def step(self, dt=0.1):
        """Один шаг моделирования."""
        if self._battery <= 0.0:
            self._speed = 0.0
            return
        self.x += self._speed * math.cos(self.theta) * dt
        self.y += self._speed * math.sin(self.theta) * dt
        self._battery = max(0.0, self._battery - self.energy_rate() * dt)

    def __str__(self):
        return (f"{self.name}: x={self.x:.2f} м, y={self.y:.2f} м, "
                f"курс={math.degrees(self.theta):.0f}°, v={self._speed:.2f} м/с")


class HeavyRobot(Robot):
    """Грузовой робот: расход энергии растёт с массой груза."""

    def __init__(self, name, payload=10.0, max_speed=1.0):
        super().__init__(name, max_speed)
        self.payload = payload

    def energy_rate(self):
        return super().energy_rate() * (1 + 0.05 * self.payload)


class RobotApp(tk.Tk):
    """Главное окно приложения."""

    SCALE = 40        # пикселей на метр
    SIZE = 400        # размер холста, пикс.
    DT = 0.1          # шаг моделирования, с

    def __init__(self, robot):
        super().__init__()
        self.title("Панель управления мобильной платформой")
        self.resizable(False, False)
        self.robot = robot
        self.trail = []
        self.running = False
        self.info = tk.StringVar()
        self.speed_var = tk.DoubleVar(value=0.0)
        self._build_widgets()
        self._redraw()
        self.after(int(self.DT * 1000), self._tick)

    def _build_widgets(self):
        self.canvas = tk.Canvas(self, width=self.SIZE, height=self.SIZE, bg="white")
        self.canvas.grid(row=0, column=0, padx=5, pady=5)

        panel = ttk.LabelFrame(self, text="Управление")
        panel.grid(row=0, column=1, sticky="n", padx=5, pady=5)

        ttk.Label(panel, text="Скорость, м/с:").pack(anchor="w")
        ttk.Scale(panel, from_=0.0, to=self.robot.max_speed,
                  variable=self.speed_var,
                  command=self._on_speed).pack(fill="x", pady=3)
        ttk.Button(panel, text="Влево 15°",
                   command=lambda: self._turn(15)).pack(fill="x", pady=2)
        ttk.Button(panel, text="Вправо 15°",
                   command=lambda: self._turn(-15)).pack(fill="x", pady=2)
        ttk.Button(panel, text="Старт / Пауза",
                   command=self._toggle).pack(fill="x", pady=2)
        ttk.Button(panel, text="Сброс", command=self._reset).pack(fill="x", pady=2)

        ttk.Label(panel, text="Заряд батареи:").pack(anchor="w", pady=(8, 0))
        self.bar = ttk.Progressbar(panel, maximum=100, length=140)
        self.bar.pack(fill="x")
        ttk.Label(self, textvariable=self.info).grid(row=1, column=0, columnspan=2)

    # ----- обработчики событий -----
    def _on_speed(self, value):
        try:
            self.robot.speed = float(value)
        except ValueError as err:
            messagebox.showerror("Ошибка", str(err))

    def _turn(self, angle):
        self.robot.turn(angle)
        self._redraw()

    def _toggle(self):
        self.running = not self.running

    def _reset(self):
        self.running = False
        self.robot.reset()
        self.speed_var.set(0.0)
        self.trail.clear()
        self._redraw()

    def _tick(self):
        """Таймер моделирования."""
        if self.running:
            self.robot.step(self.DT)
            self.trail.append((self.robot.x, self.robot.y))
            del self.trail[:-500]          # хранить последние 500 точек
            self._redraw()
            if self.robot.battery <= 0.0:
                self.running = False
                messagebox.showwarning("Внимание", "Батарея разряжена")
        self.after(int(self.DT * 1000), self._tick)

    # ----- отрисовка -----
    def _to_px(self, x, y):
        c = self.SIZE / 2
        return c + x * self.SCALE, c - y * self.SCALE

    def _redraw(self):
        cv, r = self.canvas, self.robot
        cv.delete("all")
        c = self.SIZE / 2
        cv.create_line(0, c, self.SIZE, c, fill="#ccc")
        cv.create_line(c, 0, c, self.SIZE, fill="#ccc")
        if len(self.trail) > 1:
            pts = [v for p in self.trail for v in self._to_px(*p)]
            cv.create_line(*pts, fill="blue")
        px, py = self._to_px(r.x, r.y)
        cv.create_oval(px - 8, py - 8, px + 8, py + 8, fill="orange", outline="black")
        cv.create_line(px, py, px + 16 * math.cos(r.theta),
                       py - 16 * math.sin(r.theta), width=2, fill="red")
        self.bar["value"] = r.battery
        self.info.set(f"{r}   заряд={r.battery:.1f} %")


def main():
    robot = HeavyRobot("AGV-1", payload=5.0, max_speed=2.0)
    app = RobotApp(robot)
    app.mainloop()


if __name__ == "__main__":
    main()
```
#### Описание работы программы

1. Класс Robot инкапсулирует состояние (положение, курс, скорость, заряд); скорость задаётся через
свойство с проверкой диапазона, заряд доступен только для чтения.
2. Класс HeavyRobot наследует Robot и переопределяет energy_rate(); метод step() базового
класса автоматически использует новую версию (полиморфизм).
3. Класс RobotApp наследует tk.Tk, создаёт виджеты в _build_widgets() и не содержит расчётов
модели — только вызывает методы объекта robot и перерисовывает холст.
4. Метод _tick() с помощью after() периодически запускает шаг моделирования, не блокируя
окно.
5. Ошибочное значение, отклонённое свойством speed, перехватывается через try/except и
выводится в диалоговом окне.

### Требования к программе
Программа должна:
1. быть написана на Python 3 с использованием Tkinter (допускается ttk);
2. содержать не менее трёх классов: два класса модели, связанных наследованием, и класс окна
приложения (наследник tk.Tk или отдельный класс с ссылкой на корневое окно);
3. демонстрировать инкапсуляцию (минимум одно свойство с проверкой значения), наследование с
вызовом super() и полиморфизм (переопределённый метод);
4. реализовывать метод __str__ хотя бы в одном классе модели;
5. отделять логику модели от интерфейса (классы модели не импортируют tkinter);
6. использовать не менее четырёх разных типов виджетов, в том числе Canvas или Progressbar для
наглядной индикации состояния;
7. обрабатывать некорректный ввод через try/except без аварийного завершения программы;
8. содержать функцию main(), docstring у классов и комментарии к основным блокам.
### Порядок выполнения работы
1. Изучить теоретический материал и пример.
2. Получить вариант задания у преподавателя.
3. Спроектировать классы модели (атрибуты, методы, иерархия) и макет окна.
4. Реализовать классы модели и проверить их работу без интерфейса (тестовый код в if __name__
== "__main__":).
5. Реализовать окно приложения и подключить обработчики событий.
6. Проверить программу на штатных и граничных сценариях (недопустимый ввод, крайние
значения).
7. Оформить отчёт и продемонстрировать работу программы преподавателю.
### Задание:
#### Вариант 10 Складской AGV на сетке.
Классы: GridMap (размер, препятствия), AGV (позиция, метод
шага), SmartAGV (потомок, обход препятствия). Окно: Canvas с клеточной картой; щелчок левой кнопкой
задаёт цель, правой — препятствие; кнопка «Старт»; счётчик пройденных клеток.
### Код программы:
```python
import tkinter as tk
from tkinter import ttk, messagebox



class GridMap:
        
    def __init__(self, width=15, height=15):
        self.width = width
        self.height = height
        self.obstacles = set()
        self.target = None

    def add_obstacle(self, x, y):    
        if 0 <= x < self.width and 0 <= y < self.height:
            self.obstacles.add((x, y))

    def remove_obstacle(self, x, y):
        
        self.obstacles.discard((x, y))

    def set_target(self, x, y):
        
        if 0 <= x < self.width and 0 <= y < self.height:
            self.target = (x, y)

    def is_obstacle(self, x, y):
        
        return (x, y) in self.obstacles

    def is_valid(self, x, y):
        
        return 0 <= x < self.width and 0 <= y < self.height and not self.is_obstacle(x, y)

    def clear_obstacles(self):
        
        self.obstacles.clear()

    def __str__(self):
        return f"GridMap {self.width}x{self.height}, obstacles: {len(self.obstacles)}, target: {self.target}"


class AGV:
    
    
    def __init__(self, grid, x=0, y=0, max_battery=100):
        self.grid = grid
        self.x = x
        self.y = y
        self.steps = 0
        self.status = "standing"
        self.max_battery = max_battery
        self._battery = max_battery

    @property
    def battery(self):
        
        return self._battery

    @battery.setter
    def battery(self, value):
        
        if not 0 <= value <= self.max_battery:
            raise ValueError(f"Заряд должен быть в диапазоне 0...{self.max_battery}")
        self._battery = value

    def reset(self, x=0, y=0):
        
        self.x = x
        self.y = y
        self.steps = 0
        self.status = "idle"
        self.battery = self.max_battery

    def step(self):
        
        
        if self.grid.target is None:
            self.status = "no_target"
            return
        if self.battery <= 0:
            self.status = "dead_battery"
            return
        if (self.x, self.y) == self.grid.target:
            self.status = "reached"
            return

        tx, ty = self.grid.target
        dx = 1 if tx > self.x else -1 if tx < self.x else 0
        dy = 1 if ty > self.y else -1 if ty < self.y else 0

        moved = False
        if dx != 0:
            if self.grid.is_valid(self.x + dx, self.y):
                self.x += dx
                moved = True
            else:
                self.status = "stuck"
        elif dy != 0:
            if self.grid.is_valid(self.x, self.y + dy):
                self.y += dy
                moved = True
            else:
                self.status = "stuck"

        if moved:
            self.steps += 1
            self.battery -= 1
            self.status = "moving"

    def __str__(self):
        
        return f"{self.__class__.__name__} at ({self.x}, {self.y}), steps: {self.steps}, battery: {self.battery}%, status: {self.status}"


class SmartAGV(AGV):

    def __init__(self, grid, x=0, y=0, max_battery=100):
        super().__init__(grid, x, y, max_battery)
        self._prev = None  # клетка, из которой робот пришёл на текущем шаге

    def reset(self, x=0, y=0):
        super().reset(x, y)
        self._prev = None

    def step(self):
        if self.grid.target is None:
            self.status = "no_target"
            return
        if self.battery <= 0:
            self.status = "dead_battery"
            return
        if (self.x, self.y) == self.grid.target:
            self.status = "reached"
            return

        targetx, targety = self.grid.target
        dx = 1 if targetx > self.x else -1 if targetx < self.x else 0
        dy = 1 if targety > self.y else -1 if targety < self.y else 0

        candidates = []
        if dx != 0:
            candidates.append((self.x + dx, self.y))
        if dy != 0:
            candidates.append((self.x, self.y + dy))
        if dx != 0:
            candidates.append((self.x, self.y + 1))
            candidates.append((self.x, self.y - 1))
        if dy != 0:
            candidates.append((self.x + 1, self.y))
            candidates.append((self.x - 1, self.y))

        moved = False
        for nx, ny in candidates:
            if (nx, ny) == self._prev:
                continue
            if self.grid.is_valid(nx, ny):
                self._prev = (self.x, self.y)
                self.x, self.y = nx, ny
                moved = True
                break

        if moved:
            self.steps += 1
            self.battery -= 1
            self.status = "moving"
        else:
            self.status = "stuck"




class AGVApp(tk.Tk):
    
    
    CELL_SIZE = 30  
    GRID_W = 15     
    GRID_H = 15     
    DT = 300        

    def __init__(self):
        super().__init__()
        self.title("Лабораторная работа 5, Вариант 10 Складской AGV на сетке")
        self.resizable(False, False)

        self.grid_map = GridMap(self.GRID_W, self.GRID_H)
        self.agv = SmartAGV(self.grid_map)
        self.running = False
        self.trail = []

        self.info_var = tk.StringVar(value="Готов двигаться. ЛКМ - поставить цель, ПКМ - поставить препятствие.")
        self.stats_var = tk.StringVar(value="Шаги: 0 | Заряд: 100%")
        self.agv_type_var = tk.StringVar(value="SmartAGV")

        self._build_widgets()
        self._redraw()

    def _build_widgets(self):
        
        
        self.canvas = tk.Canvas(self, width=self.GRID_W * self.CELL_SIZE, 
                                height=self.GRID_H * self.CELL_SIZE, bg="white")
        self.canvas.grid(row=0, column=0, padx=10, pady=10)
        
        
        self.canvas.bind("<Button-1>", self._on_left_click)
        self.canvas.bind("<Button-3>", self._on_right_click)

        
        panel = ttk.LabelFrame(self, text="Управление")
        panel.grid(row=0, column=1, sticky="n", padx=10, pady=10)

        
        ttk.Label(panel, text="Тип робота:").pack(anchor="w", pady=(0, 2))
        self.combo = ttk.Combobox(panel, textvariable=self.agv_type_var, 
                                  values=["AGV", "SmartAGV"], state="readonly", width=12)
        self.combo.pack(fill="x", pady=(0, 10))

        
        ttk.Button(panel, text="Старт / Пауза", command=self._toggle).pack(fill="x", pady=2)
        ttk.Button(panel, text="Сброс", command=self._reset).pack(fill="x", pady=2)
        ttk.Button(panel, text="Очистить карту", command=self._clear_map).pack(fill="x", pady=2)

        
        ttk.Label(panel, text="Заряд батареи:").pack(anchor="w", pady=(10, 0))
        self.bar = ttk.Progressbar(panel, maximum=100, length=140)
        self.bar.pack(fill="x")

        
        ttk.Label(panel, textvariable=self.stats_var).pack(anchor="w", pady=(10, 0))
        ttk.Label(self, textvariable=self.info_var, foreground="blue").grid(row=1, column=0, columnspan=2, pady=(0, 10))

    
    def _on_left_click(self, event):
        
        try:
            x = event.x // self.CELL_SIZE
            y = event.y // self.CELL_SIZE
            if self.grid_map.is_valid(x, y) or (x, y) == (self.agv.x, self.agv.y):
                self.grid_map.set_target(x, y)
                self.grid_map.remove_obstacle(x, y)
                self.info_var.set(f"Цель установлена: ({x}, {y})")
                self._redraw()
        except Exception as e:
            messagebox.showerror("Ошибка клика", str(e))

    def _on_right_click(self, event):
        
        try:
            x = event.x // self.CELL_SIZE
            y = event.y // self.CELL_SIZE
            if (x, y) != (self.agv.x, self.agv.y) and (x, y) != self.grid_map.target:
                self.grid_map.add_obstacle(x, y)
                self._redraw()
        except Exception as e:
            messagebox.showerror("Ошибка клика", str(e))

    
    def _toggle(self):
        
        if self.agv.status in ("reached", "stuck", "zero_battery"):
            messagebox.showinfo("Внимание", f"Робот не может двигаться. Статус: {self.agv.status}. Нажмите Сброс.")
            return
            
        self.running = not self.running
        if self.running:
            self._tick()

    def _reset(self):
        
        self.running = False
        agv_type = self.agv_type_var.get()
        if agv_type == "AGV":
            self.agv = AGV(self.grid_map)
        else:
            self.agv = SmartAGV(self.grid_map)
        self.trail = []
        self.info_var.set("Робот сброшен в начало координат (0, 0).")
        self._redraw()

    def _clear_map(self):
        
        self.grid_map.clear_obstacles()
        self.grid_map.target = None
        self.info_var.set("Карта очищена.")
        self._redraw()

    def _tick(self):
        
        if self.running:
            self.trail.append((self.agv.x, self.agv.y))
            self.agv.step()
            self._redraw()

            if self.agv.status in ("reached", "stuck", "zero_battery"):
                self.running = False
                if self.agv.status == "reached":
                    messagebox.showinfo("Успешно", "Цель достигнута")
                elif self.agv.status == "stuck":
                    messagebox.showwarning("Тупик", "Робот застрял (Обычный AGV не умеет обходить).")
                elif self.agv.status == "dead_battery":
                    messagebox.showwarning("Внимание", "Батарея разряжена")
            
            if self.running:
                self.after(self.DT, self._tick)

    def _redraw(self):
        
        cv = self.canvas
        cv.delete("all")
        cs = self.CELL_SIZE

        
        for i in range(self.GRID_W + 1):
            cv.create_line(i * cs, 0, i * cs, self.GRID_H * cs, fill="#eee")
        for i in range(self.GRID_H + 1):
            cv.create_line(0, i * cs, self.GRID_W * cs, i * cs, fill="#eee")

        
        for (x, y) in self.grid_map.obstacles:
            cv.create_rectangle(x*cs, y*cs, (x+1)*cs, (y+1)*cs, fill="gray", outline="black")

        
        if self.grid_map.target:
            tx, ty = self.grid_map.target
            cv.create_oval(tx*cs+5, ty*cs+5, (tx+1)*cs-5, (ty+1)*cs-5, fill="green", outline="darkgreen")

        
        if len(self.trail) > 1:
            pts = []
            for (x, y) in self.trail:
                pts.extend([x*cs + cs//2, y*cs + cs//2])
            cv.create_line(*pts, fill="blue", dash=(4, 2))

        
        rx, ry = self.agv.x, self.agv.y
        color = "orange" if isinstance(self.agv, SmartAGV) else "red"
        cv.create_rectangle(rx*cs+2, ry*cs+2, (rx+1)*cs-2, (ry+1)*cs-2, fill=color, outline="black")

        
        self.bar["value"] = self.agv.battery
        self.stats_var.set(f"Шаги: {self.agv.steps} | Заряд: {self.agv.battery}% | Статус: {self.agv.status}")


def main():
    
    app = AGVApp()
    app.mainloop()

if __name__ == "__main__":
    main()
```
### Работа программы:
![Работа программы 1](image.png)
![Работа программы 2](image2.png)

### Вывод:
В ходе работы мной были изучены основы объектно-ориентированного программирования в Python (классы, инкапсуляция, наследование, полиморфизм) и получены практические навыки разработки настольного приложения с графическим интерфейсом на библиотеке Tkinter для моделирования и контроля мехатронного объекта.

Задание успешно выполнено для варианта **10**