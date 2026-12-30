"""Test one trusted, locally generated UFO with MadGraph 3.5.17. No event generation."""
import argparse
from contextlib import chdir
import json
import math
from pathlib import Path
import shutil
import sys
import tempfile
from reference import PB, expected_pb


def quadrature(n):
    """Gauss-Legendre abscissas and weights, ordered from right to left."""
    for i in range(1, n+1):
        x = math.cos(math.pi*(i-.25)/(n+.5))
        for _ in range(32):
            a, b = 1.0, x
            for k in range(2, n+1):
                a, b = b, ((2*k-1)*x*b - (k-1)*a)/k
            derivative = n*(a - x*b)/(1-x*x)
            if abs(b/derivative) < 1e-15:
                break
            x -= b/derivative
        else:
            raise ArithmeticError('Quadrature did not converge')
        yield x, 2/((1-x*x)*derivative**2)


def test(mg, ufo, name, plan):
    sys.path.insert(0, str(mg))
    from models import import_ufo
    from madgraph.core import base_objects, diagram_generation, helas_objects
    from madgraph.various import process_checks
    model = import_ufo.import_model(str(ufo), restrict=False, prefix='mdl_')
    settings = plan['models'][name]
    external = {p.name.removeprefix('mdl_'): p for p in model.get('parameters')[('external',)]}
    for key, value in settings['overrides'].items():
        external[key].value = float(value)
    if settings['process'].startswith('a a >'):
        for p in external.values():
            if p.lhablock.lower() == 'decay':
                p.value = 0.0
    engine = process_checks.MatrixElementEvaluator(model, reuse=False)
    actual = engine.full_model.get('parameter_dict')

    def read(key):
        z = complex(actual[key])
        if abs(z.imag) > 1e-10 or not math.isfinite(z.real):
            raise ValueError('Expected real parameter '+key)
        return z.real

    for key, value in settings['overrides'].items():
        if read(external[key].name) != value:
            raise ValueError('Override failed')
    names = {}
    for p in model.get('particles'):
        names[p.get('name')] = p.get('pdg_code')
        if not p.get('self_antipart'):
            names[p.get('antiname')] = -p.get('pdg_code')
    labels = settings['process'].split()
    orders = {key: int(value) for key, value in (s.split('=') for s in labels[5:])}
    ids = [names[key] for key in labels[:2]+labels[3:5]]
    final = model.get_particle(ids[2])
    first_mass, second_mass, mass, fourth_mass = [read(model.get_particle(pid).get('mass')) for pid in ids]
    if mass <= 0 or mass != fourth_mass or first_mass != second_mass:
        raise ValueError('Pair masses do not match')
    inputs = dict(mass_GeV=mass, twice_spin=final.get('spin')-1, charge=abs(final.get('charge')),
                  colour_dimension=abs(final.get('color')))
    if ids[:2] == [22,22] and ids[2] == -ids[3] and inputs['charge'] > 0:
        if read(final.get('width')) != 0 or any(read(p.name) != 0 for p in external.values() if p.lhablock.lower() == 'decay'):
            raise ValueError('Photon comparison requires stable particles')
        inputs['external_widths_GeV'] = 0
        inputs.update(initial='photons', aEWM1=read(external['aEWM1'].name))
        energies = [2*mass/math.sqrt(1-b*b) for b in plan['photon_beta']]
    elif ids[:2] == [6,-6] and not inputs['charge'] and inputs['colour_dimension'] == 1:
        keys = ('MT','ymt','MH','WH','lamV' if inputs['twice_spin']==2 else 'lamHS')
        inputs.update(initial='top', **{k:read(external[k].name) for k in keys})
        energies = plan['portal_energy_GeV']
    else:
        raise ValueError('Unsupported channel')
    legs = base_objects.LegList([base_objects.Leg({'id':pdg, 'state':j >= 2}) for j,pdg in enumerate(ids)])
    proc = base_objects.Process({'legs':legs, 'model':model, 'orders':orders})
    amplitude = diagram_generation.Amplitude(proc)
    matrix = helas_objects.HelasMatrixElement(amplitude)
    diagrams = len(matrix.get('diagrams'))
    if diagrams < 1:
        raise ValueError('Missing diagrams')
    rows = []
    for energy in energies:
        e = energy/2
        incoming = math.sqrt(e*e-first_mass**2)
        outgoing = math.sqrt(e*e-mass**2)
        terms = []
        for z, weight in quadrature(plan['nodes']):
            x = outgoing*math.sqrt(1-z*z)
            momenta = [[e,0.,0.,incoming], [e,0.,0.,-incoming],
                       [e,x,0.,outgoing*z], [e,-x,0.,-outgoing*z]]
            value, _ = engine.evaluate_matrix_element(matrix, p=momenta)
            if not (math.isfinite(value) and value > 0):
                raise ValueError('Invalid squared matrix element')
            terms.append(weight*value)
        measured = PB*outgoing/incoming*math.fsum(terms)/(32*math.pi*energy**2)
        predicted = expected_pb(inputs, energy)
        if not predicted > 0:
            raise ValueError('Nonpositive reference')
        error = abs(measured/predicted-1)
        rows.append(dict(energy_GeV=energy, expected_pb=predicted, observed_pb=measured,
                         relative_error=error, passed=error<=plan['tolerance']))
    return dict(model=name, version=plan['version'], **settings, inputs=inputs, diagrams=diagrams,
                nodes=plan['nodes'], relative_tolerance=plan['tolerance'], comparisons=rows,
                passed=all(row['passed'] for row in rows))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('model')
    for opt in ('mg5','ufo','output'):
        p.add_argument('--'+opt, type=Path, required=True)
    args = p.parse_args()
    plan = json.loads(Path(__file__).with_name('plan.json').read_text())
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)/'model_copy'
        root.mkdir()
        for file in args.ufo.glob('*.py'):
            shutil.copyfile(file, root/file.name)
        # MG5 can write parser tables to its current working directory.
        mg5 = args.mg5.resolve()
        with chdir(tmp):
            report = test(mg5, root, args.model, plan)
    with args.output.open('x') as out:
        print(json.dumps(report, indent=2, allow_nan=False), file=out)
    raise SystemExit(0 if report['passed'] else 1)
