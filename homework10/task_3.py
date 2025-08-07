# Из набора тестов задания task_2 создайте один тест с параметрами, используя @pytest.mark.parametrize
# Промаркируйте 1 параметр из выборки как smokе, а 1 набор данных скипните

import pytest


def all_division(*arg1):
    division = arg1[0]
    for i in arg1[1:]:
        division /= i
    return division


@pytest.mark.parametrize(
    "args, expected, test_id",
    [
        pytest.param((100, 2, 5, 10), 1, "smoke_test_positive", marks=pytest.mark.smoke),
        pytest.param((9,), 9, "single_argument", marks=pytest.mark.skip("Пропускаем проверку на список из одного аргумента")),
        pytest.param((99, 0), None, "division_by_zero"),
        pytest.param((666, "3"), None, "invalid_type"),
    ],
)



def test_parametrized_division(args, expected, test_id):
    if "division_by_zero" in test_id:
        with pytest.raises(ZeroDivisionError):
            all_division(*args)
    elif "invalid_type" in test_id:
        with pytest.raises(TypeError):
            all_division(*args)
    else:
        assert all_division(*args) == expected, f"Тест {test_id} не пройден"