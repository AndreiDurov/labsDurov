def preumatic_drive_move(t_max, dt):
	target = 100.0
	speed = 2.0
	position = 0.0
	timenow = 0.0
	zero = 0.0
	errstatus = ''
	if t_max <= 0 or dt <= 0 or speed <= 0:
		print('error')
	ending = False
	direction = True
	print('отсчёт из точки А')
	while (direction == True):
		if position >= target:
			position = target
			print('достигнута точка Б')
			direction = False
		if timenow >= t_max:
			errstatus = 'таймаут'
			break
		position += speed * dt
		timenow += dt
	while (direction == False):
		if position <= zero:
			position = zero
			print('достигнута точка A')
			direction = True
		if timenow >= t_max:
			errstatus = 'таймаут'
			break
		position -= speed * dt
		timenow += dt
	return position, errstatus
print('введите максимальное время движения штока')		
t_max = float(input())
print('введите шаг времени')
dt = float(input())
print('запуск программы')
position, status = preumatic_drive_move(t_max, dt)
print(position, status)