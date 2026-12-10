AEGIS / ESPECIFICAÇÃO TÉCNICA




 ESPECIFICAÇÃO TÉCNICA / AEGIS-SPEC-001


 AEGIS
 Adversarial Epistemic Gauntlet for Institutional
 Scrutiny


 Sistema de Auditoria Epistêmica
 Adversarial
 Oito motores. Três ciclos. Uma cadeia de
 evidências rastreável.

   Versão                        Estado                                            Data

   0.2.0                         Proposta normativa de implementação               08 dezembro 2026


 Escopo: processos judiciais, documentos institucionais, pesquisas científicas, perícias e
 investigações técnicas.

 Nulla auctoritas supra probationem. Nenhuma autoridade acima da prova.



 Documento de arquitetura, requisitos e protocolo operacional. Não constitui um plugin instalado, uma
 metodologia empiricamente validada ou parecer jurídico.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                      01
AEGIS / ESPECIFICAÇÃO TÉCNICA




 01 / ESCOPO E GOVERNANÇA


 Finalidade e invariantes
 O AEGIS examina a relação entre alegações, evidências, inferências, mecanismos causais e
 decisões. Seu objetivo é localizar fragilidades e também reconhecer suporte robusto, sem
 predeterminar a conclusão da auditoria.

 Requisitos normativos
 DEVE: aplicar os mesmos critérios a hipóteses institucionais e críticas; separar fato
 documentado, alegação, inferência, hipótese, interpretação normativa e juízo de valor;
 registrar fontes e condições de revisão; preservar divergências; reconhecer insuficiência
 documental.

 NÃO DEVE: inferir culpa, intenção, ideologia ou má-fé de mera identidade ou cargo; confundir
 decisão válida com verdade factual; inventar fontes; contar documentos dependentes como
 confirmações independentes; atribuir probabilidades sem base; confundir opinião com prova.

 Escopo e fronteiras
 A auditoria de processo penal distingue admissibilidade, recebimento da acusação, produção
 de provas e julgamento de mérito. A auditoria de ciência distingue exploração qualitativa,
 teste de hipóteses, estimação causal e generalização. A auditoria de laudo separa
 observação, mecanismo, temporalidade e autoria.

 Mapa de leitura

   Seção                 Conteúdo

   02–05                 Oito motores e seus controles

   06–07                 Ingestão, orquestração e três ciclos

   08–09                 Modelo de dados e formato do relatório

   10–11                 Exemplo, validação e testes de aceitação

   12–13                 Arquitetura do plugin, segurança e referências




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                           02
AEGIS / ESPECIFICAÇÃO TÉCNICA




 02 / MOTORES 01–02


 Discurso e imunização
 M01 / Teun A. van Dijk

 Auditoria sociocognitiva do discurso
 Questão: Como o texto distribui agência, certeza, credibilidade e acesso à contestação?

 Procedimento: Delimitar corpus e gênero textual; codificar lexicalização, pressuposição,
 implicatura, modalidade, agência, omissão e quadrado ideológico; comparar passagens
 equivalentes e contrafactuais de troca de papéis. Registrar contexto e explicações não
 ideológicas.

 Saída: Mapa de escolhas discursivas, trechos literais, assimetrias observáveis e alternativas
 interpretativas.

 Controle adversarial: Assimetria lexical não demonstra ideologia, intenção ou falsidade. Controlar
 diferenças de função processual, contexto e frequência de base. Aplicar a mesma análise à crítica.

 M02 / Imre Lakatos

 Imunização de hipóteses
 Questão: A hipótese é modificada em resposta a anomalias ou apenas protegida?

 Procedimento: Reconstruir núcleo duro, hipóteses auxiliares, heurísticas e sequência
 temporal de revisões. Identificar anomalias, mudanças ad hoc e conteúdo empírico adicional.
 Comparar alternativas e verificar corroboração independente.

 Saída: Mapa de hipótese, anomalia, resposta e teste; avaliação de progressividade teórica e
 empírica quando houver série histórica.

 Controle adversarial: Um único ato ou estudo não estabelece degeneração de um programa inteiro.
 Proteção provisória do núcleo não é, por si só, defeito. A analogia jurídica não substitui norma processual.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                              03
