"""Regressione (28/12/2026) di tools/pubblica_cruscotto.sh: la ricostruzione non lascia docs/ modificato nel clone,
committa anche gli indici rigenerati e non committa ciò che un'altra sessione ha messo nell'indice."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

R = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(not all(shutil.which(x) for x in ("bash", "git", "flock")),
                                reason="servono bash, git e flock")


def sh(*a, cwd):
    return subprocess.run(a, cwd=cwd, check=True, capture_output=True, text=True).stdout


def scrivi(p, s, eseguibile=False):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8")
    if eseguibile:
        p.chmod(0o755)


def test_docs_pulito_e_commit_limitato(tmp_path):
    origine, clone, bin_ = tmp_path / "origine.git", tmp_path / "clone", tmp_path / "bin"
    sh("git", "init", "-q", "--bare", str(origine), cwd=tmp_path)
    clone.mkdir()
    sh("git", "init", "-q", "-b", "main", cwd=clone)
    for k, v in (("user.name", "prova"), ("user.email", "prova@example.invalid"), ("commit.gpgsign", "false")):
        sh("git", "config", k, v, cwd=clone)
    sh("git", "remote", "add", "origin", str(origine), cwd=clone)
    scrivi(clone / ".gitignore", "lavoro/\n.venv/\ndata/\n")
    scrivi(clone / "sito/content/enti/anac-cruscotto.md", "misura 1\n")
    scrivi(clone / "sito/static/dati/anac-cruscotto.json", "{}\n")
    scrivi(clone / "docs/index.html", "misura 1\n")
    scrivi(clone / "report/anac/problemi.yaml", "- id: P01\n")
    (clone / "tools").mkdir()
    shutil.copy(R / "tools/pubblica_cruscotto.sh", clone / "tools/pubblica_cruscotto.sh")
    sh("git", "add", "-A", cwd=clone)
    sh("git", "commit", "-qm", "inizio", cwd=clone)
    sh("git", "push", "-q", "-u", "origin", "main", cwd=clone)
    # cruscotto_anac.py finto: nuova misura; hugo finto: l'indice riporta la misura (come feed e sitemap)
    scrivi(clone / ".venv/bin/python", "#!/bin/bash\necho 'misura 2' > sito/content/enti/anac-cruscotto.md\n", True)
    scrivi(bin_ / "hugo", "#!/bin/bash\nmkdir -p docs/enti/anac-cruscotto\ncp sito/content/enti/anac-cruscotto.md docs/index.html\n"
           "cp sito/content/enti/anac-cruscotto.md docs/enti/anac-cruscotto/index.html\n"
           "cp sito/data/anac_problemi.yaml docs/problemi.html\n", True)
    scrivi(clone / "config/lavoro-incompleto.yaml", "x: 1\n")
    sh("git", "add", "config/lavoro-incompleto.yaml", cwd=clone)
    env = {**os.environ, "PATH": f"{bin_}:{os.environ['PATH']}"}
    subprocess.run(["bash", "tools/pubblica_cruscotto.sh"], cwd=clone, env=env, check=True, timeout=120)
    assert sh("git", "--git-dir", str(origine), "show", "main:docs/index.html", cwd=tmp_path) == "misura 2\n"
    assert sh("git", "--git-dir", str(origine), "show", "main:sito/content/enti/anac-cruscotto.md", cwd=tmp_path) == "misura 2\n"
    assert sh("git", "--git-dir", str(origine), "show", "main:docs/problemi.html", cwd=tmp_path) == "- id: P01\n"
    pubblicati = sh("git", "--git-dir", str(origine), "ls-tree", "-r", "--name-only", "main", cwd=tmp_path).split()
    assert "config/lavoro-incompleto.yaml" not in pubblicati
    stato = sh("git", "status", "--porcelain", cwd=clone)
    assert "docs/" not in stato and "anac-cruscotto" not in stato
    assert "lavoro-incompleto.yaml" in stato   # resta alla sessione che l'ha preparato
