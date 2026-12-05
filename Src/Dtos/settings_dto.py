from Src.Core.abstract_dto import abstract_dto
from Src.Core.validator import validator
from Src.Models.settings_model import settings_model
from Src.Models.company_model import company_model
from Src.Dtos.report_type_enum import report_type_enum

"""
DTO для описания настроек
"""
class settings_dto(abstract_dto):
    # Наименование директора
    __boss_name:str = ""
    # Наименование главного бухгалтера
    __account_name:str = ""
    # Первый старт
    __first_start:bool = True
    # Формат по умолчанию
    __report_type:str = ""
    # Наименование
    __name_company: str = ""
    # ИНН
    __inn: str = ""
    # БИК
    __bik: str = ""
    # Корреспондентский счет
    __corr_account: str = ""
    # Банковский счет
    __account: str = ""
    # Вид собственности
    __ownership: str = ""
    

    def __init__(self):
        super().__init__()

    """
    Наименование
    """
    @property
    def name_company(self) -> str:
        return self.__name_company

    @name_company.setter
    def name_company(self, value: str) -> None:
        self.__name_company = value

    """
    ИНН
    """
    @property
    def inn(self) -> str:
        return self.__inn

    @inn.setter
    def inn(self, value: str) -> None:
        self.__inn = value

    """
    БИК
    """
    @property
    def bik(self) -> str:
        return self.__bik

    @bik.setter
    def bik(self, value: str) -> None:
        self.__bik = value

    """
    Корреспондентский счет
    """
    @property
    def corr_account(self) -> str:
        return self.__corr_account

    @corr_account.setter
    def corr_account(self, value: str) -> None:
        self.__corr_account = value

    """
    Банковский счет
    """
    @property
    def account(self) -> str:
        return self.__account

    @account.setter
    def account(self, value: str) -> None:
        self.__account = value

    """
    Вид собственности
    """
    @property
    def ownership(self) -> str:
        return self.__ownership

    @ownership.setter
    def ownership(self, value: str) -> None:
        self.__ownership = value

    """
    Наименование руководителя
    """
    @property
    def boss_name(self) -> str:
        return self.__boss_name


    @boss_name.setter
    def boss_name(self, value: str) -> None:
        self.__boss_name = value

    """
    Наименование главного бухгалтера
    """
    @property
    def account_name(self) -> str:
        return self.__account_name

    @account_name.setter
    def account_name(self, value:str) -> None:
        self.__account_name = value

    """
    Флаг первый старт
    """
    @property
    def first_start(self) -> bool:
        return self.__first_start

    @first_start.setter
    def first_start(self, value:bool) -> None:
        if value is None:
            self.__first_start = False
        else:    
            self.__first_start = value

    """
    Тип отчетов по умолчанию
    """
    @property
    def report_type(self) -> str:
        return self.__report_type

    @report_type.setter
    def report_type(self, value:str) -> None:
        if self.report_type is None:
            self.__report_type = "TXT"
        else:    
            self.__report_type = value

    """
    Фабричный метод создания DTO из доменной модели
    """
    def from_domain_model(self, source: settings_model) -> "settings_dto":
        validator.validate( source, settings_model)

        dto = settings_dto()
        dto.account_name = source.account_name
        dto.boss_name = source.boss_name
        dto.bik = source.company.bik
        dto.account = source.company.account
        dto.inn = source.company.inn
        dto.first_start = source.first_start
        dto.name_company = source.company.name
        dto.ownership = source.company.ownership
        dto.corr_account = source.company.corr_account
        return dto

    
    """
    Поддержка маппинга.
    """
    def mapping(self, cache: dict) -> "settings_model":
        company_domain = company_model()

        if self.bik is not None:
            company_domain.bik = self.bik
        if self.account is not None:
            company_domain.account = self.account
        if self.corr_account is not None:
            company_domain.corr_account = self.corr_account
        if self.inn is not None:
            company_domain.inn = self.inn
        if self.ownership is not None:
            company_domain.ownership = self.ownership
        if self.name_company is not None:
            company_domain.name = self.name_company

        settings_domain = settings_model()
        settings_domain.company = company_domain 

        if self.account_name is not None:
            settings_domain.account_name = self.account_name
        if self.boss_name is not None:
            settings_domain.boss_name = self.boss_name

        settings_domain.first_start = self.first_start
        settings_domain.default_report_type = report_type_enum.report_type_from_string(self.report_type )

        return settings_domain


    """
    Фабричный метод для создания Dto
    """
    def from_dict(self, source: dict) -> "settings_dto":
        return super().from_dict(source)