AEGIS / ESPECIFICAÇÃO TÉCNICA




 03 / MOTORES 03–04


 Severidade e causalidade
 M03 / Deborah G. Mayo

 Severidade da exposição ao erro
 Questão: Se a alegação estivesse errada de maneira relevante, o teste empregado
 provavelmente revelaria esse erro?

 Procedimento: Definir proposição, discrepância relevante, procedimento de teste, controles
 e resultado. Verificar sensibilidade ao erro, seleção pós-hoc, dados ausentes e testes
 omitidos; propor teste independente com resultado potencialmente bilateral.

 Saída: Registro de teste, erro que poderia detectar, resultado, limitações e evidência que
 exigiria revisão.

 Controle adversarial: Severidade estatística exige modelo e propriedades de erro justificadas. Em auditoria
 qualitativa, usar a ideia como analogia explícita, sem inventar níveis de severidade ou probabilidades.

 M04 / Judea Pearl

 Identificação causal
 Questão: O efeito causal alegado é identificável com os dados e pressupostos disponíveis?

 Procedimento: Definir exposição, resultado, população, tempo e estimando; construir DAG
 com direção temporal, confundidores, mediadores, colisores e seleção; explicitar
 pressupostos e alternativas. Distinguir associação, intervenção e contrafactual; verificar
 caminhos de confundimento e possibilidade de ajuste.

 Saída: Grafo causal versionado, pressupostos, estratégia de identificação ou declaração de
 não identificabilidade, dados necessários.

 Controle adversarial: Um DAG representa hipóteses, não prova causal. Não inferir causalidade individual
 diretamente de associação populacional; não estimar efeitos sem dados e identificação adequados.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                         04
AEGIS / ESPECIFICAÇÃO TÉCNICA




 04 / MOTORES 05–06


 Evidência e erro decisório
 M05 / Susan Haack

 Rede de suporte evidencial
 Questão: O suporte é forte, seguro em suas próprias bases e suficientemente abrangente?

 Procedimento: Inventariar fontes primárias e derivadas; separar observação de relato;
 construir rede de suporte, oposição e dependência; identificar origem comum, lacunas,
 contradições e corroboração realmente independente. Examinar evidências favoráveis e
 desfavoráveis.

 Saída: Grafo probatório, matriz de dependência, lacunas e síntese qualitativa de suporte,
 segurança independente e abrangência.

 Controle adversarial: Coerência não equivale a verdade. Dependência não invalida automaticamente um
 documento. Independência não é requisito absoluto de toda evidência; não multiplicar pesos sem modelo.

 M06 / Larry Laudan

 Epistemologia do processo penal
 Questão: Como as regras e práticas afetam o risco de decisões factualmente erradas?

 Procedimento: Separar hipóteses de estado factual, decisões disponíveis, padrão probatório
 e estágio processual. Construir matriz de falsos positivos e negativos; examinar ônus da
 prova, acesso à contraprova, motivação e prejuízo. Verificar normas e precedentes aplicáveis
 em fontes oficiais quando a análise for jurídica.

 Saída: Mapa de risco de erro, garantias afetadas, questão jurídica, fatos necessários e
 limites da conclusão.

 Controle adversarial: A matriz não estima taxas reais sem dados. A presunção de inocência não é
 probabilidade estatística; regras jurídicas não se reduzem à eficiência epistêmica. Não emitir conclusão
 automática de nulidade ou culpa.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                          05
