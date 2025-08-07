# Напишите 5 тестов на функцию all_division. Обязательно должен быть тест деления на ноль.
# Промаркируйте часть тестов. Например, smoke.
# В консоли с помощью pytest сделайте вызов:
# 1) Всех тестов
# 2) Только с маркером smoke
# 3) По маске. Выберите такую маску, чтобы под неё подпадали не все тесты, но больше одного
# Пришлите на проверку файл с тестами и скрины с вызовами и их результаты
import pytest


def all_division(*arg1):

    division = arg1[0]
    for i in arg1[1:]:
        division /= i
    return division



print(all_division(156, 4, 6, 3, 1))

class Test_for_division:
    @pytest.mark.smoke
    def test_First(self):
        assert all_division(100, 2, 5, 10) == 1, 'Некорректный результат, должно получиться 1'

    @pytest.mark.smoke
    def test_One_Element(self):
        assert all_division(9) == 9, 'Если аргумент один, функция должна вернуть этот элемент'

    @pytest.mark.additional
    def test_Divide_By_Zero(self):
        with pytest.raises(ZeroDivisionError):
            all_division(99, 0), 'Делить на ноль нельзя!'

    @pytest.mark.additional
    def test_first_zero(self):
        assert all_division(0, 5, 10, 7) == 0, '0 / 5 / 10 / 7 == 0'

    @pytest.mark.smoke
    def test_Divide_By_Zero2(self):
        with pytest.raises(ZeroDivisionError):
            all_division(99, 3, 11, 0, 1), 'Делить на ноль нельзя!'

    @pytest.mark.smoke
    def test_Divide_By_char(self):
        with pytest.raises(TypeError):
            all_division(666, "3"), "В числе аргументов есть не число"




# Вызов всех тестов  pytest task_2.py::Test_for_division -v
#
# Вызов тестов с маркером smoke  pytest task_2.py::Test_for_division -m smoke  -v
#
# Вызов тестов по маске  pytest task_2.py::Test_for_division -k "test_Divide_By_"  -v