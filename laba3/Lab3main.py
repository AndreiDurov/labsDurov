import sys
from Lab3module import (calculate_shift_consumption, get_peak_hours, get_unique_tariffs)

def main():
    peaklevel = float(sys.argv[1]) if len(sys.argv) > 1 else 400.0


    hourlypower = [150, 140, 130, 140, 160, 200, 350, 420, 450, 480, 460, 430, 410, 440, 470, 490, 420, 380, 300, 250, 210, 180, 160, 150]
    tarifmap = {
        'Смена 1 (Ночь)': 'Ночная тарифная зона',
        'Смена 2 (День)': 'Дневная тарифная зона',
        'Смена 3 (Вечер)': 'Вечерняя тарифная зона'
    }
    consumption = calculate_shift_consumption(hourlypower)
    peaks = get_peak_hours(hourlypower, peaklevel)
    tariffs = get_unique_tariffs(tarifmap)

    print("=== АУДИТ ЭЛЕКТРОПОТРЕБЛЕНИЯ === \n Потребление по сменам (срезы [0:8], [8:16], [16:24]):")
    for shift, energy in consumption.items():
        print(f' - {shift}: {energy} кВт*ч')
    print(f'Пиковые часы (> {peaklevel:.1f} кВт): {peaks}')
    print(f'Тарифные зоны: {tariffs}')
if __name__ == "__main__":
    main()

