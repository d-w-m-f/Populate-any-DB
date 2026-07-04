import os
import asyncio
from arq import Worker
from arq.connections import RedisSettings
from shared.dtos import TaskInputDTO
from tasks.populate_database import PopulateDatabase

# -----------------------------------------------------------------------------
# O QUE É ESTE ARQUIVO E COMO O ARQ FUNCIONA?
# -----------------------------------------------------------------------------
# O Arq é um framework de tarefas em background (background jobs) para Python
# que utiliza Redis para armazenar a fila de mensagens e asyncio para executar.
# Diferente do Celery (que usa multiprocessamento bloqueante), o Arq roda em um
# único processo com um Event Loop assíncrono.
#
# COMO EXECUTAR O WORKER:
# No terminal, você vai rodar:
# `arq main.WorkerSettings`
# O comando vai procurar a classe WorkerSettings abaixo e subir o worker.
# -----------------------------------------------------------------------------

# Lendo a URL do Redis via variável de ambiente (ou usando default)
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

async def startup(ctx):
    """
    Função chamada quando o Worker inicia.
    Pode ser usada para abrir conexões persistentes (ex: Pool de banco)
    que serão reutilizadas por todas as jobs. Por enquanto, não faremos nada.
    """
    print("Worker está subindo e conectando ao Redis...")

async def shutdown(ctx):
    """
    Função chamada quando o Worker é desligado.
    Útil para fechar pools de conexão graciosamente.
    """
    print("Worker desligando...")

async def run_populate_task(ctx, payload: dict):
    """
    Esta é a função 'envelopadora' que o Arq vai executar.
    O Arq só entende dicionários nativos ou strings como payload.
    Portanto, a função recebe um dict, valida no Pydantic DTO, 
    e então despacha para a nossa classe de Task.
    """
    # 1. Validação Pydantic: garante que o dict recebido da fila
    #    tem exatamente a estrutura esperada. Se der erro, a job falha.
    dto = TaskInputDTO(**payload)
    
    # 2. Instancia e roda a Task de Negócio
    task_handler = PopulateDatabase(dto)
    await task_handler.run()


class WorkerSettings:
    """
    Configuração principal que a CLI do Arq vai ler.
    """
    
    # functions: Lista de tarefas que este worker sabe processar.
    # Quando enviar uma job, o nome deve ser "run_populate_task"
    functions = [run_populate_task]
    
    # redis_settings: Configura como o worker fala com o broker Redis
    redis_settings = RedisSettings.from_dsn(REDIS_URL)
    
    # max_jobs: O "pulo do gato" para não sobrecarregar sua máquina!
    # Este número diz quantas tarefas o worker puxa do Redis e processa
    # simultaneamente no event loop. Como rodar o Ollama pesa, deixamos em 5.
    max_jobs = 5
    
    # job_timeout: Tempo máximo em segundos que uma job pode durar antes
    # de ser abortada (cancelemento da task asyncio). Chamadas para LLM
    # podem demorar, então damos um timeout generoso de 5 minutos.
    job_timeout = 300
    
    # max_tries: Quantas vezes o Arq vai tentar rodar a job se der erro.
    max_tries = 3
    
    # Hooks de inicialização
    on_startup = startup
    on_shutdown = shutdown
