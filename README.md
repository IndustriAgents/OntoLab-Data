# OntoLab-Data

Small, fictional fixtures for [OntoLab-AI](https://github.com/IndustriAgents/OntoLab-AI) and [OntoLab](https://github.com/IndustriAgents/OntoLab). These examples illustrate data structures and test cases. They are unsuitable for measuring generalization.

| Directory | Contents |
| --- | --- |
| datasets/ontology-extraction | Three annotated passages and a factory property dictionary |
| datasets/question-bank | Example property plans, a missing-candidate task and a supported answer |
| ontologies/industrial | Turtle ontology for the motor example |
| benchmarks/decision-making | Twelve simulated routing cases |
| schemas | JSON Schema definitions for the question bank records |
| metadata | Provenance and checksums |

Run `python3 scripts/check.py` with Python 3.10+ to verify fixture integrity.

## Try the same example across all three projects

1. **Explore the ontology in [OntoLab](https://github.com/IndustriAgents/OntoLab).** Import [motor.ttl](ontologies/industrial/motor.ttl) as Turtle. Find the property `manufacturedBy`, which links a motor to a manufacturer.
2. **Follow the evidence in OntoLab-Data.** Read the [property plan](datasets/question-bank/bank.json), [missing-candidate task](datasets/question-bank/escalation.json) and [example answer](datasets/question-bank/answer.json). The answer identifies Siemens and quotes the sentence supporting that relationship.
3. **Replay the routing decision in [OntoLab-AI](https://github.com/IndustriAgents/OntoLab-AI).** From that repository, run `make setup` followed by `python3 scripts/workspace.py demo question-bank`. Compare the first two [routing cases](benchmarks/decision-making/routes.json). A missing maker triggers extraction, while a known maker proceeds to verification.

The routing demo uses a bundled copy of the cases with simulated scores. It does not generate the example answer or write facts into OntoLab.

## Local storage

When the two repositories are siblings, OntoLab-AI defaults to `OntoLab-Data/local/` for working files. Its public examples remain separate from generated outputs. Set `ONTOLAB_DATA_DIR` to choose another working directory. This path is excluded from Git. Keep raw sources, personal information, model weights, training runs, logs, credentials and sealed evaluations out of public commits. Git ignore rules are not access controls. Use protected storage for sensitive material.

See [contribution guidance](CONTRIBUTING.md) and [usage notes](licenses/README.md).

## License and citation

Original data and documentation use [CC BY 4.0](LICENSE). Original scripts use [MIT](LICENSE-CODE). See [scope and attribution](LICENSING.md) and [citation metadata](CITATION.cff).
