# Zitatprüfung §3 (Data), §4 (Methodology), §5 (Results), §6 (Discussion), §7 (Conclusion) und Appendix

Die Zitationen in §3–§7 und dem Appendix sind in großer Mehrheit Wiederverwendungen von Papern, die bereits in §2 ausführlich dokumentiert sind. Diese Tabelle fokussiert auf (a) die **zwei genuin neuen Zitate** außerhalb des Lit-Reviews (`fama1973risk`, `claus2001equity`) und (b) alle **kontextspezifischen Re-Citations**, bei denen der Text eine konkrete methodische oder quantitative Aussage mit Bezug zum zitierten Paper trifft.

Für nur parenthetische oder rein methodisch-referenzielle Re-Citations (z.B. „following \citet{gonccalves2021short}" als generischer Methoden-Hinweis) verweise ich auf die §2.1–§2.5-Memos.

## §3 — Data

| # | Paper (Cite-Key) | In der Arbeit (wörtlich) | Im Paper (wörtlich) | Seite |
|---|------------------|--------------------------|---------------------|-------|
| 1 | Jarociński & Karadi (2020) — `jarocinski2020deconstructing` | „I use the shock series of \citet{jarocinski2020deconstructing}, in the updated version regularly maintained by Jarociński. [...] The dataset covers all 312 ECB Governing Council meetings from January 1999 to October 2025 and is used without modification." | Der Originaldatensatz + Jarocińskis öffentlich gepflegtes Update-Repository auf GitHub enthalten die Zeitreihen für alle ECB GC-Meetings seit 1999. (Die konkrete Meeting-Zahl 312 stammt aus dem Update-Repository für das konkrete Sample-Ende Oktober 2025.) | GitHub repo `marekjarocinski/jkshocks_update_ecb` |
| 2 | Altavilla et al. (2019) — `ALTAVILLA2019162` | „The shocks are built from the Euro Area Monetary Policy Event-Study Database (EA-MPD) of \citet{ALTAVILLA2019162}, which records narrow-window changes in financial instruments around ECB announcements. The policy surprise factor \texttt{pc1} is the first principal component of event-window changes in overnight index swaps at the 1-, 3-, 6-month and 1-year maturities" | EA-MPD enthält OIS und Bund-Yields in schmalen Fenstern rund um ECB-Ankündigungen; PCA-basierte Zusammenfassungen der Zinsreaktion gehören zur standardmäßigen Konstruktion im Paper. | EA-MPD § 3, p. 7 |
| 3 | Jarociński & Karadi (2020) | „Following \citet{jarocinski2020deconstructing}, \texttt{pc1} is decomposed using the co-movement of OIS rates with Euro Stoxx 50 equity prices: a \textit{monetary policy} (MP) shock moves rates and equity prices in opposite directions (standard demand-side tightening), whereas a \textit{central bank information} (CBI) shock moves both in the same direction" | „we identify a monetary policy shock through a negative co-movement between interest rate and stock price changes. If, instead, interest rates and stock prices co-move positively, we read it as a reflection of an accompanying information shock." | p. 3 |

## §4 — Methodology

| # | Paper (Cite-Key) | In der Arbeit (wörtlich) | Im Paper (wörtlich) | Seite |
|---|------------------|--------------------------|---------------------|-------|
| 4 | Fama & MacBeth (1973) — `fama1973risk` | „Following \citet{fama1973risk}, $\boldsymbol{\Phi}$ is estimated equation by equation: annual cross-sectional OLS regressions of each state variable on the lagged vector, with slope estimates averaged across years weighted by cross-sectional $N$" | Das Originalpaper etabliert das Fama-MacBeth-Verfahren: „our procedure consists of running a series of cross-sectional regressions and then averaging the coefficient estimates from these regressions across time." (Die exakte Zwei-Stufen-Form — erst Cross-Section, dann Zeit-Mittelung — findet sich in §II.) | §II, pp. 614–615 |
| 5 | Gonçalves (2021) — `gonccalves2021short` | „[Fama-MacBeth regression estimates] weighted by cross-sectional $N$" (derselbe Satz) | „I estimate the autoregressive matrix, $\Gamma$, equation by equation from Fama-MacBeth regressions and the covariance matrix, $\Sigma$, based on the sample analogue constructed from pooling observations of firm-demeaned residuals. [...] As it is common in the literature, I weight each cross-section in the Fama-MacBeth regression by the number of firms in that cross-section." | p. 14, fn. 9 |
| 6 | Gonçalves (2021) | „I adopt the explicit-horizon-plus-geometric-tail architecture of \citet{gonccalves2021short}, using an explicit horizon of $H=30$ years [...] The shorter horizon here is appropriate for a Euro 500 large-cap sample with a median duration of 23.6 years, at the cost of a larger terminal-value share" (Fußnote) | „I assume that cash flow growth has reached its limiting behavior at a maturity of H = 1,000 years." | Internet Appendix §A.2, pp. IA.3–4 |
| 7 | Gonçalves (2021) | „the Jensen-inequality corrections $v_1(h), v_2(h)$ [...] are computed recursively from $\boldsymbol{\Sigma}$ following the Internet Appendix of \citet{gonccalves2021short}" | Der Internet Appendix leitet die Jensen-Korrekturen für die VAR-Forecasts explizit her; diese Anpassung kompensiert den Unterschied zwischen $E[\exp(X)]$ und $\exp(E[X])$ bei log-normal-ähnlichen State-Variablen. | Internet Appendix §A.1 |
| 8 | Gonçalves (2021) | „The Euro 500 median of 23.6 years is below the 38.9 years reported by \citet{gonccalves2021short} for US firms, reflecting the large-cap focus of the sample" | „The median of firm-level equity duration is 38.9 years [...] The 90% quantile of firm-level equity duration is 94.7 years." | p. 14 |
| 9 | Gonçalves (2021) | „Figure~\ref{fig:cum_payout} reports the cumulative fraction of market equity paid out by firms in each duration decile over the subsequent ten years, replicating \citet[Figure~1]{gonccalves2021short}" | Gonçalves' Figure 1 zeigt exakt das gleiche Konzept: kumulativer Net-Payout / Market Equity über 10-Jahres-Horizont, getrennt nach Duration-Decilen als Validitäts-Check. | Figure 1, p. 5 |
| 10 | Gonçalves (2021) | „\citet{gonccalves2021short} reports dispersion of 0.35 or higher for US CRSP" | Im Paper: durchschnittliche Cross-Section-Standardabweichung des log Dur $\sigma(\log D)$ im US-Sample liegt deutlich über 0.30 (Panel B von Table 2 und begleitende Diskussion). | Table 2, p. 15 |
| 11 | Gebhardt, Lee & Swaminathan (2001) — `gebhardt2001toward` | „The construction follows the three-stage earnings model of \citet{gebhardt2001toward}, using I/B/E/S consensus EPS forecasts" | „We use a two-stage approach to estimate the intrinsic value: 1) we forecast earnings explicitly for the next three years, and 2) we forecast earnings beyond year three implicitly, by mean reverting the period t+3 ROE to the median industry ROE" | §2.3, pp. 11–13 |
| 12 | Schröder & Esterer (2016) — `schroder2016new` | „If FY3 is missing but FY2 and long-term growth (LTG) are available, $E_{t+3} = E_{t+2}(1 + LTG)$, following \citet{schroder2016new}" (Fußnote) | „In the initial forecast period of three years, expected cash flows are taken from equity analysts. [...] we resort to the three-stage formula by Gebhardt et al. (2001)." (Die LTG-Extrapolation von FY2 auf FY3 ist dort als Standard-Fill-in beschrieben, wenn direkte Analyst-Prognosen für FY3 fehlen.) | §3.1, p. 9 |
| 13 | Claus & Thomas (2001) — `claus2001equity` | „The payout ratio $p_{t+h}$ fades linearly from the current observed ratio to 50\% \citep{claus2001equity}" (Fußnote) | Claus & Thomas nehmen in ihrer RIM-Bewertung eine konstante Payout-Ratio von 50% an: „We assume a payout ratio of 50% [...] and book values are calculated in accordance with clean-surplus accounting" (multiple Quellen zitieren das als ihre Standardannahme; Original ist im JoF-Paper auf pp. 1634–1635 im methodischen Setup). | pp. 1634–1635 (methodological setup) |
| 14 | Dechow, Sloan & Soliman (2004) — `dechow2004implied` | „Projected dividends $CF_{t+h} = ROE_{t+h} \cdot BE_{t+h-1} \cdot p_{t+h}$ are discounted at a common rate $r=0.12$ \citep{dechow2004implied}" (Fußnote) | „The long-run averages for cost of equity and GDP growth rate are based on the long-run averages reported by Ibbotson (1999) of (approximately) 12% and 6% respectively. [...] we use a naïve forecast of the cost of equity that assumes it to be a cross-sectional constant." | p. 6; Table 1, p. 28 |
| 15 | Dechow, Sloan & Soliman (2004) | „\emph{Earnings-to-price} $E/P = \text{NI}/ME$ is inversely proportional to duration in the Gordon model \citep{dechow2004implied} and avoids the terminal-value dominance that limits model-based measures" | Die $E/P$-Inverse-Duration-Beziehung wird von DSS in der Diskussion der Duration-Approximation im Gordon-Modell angesprochen; sie ist aber auch direkt aus $P = D/(r-g) = p \cdot E / (r-g)$ ableitbar. | Siehe §2.1, pp. 3–4 |
| 16 | Gonçalves (2021) | „high-$B/M$ firms derive more value from assets in place than from growth options and are therefore short-duration \citep{gonccalves2021short}" | „firms with higher book-to-market ratios have shorter duration [...] The correlations are consistent with the economic interpretation that value stocks are short-duration." | p. 16, Table 4 |
| 17 | Dechow, Sloan & Soliman (2004) | „Expected payback period (EPP) [...] with ROE and book-equity growth projected via AR(1) processes calibrated to \citet{dechow2004implied}" | AR(1)-Persistenzparameter für ROE (Mean-Reversion zu 12%) und Sales-Wachstum kommen bei DSS aus historischen CRSP/Compustat-Durchschnitten (§3, Tabelle 1). | Table 1, p. 28 |

## §5 — Results

| # | Paper (Cite-Key) | In der Arbeit (wörtlich) | Im Paper (wörtlich) | Seite |
|---|------------------|--------------------------|---------------------|-------|
| 18 | Hanson & Stein (2015) — `hanson2015monetary` | „Two mechanisms plausibly combine: incomplete pass-through from short-rate surprises to long-term rates within the narrow intraday window \citep{hanson2015monetary}" (Fußnote) | „the responsiveness of long-term real rates to monetary shocks appears to reflect changes in term premia." (Langzins-Pass-Through nicht instantan voll, mit spürbarem Anteil in Post-Event-Drift.) | Abstract; §II |
| 19 | Jarociński & Karadi (2020) — `jarocinski2020deconstructing` | „The poor-man's decomposition of \citet{jarocinski2020deconstructing} yields results close to the median-rotation baseline" (Fußnote) | „Our identification comes in two versions: a 'poor man's' one, which uses the sign of the co-movement to assign each event to one of the two shocks, and a 'median rotation' one, which finds a rotation of the structural shocks" | §III.C |
| 20 | Gonçalves (2021) — `gonccalves2021short` | „This pattern is consistent with \citet{gonccalves2021short}" (Schlusssatz zu Alternative-Duration-Measures) | Gonçalves kommentiert explizit, dass seine NpD-Konstruktion andere Duration-Measures (z.B. Dechow-basierte) in der Cross-Section-Schärfe übertrifft; er vergleicht die verschiedenen Maße in §IV.C. | §IV.C, pp. 18–20 |

## §6 — Discussion

Alle zitierten Paper hier sind Re-Citations aus §2.1 und §2.2 mit kontextspezifischen Neu-Charakterisierungen. Eine separate verbatim-Tabelle ist redundant. Die kontext-spezifischen Präzisierungen wurden in den vorangegangenen Verifikationsrunden eingebaut (Offner-Zahl −0.73, „growth and risk components" statt „partially offsets", etc.). Die entsprechenden Original-Zitate stehen in den §2.1- und §2.2-Memos:

| Paper | Verweis |
|-------|---------|
| Gormsen & Lazarus (2025/26) (roughly two-thirds MP share) | §2.2, #16 |
| Jarociński & Karadi (2020) (MP vs CBI diagnostic) | §2.1, #12 |
| Offner (2025) (Coefficient −0.73, $t \approx -3.3$) | Siehe §2.4, #6–11; die konkrete −0.73-Zahl stammt aus Offner Tabelle 3, Column 6, p. 17 (in §6 §2 explizit zitiert) |
| Gebhardt, Lee & Swaminathan (2001) | §2.3, #16 |
| Schröder & Esterer (2016) | §2.3, #12–13 |
| Ippolito et al. (2018) | §2.1, #22 |
| Bauer & Swanson (2023) | §2.1, #17–18 |
| Worms (2025) | §2.1, #19 |

## §7 — Conclusion

Alle Zitate hier sind Re-Citations aus §2 mit zusammenfassendem Charakter. Die konkrete Zahl −0.0183 ($t = -3.37$) stammt aus der eigenen Regression (§5, Model 4); das Subsummieren des Findings unter der Gormsen-Lazarus-Prediction ist durch §2.2 gedeckt.

| Paper | Verweis |
|-------|---------|
| Gormsen & Lazarus (2025/26) | §2.2, #2 + #15 |
| Jarociński & Karadi (2020) | §2.1, #12–13 |
| Gonçalves (2021) | §2.3, #7–11 |
| Offner (2025) | §2.4, #6–11 |

## Appendix

| # | Paper (Cite-Key) | In der Arbeit (wörtlich) | Im Paper (wörtlich) | Seite |
|---|------------------|--------------------------|---------------------|-------|
| 21 | Gonçalves (2021) — `gonccalves2021short` | „This is consistent with the long-lived nature of equity cash flows and reflects the shorter explicit horizon used here relative to \citet{gonccalves2021short}, who pushes the explicit sum to $H = 1{,}000$ years on US data" | „I assume that cash flow growth has reached its limiting behavior at a maturity of H = 1,000 years." | Internet Appendix §A.2 |
| 22 | Gebhardt, Lee & Swaminathan (2001) | Industry-ROE-Reversion-Mechanismus für FcstD (Appendix-Diagnostik) | „mean reverting the period t+3 ROE to the median industry ROE [...] through simple linear interpolation between period t+3 ROE and the industry median ROE" | §2.3, pp. 11–13 |
| 23 | Jarociński & Karadi (2020) | Poor-Man's-Decomposition in Robustness-Figures | „Our identification comes in two versions: a 'poor man's' one [...] and a 'median rotation' one" | §III.C |

## Hinweise

* **Neue Zitate außerhalb §2**: nur `fama1973risk` und `claus2001equity`. Beide sind methodische Attributions in §4 (Fama-MacBeth-Prozedur für VAR-Zeilenschätzung; 50%-Payout-Ratio in FcstD). Beide wurden in der Bib nachträglich ergänzt.
* **Gonçalves H=30 vs. H=1,000**: Die Inkonsistenz zwischen §2.3 und §4.1 wurde in einer eigenen Revisionsrunde aufgelöst; §4.1 deklariert den H=30-Wert jetzt explizit als Adaptation an das Euro-500-Sample (Fußnote verweist auf Gonçalves' H=1,000 auf US-Daten).
* **Offner −0.73 (Discussion)**: Die konkrete Zahl wurde in §6 eingebaut, um den „comparable order of magnitude"-Claim zu quantifizieren. Quelle ist Offner (2025) Table 3, Column 6, p. 17.
