from Src.Core.abstract_service import abstract_service
from Src.Logics.storage_manager import storage_manager
from Src.Logics.storage_reposity import storage_repository
from Src.Core.validator import validator
from Src.Core.abstract_error import abstract_error
from Src.Core.abstract_model import abstact_model
from Src.Core.common import common


"""
Сервис для выполнения CRUD операций с набором доменных сущностей
"""
class crud_service(abstract_service, abstract_error):
    # Инстанс менеджера
    __manager:storage_manager = None
    # Инстант репозитория
    __repository:storage_repository = None

    def __init__(self, manager:storage_manager):
        super().__init__()
        validator.validate( manager, storage_manager )
        self.__manager = manager
        self.__repository = manager.repository


    """
    Добавить новую сущность
    """
    def add(self, type:str, item:abstact_model) -> bool: 
        validator.validate( item, abstact_model)
        # Не добавлять дубликат
        if self.exists_key( item.unique_code ):
            return False

        if type not in self.__manager.data:
            return False
        
        data = self.__manager.data [ type ]
        data.append ( item )
        self.__repository.registry( item )

 
    """
    Получить карточку сущности
    """
    def get(self, type:str, unique_code:str)-> abstact_model:
        validator.validate( type, str)
        if not self.exists_key( type ):
            self.set_exception(f"Не найден указанный тип {type} в хранилище!")
            return None

        result = self.__repository.get ( unique_code )
        return result

    """
    Получить список сущностей для указаного типа
    """    
    def list(self, type:str) -> list[abstact_model]:
        validator.validate( type, str)
        if not self.exists_key( type ):
            self.set_exception(f"Не найден указанный тип {type} в хранилище!")
            return []

        return self.__manager.data[ type ]
        

    """
    Удалить сущность
    """    
    def delete(self, type:str, unique_code:str) -> bool:
        validator.validate( type, str)
        if type not in self.__manager.data:
            return False

        data = self.__manager.data [ type ]    
        item = next((x for x in data if x.unique_code == unique_code), None)
        if item is not None:
            data.remove ( item )
            self.__repository.delete( item )

    """
    Обновить сущность
    """    
    def update(self, type:str, source:abstact_model) -> bool:
        validator.validate( source, abstact_model)
        if type not in self.__manager.data:
            return False

        # Находим запись в данных хранилища
        data = self.__manager.data[type]
        item = next((x for x in data if x.unique_code == source.unique_code), None)
        if item is None:
            return False

        # Копируем все изменяемые поля из source в item (кроме unique_code)
        fields = common.get_writable_fields( source )
        for field in fields:
            if field == 'unique_code':
                continue
            value = getattr( source, field )
            setattr( item, field, value )

        return True

    """
    Проверить существование ключа типа сущности
    """
    def exists_key(self, source:str) -> bool:
        validator.validate( source, str)
        items =  storage_manager.domains()
        if source in items.keys():
            return True
        else:
            return False