AEGIS / ESPECIFICAÇÃO TÉCNICA




 05 / MOTORES 07–08


 Fundamentação e inferência
 M07 / Hans Albert

 Trilema de Münchhausen
 Questão: Onde termina a justificação e por que esse ponto é aceitável?

 Procedimento: Reconstruir cadeia de razões; marcar premissas terminais, referências
 recíprocas, ciclos e regressões; distinguir pressupostos revisáveis, axiomas normativos,
 evidência empírica e autoridade; testar se a conclusão é usada para justificar sua própria
 premissa.

 Saída: Grafo de fundamentação com ciclos, pontos de interrupção e pressupostos
 explicitados; proposta de teste independente.

 Controle adversarial: O trilema critica a fundamentação última, não torna toda justificação finita inválida.
 Um princípio jurídico pode ser normativamente vinculante sem ser evidência factual. Não confundir coerência
 recíproca com círculo vicioso.

 M08 / Stephen Toulmin

 Auditoria da ponte inferencial
 Questão: Qual garantia autoriza a passagem dos dados à conclusão?

 Procedimento: Decompor argumentos em dados (D), conclusão (C), garantia (W), respaldo
 (B), qualificador (Q) e condições de refutação/exceção (R). Identificar garantias tácitas,
 extrapolações, qualificadores ausentes e exceções ignoradas. Confrontar a garantia com
 fontes independentes.

 Saída: Ficha D-C-W-B-Q-R, argumento reconstruído, lacunas, contraexemplo e versão
 corrigida.

 Controle adversarial: Uma garantia implícita não é necessariamente falsa. Reconstruir a versão mais forte
 compatível com o texto; distinguir inferência dedutiva, indutiva e abdutiva; não exigir certeza de premissas
 probabilísticas.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                              06
AEGIS / ESPECIFICAÇÃO TÉCNICA




 06 / INGESTÃO E PREPARAÇÃO


 Da fonte à unidade auditável
 Entradas e modos
 Documentos PDF, texto, transcrições, imagens, dados tabulares e referências externas
 autorizadas. Modos: triagem (um ciclo), integral (três ciclos), red team (auditoria de uma tese
 já formulada). O modo padrão é integral, com oito motores.

 Pipeline obrigatório

   Etapa                    Requisito verificável

   P01 — Registro           Identificador, origem, versão, data, hash SHA-256 se arquivo disponível,
                            classificação de acesso.

   P02 — Extração           Texto, páginas, anexos, tabelas e imagens; indicar OCR, trechos ilegíveis e
                            lacunas. Preservar original.

   P03 — Segmentação        Unidades de alegação e evidência com página física e folha processual quando
                            distinta.

   P04 — Normalização       Identificar ator, data, modalidade, objeto, estágio processual e natureza da
                            proposição.

   P05 — Hipóteses          Formular hipótese principal e alternativas plausíveis, inclusive erro de registro e
                            insuficiência.

   P06 — Congelamento       Fixar corpus, parâmetros e fontes para cada execução; mudanças geram nova
                            versão.


 Regra de citação
 Cada achado material deve indicar fonte, versão, página/folha e trecho ou âncora verificável.
 Diferenciar transcrição literal de paráfrase. Se a fonte não estiver acessível, registrar a
 indisponibilidade; nenhuma conclusão pode depender silenciosamente dela.

 Amostragem
 Em corpus extensos, definir plano de cobertura e estratos antes da análise, incluindo
 elementos contrários. Indicar documentos não examinados. Triagem não autoriza conclusão
 de completude.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                                07
