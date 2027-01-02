from playwright.sync_api import sync_playwright
import os, pathlib

pw = sync_playwright().start()
b = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
p = b.new_page()
errors = []
p.on("pageerror", lambda e: errors.append(str(e)))
p.set_default_timeout(4500)
p.goto(
    (pathlib.Path(__file__).resolve().parent.parent / "studio.html").resolve().as_uri()
)


def click(x):
    p.locator(x).first.click()


def goto():
    click("[data-page=spatial]")


def ev(x):
    return p.evaluate(x)


def test():
    goto()
    click("#addStudy")
    p.fill("[data-rec=question]", "First")
    p.select_option("#projectPicker", "ridge")
    goto()
    click("#addStudy")
    p.fill("[data-rec=question]", "Second")
    p.select_option("#projectPicker", "weather")
    goto()
    assert p.input_value("[data-rec=question]") == "First"
    p.reload()
    goto()
    assert p.input_value("[data-rec=question]") == "First"
    click("[data-page=flow]")
    click("#moduleRoot button")
    assert p.input_value("[data-rec=question]") == "First"
    a = ev('projectBackup().items.find(x=>x[0]=="weather")[1].s.selectedId')
    click("#nextAz")
    click("#saveCam")
    p.reload()
    goto()
    assert ev('projectBackup().items.find(x=>x[0]=="weather")[1].s.selectedId') == a
    assert p.locator(".paneS svg").count() > 1
    assert (
        len(
            set(
                ev(
                    '[...document.querySelectorAll(".paneS polygon:first-child")].map(e=>e.getAttribute("points"))'
                )
            )
        )
        == 1
    )
    p.set_viewport_size({"width": 390, "height": 840})
    p.locator(".mobileS").last.click()
    assert p.locator(".paneS:visible").count() == 1
    p.set_viewport_size({"width": 1280, "height": 800})

    assert ev(
        """()=>{let s=DHScheme.seed(),o=s.options[0];o.blocks=[{id:'a',x:0,y:0,w:8,d:6,h:3},{id:'b',x:0,y:0,w:6,d:6,z:3,h:4}];let a=DHScheme.analyze(s,o),r=DHDimensions.read(DHDimensions.write(s,'D0'));return a.projected===48&&a.gross===84&&r.schemes[0].blocks[1].z===3}"""
    )

    assert ev(
        """()=>{let s=DHScheme.seed(),b=s.options[0].blocks[0];b.proof={w:{locked:true}};let raw=DHDimensions.write(s,'D0');raw.schemes[0].blocks[0].w++;let old=JSON.stringify(s);try{DHDimensions.apply(s,DHDimensions.read(raw));return false}catch(e){return /locked/.test(e.message)&&old===JSON.stringify(s)}}"""
    )

    click("#productionS")
    ev("document.querySelector('#tryS').closest('details').open=true")
    click("#tryS")
    assert "m²" in p.inner_text("#diffS")

    before = ev(
        "JSON.stringify(projectBackup().items.find(x=>x[0]=='weather')[1].s.options)"
    )
    click("#applyS")
    ev("document.querySelector('#undoS').closest('details').open=true")
    click("#undoS")
    assert before == ev(
        "JSON.stringify(projectBackup().items.find(x=>x[0]=='weather')[1].s.options)"
    )

    ev("document.querySelector('#keepCut').closest('details').open=true")
    p.fill("#offsetS", "")
    assert not p.locator("#snapS select").count()
    p.fill("#offsetS", "16")
    click("#keepCut")
    p.reload()
    goto()
    assert p.input_value("#offsetS") == "16"

    click("#blindS")
    assert p.locator(".infoS:visible").count() == 0
    p.fill("[data-rec=first]", "Keep both")
    click("#advanceS")
    assert p.locator(".infoS:visible").count() > 0
    click("#productionS")

    ev("document.querySelector('#eyeSave').closest('details').open=true")
    click("#eyeSave")
    assert p.inner_text("#eyeSave") == "Observer saved"

    ev("document.querySelector('[data-anchor]').closest('details').open=true")
    for i, v in enumerate([1, 10, 2, 10, 3]):
        p.fill('[data-anchor="%d"]' % i, str(v))
    assert "Conflicting" in ev(
        "document.querySelector('[data-anchor]').closest('details').innerText"
    )

    ev("document.querySelector('#finishS').closest('details').open=true")
    p.select_option("[aria-label=Surface]", "Roof")

    def fills():
        return ev(
            "[...document.querySelectorAll('.paneS polygon')].map(p=>p.getAttribute('fill'))"
        )

    plain = fills()
    p.select_option("[aria-label=Finish]", "Cedar")
    old = ev(
        "[...document.querySelectorAll('.paneS polygon')].map(p=>p.getAttribute('points'))"
    )
    click("#finishS")
    assert old == ev(
        "[...document.querySelectorAll('.paneS polygon')].map(p=>p.getAttribute('points'))"
    )

    cedar = fills()
    assert cedar != plain
    click("#neutralS")
    assert fills() != cedar
    click("#neutralS")
    assert fills() == cedar
    ev("document.querySelector('#issueS').closest('details').open=true")
    with p.expect_download() as d:
        click("#issueS")
    data = d.value.path().read_text()
    assert "PRELIMINARY" in data and "Keep both" not in data and "polyline" not in data

    click("#nextAz")
    assert "massing" in p.inner_text("#issuesS")
    ev(
        "document.querySelector('[aria-label=\"Fin anchor\"]').closest('details').open=true"
    )
    p.wait_for_selector('[aria-label="Fin anchor"] + div article')
    assert p.locator('[aria-label="Fin anchor"] + div article').count() == 3

    assert ev(
        """()=>{let s=DHScheme.seed(),o=s.options[0];o.blocks=[{id:'x',x:1,y:2,z:3,w:5,d:3,h:3}];let a=DHDelivery.massIntent({project:'fixture',revision:'D1'},o,{model:'copy',level:'L1',purpose:'test'}),r=structuredClone(a),b=r.blocks[0];b.uniqueId='test';if(b.east!==1000||b.north!==-2000||b.base!==3000||DHDelivery.compareMass(a,r).length)return false;b.base+=2;return DHDelivery.compareMass(a,r).length===1}"""
    )

    ev("document.querySelector('#resumeS').closest('details').open=true")
    with p.expect_download() as d:
        click("#resumeS")
    assert "## Resume" in d.value.path().read_text()
    with p.expect_download() as d:
        click("#save")
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp) / "copy.html"
        d.value.save_as(copy)
        page = b.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(copy.as_uri())
        page.click("[data-page=spatial]", timeout=3000)
        assert (
            page.input_value("[data-rec=question]") == "First"
            and page.input_value("#offsetS") == "16"
        )
        page.close()


try:
    test()
    assert not errors
    print("PASS")
finally:
    b.close()
    pw.stop()
