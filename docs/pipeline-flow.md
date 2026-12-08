# Pipeline flow

Upload -> validate -> FFmpeg normalization -> optional VAD -> chunk with global offsets -> ASR -> text normalization -> hierarchical LLM extraction -> Pydantic validation -> exporters -> frontend.