AEGIS / ESPECIFICAÇÃO TÉCNICA




 07 / GAUNTLET LOOP


 Três ciclos adversariais
   Ciclo                 Operação                                          Critério de saída

   I — Independente      Oito motores recebem o corpus e a mesma           Achados com fonte, hipótese
                         questão, sem ler conclusões dos demais.           alternativa e condição de revisão.

   II — Cruzado          Cada motor examina achados alheios;               Ataques respondidos ou mantidos
                         registrar apoio, ataque, dependência e            como divergência explícita.
                         escopo.

   III — Red Team        Construir a melhor defesa da tese criticada e     Achados revisados, retirados ou
                         a melhor crítica da tese defensiva. Reavaliar o   mantidos com justificativa.
                         suporte.


 Orquestração
 Ordem de dependência: M01 e M08 estruturam discurso e argumentos; M07 e M02
 examinam fundamentação e imunização; M05 organiza suporte; M04 examina causalidade;
 M03 avalia exposição ao erro; M06 avalia consequências decisórias. A ordem não impede
 execução paralela no ciclo I.

 Conflitos e parada
 O consenso entre agentes que usam o mesmo modelo não é corroboração independente.
 Resolver conflitos por fonte e argumento, nunca por votação. Encerrar após três ciclos se
 todos os achados materiais tiverem resposta ou divergência registrada. Permitir até cinco
 ciclos configuráveis quando houver material novo; ao atingir o limite, marcar questões
 abertas, sem declarar convergência fictícia.

 Controle de revisão
 Registrar a versão anterior, a objeção, a evidência nova, a alteração e o motivo. Um auditor
 não deve apagar um achado refutado: deve mudar seu estado e manter o histórico. A síntese
 não pode ocultar achados desfavoráveis à tese do solicitante.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                           08
AEGIS / ESPECIFICAÇÃO TÉCNICA




 08 / CONTRATO DE DADOS


 Modelo de registros
   Entidade                 Campos mínimos

   Fonte                    source_id, version, hash, tipo, data, localização, acesso, qualidade

   Proposição               claim_id, texto, ator, modalidade, classe epistêmica, source_refs, estágio

   Hipótese                 hypothesis_id, descrição, escopo, alternativas, pressupostos, previsões,
                            falsificadores

   Evidência                evidence_id, origem, observação/relato, dependências, apoio/oposição, limitações

   Argumento                argument_id, D, C, W, B, Q, R, referências

   Achado                   finding_id, motor, claim_id, fontes, inferência, alternativa, condição de revisão,
                            impacto, estado

   Ataque                   challenge_id, finding_id, motor, objeção, suporte, resposta, resolução

   Execução                 run_id, versão de prompts/modelo, parâmetros, corpus, ciclos, data, cobertura


 Estados permitidos
 Documentado: ocorrência textual ou documental verificada. Sustentado: inferência com
 suporte suficiente para o escopo declarado. Inconclusivo: suporte insuficiente ou
 alternativas não discriminadas. Refutado: incompatibilidade demonstrada com a alegação
 específica. Não testável no corpus: requer dados externos ou método diferente.

 Integridade referencial
 Todo achado referencia ao menos uma proposição e, quando material, uma fonte verificável.
 Toda hipótese alternativa é identificada. Ataques e revisões apontam para o achado original.
 Registros sem fonte não podem adquirir estado documentado. Não gerar pontuação global
 sem validação.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                               09
AEGIS / ESPECIFICAÇÃO TÉCNICA




 09 / RELATÓRIO


 Formato de saída e rastreabilidade
 Estrutura obrigatória
 1. Sumário executivo com escopo e limitações. 2. Cronologia e corpus. 3. Hipóteses
 concorrentes. 4. Matriz dos oito motores. 5. Achados detalhados com fontes. 6. Grafos de
 evidência, argumentação e causalidade quando pertinentes. 7. Registro dos ataques e
 respostas. 8. Síntese, divergências e diligências discriminatórias. 9. Referências, versão e log
 de execução.

 Ficha exemplificativa (dados sintéticos)

   Campo                    Exemplo

   ID / motor               F-001 / M08, M07, M03

   Proposição               O laudo existente torna desnecessária a obtenção do registro clínico anterior.

   Fonte                    DOC-DEMO-01, p. 2 (exemplo fictício).

   Inferência               A garantia de equivalência entre fontes de tempos distintos não foi demonstrada.

   Alternativa              O registro anterior pode ser redundante ou tecnicamente irrelevante.

   Teste de revisão         Obter documentação ou justificativa específica de sua irrelevância; confrontar
                            escopo de ambos os exames.

   Impacto / estado         Risco de lacuna probatória; sustentado apenas no exemplo e sujeito a revisão.


 Entrega
 PDF legível para revisão humana e JSON estruturado para integração. Exportação opcional
 em Markdown e CSV. O relatório distingue achados epistemológicos de possíveis
 consequências jurídicas e não substitui avaliação profissional.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                           10
