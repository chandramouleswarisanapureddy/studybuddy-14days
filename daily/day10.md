# Day 10 – Vector Stores and Retrievers

**Date:** 30/12/2026  
**Project:** StudyBuddy AI

## 1. What I Learned

- What vector stores and vector databases are.
- How Chroma stores document chunks and their embeddings.
- How semantic search retrieves information based on meaning.
- How to save a vector database locally using `persist_directory`.
- How retrievers return relevant document chunks.
- The difference between similarity search and Maximum Marginal Relevance (MMR).
- How the `k` parameter controls the number of requested results.

## 2. Document Loading

Created `load_all(folder)` in `studybuddy/loaders.py`.

Successfully loaded the PDF:

`data/excel-beginner.pdf`

Total documents loaded: 1

## 3. Chroma Vector Store Implementation

Updated `studybuddy/kb.py` with:

- `split_docs(docs)`
- `get_embeddings()`
- `build_index(docs)`
- `get_retriever(store, k, search_type)`

Used the `sentence-transformers/all-MiniLM-L6-v2` embedding model.

Saved the vector database locally in:

`./chroma_db`

Implemented a check to add documents only when the collection is empty.

## 4. Semantic Search Experiment

Tested five questions:

1. What is Microsoft Excel?
2. How do I use formulas in Excel?
3. What is the SUM function?
4. How can I create charts in Excel?
5. How can I filter data in Excel?

**Observation:**

The searches returned passages from `data/excel-beginner.pdf`, including source filename and page number.

The retrieved passages were relevant to the Excel questions.

## 5. k and MMR Comparison

Compared normal similarity search and MMR.

| Search Method | k | Results Returned |
|---|---:|---:|
| Similarity | 2 | 2 |
| Similarity | 6 | 2 |
| MMR | 2 | 2 |
| MMR | 6 | 2 |

**Observation:**

Only two chunks were available because the PDF produced two chunks.

Both search methods returned the same two chunks in this experiment. Therefore, this small dataset was not sufficient to demonstrate the full diversity benefit of MMR.

## 6. Project Updates

- Added Chroma integration.
- Implemented persistent vector storage.
- Implemented retriever functionality.
- Added `chroma_db/` to `.gitignore`.
- Updated `requirements.txt`.

## 7. Key Takeaway

Today I learned how to store document embeddings in Chroma and retrieve relevant passages using semantic search. This is an important step toward building a Retrieval-Augmented Generation (RAG) system for StudyBuddy AI.

**Day 10 Status: Completed Learning and Implementation!**