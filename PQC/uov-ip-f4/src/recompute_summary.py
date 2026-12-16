"""Extract manuscript tables and recompute presentation-level arithmetic.

This is not the F4 estimator or a solver. Python standard library only.
"""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / 'sources' / 'paper'


def records():
    applications = []
    for name in ('application_uov.tex', 'application_other.tex'):
        for line in (PAPER / name).read_text().splitlines():
            if not re.match(r'^(uov-|QR-UOV |MQOM |MAYO\d|SNOVA )', line):
                continue
            cells = [x.strip() for x in line.split('&')]
            parameters = list(map(int, re.search(r'\((\d+),(\d+),(\d+)\)', cells[1]).groups()))
            values = [float(re.match(r'[\d.]+', cell).group()) for cell in cells[2:]]
            applications.append(dict(name=cells[0], q=parameters[0], n=parameters[1],
                equations=parameters[2], wxl=values[0], wxl_guesses=int(values[1]),
                hybrid_f5=values[2], f4_lower=values[3], f4_upper=values[4],
                outer_guesses=int(values[5]), source=name))
    experiments = []
    text = (PAPER / '06_experiments.tex').read_text()
    for line in text.splitlines():
        if not re.match(r'^\d+ & \d+/1024', line):
            continue
        cells = [x.strip() for x in line.split('&')]
        experiments.append(dict(m=int(cells[0]), trials=1024,
            passing=int(cells[1].split('/')[0]),
            passing_peak=int(cells[2]), failing_peak=int(cells[3]), bound_peak=int(cells[4]),
            passing_ops=float(re.search(r'2\^\{([\d.]+)\}', cells[5])[1]),
            failing_ops=float(re.search(r'2\^\{([\d.]+)\}', cells[6])[1]),
            model_ops=float(re.search(r'2\^\{([\d.]+)\}', cells[7])[1])))
    trace = []
    text = (PAPER / '07_applications.tex').read_text()
    for line in text.splitlines():
        if not re.match(r'^(Direct affine F4|One guess, separate|\\textbf\{Learning|\\quad Homogeneous|\\quad Affine replay)', line):
            continue
        cells = line.split('&')
        label = re.sub(r'\\textbf\{([^}]+)\}', r'\1', cells[0]).replace('\\quad ', '').strip()
        nums = [float(re.search(r'[\d.]+', c)[0]) for c in cells[1:]]
        trace.append(dict(name=label, field_ops=nums[0], peak_degree=int(nums[1]),
            peak_rows=nums[2], peak_columns=nums[3], coefficient_bits=nums[4]))
    p44 = math.prod(1 - 256.0**(-j) for j in range(1, 45)) * (1-1/256)**43
    arithmetic = dict(
        rounded_stage_sum=128.10+math.log2(1+2**(127.82-128.10)),
        uniform_gate_factor=2*8**2+8,
        gate_interval=[128.964+math.log2(136),128.965+math.log2(136)],
        direct_to_trace_ratio=2**(133.46-128.96),
        storage_ratio=2**(96.57-93.25),
        coefficient_bytes_log2=93.25-3,
        target_gap=143-136.05,
        hypothesis_probability=p44,
        change_order_log2=44+(2.81-1)*math.log2(math.comb(44,22)),
        lefschetz_exponent=2.81+math.log2(27/16),
        macaulay_exponent=2*2.81)
    return dict(omega=2.81, applications=applications, experiments=experiments,
                trace=trace, arithmetic=arithmetic)


if __name__ == '__main__':
    print(json.dumps(records(), indent=2))
