# Arctic Mercury Box Model

## Model code accompaniment for Zolkos et al. (2026)
Riverine discharges are large sources of inorganic mercury (Hg) to the Arctic Ocean and atmosphere. However, data on monomethylmercury (MeHg), the main Hg species that biomagnifies in food webs, are sparsely available for Arctic rivers. Here we report a mean annual MeHg concentration across six major Arctic rivers between 2020 and 2024 of 0.06 ± 0.04 ng L–1. Riverine MeHg fluxes were significantly higher during the spring-summer thaw period (Tukey’s honest significant difference; p < 0.01) compared to other seasons, and a redundancy analysis suggested MeHg fluxes are comobilized with organic matter and modulated by peatland water storage. Upscaled riverine MeHg discharges from the pan-Arctic watershed were 400 ± 36 kg y–1. Results from an updated geochemical model for the Arctic Ocean forced using Hg inputs from rivers from this study suggest direct MeHg discharges only contribute approximately 2.6% (range: 2.3–3.7%) to the MeHg reservoir in the polar mixed layer. By contrast, inorganic Hg inputs from rivers produce approximately 12% of the MeHg reservoir in the upper ocean (0–200 m), based on ranges of methylation and demethylation rates from past work. Thus, climate-driven changes in inorganic Hg loading from rivers are likely to be important determinants of future MeHg concentrations in the Arctic Ocean.

### Article citation:

 >   Methylmercury Export from Arctic Great Rivers: Magnitude, Controls, and Implications for Arctic Budgets (2026)
  Scott Zolkos; Colin P. Thackray; Prentiss H. Balcom; Suzanne E. Tank; James W. McClelland; Robert G.M. Spencer;
  Anya Suslova; Alexander Shiklomanov; Edda A. Mutter; Alexander V. Zhulidov; Tatiana Gurtovaya; Nikita Zimov;
  Sergey Zimov; Edwin Amos; David P. Krabbenhoft; Robert M. Holmes; Elsie M. Sunderland
   https://doi.org/10.1021/acs.est.6c06101

## Correspondence

For questions, bug fixes, comments, please contact Colin Thackray (colin_thackray@seas.harvard.edu)

## Model calculations
Model calculations are performed in the notebook arctic_ocean_box_model/arctic_box.ipynb

Intrinsic model rates are defined in arctic_ocean_box_model/rates.py and external forcing is defined in the model notebook.

## Prerequisites
 - boxey v1.0.0 (https://zenodo.org/records/14939082)
 - numpy (v2.3.0 used)

