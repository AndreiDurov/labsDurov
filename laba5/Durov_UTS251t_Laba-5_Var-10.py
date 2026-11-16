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