def calculate_shift_consumption(hourlypower):
    if len(hourlypower) != 24:
        raise ValueError('error: list hourlypower is not 24 positions long')
    night = hourlypower[0:8]
    day = hourlypower[8:16]
    evening = hourlypower[16:24]
    consumption = {
        "Смена 1 (Ночь)": sum(night),
        "Смена 2 (День)": sum(day),
        "Смена 3 (Вечер)": sum(evening)
    }

    return consumption

def get_peak_hours(hourlypower, peaklevel):
    peaks = []
    for h in range(len(hourlypower)):
        if hourlypower[h] > peaklevel:
            peaks.append(h)
    return peaks

def get_unique_tariffs(tarifmap):
    if not tarifmap:
        return set()
    return set(tarifmap.values())