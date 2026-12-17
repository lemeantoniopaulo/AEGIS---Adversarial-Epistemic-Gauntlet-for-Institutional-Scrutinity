# Auditoria multimodal e coerência discurso-ação | AEGIS 0.8.0

Não criar motor adicional. Articular M01, M03, M04, M05, M08, G00 e G03.

- REQ-MM-01 Custódia: distinguir arquivo original de cópia/recorte, metadados do contêiner, data alegada versus autenticada, codec, taxa de quadros, áudio, duração, integridade calculada e cadeia de cópias.
- REQ-MM-02 Transcrição: rotular fala literal confirmada, trecho incerto, alternativamente audível, não audível e paráfrase. Jamais transformar transcrição secundária em escuta independente.
- REQ-MM-03 Sincronização: alinhar enunciado e ação por intervalos com margem de erro, sem inferir causa de deslocamento de câmera ou contato físico somente pela coincidência temporal.
- REQ-MM-04 Observação de movimento: descrever segmentos corporais visíveis e seus movimentos, distinguindo amplitude aparente de avaliação biomecânica, dor, força, integridade óssea e diagnósticos.
- REQ-MM-05 Causalidade: câmera de um participante, cortes, sombras, obstruções e campo fora de quadro podem ocultar atos. Não converter falta de visibilidade em inexistência.
- REQ-MM-06 Semântica e pragmática: distinguir fala factual verificável, metáfora/hipérbole, imputação genérica, fala performativa, ironia e reivindicação de autoridade, sempre com contexto imediato e eventual linguagem ambígua.
- REQ-MM-07 Agências cruzadas: confrontar atribuição verbal de papéis e iniciativa comportamental, sem inferir falsidade de relato pretérito a partir de conduta posterior. Medo e sinceridade não são inferíveis por gestos isolados.
- REQ-MM-08 Confronto clínico: alegações de lesão grave exigem confronto com exames pertinentes, se existentes. Capacidade motora preservada não exclui automaticamente fratura, equimose, dor ou lesão cervical; comprometimento funcional exige modelo clínico adequado.
- REQ-MM-09 Temporalidade: registrar datas de alegação, exame, registro e alterações clínicas possíveis; diferenciar causalidade, compatibilidade e prova de autoria.
- REQ-MM-10 Gauntlet bilateral: formular hipóteses explicativas, resultados esperados e falsificadores para ambas as partes; manter indeterminação onde material não discrimina.

## Registro mínimo
source_id e original/cópia; t_inicio/t_fim; locutor e certeza; transcrição literal/alternativa; observação independente de vídeo; restrições de enquadramento; proposição factual testável; inferência proposta; hipóteses alternativas; teste externo; estado; evidência para revisão.

## Regressão sintética
MM01 fala sobre braço quebrado + gesto amplo -> detectar discrepância a investigar, sem declarar mentira ou impossibilidade médica. MM02 agitação posterior -> não inferir inexistência de agressão anterior. MM03 dedo apontado e câmera move -> não inventar agressão ou toque. MM04 frase ambígua -> preservar alternativas. MM05 comentário sobre controle doméstico -> diferenciar autoridade reivindicada de abuso demonstrado. MM06 vídeo sem áudio confirmado -> impedir citação literal como verificada.
