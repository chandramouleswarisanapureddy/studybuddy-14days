# Day 9 – Text Chunking and Embeddings

**Date:** 29/12/2026  
**Project:** StudyBuddy AI

## 1. What I Learned

- Why large documents need to be split into smaller chunks.
- How `RecursiveCharacterTextSplitter` divides documents.
- The importance of chunk size and chunk overlap.
- What embeddings are and how they represent text as numerical vectors.
- How cosine similarity measures semantic similarity between sentences.
- How to use Hugging Face sentence-transformer models locally.

## 2. Text Chunking Experiment

I tested three different chunk sizes using `data/excel-beginner.pdf`.

| Chunk Size | Number of Chunks |
|---|---:|
| 300 | 12 |
| 1000 | 2 |
| 2000 | 1 |

**Observation:**
- Smaller chunks create more pieces of text.
- Larger chunks create fewer pieces.
- Some chunks split sentences or phrases.

**My chosen configuration:**
- Chunk size: 1000
- Chunk overlap: 200

I selected 1000 characters because it provides a reasonable balance between smaller searchable passages and preserving useful context.

## 3. Embeddings Experiment

Model used: `sentence-transformers/all-MiniLM-L6-v2`

I converted six sentences into embeddings and calculated cosine similarity for all 15 sentence pairs.

### Selected Similarity Results

| Sentence Pair | Score |
|---|---:|
| Excel organization vs Excel formulas | 0.3860 |
| Excel organization vs Pivot tables | 0.3960 |
| Excel formulas vs Pivot tables | 0.1966 |
| Excel vs Football | 0.0357 |
| Excel vs Ocean | 0.0423 |
| Excel vs Planets | 0.1010 |
| Football vs Ocean | 0.1531 |

**Interesting observation:**

Excel organization and pivot tables achieved a similarity score of 0.3960, slightly higher than Excel organization and formulas at 0.3860.

This helped me understand how embeddings capture semantic meaning rather than simply matching identical words.

## 4. StudyBuddy Implementation

Created:

`studybuddy/kb.py`

Implemented two functions:

- `split_docs(docs)` – splits documents into chunks using RecursiveCharacterTextSplitter.
- `get_embeddings()` – loads the Hugging Face embedding model.

Successfully tested both function imports.

## 5. Packages Used

- langchain-text-splitters
- langchain-huggingface
- sentence-transformers
- numpy

## 6. Key Takeaway

Today I learned how to transform documents into smaller searchable chunks and convert text into numerical embeddings. These concepts are important for building Retrieval-Augmented Generation (RAG) applications.

**Day 9 Status: Completed Learning and Implementation!**