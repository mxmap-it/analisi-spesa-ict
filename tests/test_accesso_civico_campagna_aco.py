"""Test di campagna_aco.py (#86): casi limite delle righe. Eseguire: .venv/bin/python -m unittest tests/test_accesso_civico_campagna_aco.py"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "tools/accesso_civico"))
import campagna_aco as ca  # noqa: E402


class TestCampagnaAco(unittest.TestCase):
    def test_data(self):
        self.assertEqual(ca._data("2026-11-03T10:00:00"), "03/11/2026")
        self.assertIsNone(ca._data("03/11/2026"))
        self.assertIsNone(ca._data(None))

    def test_documento_casi_limite(self):
        self.assertEqual(ca.documento({"prima": "2026-11-03"}), "")  # senza ultima: niente KeyError
        self.assertEqual(ca.documento({"prima": "3/11/2026", "ultima": "2026-11-25"}), "")
        t = ca.documento({"prima": "2026-11-03", "ultima": "2026-11-25", "at_url": "https://x.it/at",
                          "oggetto": "sezione AT", "prove": "4", "giorni": "22"})
        self.assertIn("(https://x.it/at) non risulta raggiungibile dal 03/11/2026 al 25/11/2026 (4 prove in 22 giorni)", t)

    def test_scarti_con_motivo_e_senza_csv(self):
        ipa = {"1": {"codice_ipa": "c_1", "pec": "p@pec.it"}, "2": {"codice_ipa": "c_2", "pec": ""}}
        with tempfile.TemporaryDirectory() as d, mock.patch.object(ca, "indicepa", return_value=ipa):
            p = Path(d) / "persistenti.json"
            p.write_text(json.dumps({"cf": ["1", "2", "3"]}), encoding="utf-8")
            enti, _ = ca.enti_da_persistenti(p, None)  # senza persistenti.csv: avviso, nessun errore
            c = ca.costruisci(enti, {}, codice="t", documenti_comuni=[], limite=None)
            motivi = sorted(s["motivo"].split(" (")[0] for s in c["scartati"])
            self.assertEqual(motivi, ["cf non in IndicePA", "nessun documento", "senza PEC in IndicePA"])
            c = ca.costruisci(enti, {}, codice="t", documenti_comuni=["Registro degli accessi"], limite=None)
            self.assertEqual([r["codice_ipa"] for r in c["righe"]], ["c_1"])


if __name__ == "__main__":
    unittest.main()
