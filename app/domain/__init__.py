"""Domain layer: entities and ports (interfaces).

No infrastructure imports are allowed here (no qdrant_client, no
sqlalchemy, no ollama SDK). This layer defines *what* the system does,
never *how*.
"""
