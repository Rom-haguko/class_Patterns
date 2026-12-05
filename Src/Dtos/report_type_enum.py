from enum import Enum

"""
Типы отчетов
"""
class report_type_enum(Enum):
    
    """
    Текстовый формат
    """
    TXT = 1

    """
    Формат CSV
    """
    CSV = 2

    """
    Формат документации
    """
    MARKDOWN = 3


    """
    Получить код типа отчета по строке
    """
    @staticmethod
    def report_type_from_string(value: str) -> int:
        if value is None:
            return 1
        try:
            return int(str(value).strip())
        except (ValueError, TypeError):
            return 1