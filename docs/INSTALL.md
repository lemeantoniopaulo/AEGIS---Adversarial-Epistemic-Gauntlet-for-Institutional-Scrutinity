# Instalação e início rápido | AEGIS 0.8.0

Versão de teste. O AEGIS é um protocolo instrucional de auditoria epistemológica, distribuído como uma skill, não um servidor MCP ou aplicativo autônomo.

## 1. ChatGPT: pacote portátil

1. Abra o [ZIP da versão 0.8.0](../releases/v0.8.0/AEGIS-0.8.0-chatgpt.zip) no GitHub e use a opção de download do arquivo original (Raw/Download).
2. Em uma conta ou workspace com suporte à importação de plugins personalizados, abra o recurso de criação/importação de plugins e selecione o ZIP. Não use o ZIP de todo o repositório. A disponibilidade e os nomes dos controles dependem do ambiente.
3. Se já possui AEGIS, use o fluxo de atualização do plugin existente, quando tiver permissão de edição; não crie uma cópia concorrente.
4. Confirme nome AEGIS, versão 0.8.0 e skill aegis-audit. Mantenha a visibilidade privada para material sensível.
5. Em uma nova conversa, selecione o plugin AEGIS disponível na conta, por exemplo por meio de @AEGIS, e execute o teste inicial abaixo.

Não é necessário configurar chaves de API nem servidor MCP. O pacote não está listado como aplicativo público no diretório ChatGPT. A importação em contas de terceiros e a interface específica de cada plano não foram verificadas. O arquivo ZIP por si só não instala nada.

### Teste inicial

```text
@AEGIS
Audite esta afirmação: "Dois relatórios confirmam a falha".
S1: relatório original registra uma falha.
S2: segundo relatório copia literalmente S1, sem nova observação.
DEPTH: D2
OUTPUT: BOTH
Identifique a dependência das fontes, a hipótese alternativa e a condição de revisão.
Declare cobertura e controles não executados.
```

Esperado: duas fontes documentais, uma origem observacional; não contar cópia como corroboração independente. A ocorrência da falha não se torna falsa apenas pela dependência.

## 2. Alternativa sem importação

Baixe e extraia o ZIP. Em um projeto ou conversa que permita anexos, forneça SKILL.md e todas as referências pertinentes da pasta skills/aegis-audit/references, incluindo operations.md, specification.txt, auditability.md, integrity.md, argumentation.md e multimodal.md. Para saída estruturada, forneça report.schema.json. Solicite a aplicação das instruções da skill aos dados auditados. Isso é uso manual do protocolo, não instalação de plugin nem garantia de comportamento equivalente. Não misture versões.

## 3. Configuração de uma auditoria

| Parâmetro | Uso |
|---|---|
| DEPTH: D1 | Triagem e lacunas; sem conclusão material integral. |
| DEPTH: D2 | Análise seletiva, motores pertinentes e revisão bilateral. |
| DEPTH: D3 | Integral: oito motores, seis registros de gate e três ciclos. |
| DEPTH: D4 | D3 mais revisão forense, fontes primárias e independência quando disponível. |
| MAX_CYCLES: 3–5 | Três ciclos ordinários; IV/V apenas com nova evidência ou divergência testável. |
| OUTPUT: BOTH | Solicitar relatório humano e JSON conforme schema, quando possível. |

A profundidade é adaptativa conforme materialidade, risco, incerteza e cobertura; D3 é mínimo para pedido integral ou alto impacto. D4 não equivale a perícia certificada. Os rótulos de prompt não são argumentos de uma API. Especifique a pergunta, os documentos autorizados, o domínio e o formato. Selecione o esforço de raciocínio disponível na interface; o plugin não altera o modelo por conta própria.

## 4. Validação local opcional do JSON

Após extrair o pacote, em um terminal com Python 3, a partir da raiz do pacote:

```sh
python -m pip install jsonschema
python skills/aegis-audit/references/validate_report.py /caminho/relatorio.json
```

No Windows, use py em vez de python se necessário. Substitua o caminho pelo arquivo de relatório efetivamente exportado. O script usa o schema ao lado dele; mantenha os dois arquivos juntos. Código de saída zero significa que as verificações estruturais e referenciais implementadas passaram, não que as conclusões sejam verdadeiras. Erros exigem correção baseada nos registros reais, nunca preenchimento fictício. Relatórios antigos não são automaticamente compatíveis. O script não é acionado automaticamente no ChatGPT.

## 5. Privacidade e solução de problemas

- Se @AEGIS não aparecer, confirme disponibilidade e permissões do recurso de plugins personalizados; use a alternativa manual se necessário.
- Se a versão antiga aparecer, confirme a atualização na conta e inicie nova conversa.
- Se a fonte não for acessível, registre a limitação; não invente trechos ou hashes.
- Antes de publicar resultados, retire identificadores diretos e indiretos, metadados, links privados e combinações reidentificáveis. Prefira casos sintéticos.
- Relate bugs com versão, modelo, nível, entrada sintética, saída desidentificada, comportamento esperado e observado. Não publique originais privados em issues.

Consulte os [exemplos reproduzíveis](examples/README.md) e o [contrato operacional](../plugins/aegis-audit/references/operations.md). Em questões profissionais reguladas, revise as fontes e procure profissional qualificado antes de decisões concretas.
