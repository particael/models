"""Analytical Born cross sections in pb. See the derivations in README.md."""
import math

PB = 389379365.6


def expected_pb(inputs, energy):
    m = inputs['mass_GeV']
    s = energy**2
    beta = math.sqrt(1 - 4*m*m/s)
    spin = inputs['twice_spin']
    if inputs['initial'] == 'photons':
        coefficient = PB * math.pi * inputs['colour_dimension'] * inputs['charge']**4 / (inputs['aEWM1']**2 * s)
        if spin == 1:
            return 4*coefficient*((3-beta**4)*math.atanh(beta) - beta*(2-beta**2))
        if spin == 0:
            return 2*coefficient*(beta*(2-beta**2) - (1-beta**4)*math.atanh(beta))
        raise ValueError('Unsupported photon final state')
    if inputs['initial'] != 'top' or spin not in (0, 2):
        raise ValueError('Unsupported Higgs final state')
    mt, mh, wh = inputs['MT'], inputs['MH'], inputs['WH']
    form = inputs['ymt']*inputs['lamHS'] if spin == 0 else inputs['ymt']*inputs['lamV']/2
    msq = (s-4*mt**2)*form**2 / (6*((s-mh**2)**2 + (mh*wh)**2))
    if spin == 2:
        msq *= (2 + (s/(2*m*m)-1)**2)/2
    return PB * msq * beta / (16*math.pi*s*math.sqrt(1-4*mt**2/s))
