## Open-Source Analysis Tool
We provide a free Python script (`bio_pore_analyzer.py`) in this repository to automatically categorize your raw scaffold data into Parvo, Medio, and Magno distributions and generate publication-ready figures.

# 3D Bioprinting Pore Nomenclature & Standards

A centralized, open-access reference repository dedicated to standardizing pore terminology, sizing classifications, and structural ontologies within the field of 3D bioprinting and hydrogel biofabrication.

## The Nomenclature Problem in Biofabrication
Historically, pore classifications have relied strictly on the **IUPAC nomenclature** (categorizing pores into *micro-* [< 2 nm], *meso-* [2–50 nm], and *macro-* [> 50 nm]). While perfectly suited for physical chemistry and material science, this framework completely breaks down when applied to tissue engineering and 3D bioprinting, where cellular interactions require pore scales that are several orders of magnitude larger.

To bridge this interdisciplinary gap, this repository hosts the specialized, field-specific size classification proposed by **Trifonov et al. (2024)**, establishing a cohesive lexicon tailored specifically to hydrogels and bioprinted constructs.

---

## Standardized Bio-Pore Sizing Framework

For interconnected pore networks within bioprinted hydrogels and cellular scaffolds, the following nomenclature is recommended based on biological and mass-transport relevance:

### 1. Parvo-pores ($d < 25\ \mu\text{m}$)
* **Characteristics:** Microscopic pores typically found within the bulk hydrogel matrix or crosslinked polymer networks.
* **Biological Context:** Primarily responsible for the diffusion of small molecules, essential nutrients, signaling factors, and metabolic waste. They are generally too small to allow active cellular migration or infiltration.

### 2. Medio-pores ($25\ \mu\text{m} < d < 100\ \mu\text{m}$)
* **Characteristics:** Intermediate-sized voids that act as transition zones within the printed matrix.
* **Biological Context:** Play a critical role in early-stage cellular anchoring, local tissue bridging, and facilitating the sprouting of micro-capillaries (early angiogenesis).

### 3. Magno-pores ($d > 100\ \mu\text{m}$)
* **Characteristics:** Macroscopic, structurally defined channels typically dictated by the 3D printer's toolpath and filament deposition spacing.
* **Biological Context:** Essential for macro-vascularization, deep cellular infiltration, host tissue ingrowth, and the structural integration of the bio-printed implant post-transplantation.

---

## Summary Comparison: IUPAC vs. Biofabrication Ontology

| Sizing Scale | IUPAC Definition (Classical Materials Science) | Modern Biofabrication Terminology (Trifonov et al., 2024) | Primary Biological/Functional Role |
| :--- | :--- | :--- | :--- |
| **$< 2\text{ nm}$** | Micropores | *Intra-network / Sub-parvo spaces* | Sub-cellular molecular sieving |
| **$2\text{ nm} - 50\text{ nm}$** | Mesopores | *Intra-network / Sub-parvo spaces* | Hydrogel swelling & hydration kinetics |
| **$50\text{ nm} - 25\ \mu\text{m}$** | Macropores | **Parvo-pores** ($d < 25\ \mu\text{m}$) | Basic nutrient and gas diffusion |
| **$25\ \mu\text{m} - 100\ \mu\text{m}$**| Macropores | **Medio-pores** ($25 < d < 100\ \mu\text{m}$) | Cell anchoring & capillary sprouting |
| **$> 100\ \mu\text{m}$** | Macropores | **Magno-pores** ($d > 100\ \mu\text{m}$) | Macro-vascularization & tissue ingrowth |

---

## Implementation & How to Cite

Researchers, manuscript reviewers, and tissue engineers are encouraged to adopt this terminology in their *Materials and Methods* sections or *Introduction* frameworks to avoid ambiguity. 

If you are using this nomenclature framework in your research, please cite the foundational review paper:

```text
Trifonov, A., Shehzad, A., Mukasheva, F., Moazzam, M., & Akilbekova, D. (2024). Reasoning on Pore Terminology in 3D Bioprinting. Gels, 10(2), 153. [https://doi.org/10.3390/gels10020153](https://doi.org/10.3390/gels10020153)
