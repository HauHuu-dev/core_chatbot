logger.info(
    "rerank_completed",
    extra={
        "total_docs": len(all_docs),
        "selected": len(ranked_docs)
    }
)
