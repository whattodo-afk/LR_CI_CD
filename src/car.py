class TooMuchFuelError(Exception):
    """Исключение при попытке залить слишком много топлива."""

    def __init__(self):
        message = "Вы пытаетесь залить слишком много бензина!"
        super().__init__(message)


class NotEnoughFuelError(Exception):
    """Исключение при недостатке топлива для поездки."""

    def __init__(self):
        message = "Не доедем жеж..."
        super().__init__(message)


class Car:
    def __init__(self, model: str, fuel_capacity: float) -> None:
        self._model = model
        self._max_fuel_capacity: float = fuel_capacity
        self._fuel_in_tank: float = 0

    def get_current_fuel_level(self) -> float:
        return self._fuel_in_tank

    def refuel_car(self, fuel_quantity: float):
        if self._max_fuel_capacity - self._fuel_in_tank < fuel_quantity:
            raise TooMuchFuelError
        self._fuel_in_tank += fuel_quantity

    def drive(self, distance_km: float):
        # Считаем, что расход 8 литров на 100 км
        fuel_burned: int = 8 * (distance_km / 100)
        # Проверка расхода топлива
        if self._fuel_in_tank < fuel_burned:
            raise NotEnoughFuelError
        self._fuel_in_tank -= fuel_burned
        return self.get_current_fuel_level()
