# CUSAT RAG — Academic Regulations Assistant

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-RAG-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Overview

A Retrieval-Augmented Generation (RAG) based academic assistant designed to provide accurate, source-grounded and version-aware answers about the academic regulations of Cochin University of Science and Technology (CUSAT).

The project initially focuses on the MSc Computer Science programme.

## Objectives

- Extract academic information from official university documents.
- Convert unstructured PDF content into structured data.
- Handle syllabus amendments and regulation versions.
- Build a searchable academic knowledge base.
- Generate accurate answers with source citations.
- Reduce hallucinations through retrieval-based generation.

## Data Sources

| Document | Year |
| --- | --- |
| MSc Computer Science Regulations | 2024 |
| MSc Computer Science AI Syllabus and Regulations Amendment | 2025 |
| PG Academic Regulations | 2021 |

## Project Architecture

The following diagram represents the planned architecture.

```mermaid
flowchart TD
    A[Official PDF Documents] --> B[Text Extraction]
    B --> C[Cleaning and Correction]
    C --> D[Structured Academic Data]
    D --> E[Chunking and Metadata]
    E --> F[Embedding Generation]
    F --> G[Vector Database]
    H[User Query] --> I[Retrieval Pipeline]
    G --> I
    I --> J[LLM Response Generation]
    J --> K[Answer with Source Citations]
```

## Project Structure

```text
cusat-rag/
├── data/
│   ├── raw/
│   ├── processed/
│   └── sources.csv
├── src/
│   ├── extract.py
│   ├── clean.py
│   ├── correct_pages.py
│   ├── extract_tables.py
│   ├── extract_tables_2024.py
│   ├── extract_electives.py
│   ├── extract_electives_2024.py
│   ├── extract_programme_requirements.py
│   ├── extract_grading_rules.py
│   ├── merge_courses.py
│   └── merge_electives.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Development Progress

| Component | Status |
| --- | --- |
| Official document collection | Completed |
| PDF text extraction | Completed |
| Text cleaning and correction | Completed |
| Curriculum extraction | Implemented |
| Elective extraction | Implemented |
| Course and elective merging | Implemented |
| Programme requirements extraction | Implemented |
| Grading rules extraction | Implemented |
| Data validation | Pending |
| Metadata enrichment | Pending |
| Document chunking | Pending |
| Embedding generation | Pending |
| Vector database integration | Pending |
| Retrieval pipeline | Pending |
| LLM integration | Pending |
| Evaluation and testing | Pending |
| User interface and deployment | Pending |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Miqdad7/cusat-rag.git
cd cusat-rag
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows (Git Bash):

```bash
source venv/Scripts/activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Development Roadmap

- [x] Document collection
- [x] PDF extraction and cleaning
- [x] Structured academic data extraction
- [ ] Data validation and metadata enrichment
- [ ] Chunking and embedding generation
- [ ] Vector database integration
- [ ] Version-aware retrieval
- [ ] LLM-based answer generation
- [ ] Source citation generation
- [ ] System evaluation
- [ ] User interface and deployment

## Project Status

This project is currently under active development.

The initial data extraction and structuring pipeline has been implemented. Data validation, retrieval and generation components are yet to be completed.

## Disclaimer

This is an independent academic project and is not an official CUSAT service. Users should refer to official university documents for authoritative academic information.
