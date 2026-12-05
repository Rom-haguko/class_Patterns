from Src.Core.abstract_manager import abstract_manager
from Src.Core.validator import validator, operation_exception
import json
import os
from Src.Models.settings_model import settings_model
from Src.Models.company_model import company_model
from Src.Core.common import common
from Src.Core.abstract_observabile import abstract_observabile
from Src.Core.event_type import event_type
from Src.Logics.observer import observer
from Src.Logics.convertor import convertor
from Src.Logics.mapping_factory import mapping_factory
from Src.Core.abstract_error import abstract_error

"""
Менеджер для работы с настройками
"""
class settings_manager(abstract_manager, abstract_observabile, abstract_error):
    # Наименование файла по умолчанию
    __default_file_name:str = "settings.json"
    # Настройки
    __settings:settings_model = None
    # Загруженные сырые данные
    __data:list = [] 
    # Конвертор
    __convertor:convertor
    # Преобразователь
    __mapping:mapping_factory


    def __init__(self):
        super().__init__()
        self.__settings = settings_model()
        self.__convertor = convertor()
        self.__mapping = mapping_factory()
        
        observer.add ( self )
       

    # Singletone
    def __new__(cls):
          if not hasattr(cls, 'instance'):
                  cls.instance = super(settings_manager, cls).__new__(cls)
          return cls.instance 
  
    """
    Загрузка данных
    """
    def load(self, file_name:str = ""):
        self.__error_text = ""

        # Определим название фала
        inner_file_name = file_name if file_name.strip() != "" else self.__default_file_name
        validator.validate(inner_file_name, str)

        # Дополним имя с учетом текщего каталога
        full_file_name = os.path.abspath(inner_file_name)        
        if not os.path.exists(full_file_name):
            raise operation_exception(f'Не найден указанный файл {full_file_name}')

        try:
            with open(full_file_name, "r") as file:
                observer.create ( event_type.load_settings() )   

                self.__data = json.load(file)
                self.is_loaded = self.build()
                if not self.is_loaded:
                    self.__settings = self.__create_default_data() 
                    observer.create( event_type.change_settings() )
        except Exception as ex:
            self.set_exception( ex )

    """
    Модель настроек
    """
    @property
    def settings(self) -> settings_model:
        return self.__settings

    """
    Обработать загруженные данные
    """
    def build(self) -> bool:
        self.__error_text = ""

        if len(self.__data) == 0:
              return False

        try: 
            settings = self.__convertor.deserialize( self.__data ) 
            if self.__convertor.is_error:
                raise operation_exception(f"Невозможно загрузить и обработать настройки!\n{ self.__convertor.error_text }")
            self.__settings = settings

            return True        
        except Exception as ex:
            self.set_exception( ex )
            return False          


    """
    Сформировать настройки по умолчанию
    """
    def __create_default_data(self) -> settings_model:
        result = settings_model()

        company = company_model()
        company.bik = "044525225"
        company.inn = 123456789999
        company.corr_account = "30101810400000000225"
        company.name = " Сбербанка (Москва)"
        company.account = "40812810400000000225"

        result.company = company
        result.boss_name = "Воловиков Александр Сергеевич"
        result.account_name = "Балахчи Анна Георгиевна"

    """
    Обработка сообщений
    """
    def handler(self, event_types: str, params: object = None):
        if event_types == event_type.load_settings():
            print ( f"Настройки {event_types}")

    
