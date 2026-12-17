\# CUSAT RAG – Academic Regulations Assistant



\## Overview



A Retrieval-Augmented Generation (RAG) based academic assistant designed to answer questions about the academic regulations, curriculum, electives, programme requirements and grading rules of Cochin University of Science and Technology (CUSAT).



The project initially focuses on the MSc Computer Science programme, with the objective of providing accurate, source-grounded and version-aware academic information.



\## Objectives



\- Extract academic information from official university documents.

\- Clean and structure unstructured PDF content.

\- Handle syllabus amendments and regulation versions.

\- Develop a searchable academic knowledge base.

\- Generate accurate answers with source references.

\- Reduce hallucinations through retrieval-based generation.



\## Data Sources



\- MSc Computer Science Regulations 2024

\- MSc Computer Science AI Syllabus and Regulations Amendment 2025

\- PG Academic Regulations 2021



\## Project Structure



```

cusat-rag/

├── data/

│   ├── raw/

│   ├── processed/

│   └── sources.csv

├── src/

├── .gitignore

├── requirements.txt

└── README.md

```



\## Development Progress



\### Implemented



\- \[x] Official document collection

\- \[x] PDF text extraction

\- \[x] Text cleaning and correction

\- \[x] Curriculum extraction

\- \[x] Elective extraction

\- \[x] Course and elective data merging

\- \[x] Programme requirements extraction

\- \[x] Grading rules extraction



\### Upcoming



\- \[ ] Data validation and quality assurance

\- \[ ] Metadata enrichment

\- \[ ] Document chunking

\- \[ ] Embedding generation

\- \[ ] Vector database integration

\- \[ ] Retrieval pipeline

\- \[ ] LLM integration

\- \[ ] Source citation generation

\- \[ ] Evaluation and testing

\- \[ ] User interface and deployment



\## Installation



Create a Python virtual environment:



```bash

python -m venv venv

```



Activate the environment on Windows using Git Bash:



```bash

source venv/Scripts/activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\## Planned Architecture



```

Official PDF Documents

&#x20;       |

&#x20;       v

Extraction and Cleaning

&#x20;       |

&#x20;       v

Structured Academic Data

&#x20;       |

&#x20;       v

Chunking and Metadata

&#x20;       |

&#x20;       v

Embeddings and Vector Database

&#x20;       |

&#x20;       v

Retrieval Pipeline

&#x20;       |

&#x20;       v

LLM Response Generation

&#x20;       |

&#x20;       v

Answer with Source References

```



\## Project Status



Under active development. The initial data extraction and structuring pipeline has been implemented. The retrieval and generation components are yet to be integrated.



\## Disclaimer



This is an independent academic project and is not an official CUSAT service. Users should refer to official university documents for authoritative academic information.

