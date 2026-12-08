# Architecture

The system is split into independently testable layers:

1. Audio ingestion and preprocessing
2. ASR abstraction and Faster-Whisper engine
3. Language-aware text normalization
4. LLM extraction and hierarchical summarization
5. Pydantic validation
6. Exporters
7. FastAPI transport layer
8. React presentation layer

The API must call application services, not instantiate ASR/LLM providers inside route handlers.
