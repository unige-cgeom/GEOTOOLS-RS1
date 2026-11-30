"""Post-rendu Quarto : nettoie les fichiers PowerPoint produits par pandoc.

Pandoc laisse parfois dans le .pptx un thème de pages de notes
(ppt/theme/theme2.xml) qui n'est plus référencé, ce que certaines versions
de PowerPoint signalent comme une « réparation ». On le retire proprement.
"""
import os, re, zipfile, shutil, tempfile

out_dir = os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site")
for root, _, files in os.walk(out_dir):
    for f in files:
        if not f.endswith(".pptx"):
            continue
        path = os.path.join(root, f)
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            rels = "".join(z.read(n).decode("utf8", "ignore") for n in names if n.endswith(".rels"))
            orphans = [n for n in names if re.fullmatch(r"ppt/theme/theme\d+\.xml", n)
                       and os.path.basename(n) not in rels]
            if not orphans:
                continue
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pptx").name
            with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
                for n in names:
                    if n in orphans:
                        continue
                    data = z.read(n)
                    if n == "[Content_Types].xml":
                        s = data.decode("utf8")
                        for o in orphans:
                            s = re.sub(r'<Override PartName="/%s"[^>]*/>' % re.escape(o), "", s)
                        data = s.encode("utf8")
                    out.writestr(z.getinfo(n), data)
        shutil.move(tmp, path)
        print(f"fix_pptx: {path} ({', '.join(orphans)} retiré)")
