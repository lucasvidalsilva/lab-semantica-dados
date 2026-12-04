# Referências

Fontes primárias usadas na fundamentação e no carrossel. Metadados e resumos conferidos nas páginas editoriais; a leitura integral dos métodos permanece necessária antes de uma coleta com LLM. Não se trata de revisão sistemática.

| ID | Fonte | Uso neste laboratório |
|---|---|---|
| R01 | Codd, E. F. (1979). [Extending the Database Relational Model to Capture More Meaning](https://doi.org/10.1145/320107.320109). *ACM Transactions on Database Systems*, 4(4), 397–434. | Antecedente histórico de representação de significado em modelos de dados. |
| R02 | Bhaskar et al. (2023). [Benchmarking and Improving Text-to-SQL Generation under Ambiguity](https://aclanthology.org/2023.emnlp-main.436/). EMNLP. | AmbiQT: perguntas com duas traduções SQL plausíveis. |
| R03 | [PRACTIQ: A Practical Conversational Text-to-SQL dataset with Ambiguous and Unanswerable Queries](https://aclanthology.org/2025.naacl-long.13/). NAACL, 2025. | Perguntas ambíguas ou irrespondíveis e necessidade de esclarecimento. |
| R04 | DuckDB. [Security](https://duckdb.org/security). | Isolamento para SQL não confiável. |
| R05 | Astral. [Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/). | Ambiente reproduzível. |
| R06 | GitHub. [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use). | CI com permissões mínimas e ações fixadas por SHA. |

Codd não é citado como descobridor da ambiguidade em linguagem natural. AmbiQT sustenta a existência de interpretações SQL alternativas, não uma taxa de acerto do nosso estudo.
