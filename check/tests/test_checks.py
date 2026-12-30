"""Tests on synthetic UFO models written by tests/ufo_builder.py (no third-party model files).

Each variant reproduces one class of defect met in real models, or one class of false alarm that must stay silent
or be labelled as a convention."""
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

import ufo_builder as B                      # noqa: E402
from particael_check.check import run        # noqa: E402
from particael_check.cli import main         # noqa: E402


def check(model, tmp_path, name="model"):
    d = model.write(str(tmp_path / name))
    return run(d, tmpdir=str(tmp_path))


def classes(res, kind=None):
    items = res["findings"] + res["notes"]
    return sorted(i["class"] for i in items if kind is None or i["kind"] == kind)


def only(res, cls):
    hits = [i for i in res["findings"] + res["notes"] if i["class"] == cls]
    assert len(hits) == 1, (cls, classes(res))
    return hits[0]


# ---------------------------------------------------------------- clean model
def test_clean_model_is_silent(tmp_path):
    res = check(B.base_model(), tmp_path)
    assert res["findings"] == [] and res["notes"] == []
    s = res["summary"]
    assert s["pairs_checked"] == 31 and s["self_conjugate_pairs"] == 22 and s["reversed_order_pairs"] == 1
    assert s["vertices_without_partner"] == 0 and s["other_vertices_skipped"] == 0
    assert s["largest_deviation"] < 1e-12
    # the generic points open the mixing phase, so a missing conjugation could not hide
    assert [p["label"] for p in res["points"] if p["built"]] == ["N0", "N1", "N2"]


# ---------------------------------------------------------------- defect classes
def test_flipped_projector_in_conjugate_vertex_is_chirality(tmp_path):
    m = B.base_model()
    m.find_vertex(["ve~", "e-", "W+"])["lorentz"] = ["FFV3"]
    res = check(m, tmp_path)
    f = only(res, "chirality")
    assert f["kind"] == "inconsistency"
    assert sorted([f["particles"], f["partner_particles"]]) == [["e+", "ve", "W-"], ["ve~", "e-", "W+"]]
    assert all(abs(v - 1.0) < 1e-9 for v in f["per_point"].values())
    assert len(res["findings"]) == 1


def test_missing_complex_conjugation_at_default(tmp_path):
    m = B.base_model()
    m.coupling("GC_wp12", "(ee*complex(0,1)*CKM1x2)/(sw*cmath.sqrt(2))")
    res = check(m, tmp_path)
    f = only(res, "flavour-matrix")
    assert f["kind"] == "inconsistency" and f["per_point"]["N0"] > 0.1
    assert f["details"]["flavour"]["missing_conjugation"] == ["CKM1x2"]
    assert any(c["coupling"] == "GC_wp12" for c in f["couplings"] + f["partner_couplings"])


def test_missing_complex_conjugation_hidden_at_default(tmp_path):
    m = B.base_model()
    m.coupling("GC_wp12", "(ee*complex(0,1)*CKM1x2)/(sw*cmath.sqrt(2))")
    m.set_param("delta", value=0.0)
    res = check(m, tmp_path)
    f = only(res, "phase-dependent")
    assert f["kind"] == "inconsistency"
    assert f["per_point"]["N0"] == 0.0 and f["per_point"]["N1"] > 0.1 and f["per_point"]["N2"] > 0.1
    assert f["details"]["caused_by"] == ["delta"]
    assert f["structure_label"] == "flavour-matrix"


def test_missing_conjugate_partner(tmp_path):
    m = B.base_model()
    m.vertices.remove(m.find_vertex(["u~", "s", "W+"]))
    res = check(m, tmp_path)
    f = only(res, "missing-conjugate-vertex")
    assert f["particles"] == ["s~", "u", "W-"] and f["kind"] == "inconsistency"
    assert res["summary"]["vertices_without_partner"] == 1


