import numbers
from typing import Any, Literal

from pydantic import BaseModel, Field, model_validator

class EntityFieldOptionalsDTO(BaseModel):
    required: bool = True
    fixed_value: Any = None
    numeric_range: tuple[float, float] | None = None
    vector_length_range: tuple[int, int] | None = None
    choices: list[Any] | None = None
    regex_pattern: str | None = None
    is_unique: bool = False
    reference: str | None = None 

class EntityFieldDTO(BaseModel):
    field_name: str
    field_types: str
    options: EntityFieldOptionalsDTO = Field(default_factory=EntityFieldOptionalsDTO)

    @model_validator(mode='before')
    @classmethod
    def flatten_options(cls, data: Any) -> Any:
        """
        Group optional fields from the main level of the dictionary
        into the 'options' key, making it compatible with EntityFieldOptionalsDTO.
        """
        if isinstance(data, dict):
            if 'options' in data:
                return data
            options_data = {}
            for key in list(data.keys()):
                if key in EntityFieldOptionalsDTO.model_fields:
                    options_data[key] = data.pop(key)
            data['options'] = options_data
        return data

type ModelToGenerate = list[EntityFieldDTO]
type AcceptedDatabases = Literal["Postgres", "MongoDB"]
type AcceptedLanguages = Literal["EN", "PT-BR"]

class TaskInputDTO(BaseModel):
    target_identifier: AcceptedDatabases
    target_namespace: str # eg db + table for postgres; db for mongodb
    target_entity_name: str # eg: collection 
    model: ModelToGenerate
    customization_prompt: str
    language_output: AcceptedLanguages = "EN"