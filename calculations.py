def calculate_eta(distance_nm, speed):
    return round(distance_nm / speed / 24, 1)

def calculate_fuel(days, fuel_per_day):
    return round(days * fuel_per_day)