def test_flavour_matrix_built_without_dagger(tmp_path):    # V.Xi.V instead of V^dagger.Xi.V
    res = check(B.base_model(dagger=False), tmp_path)
    assert classes(res) == ["flavour-matrix"]
    f = res["findings"][0]
    assert sorted([f["particles"], f["partner_particles"]]) == [["b~", "s", "Zp"], ["s~", "b", "Zp"]]
    fl = f["details"]["flavour"]
    assert fl["transposed"] == ["I1a: I1a3x2 with I1a2x3"] or fl["transposed"] == ["I1a: I1a2x3 with I1a3x2"]
    fam = fl["families"]["I1a"]
    assert fam["residual"]["residual"] > 0.01
    con = fam["construction"]
    assert con["pattern"] == "VdL . Xi . VdL" and con["hermitian_by_construction"] is False
    assert con["hermitian_form"] == "VdL^dagger . Xi . VdL"


def test_coupling_phase_scalar_and_pseudoscalar(tmp_path):
    m = B.base_model()
    m.coupling("GC_hchi", "-gchi")
    m.coupling("GC_schi5", "-(complex(0,1)*gchi5)")
    res = check(m, tmp_path)
    assert classes(res) == ["coupling-phase", "coupling-phase"]
    for f in res["findings"]:
        assert f["self_conjugate"] and all(abs(v - 2.0) < 1e-9 for v in f["per_point"].values())


def test_coupling_phase_on_part_of_the_terms(tmp_path):
    m = B.base_model()
    m.coupling("GC_hchi5", "-(complex(0,1)*gchi5)")
    v = m.find_vertex(["chi~", "chi", "H"])
    v["lorentz"] = ["FFS3", "FFS4"]
    v["couplings"] = {(0, 0): "GC_hchi", (0, 1): "GC_hchi5"}
    res = check(m, tmp_path)
    f = only(res, "coupling-phase")
    assert "part of the terms" in f["details"].get("note", "")


def test_dipole_with_one_projector_is_chirality(tmp_path):
    m = B.base_model()
    m.find_vertex(["c~", "c", "g"])["lorentz"] = ["FFV1", "FFVDP"]
    res = check(m, tmp_path)
    f = only(res, "chirality")
    assert f["particles"] == ["c~", "c", "g"] and f["self_conjugate"]


def _transition(m, proj_v, proj_w):
    m.lor("FFVT_M", [2, 2, 3], "P(-1,3)*Sigma(-1,3,2,-2)*ProjM(-2,1)")
    m.lor("FFVT_P", [2, 2, 3], "P(-1,3)*Sigma(-1,3,2,-2)*ProjP(-2,1)")
    m.ext("ftr", 0.2, "DIPOLE", [2])
    m.coupling("GC_tr", "ee*ftr/2.")
    m.vertex(["e+", "x1-", "a"], [proj_v], {(0, 0): "GC_tr"})
    m.vertex(["x1+", "e-", "a"], [proj_w], {(0, 0): "GC_tr"})
    return m


def test_transition_dipole(tmp_path):
    good = check(_transition(B.base_model(), "FFVT_M", "FFVT_P"), tmp_path, "good")
    assert good["findings"] == [] and good["notes"] == []
    bad = check(_transition(B.base_model(), "FFVT_M", "FFVT_M"), tmp_path, "bad")
    f = only(bad, "chirality")
    assert sorted([f["particles"], f["partner_particles"]]) == [["e+", "x1-", "a"], ["x1+", "e-", "a"]]


def test_reversed_fermion_order_flipped_projector(tmp_path):
    m = B.base_model()
    m.find_vertex(["x1+", "e-", "s0"])["lorentz"] = ["FFS1"]
    res = check(m, tmp_path)
    f = only(res, "chirality")
    assert f["reversed_fermion_order"] is True


def test_four_fermion_contact_wrong_phase(tmp_path):
    m = B.base_model()
    m.coupling("GC_4f", "c4f")
    res = check(m, tmp_path)
    f = only(res, "coupling-phase")
    assert f["particles"] == ["e+", "e-", "mu+", "mu-"]


def test_default_inputs_violate_model_relation(tmp_path):
    m = B.base_model()
    m.ext("MA", 100.0, "MASS", [9000020])
    m.ext("MB", 200.0, "MASS", [9000021])
    m.internal("sth", "cmath.sqrt(MA**2 - MB**2)/MB")
    m.lor("SSS1", [1, 1, 1], "1")
    m.coupling("GC_sss", "complex(0,1)*sth*MS")
    m.vertex(["s0", "S-", "S+"], ["SSS1"], {(0, 0): "GC_sss"})
    res = check(m, tmp_path)
    f = only(res, "default-inputs")
    assert f["details"]["real_parameters_complex_at_default"] == ["sth"]
    assert res["points"][0]["real_parameters_complex"] == ["sth"]


