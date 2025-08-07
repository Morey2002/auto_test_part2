import pytest
import time
import datetime


@pytest.fixture(scope="class") #  замеряет время выполнения тестового класса
def class_timer(request):
    start_time = time.time()
    print(f"\nНачало выполнения класса {request.cls.__name__} в {datetime.datetime.now()}")

    yield  #  все, что написано над будет исполнено до теста, все, что ниже — после теста

    end_time = time.time()
    diff = end_time - start_time
    print(f"\nЗавершение класса {request.cls.__name__} в {datetime.datetime.now()}")
    print(f"Общее время выполнения класса: {diff:.2f} секунд")


@pytest.fixture #  замеряет время выполнения отдельного теста
def test_timer():
    start_time = time.time()

    yield  #

    end_time = time.time()
    diff = end_time - start_time
    print(f"\nВремя выполнения теста: {diff:.4f} секунд")