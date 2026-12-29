def ft_plant_age() -> None:
    HARVEST_AGE: int = 60
    MSG_IS_READY: str = "Plant is ready to harvest!"
    MSG_NEEDS_GROW: str = "Plant needs more time to grow."
    age: int = int(input("Enter plant age in days: "))
    result: str = MSG_IS_READY if (age > HARVEST_AGE) else MSG_NEEDS_GROW
    print(result)