def test_charge_not_conserved(tmp_path):
    m = B.base_model()
    m.coupling("GC_env", "-(complex(0,1)*ye)")
    m.vertex(["e+", "ve", "H"], ["FFS1"], {(0, 0): "GC_env"})
    m.vertex(["ve~", "e-", "H"], ["FFS2"], {(0, 0): "GC_env"})
    res = check(m, tmp_path)
    hits = [f for f in res["findings"] if f["class"] == "charge-not-conserved"]
    assert sorted(h["charge_sum"] for h in hits) == [-1.0, 1.0]


def test_photon_coupling_normalisation(tmp_path):
    m = B.base_model()
    m.coupling("GC_mua", "-(ee*complex(0,1))/2.")
    m.find_vertex(["mu+", "mu-", "a"])["couplings"] = {(0, 0): "GC_mua"}
    res = check(m, tmp_path)
    f = only(res, "gauge-coupling-normalisation")
    assert f["fermion"] == "mu-" and f["K_L"].startswith("0.5")
    assert res["gauge_reference"]["photon_reference"]["from"] == "ee"


def test_gluon_coupling_normalisation(tmp_path):
    m = B.base_model()
    m.coupling("GC_g2", "2*complex(0,1)*G")
    m.find_vertex(["d~", "d", "g"])["couplings"] = {(0, 0): "GC_g2"}
    res = check(m, tmp_path)
    f = only(res, "gauge-coupling-normalisation")
    assert f["particles"] == ["d~", "d", "g"] and f["c_L_over_i_gs"].startswith("2")


# ---------------------------------------------------------------- false-alarm classes: silent or labelled convention
def test_rounding_residue_is_silent(tmp_path):    # large cancellations
    m = B.base_model()
    m.ext("lhs", 0.1, "DARK", [4])
    m.ext("Mbig", 1.0e5, "DARK", [5])
    m.ext("tr", 0.7, "DARK", [6])
    m.lor("SSS1", [1, 1, 1], "1")
    m.coupling("GC_hss", "complex(0,1)*lhs*MS + ((Mbig + tr)**2 - Mbig**2 - 2*Mbig*tr - tr**2)")
    m.vertex(["H", "S-", "S+"], ["SSS1"], {(0, 0): "GC_hss"})
    res = check(m, tmp_path)
    assert res["findings"] == [] and res["notes"] == []
    row = next(p for p in res["pairs"] if p["particles"] == ["H", "S-", "S+"])
    assert row["raw_deviation"] > 1e-9          # a naive comparison would flag it
    assert row["deviation_unconstrained"] == 0.0
    assert res["summary"]["pairs_within_rounding"] >= 1


def test_quantity_treated_as_real_is_a_convention(tmp_path):
    m = B.base_model()
    m.ext("rLam", 0.1, "HMIX", [1])
    m.ext("iLam", 0.0, "IMHMIX", [1])
    m.internal("Lam", "rLam + complex(0,1)*iLam", "complex")
    m.lor("SSSS1", [1, 1, 1, 1], "1")
    m.coupling("GC_l4", "-6*complex(0,1)*complexconjugate(Lam)")
    m.vertex(["H", "H", "H", "H"], ["SSSS1"], {(0, 0): "GC_l4"})
    res = check(m, tmp_path)
    assert res["findings"] == []
    n = only(res, "input-relation")
    assert n["kind"] == "convention" and n["per_point"]["N0"] == 0.0
    assert "iLam" in n["details"]["held_at_zero"]
    assert res["constraints"]["k1_held_at_zero"].keys() == {"iLam"}