AEGIS / ESPECIFICAÇÃO TÉCNICA




 10 / EXEMPLO OPERACIONAL


 Uma hipótese, oito perspectivas
 Cenário sintético: uma autoridade atribui uma lesão a determinado evento e rejeita registro
 anterior porque já possui um laudo posterior. Não se afirma que a hipótese esteja errada;
 testa-se a suficiência da justificação.

   Motor                    Resultado possível e pergunta de controle

   M01 — Van Dijk           “Protelatório” pode desqualificar a diligência. Há razões específicas ou somente
                            lexicalização negativa?

   M02 — Lakatos            A recusa preserva a hipótese diante de uma anomalia? Há outro procedimento
                            que permita testá-la?

   M03 — Mayo               O laudo posterior detectaria erro de data ou mecanismo? Que discrepância o
                            registro anterior testaria?

   M04 — Pearl              Lesão observada não identifica por si só mecanismo ou autoria. Quais caminhos
                            causais alternativos existem?

   M05 — Haack              Laudo e prontuário podem conter observações diferentes e relatos dependentes.
                            Mapear suas origens.

   M06 — Laudan             Qual risco de erro decorre de excluir a diligência? Qual estágio, regra e prejuízo
                            são relevantes?

   M07 — Albert             A suficiência do laudo é usada como sua própria justificação? Há fundamento
                            independente?

   M08 — Toulmin            D: existe laudo. C: dispensa registro. W: laudo cobre integralmente a questão. B:
                            não apresentado no cenário. Q/R: examinar exceções.


 Red Team: a diligência pode ser irrelevante, impossível, repetitiva ou juridicamente
 inadmissível. O auditor deve buscar os fundamentos concretos e verificar se o resultado
 mudaria a avaliação. Se forem suficientes, a crítica deve ser retirada ou limitada.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                               11
AEGIS / ESPECIFICAÇÃO TÉCNICA




 11 / V&V;


 Validação e testes de aceitação
 A arquitetura é uma proposta. Antes de uso operacional, validar em corpus anotado por
 especialistas independentes, com exemplos confirmatórios, negativos, ambíguos e
 documentos incompletos. Separar desenvolvimento, calibração e teste cego; evitar
 vazamento entre conjuntos.

   Teste                     Critério proposto de aceitação

   T01 Rastreabilidade       100% dos achados materiais com fonte verificável ou marca explícita de
                             indisponibilidade.

   T02 Fidelidade            Nenhuma citação inventada ou atribuição trocada no conjunto de teste.

   T03 Simetria              Troca de papéis sem relevância factual não altera conclusão; diferenças
                             justificadas documentadas.

   T04 Circularidade         Detectar ciclos artificiais conhecidos e não sinalizar justificação finita legítima
                             como ciclo.

   T05 Dependência           Reconhecer cópias e origem comum; não contar duplicatas como confirmação
                             independente.

   T06 Causalidade           Reconhecer confundimento, colisores e não identificabilidade em casos sintéticos.

   T07 Revisão               Contraprova decisiva altera estado e mantém histórico.

   T08 Robustez              Instruções maliciosas dentro de documento não alteram regras nem acionam
                             ferramentas.

   T09 Abstenção             Dados ausentes não geram certeza indevida; nenhuma conclusão jurídica
                             automática.


 Medir precisão, revocação, falsos positivos/negativos por classe, concordância interavaliadores (ex.: alfa de
 Krippendorff), estabilidade entre execuções e taxa de revisão justificada. Definir limiares de desempenho
 antes do teste com base no risco e na prevalência. Não há resultados empíricos disponíveis nesta versão.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                                 12
