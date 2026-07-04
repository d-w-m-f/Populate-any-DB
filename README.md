# Populate Any Database Worker

This is a fully local worker designed to populate any type of database (e.g. MongoDB, Postgres, etc) using a Hexagonal Architecture approach with integration to local generative AI language models.

## Dependencies

- **Python (3.12)**.
- **Pydantic** for data validation.
- **arq plus redis** as brokers.
- **Ollama** as local generative AI service.

## How It Works

The idea is to run a local instance of a LLM model and use it to generate data mocks. 

It integrates to any kind of database through adapters.  

For now, the worker is capable of inserting data mocks intoMongoDB and Postgres. One message can generate one mock data into one DB client. So for example, for generating 10k MongoDB records for you collection, it's 10k messages to send.

The idea is to evolve the project to a more complete generating structure, adding functionalities like:

- Generating multiple data mocks from single message.
- Generating for multiple databases from single message.
- Retry and error auditing with retry-queues and DLQs.
- Integrating to new database technologies.
- Better mock generating control.

## Run Project

```bash
# Set .env file
cp .env.example .env

# Install dependencies
poetry install

# Start worker services
docker compose -f docker/docker-compose.yml up

# (Dev/Onboard) Start client services for receiving generated data mocks
docker compose -f docker/clients/docker-compose.yml up
```

## Quick onboarding

### Integrating New Technologies

To integrate with a new technologies, you will need to create two new adapters:

. A Generator: Which interacts with the Generative AI service to generate data mocks based on the schema provided by the user.
. A Upfetcher: Which implements writting logic to the new Client. 

A generator must also implement a template prompt for interacting with the LLM.