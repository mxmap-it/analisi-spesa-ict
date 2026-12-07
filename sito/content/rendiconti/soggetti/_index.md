---
title: "Rendiconti automatici per soggetto"
date: 2026-12-07
description: "Per i soggetti che si sottraggono alla trasparenza (società escluse dall'accesso civico o con rischio alto di diniego) un rendiconto generato in automatico dai dati già del progetto e ripubblicato a ogni giro. Prototipo 0.1."
---

**Prototipo 0.1 del 7/12/2026** · ticket [#86](https://github.com/mxmap-it/analisi-spesa-ict/issues/86), estensione in [#90](https://github.com/mxmap-it/analisi-spesa-ict/issues/90) · proposta per Fabio. Quando l'accesso civico non si applica (società quotate e loro controllate) o rischia il diniego, ciò che si sa della spesa ICT del soggetto viene dai dati pubblici. Ogni rendiconto è generato da `tools/verifiche/rendiconti_soggetti.py` con l'elenco in `config/rendiconti-soggetti.yaml` e non contiene testo scritto a mano.

| soggetto | ambito dell'accesso civico | CIG ICT | M€ |
|---|---|---|---|
| [Trenitalia S.p.A.](/rendiconti/soggetti/trenitalia/) | inclusa nell'accesso civico, con rischio alto di diniego | 630 | 467,8 |
| [RAI - Radiotelevisione italiana S.p.A.](/rendiconti/soggetti/rai/) | inclusa nell'accesso civico, con rischio alto di diniego | 1.172 | 733,9 |
| [Cassa depositi e prestiti S.p.A.](/rendiconti/soggetti/cassa-depositi-e-prestiti/) | esclusa dall'accesso civico | 892 | 597,5 |
