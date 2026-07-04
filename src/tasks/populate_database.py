import traceback
from components.ports.protocol import TaskProtocol
from pydantic import validate_call
from shared.dtos import TaskInputDTO
from components.factories.port_factory import PortFactory

class PopulateDatabase(TaskProtocol[TaskInputDTO]):
    def __init__(self, args: TaskInputDTO):
        self._target_identifier = args.target_identifier
        self._target_namespace = args.target_namespace
        self._target_entity_name = args.target_entity_name
        self._model = args.model
        self._customization_prompt = args.customization_prompt
        self._language_output = args.language_output

        self._generator = PortFactory.get_generator_adapters(self._target_identifier)
        self._upfetcher = PortFactory.get_upfetcher_adapter(self._target_identifier)
        self._monitoring = PortFactory.get_monitoring_adapter()
        self._args_dict = args.model_dump()
    
    @validate_call
    async def run(self):
        await self._monitoring.connect()
        try:
            generated_data = await self._generator.generate_model_mock(
                schema_definition=self._model,
                instructions=self._customization_prompt
            )

            await self._upfetcher.connect()
            try:
                inserted = await self._upfetcher.insert_record(
                    target_namespace=self._target_namespace,
                    target_entity_name=self._target_entity_name,
                    record=generated_data
                )
                print(f"Successfully inserted record into {self._target_identifier}")
                await self._monitoring.log_task_execution(
                    task_name="PopulateDatabase",
                    args=self._args_dict,
                    status="SUCCESS"
                )
            finally:
                await self._upfetcher.disconnect()
        except Exception as e:
            error_msg = str(e)
            tb = traceback.format_exc()
            print(f"Task failed: {error_msg}")
            await self._monitoring.log_task_execution(
                task_name="PopulateDatabase",
                args=self._args_dict,
                status="FAILED",
                error=error_msg,
                traceback=tb
            )
            raise
        finally:
            await self._monitoring.disconnect()
