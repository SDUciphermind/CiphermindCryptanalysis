"""Regenerate tabulated manuscript values and the machine-readable summary."""
import json
from recompute_summary import ROOT, records


def build():
    d = records()
    (ROOT/'data/results.json').write_text(json.dumps(d, indent=2)+'\n')
    lines = ['# MQ parameter comparisons', '',
        'All values are base-two logarithms. Groebner columns use gate equivalents at '
        '$\\omega=2.81$, with $2(\\log_2 q)^2+\\log_2 q$ gate equivalents per field operation. '
        'Lower evaluates the same route and guess count using the lower column-width bounds.', '',
        'WXL retains the specifications\' cost conventions and total guesses. UOV PWXL uses '
        'the RAM gate-count model and already includes the same arithmetic conversion as F4. '
        'For uov-Ip the matrix-estimate gap is 9.95 exponent bits; MEM-2D overhead is separate '
        '(see [cost comparison](complexity_breakdown.md)). HybridF5 shares the outer enumeration with F4 but optimizes its '
        'internal guesses separately. Partitioned estimates include the auxiliary '
        'and terminal multiplicities.', '',
        '| Parameter set $(q,n_0,s_0)$ | WXL (guesses; source units) | HybridF5 | F4 Lower / Upper | Outer $k$ |',
        '| --- | ---: | ---: | ---: | ---: |']
    for r in d['applications']:
        lines.append(f"| {r['name']} $({r['q']},{r['n']},{r['equations']})$ | {r['wxl']:g} ({r['wxl_guesses']}) | {r['hybrid_f5']:.2f} | {r['f4_lower']:.2f} / {r['f4_upper']:.2f} | {r['outer_guesses']} |")
    lines += ['', 'Sources: [UOV table](../sources/paper/application_uov.tex), '
              '[other schemes](../sources/paper/application_other.tex), '
              '[model and partitions](../sources/paper/app_application_survey.tex). '
              'The MQOM rows above use round-three parameters.', '']
    (ROOT/'tables/parameter_comparison.md').write_text('\n'.join(lines))
    lines = ['# Finite-field experiments', '',
        'For each dimension, 1,024 independent uniform square homogeneous quadratic systems '
        'over $\\mathbb F_{256}$ were tested for regularity, almost-revlex initial ideal '
        'and all square prefix profiles. Passing statistics are medians over the first '
        '16 passing runs; failing statistics are maxima over all failing runs. '
        'Operation counts below are base-two logarithms.', '',
        '| $m$ | Passing / 1024 (%) | Peak columns: passing / failing / budget | Field ops: passing / failing / model |',
        '| ---: | ---: | ---: | ---: |']
    for r in d['experiments']:
        lines.append(f"| {r['m']} | {r['passing']} ({100*r['passing']/1024:.2f}%) | {r['passing_peak']} / {r['failing_peak']} / {r['bound_peak']} | {r['passing_ops']:.2f} / {r['failing_ops']:.2f} / {r['model_ops']:.2f} |")
    lines += ['', '| Experiment | Scale | Observation |', '| --- | --- | --- |',
        '| Transverse Thomae--Wolf reductions | 4,096 trials at uov-Ip parameters | All vinegar projections had rank 44 |',
        '| Engine widths (msolve 0.9.5, one thread) | 48 systems; 248 pair rounds | Every pair-round width within both bounds |',
        '| Lower-degree tails | 24 affine systems over GF(257), 2--5 variables | All 426 nonzero discarded tails reduced to zero |',
        '| Learning and replay | 3 planted square systems over GF(17), 11 variables | Same reduced grevlex basis; direct / two-stage median cost ratio 7.19 |',
        '| One-variable enumeration | 6 planted systems over GF(17), 10--11 variables | Same field points; mean basis-work ratios 1.090 and 1.222 |', '',
        'At $m=44$, the degree-wise pivot model predicts 84.18% joint structural validity '
        'conditional on transversality.', '',
        'Sources: [finite-field experiments](../sources/paper/06_experiments.tex) and '
        '[experimental appendix](../sources/paper/app_experiments.tex).', '']
    (ROOT/'tables/experimental_validation.md').write_text('\n'.join(lines))


if __name__ == '__main__':
    build()
