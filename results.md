Test set: 25 in-scope and 8 out-of-scope questions, 19 chunks, K=4.

| Config | Embedding | Reranker | Hit@1 | Hit@4 | MRR | Threshold | In-scope answered | Out-of-scope refused | False-answer rate |
|---|---|---|---|---|---|---|---|---|---|
| A | all-MiniLM-L6-v2 | no | 80% | 100% | 0.90 | 0.39 | 100% | 100% | 0% |
| B | all-MiniLM-L6-v2 | yes | 96% | 100% | 0.97 | 0.39 | 100% | 100% | 0% |
| C | BAAI/bge-small-en-v1.5 | no | 96% | 100% | 0.98 | 0.68 | 100% | 100% | 0% |
| D | BAAI/bge-small-en-v1.5 | yes | 96% | 100% | 0.97 | 0.68 | 100% | 100% | 0% |
