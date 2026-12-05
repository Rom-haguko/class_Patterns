from Src.Logics.settings_manager import settings_manager
from Src.Logics.storage_manager import storage_manager
from Src.Logics.report_factory import report_factory
import connexion
from Src.Logics.settings_manager import settings_manager
from Src.Logics.convertor import convertor
from flask import request
from Src.Logics.crud_service import crud_service
from Src.Core.abstract_model import abstact_model

# Необходимо установить pip install flask connexion
# source venv/bin/activate
# pip install "connexion[flask]"
# pip install "connexion[uvicorn]"
# pip install connexion[swagger-ui]
# swagger - http://0.0.0.0:8080/ui/

api = connexion.FlaskApp(__name__, specification_dir="./")

# Настройки
settings_manager = settings_manager()
settings_manager.load()

# Хранилище
storage_manager = storage_manager(settings_manager.settings)
storage_manager.build()

# Конвертор
worker = convertor()

# CRUD операции
service = crud_service(storage_manager)


"""
Common API
"""

"""
Получить отчет в формате по умолчанию
"""
@api.route("/api/get_default_report", methods=["GET"])
def get_default_report():
    try:
        key = request.args.get('type') 
        unique_code = request.args.get('unique_code')

        items = storage_manager.data[ key ]
        item = next((obj for obj in items if hasattr(obj, 'unique_code') and obj.unique_code == unique_code), None)

        factory = report_factory(settings_manager.settings)
        report_type = factory.create_default()
        result = report_type().build( item )
        
        return result.text, 200, {'Content-Type': result.format}
    except Exception as ex:
        return  f"Ошибка: {ex}!", 500

"""
Получить список типов сущностей
"""
@api.route("/api/get_type_entities", methods=["GET"])
def get_type_entities():
    source = storage_manager.domains()
    result = worker.serialize( source )
    return result, 200, {'Content-Type': 'text/json'}

"""
Получить список сущностей
"""
@api.route("/api/list", methods=["GET"])
def get_entities():
    key = request.args.get('type')
    source = service.list( key )
    result = worker.serialize( source )
    return result, 200, {'Content-Type': 'text/json'}


"""
CRUD API
"""

"""
Добавить новую запись
"""
@api.route("/api/append", methods=["POST"])
def append_entity():
    data = request.get_json()
    if "type" not in data:
        return "Переданные данные не содержат ключ type!", 403, {'Content-Type': 'text/json'}

    domain_type = data[ "type" ]
    try:
        domain = worker.deserialize( domain_type )
        service.add ( domain_type, domain )
        return "{}", 200, {'Content-Type': 'text/json'}
    except Exception as ex:
        return f"Ошибка при обработке данных!\n{ex}", 500, {'Content-Type': 'text/json'}


"""
Получить карточку сущности
"""
@api.route("/api/get_entity", methods=["GET"])
def get_entity():
    try:
        type_key = request.args.get('type')
        unique_code = request.args.get('unique_code')

        domain = service.get(type_key, unique_code)
        if domain is None:
            return f"Сущность с кодом {unique_code} не найдена!", 404, {'Content-Type': 'text/json'}

        result = worker.serialize( domain )
        return result, 200, {'Content-Type': 'text/json'}
    except Exception as ex:
        return f"Ошибка при получении сущности!\n{ex}", 500, {'Content-Type': 'text/json'}


"""
Обновить сущность
"""
@api.route("/api/update", methods=["PATCH"])
def update_entity():
    try:
        data = request.get_json()
        if "storage_key" not in data:
            return "Переданные данные не содержат ключ storage_key!", 403, {'Content-Type': 'text/json'}

        type_key = data["storage_key"]
        domain = worker.deserialize(data)
        if domain is None:
            return "Ошибка десериализации!", 400, {'Content-Type': 'text/json'}

        result = service.update(type_key, domain)
        if not result:
            return f"Сущность с кодом {domain.unique_code} не найдена!", 404, {'Content-Type': 'text/json'}

        return "{}", 200, {'Content-Type': 'text/json'}
    except Exception as ex:
        return f"Ошибка при обновлении сущности!\n{ex}", 500, {'Content-Type': 'text/json'}


"""
Удалить сущность
"""
@api.route("/api/delete", methods=["DELETE"])
def delete_entity():
    try:
        type_key = request.args.get('type')
        unique_code = request.args.get('unique_code')

        service.delete(type_key, unique_code)
        return "{}", 200, {'Content-Type': 'text/json'}
    except Exception as ex:
        return f"Ошибка при удалении сущности!\n{ex}", 500, {'Content-Type': 'text/json'}


if __name__ == "__main__":
    api.add_api('openapi.yaml')
    api.run(host = "0.0.0.0", port = 8080)
