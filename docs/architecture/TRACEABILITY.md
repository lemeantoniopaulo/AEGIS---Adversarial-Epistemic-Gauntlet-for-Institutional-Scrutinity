# Rastreabilidade técnica | AEGIS 0.8.0

| Componente | Referência operacional | Contrato ou teste |
|---|---|---|
| M01–M08 | [Especificação](../specification/AEGIS-v0.8.0-Core.md) | Achados e ataques |
| G00–G04 | [Auditabilidade](../../plugins/aegis-audit/references/auditability.md) | Matriz de gates |
| G01-I | [Integridade](../../plugins/aegis-audit/references/integrity.md) | Hipóteses de integridade |
| D1–D4 e ciclos | [Contrato operacional](../../plugins/aegis-audit/references/operations.md) | Cobertura e execução |
| REQ-ARG | [Argumentação](../methods/ARGUMENTATION.md) | Registro argumentativo |
| REQ-MM | [Multimodal](../methods/MULTIMODAL.md) | Registro multimodal |
| Saída estruturada | [JSON Schema](../../schemas/report.schema.json) | [Validador](../../plugins/aegis-audit/references/validate_report.py) |
| Exemplos | [Estudos de caso](../examples/README.md) | Critérios didáticos de revisão |

O schema verifica estrutura; o validador acrescenta controles referenciais. Nenhum deles certifica suficiência evidencial.
