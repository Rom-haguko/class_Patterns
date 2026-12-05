from abc import ABC, abstractmethod
import uuid
from Src.Core.validator import argument_exception, validator

"""
Абстрактный класс для наследования моделей
Содержит в себе только генерацию уникального кода
"""
class abstact_model(ABC):
    # Уникальный код
    __unique_code:str
    # Наименование группы в storage_manager
    __storage_key:str = ""

    def __init__(self) -> None:
        super().__init__()
        self.__unique_code = uuid.uuid4().hex

    """
    Уникальный код
    """
    @property
    def unique_code(self) -> str:
        return self.__unique_code
    
    @unique_code.setter
    def unique_code(self, value: str):
        if value.strip() == "":
            raise argument_exception("value", "Некорректно передан параметр!")

        self.__unique_code = value.strip()

    """
    Перегрузка штатного варианта сравнения
    """
    def __eq__(self, value) -> bool:
        if value is  None: return False
        if not isinstance(value, abstact_model): return False

        return self.unique_code == value.unique_code

    """ 
    Полное название класса (включая модули) 
    """ 
    @property 
    def type(self) -> str:
         return f"{self.__class__.__module__}.{self.__class__.__qualname__}"

    @type.setter
    def type(self, value:str):
        pass

    """
    Код в группе данных storage_manager
    """
    @property    
    def storage_key(self)-> str:
        return self.__storage_key

    @storage_key.setter
    def storage_key(self, value:str) -> None:
        self.__storage_key = value