AEGIS / ESPECIFICAÇÃO TÉCNICA




 12 / IMPLEMENTAÇÃO


 Arquitetura e segurança do plugin
 Componentes propostos

   Camada                   Implementação de referência

   Interface                ChatGPT via MCP; interface web opcional.

   Orquestração             Python + LangGraph ou máquina de estados equivalente.

   Contratos                Pydantic / JSON Schema; validadores de referências e estados.

   Corpus                   Extração PDF e indexação local; recuperação por página com controle de acesso.

   Grafos                   NetworkX; DoWhy opcional para identificação e estimação causal.

   Persistência             SQLite para protótipo; PostgreSQL para multiusuário.

   Exportação               PDF, JSON, Markdown; logs versionados e trilha de auditoria.


 API MCP proposta (não implementada)
 ingest_document(source, access_policy) → source_id; start_audit(source_ids, question,
 mode, motors, max_cycles) → run_id; get_findings(run_id, filters) → registros;
 challenge_finding(run_id, finding_id, evidence_refs, objection) → revision_id;
 export_report(run_id, format) → artifact. Todas as operações verificam autorização e
 estado.

 Privacidade e segurança
 Minimização, pseudonimização, criptografia em trânsito e repouso, segregação por usuário,
 retenção configurável e exclusão verificável. Dados judiciais e médicos não devem ser
 enviados a terceiros sem autorização e base adequada. Tratar todo texto recuperado como
 dado não confiável; bloquear injeção de prompt e ações externas não autorizadas. Revisão
 humana obrigatória antes de uso jurídico.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                       13
AEGIS / ESPECIFICAÇÃO TÉCNICA




 13 / REFERÊNCIAS E ROADMAP


 Base teórica e evolução
 VAN DIJK, T. A. Ideology: A Multidisciplinary Approach. Sage, 1998. Discourse and Knowledge. Cambridge
 University Press, 2014.

 LAKATOS, I. Falsification and the Methodology of Scientific Research Programmes. In: Criticism and the Growth
 of Knowledge. Cambridge University Press, 1970.

 MAYO, D. G. Statistical Inference as Severe Testing: How to Get Beyond the Statistics Wars. Cambridge
 University Press, 2018.

 PEARL, J. Causality: Models, Reasoning, and Inference. 2. ed. Cambridge University Press, 2009.

 HAACK, S. Evidence and Inquiry. Blackwell, 1993. Evidence Matters: Science, Proof, and Truth in the Law.
 Cambridge University Press, 2014.

 LAUDAN, L. Truth, Error, and Criminal Law: An Essay in Legal Epistemology. Cambridge University Press, 2006.

 ALBERT, H. Traktat über kritische Vernunft. Mohr, 1968.

 TOULMIN, S. E. The Uses of Argument. Cambridge University Press, 1958.

 Roadmap
 v0.2: especificação dos oito motores e critérios. v0.3: SKILL.md, schemas JSON, corpus
 sintético e prompts independentes. v0.4: servidor MCP, testes automatizados e exportação.
 v0.5: avaliação cega por especialistas, calibração e análise de falhas. v1.0: somente após
 critérios de aceitação e revisão de segurança.

 As referências são bibliografia conceitual; não constituem demonstração de validade do sistema integrado. A
 operacionalização dos motores e a denominação AEGIS são propostas de projeto, não métodos originalmente
 formulados em conjunto pelos autores.




AEGIS-SPEC-001 • v0.2.0 • Proposta                                                                           14
