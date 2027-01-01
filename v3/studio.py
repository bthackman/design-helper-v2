"""Build a private, offline comparison from a V3 study. Python 3.10+."""
import argparse
import base64
from html import escape
import json
from pathlib import Path

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}


def field(record, key):
    value = record.get(key) if isinstance(record, dict) else None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing text for {key}")
    return escape(value.strip())


def drawing(folder, name):
    if not name:
        return '<div class="empty">Concept only · drawing pending</div>'
    path = (folder / name).resolve()
    mime = MIME.get(path.suffix.lower())
    if not path.is_relative_to(folder.resolve()) or not mime or not path.is_file():
        raise ValueError("Use a local PNG, JPEG or WebP inside the study folder")
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f'<img alt="Study drawing" src="data:{mime};base64,{data}">'


def render(study, folder):
    title = field(study, "title")
    options = study.get("options")
    if not isinstance(options, list) or not 2 <= len(options) <= 4:
        raise ValueError("Compare two to four alternatives")
    warning = ""
    if any("eye" in o or "scale" in o or "analysis_image" in o for o in options):
        errors = []
        for key, label in (("scale", "scale"), ("eye", "eye point")):
            values = [o.get(key) for o in options]
            if not all(values):
                errors.append(f"Missing {label}")
            elif any(v != values[0] for v in values):
                errors.append(f"Mismatched {label}")
        if errors:
            warning = '<p role="alert"><b>Check comparison · ' + " · ".join(errors) + '</b></p>'
    cards, reviews = [], []
    for letter, option in zip("ABCD", options):
        move = field(option, "move")
        cards.append(f'<article><h3>{letter} · {move}</h3>{drawing(folder, option.get("image"))}</article>')
        items = "".join(f'<dt>{label}</dt><dd>{field(option, key)}</dd>' for key, label in [
            ("prediction", "Experience · hypothesis"), ("challenge", "Who might disagree?"),
            ("test", "Draw or measure"), ("evidence", "Available evidence"),
            ("production", "Affected work")])
        analysis = drawing(folder, option["analysis_image"]) if option.get("analysis_image") else ""
        reviews.append(f'<article><h3>{letter} · {move}</h3>{analysis}<dl>{items}</dl></article>')
    return (HEAD + f'<title>{title}</title><main><header>DESIGN HELPER &nbsp; / &nbsp; V3 &nbsp; + &nbsp; STUDY</header>'
            f'<h1>{title}</h1><p>{field(study,"moment")}</p><p><b>Hold constant</b> &nbsp; {field(study,"control")}</p>'
            + warning + f'<div class="grid">{"".join(cards)}</div>' + FIRST +
            f'<section hidden id="crit"><h2>02 &nbsp; Compare readings</h2><p>{field(study,"counter")}</p>'
            f'<div class="grid">{"".join(reviews)}</div></section>' + END)


HEAD = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<style>
*{box-sizing:border-box}body{background:#f7f5ef;color:#18352f;margin:0;font:17px/1.5 system-ui}
main{width:min(1100px,92%);margin:3rem auto}header,dt{font:bold .83rem monospace;letter-spacing:.08em;color:#944922}
h1,h2{font:normal clamp(2rem,4vw,3.9rem)/1.08 Georgia;margin:1.4rem 0}h2{font-size:2rem;border-top:1px solid;padding-top:1rem}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}
article{background:white;padding:1rem;overflow-wrap:anywhere}h3{margin:0 0 1rem}
img{width:100%;height:auto}[role=alert]{padding:1rem;background:#ffdfbd}.empty{background:#eeeee7;padding:2rem;text-align:center}
dd{margin:.3rem 0 1rem}label{display:block;margin:1rem 0}
textarea{width:100%;padding:.7rem;font:inherit;border:1px solid #7b8986;display:block;margin-top:.35rem}
button{background:#19483c;color:white;font:inherit;padding:.6rem 1rem;border:0;cursor:pointer}
small{display:block;margin:1rem 0}@media(max-width:680px){.grid{grid-template-columns:1fr}}
</style>"""
FIRST = """<h2>01 &nbsp; Your first read</h2>
<label>Where does your attention go? Describe a bodily sensation, a spatial cause and one uncertainty.
<textarea id="first" rows="3"></textarea></label>
<button id="show">Reveal the prepared critique</button>"""
END = r"""<h2>03 &nbsp; Carry it into the work</h2>
<label>What changed your mind? Keep, combine, defer or reject the options.
<textarea rows="2"></textarea></label>
<label>What will you draw or build next? Name the view, owner and affected sheets or model elements.
<textarea rows="2"></textarea></label>
<label>What observation would reopen the decision? Record the revision and actual result when available.
<textarea rows="2"></textarea></label>
<label>Next project · What will you look for without prompting?
<textarea rows="2"></textarea></label>
<button id="save">Download study notes (.md)</button>
<small>Private working notes. Download before leaving. This page has no autosave, live AI or model connection.</small>
</main><script>
const crit=document.querySelector('#crit'), show=document.querySelector('#show');
show.onclick=()=>{crit.hidden=false;show.hidden=true};
document.querySelector('#save').onclick=()=>{
const lines=['# '+document.title,'Draft study · no project decisions updated',location.pathname.split('/').pop()];
for(const el of document.querySelectorAll('main p,main h3,main dt,main dd,main label')){
 if(el.closest('[hidden]'))continue;
 if(el.matches('label'))lines.push('## '+el.firstChild.textContent.trim(),el.querySelector('textarea').value.trim()||'Open');
 else lines.push((el.matches('h3')?'## ':el.matches('dt')?'### ':'')+el.textContent.trim());
}
const link=document.createElement('a');
link.href=URL.createObjectURL(new Blob([lines.join('\n\n')+'\n'],{type:'text/markdown'}));
link.download='studio-notes.md';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
};
</script></html>"""


def build(source):
    study = json.loads(source.read_text(encoding="utf-8-sig"))
    output = source.with_suffix(".studio.html")
    output.write_text(render(study, source.parent), encoding="utf-8")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", type=Path)
    print(build(parser.parse_args().study))
