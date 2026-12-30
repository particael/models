"""Prepare two local FeynRules inputs from a licensed SM.fr. No model is executed."""
import argparse
import hashlib
import json
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()


def assemble(sm, template, plan):
    if digest(sm) != plan["standard_sha256"] or digest(template) != plan["template_sha256"]:
        raise ValueError("Unexpected SM.fr or template checksum. Check the release and line endings.")
    source = sm.decode("utf-8")
    reduced = "".join(source[seg[0]:seg[1]] if isinstance(seg, list) else seg
                      for seg in plan["standard_edits"]).encode("utf-8")
    body = template.decode("utf-8")
    for i, spans in enumerate(plan["model_insertions"], 1):
        marker = f"@@SM_{i}@@"
        if body.count(marker) != 1:
            raise ValueError("Invalid insertion marker.")
        body = body.replace(marker, "".join(source[a:b] + gap for a, b, gap in spans))
    model = body.encode("utf-8")
    if digest(model) != plan["assembled_model_sha256"] or digest(reduced) != plan["reduced_sm_sha256"]:
        raise ValueError("Assembly mismatch.")
    return model, reduced


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("standard", type=Path, help="Original SM.fr from FeynRules 2.3.49")
    parser.add_argument("output", type=Path, help="New private folder outside the repository")
    args = parser.parse_args()
    recipe = Path(__file__).resolve().parent
    plan = json.loads((recipe / "assembly.json").read_text(encoding="utf-8"))
    name = plan["filename"]
    if not name.endswith(".fr") or Path(name).name != name or name == "SM-local.fr":
        raise ValueError("Invalid model name.")
    template = (recipe.parent / "model" / (name + ".in")).read_bytes()
    model, reduced = assemble(args.standard.read_bytes(), template, plan)
    args.output.mkdir(exist_ok=False)
    for filename, data in ((name, model), ("SM-local.fr", reduced)):
        with (args.output / filename).open("xb") as out:
            out.write(data)
        print(digest(data), filename)


if __name__ == "__main__":
    main()
