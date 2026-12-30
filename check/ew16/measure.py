"""Evaluate just the two-body tree amplitudes in the EW16-1 record.

Use only trusted UFO models and a local MadGraph5_aMC@NLO 3.5.17 tree.
Run one model per Python process. No event generation or compilation.
"""
import argparse
from contextlib import chdir
import json
import math
import shutil
import sys
import tempfile
from pathlib import Path


def evaluate(mg, ufo, plan, entry):
    sys.path.insert(0, str(mg))
    from models import import_ufo
    from madgraph.core import base_objects, diagram_generation, helas_objects
    from madgraph.various import process_checks
    model = import_ufo.import_model(str(ufo), restrict=False, prefix='mdl_')
    external = {p.name.removeprefix('mdl_'): p for p in model.get('parameters')[('external',)]}
    values = {k: v for k, v in plan['inputs'].items() if k != 'Vud'}
    values['cabi'] = math.acos(plan['inputs']['Vud'])
    for i, (name, value) in enumerate(zip(entry['parameter_order'], entry['point']), 1):
        p = external[name]
        if p.lhablock.upper() != entry['block'] or list(p.lhacode) != [i]:
            raise ValueError(f'Unexpected entry for {name}')
        values[name] = value
    for k, v in values.items():
        external[k].value = float(v)
    engine = process_checks.MatrixElementEvaluator(model, reuse=False)
    actual = engine.full_model.get('parameter_dict')
    for k, v in values.items():
        if abs(actual[external[k].name] - v) > 1e-12:
            raise ValueError('parameter mismatch: '+k)
    if abs(actual['mdl_CKM1x1'] - plan['inputs']['Vud']) > 1e-12:
        raise ValueError('CKM mismatch')
    energy = plan['sqrt_s_GeV'] / 2
    mass = plan['mass_GeV']
    momentum = math.sqrt(energy**2 - mass**2)
    particle_map = {}
    for particle in model.get('particles'):
        particle_map[particle.get('name')] = particle.get('pdg_code')
        if not particle.get('self_antipart'):
            particle_map[particle.get('antiname')] = -particle.get('pdg_code')
    results = []
    for key in ('nc', 'cc'):
        text = entry[key]['process']
        labels = text.split()
        if labels[2] != '>':
            raise ValueError('Only two-to-two processes are supported')
        orders = {part.split('=')[0]: int(part.split('=')[1]) for part in labels[5:]}
        legs = base_objects.LegList()
        for j, label in enumerate(labels[:2] + labels[3:5]):
            pdg = particle_map[label]
            mass_code = model.get_particle(pdg).get('mass')
            if abs(abs(actual[mass_code]) - (0 if j < 2 else mass)) > 1e-9:
                raise ValueError(f'invalid external mass for {label}: {actual[mass_code]}')
            legs.append(base_objects.Leg({'id':pdg, 'state':j >= 2}))
        proc = base_objects.Process({'legs':legs, 'model':model, 'orders':orders})
        amp = diagram_generation.Amplitude(proc)
        matrix = helas_objects.HelasMatrixElement(amp)
        if not len(matrix.get('diagrams')):
            raise ValueError('no diagrams for '+text)
        msq = []
        for z in plan['cos_theta']:
            x = momentum * math.sqrt(1 - z*z)
            momenta = [[energy, 0., 0., energy], [energy, 0., 0., -energy],
                       [energy, x, 0., momentum*z], [energy, -x, 0., -momentum*z]]
            value, _ = engine.evaluate_matrix_element(matrix, p=momenta)
            if not (value > 0 and math.isfinite(value)):
                raise ValueError('invalid squared amplitude')
            msq.append(value)
        integral = sum(w*v for w, v in zip(plan['weights'], msq))
        rate = momentum/energy * integral / (32 * math.pi * (2*energy)**2) * 389379365.6
        results.append(dict(id=entry['id'], channel=key, process=text, msq=msq, sigma_pb=rate,
                            diagrams=len(matrix.get('diagrams'))))
    return results


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ('mg5', 'ufo', 'plan', 'output'):
        ap.add_argument('--'+key, required=True, type=Path)
    ap.add_argument('--model', required=True)
    args = ap.parse_args()
    settings = json.loads(args.plan.read_text())
    entry, = [m for m in settings['models'] if m['id'] == args.model]
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / 'input_ufo'
        root.mkdir()
        for file in args.ufo.glob('*.py'):
            shutil.copyfile(file, root/file.name)
        # MG5 can write parser tables to its current working directory.
        mg5 = args.mg5.resolve()
        with chdir(tmp):
            data = evaluate(mg5, root, settings, entry)
    with args.output.open('x') as f:
        json.dump(data, f, indent=2, allow_nan=False)
        f.write('\n')
