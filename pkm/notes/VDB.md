---
title:  VDB
created: Tuesday 21st May 2024 15:56
aliases: 
tags:
  - db
  - vector-search
  - rag
part_of:
  - "[[Databases]]"
verified: 2026-11-28
relations:
  - "part-of: [[RAG]]"
  - "alternative-to: [[Elasticsearch]]"

---
A **vector database**, **vector store** or **vector search engine** is a [[Databases|database]] that can store vectors (fixed-length lists of numbers) along with other data items. Vector databases typically implement one or more [Approximate Nearest Neighbor](https://en.wikipedia.org/wiki/Nearest_neighbor_search#Approximation_methods "Nearest neighbor search") (ANN) algorithms, so that one can search the database with a query vector to retrieve the closest matching database records.

| Tool                                               | Description                                                                 |
| -------------------------------------------------- | --------------------------------------------------------------------------- |
| [ChromaDB](https://github.com/chroma-core/chroma)  | The AI-native open-source embedding database                                |
| [Drant](https://github.com/qdrant/qdrant)          | Vector Database for the next generation of AI applications                  |
| [Milvus](https://github.com/milvus-io/milvus)      | A cloud-native vector database, storage for next generation AI applications |
| [Faiss](https://github.com/facebookresearch/faiss) | A library for efficient similarity search and clustering of dense vectors   |

