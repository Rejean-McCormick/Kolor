"""Export a palette candidate from native Kolor palettes; only color choices and a justification."""
from kolor_palette import get_style_colors, EDITABLE_CHANNELS, load_palettes
import argparse, json
from pathlib import Path
def artifact(palette: str, justification: str, overrides: dict | None = None):
    if not justification.strip() or len(justification)>1000:
        raise ValueError("Justification requise (1000 caractères max.)")
    colors=get_style_colors(palette,overrides=overrides)
    summary="Palette "+palette+" — "+", ".join(f"{k}: {colors[k]}" for k in EDITABLE_CHANNELS)+" — "+justification.strip()
    return {"format":"koa.education-artifact/1","tool":"kolor","status":"candidate","summary":summary}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--palette",choices=[x["id"] for x in load_palettes()["palettes"]],required=True)
    p.add_argument("--justification",required=True)
    p.add_argument("--output",required=True,type=Path)
    a=p.parse_args()
    with a.output.open("x",encoding="utf-8") as f:json.dump(artifact(a.palette,a.justification),f,ensure_ascii=False,indent=2)
