from Src.Logics.storage_manager import storage_manager
from Src.Models.settings_model import settings_model
from Src.Models.range_model import range_model
from Src.Logics.crud_service import crud_service

"""
Проверить метод list сервиса crud_service
"""
def test_get_list_crud_setvice():
    # Подготовка
    settings = settings_model()
    manager = storage_manager(settings)
    manager.build()
    service = crud_service(manager)

    # Действие
    result = service.list(manager.range_key())

    # Проверки
    assert len(result) > 0

# TODO: Тесты добавлены с помощью ИИ

"""
Добавить и получить сущность через crud_service
"""
def test_add_and_get_crud_service():
    # Подготовка
    settings = settings_model()
    manager = storage_manager(settings)
    manager.build()
    service = crud_service(manager)

    # Создаём новую единицу измерения
    item = range_model()
    item.name = "ТестоваяЕдиница"
    item.value = 42

    # Действие — добавляем
    service.add(manager.range_key(), item)

    # Проверки — список увеличился
    items = service.list(manager.range_key())
    assert len(items) > 0

    # Проверяем, что наша сущность есть в списке
    found = next((x for x in items if x.name == "ТестоваяЕдиница"), None)
    assert found is not None
    assert found.unique_code == item.unique_code

    # Получаем по unique_code
    retrieved = service.get(manager.range_key(), item.unique_code)
    assert retrieved is not None
    assert retrieved.name == "ТестоваяЕдиница"
    assert retrieved.value == 42


"""
Удалить сущность через crud_service
"""
def test_delete_crud_service():
    # Подготовка
    settings = settings_model()
    manager = storage_manager(settings)
    manager.build()
    service = crud_service(manager)

    # Создаём и добавляем сущность
    item = range_model()
    item.name = "УдаляемаяЕдиница"
    item.value = 99
    service.add(manager.range_key(), item)

    # Проверяем наличие
    items_before = service.list(manager.range_key())
    assert any(x.unique_code == item.unique_code for x in items_before)

    # Действие — удаляем
    service.delete(manager.range_key(), item.unique_code)

    # Проверки — сущность удалена
    items_after = service.list(manager.range_key())
    assert not any(x.unique_code == item.unique_code for x in items_after)


"""
Обновить сущность через crud_service
"""
def test_update_crud_service():
    # Подготовка
    settings = settings_model()
    manager = storage_manager(settings)
    manager.build()
    service = crud_service(manager)

    # Берём существующую единицу измерения
    items = service.list(manager.range_key())
    assert len(items) > 0
    original_item = items[0]
    original_name = original_item.name

    # Создаём обновлённую версию с тем же unique_code
    updated_item = range_model()
    updated_item.unique_code = original_item.unique_code
    updated_item.name = "ОбновленноеНазвание"
    updated_item.value = original_item.value

    # Действие — обновляем
    result = service.update(manager.range_key(), updated_item)
    assert result == True

    # Проверки — сущность обновлена
    retrieved = service.get(manager.range_key(), original_item.unique_code)
    assert retrieved is not None
    assert retrieved.name == "ОбновленноеНазвание"
    assert retrieved.name != original_name
