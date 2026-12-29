def ft_water_reminder() -> None:
    DAYS_RANGE: int = 2
    MSG_1: str = "Plants are fine"
    MSG_2: str = "Water the plants!"
    last_watering: int = int(input("Days since last watering: "))
    print(MSG_1 if last_watering <= DAYS_RANGE else MSG_2)
