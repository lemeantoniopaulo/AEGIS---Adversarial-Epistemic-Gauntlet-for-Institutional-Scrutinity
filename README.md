# AEGIS
**Adversarial Epistemic Gauntlet for Institutional Scrutiny**

*Nulla auctoritas supra probationem.*

## Núcleo único 0.8.0 — versão de teste
Cinco gates G00–G04, controle G01-I, oito motores (Van Dijk, Lakatos, Mayo, Pearl, Haack, Laudan, Albert e Toulmin), profundidade adaptativa D1–D4 e três ciclos adversariais (até cinco justificados), requisitos de fidelidade argumentativa e de coerência discursiva-audiovisual.

**RIP, NEXT, FEL, FEA/SPEC-004 e o plugin Experimental estão fora da distribuição operacional.** Seus registros históricos permanecem recuperáveis no histórico de versões; não constituem dependências atuais. A SPEC-005 descreve testes experimentais propostos, não funcionalidade validada.

## Documentos atuais
- [Especificação unificada e bibliografia](docs/specification/AEGIS-v0.8.0-Core.md)
- [Skill operacional](plugins/aegis-audit/skill.md)
- [Fidelidade argumentativa](docs/methods/ARGUMENTATION.md)
- [Análise multimodal](docs/methods/MULTIMODAL.md)
- [Casos sintéticos de regressão](tests/argumentation_multimodal_cases.md)
- [Rastreabilidade](docs/architecture/TRACEABILITY.md)
- [Benchmark proposto](docs/roadmap/AEGIS-SPEC-005.md)

As especificações 001–003 preservam a fundamentação constitutiva. Documentos 004, governança RIP, releases antigos e fluxos de integridade legados são históricos. A distribuição não contém dados de processos particulares, gravações, prontuários ou identidade de envolvidos.

**Limites:** protocolo instrucional, sem motor autônomo, peritos independentes simulados, execução clínica ou jurídica automatizada, nem certificação empírica. Casos sintéticos e testes estruturais não validam acurácia epistemológica.

Maintainer: [lemeantoniopaulo](https://github.com/lemeantoniopaulo).

## Instalação e testes
- [Pacote portátil para ChatGPT (ZIP)](releases/v0.8.0/AEGIS-0.8.0-chatgpt.zip): arquivo completo para importação onde o recurso de plugins personalizados estiver disponível; use atualização, não criação, se já possuir o AEGIS.
- [Contrato operacional](plugins/aegis-audit/references/operations.md)
- [Regressões multidomínio](plugins/aegis-audit/references/adaptive-tests.md)
- [Validador de relatórios](plugins/aegis-audit/references/validate_report.py): requer Python e jsonschema; não é executado automaticamente pelo ChatGPT.

## Guia de início rápido e exemplos
- [Instalação, configuração e validação local](docs/INSTALL.md)
- [12 exemplos sintéticos multidomínio com prompts e critérios de avaliação](docs/examples/README.md)
