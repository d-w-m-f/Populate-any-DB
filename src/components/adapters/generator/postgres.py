import json
from typing import Any, Dict, List, Optional
from components.ports.abc.generator import GeneratorPort
from shared.dtos.task_dto import ModelToGenerate
from shared.utils.ollama import generate_mock_data, check_ollama_health

class PostgresGenerator(GeneratorPort):
    async def generate_model_mock(
        self,
        schema_definition: ModelToGenerate,
        instructions: Optional[str] = None
    ) -> Dict[str, Any]:
        
        schema_dict = {}
        for field in schema_definition:
            schema_dict[field.field_name] = {
                "type": field.field_types,
                "required": field.options.required,
                "numeric_range": field.options.numeric_range,
                "vector_length_range": field.options.vector_length_range,
                "choices": field.options.choices,
                "regex_pattern": field.options.regex_pattern,
                "is_unique": field.options.is_unique,
                "reference": field.options.reference
            }
            schema_dict[field.field_name] = {k: v for k, v in schema_dict[field.field_name].items() if v is not None}

        schema_json = json.dumps(schema_dict, indent=2)
        
        base_prompt = (
            f"Generate a realistic mock data entry as a JSON object. "
            f"Adhere exactly to this PostgreSQL schema:\n{schema_json}\n"
            f"Ensure output is ONLY a valid JSON object. For UUIDs or dates, output standard string representations."
        )
        
        if instructions:
            base_prompt += f"\nAdditional Context:\n{instructions}\n"

        return await generate_mock_data(base_prompt)

    async def check_health(self) -> bool:
        return await check_ollama_health()
