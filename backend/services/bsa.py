import math

def calculate_bsa(height, weight):
    return round(math.sqrt((height * weight) / 3600), 2)