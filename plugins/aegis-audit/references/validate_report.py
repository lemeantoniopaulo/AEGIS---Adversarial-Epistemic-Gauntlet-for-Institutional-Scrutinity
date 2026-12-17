"""Validação estrutural e referencial; não certifica verdade ou qualidade do conteúdo."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).with_name('report.schema.json')
GATES = {'G00', 'G01', 'G01-I', 'G02', 'G03'}

def validate(report):
    schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
    errors = [f'{list(e.absolute_path)}: {e.message}' for e in Draft202012Validator(schema).iter_errors(report)]
    if errors:
        return errors
    def require(ok, message):
        if not ok:
            errors.append(message)
    def ids(name):
        values = [x['id'] for x in report[name]]
        require(len(values) == len(set(values)), f'{name}: ID repetido')
        return set(values)
    sources, claims, hypotheses, findings, attacks = map(ids, ('sources','claims','hypotheses','findings','attacks'))
    require('RUN' not in claims, 'RUN é reservado para G04')
    def refs(values, known, label):
        for v in values:
            require(v in known, f'{label}: referência órfã {v}')
    for x in report['claims']:
        refs(x['source_ids'], sources, 'claims.source_ids')
    for x in report['findings']:
        refs([x['claim_id']], claims, 'findings.claim_id')
        refs(x['sources'], sources, 'findings.sources')
        refs(x['hypothesis_ids'], hypotheses, 'findings.hypothesis_ids')
    for x in report['attacks']:
        refs([x['target']], findings, 'attacks.target')
    for x in report['revisions']:
        refs([x['target']], findings | attacks, 'revisions.target')
    for name in ('negative_inventory','inference_chains','source_integrity','argumentation','multimodal'):
        for x in report[name]:
            refs([x['claim_id']], claims, name+'.claim_id')
            if 'source_id' in x: refs([x['source_id']], sources, name+'.source_id')
            if 'source_ids' in x: refs(x['source_ids'], sources, name+'.source_ids')
            if 'hypothesis_id' in x: refs([x['hypothesis_id']], hypotheses, name+'.hypothesis_id')
    for x in report['multimodal']:
        a,b=x['start_seconds'],x['end_seconds']
        require(a is None or b is None or a<=b,'multimodal: intervalo invertido')
    pairs=[(x['claim_id'],x['id']) for x in report['gates']]
    require(len(pairs)==len(set(pairs)), 'gates: par repetido')
    for c,g in pairs:
        require(c in claims or (c=='RUN' and g=='G04'), f'gates: claim_id inválido {c}/{g}')
    for c in claims:
        require(all((c,g) in pairs for g in GATES), f'gates: controles ausentes para {c}')
        require((c,'G04') in pairs or ('RUN','G04') in pairs, f'gates: G04 ausente para {c}')
    coverage=[x['source_id'] for x in report['coverage_detail']]
    require(len(coverage)==len(set(coverage)), 'coverage_detail: fonte repetida')
    require(set(coverage)==sources, 'coverage_detail: cobertura não corresponde ao inventário')
    for x in report['coverage_detail']: refs(x['claim_ids'], claims, 'coverage_detail.claim_ids')
    require(report['cycles_completed']<=report['execution']['max_cycles'], 'cycles_completed excede max_cycles')
    if sources and not report['source_integrity']:
        require(bool(report['limitations']), 'source_integrity vazio sem limitação registrada')
    return errors

if __name__ == '__main__':
    errors=validate(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')))
    print('\n'.join(errors) if errors else 'OK: estrutura e referências; conteúdo não certificado.')
    sys.exit(bool(errors))