def test_input_matrix_assumed_symmetric_is_a_convention(tmp_path):
    m = B.base_model()
    for (i, j), v in {(1, 1): 0.2, (1, 2): 0.1, (2, 1): 0.1, (2, 2): 0.3}.items():
        m.ext("Cl%dx%d" % (i, j), v, "CLMIX", [i, j])
    lep = ["e", "mu"]
    for a in range(2):
        for b in range(2):
            cn = "GC_cl%d%d" % (b + 1, a + 1)
            m.coupling(cn, "-(complex(0,1)*gzp*Cl%dx%d)" % (b + 1, a + 1))
            m.vertex([lep[a] + "+", lep[b] + "-", "Zp"], ["FFV2"], {(0, 0): cn})
    res = check(m, tmp_path)
    assert res["findings"] == []
    n = only(res, "input-relation")
    assert sorted(n["details"]["caused_by"]) == ["Cl1x2", "Cl2x1"]
    assert sorted(n["details"]["matrix_relation"]) == ["Cl1x2", "Cl2x1"]


def _derivative(m, symmetric):
    st = "P(-1,1)*P(-1,3)*Gamma(3,2,1) - P(-1,3)*P(3,1)*Gamma(-1,2,1)"
    if symmetric:
        st += " + P(-1,2)*P(-1,3)*Gamma(3,2,1) - P(-1,3)*P(3,2)*Gamma(-1,2,1)"
    m.lor("FFVP", [2, 2, 3], st)
    m.ext("cD", 1.0e-4, "DARK", [7])
    m.coupling("GC_d6", "complex(0,1)*cD")
    m.vertex(["chi~", "chi", "Zp"], ["FFVP"], {(0, 0): "GC_d6"})
    return m


def test_one_sided_derivative_is_labelled_convention(tmp_path):
    res = check(_derivative(B.base_model(), False), tmp_path, "onesided")
    assert res["findings"] == []
    n = only(res, "one-sided-derivative")
    assert n["kind"] == "convention" and n["details"]["one_sided"]["particle"] == "chi~"
    sym = check(_derivative(B.base_model(), True), tmp_path, "symmetric")
    assert sym["findings"] == [] and sym["notes"] == []


def test_explicit_imaginary_input_is_a_convention(tmp_path):
    m = B.base_model()
    m.ext("gHaaRe", 0.01, "FORMFACTOR", [1])
    m.ext("gHaaIm", 0.005, "FORMFACTOR", [2])
    m.internal("gHaa", "gHaaRe + complex(0,1)*gHaaIm", "complex")
    m.lor("VVS1", [3, 3, 1], "Metric(1,2)")
    m.coupling("GC_haa", "complex(0,1)*gHaa")
    m.vertex(["a", "a", "H"], ["VVS1"], {(0, 0): "GC_haa"})
    res = check(m, tmp_path)
    assert res["findings"] == []
    n = only(res, "complex-input")
    assert n["details"]["imaginary_inputs"] == ["gHaaIm"]


# ---------------------------------------------------------------- command line
def test_cli_exit_codes_and_json(tmp_path, capsys):
    clean = B.base_model().write(str(tmp_path / "clean"))
    assert main([clean, "--tmpdir", str(tmp_path)]) == 0
    m = B.base_model()
    m.find_vertex(["ve~", "e-", "W+"])["lorentz"] = ["FFV3"]
    bad = m.write(str(tmp_path / "bad"))
    capsys.readouterr()
    assert main([bad, "--json", "--tmpdir", str(tmp_path)]) == 1
    out = json.loads(capsys.readouterr().out)
    assert out["summary"]["findings"] == 1 and out["findings"][0]["class"] == "chirality"
    assert main([str(tmp_path / "does_not_exist")]) == 2
    broken = B.base_model().write(str(tmp_path / "broken"))
    with open(os.path.join(broken, "couplings.py"), "a") as fh:
        fh.write("this is not python\n")
    assert main([broken, "--tmpdir", str(tmp_path)]) == 2


def test_cli_strict_counts_notes(tmp_path):
    m = _derivative(B.base_model(), False)
    d = m.write(str(tmp_path / "onesided"))
    assert main([d, "--tmpdir", str(tmp_path)]) == 0
    assert main([d, "--strict", "--tmpdir", str(tmp_path)]) == 1


def test_original_folder_is_not_modified(tmp_path):
    d = B.base_model().write(str(tmp_path / "m"))
    before = {f: open(os.path.join(d, f), "rb").read() for f in os.listdir(d)}
    run(d, tmpdir=str(tmp_path))
    after = {f: open(os.path.join(d, f), "rb").read() for f in os.listdir(d)}
    assert before == after
