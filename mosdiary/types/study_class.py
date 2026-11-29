from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator
from datetime import date, datetime
from decimal import Decimal


class StudyClass(BaseModel):
    """Школьный класс"""
    model_config = ConfigDict(extra='ignore')

    id: int
    """ID школьного класса"""

    display_name: str | None = None
    """Отображаемое имя класса: *3Б2*"""

    letter: str | None = None
    """Имя класса без цифры: *Б2*"""

    school_id: int
    """ID школы"""

    mentor_ids: list[int] = Field(default_factory=list)
    """ID классных руководителей"""

    class_level_num: int = Field(validation_alias='class_level_id')
    """Номер класса, *к примеру, 9 класс или 3 класс*"""

    name: str = Field(validation_alias='name')
    """Полное название класса"""

    student_cnt: int = Field(validation_alias='student_count')
    """Кол-во учеников в классе"""

    ae_percentage: float | None = None
    """Доля в % учеников класса, занимающихся дополнительным образованием"""

    #TODO: Типизировать
    home_based_periods: list = Field(default_factory=list)
    """Периоды домашнего обучения"""

    home_based: bool
    """Учится ли класс на домашнем обучении"""