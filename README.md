# Prosthodontics Pro — Master Study Suite & Monograph

### Comprehensive 15-Mark University Examination Blueprints, Clinical Prosthodontic Procedures & Interactive Study Portal for Final-Year BDS Prosthodontics

[![GitHub Pages](https://img.shields.io/badge/Live%20Web%20App-GitHub%20Pages-0284c7?style=for-the-badge&logo=github)](https://krrish41.github.io/prosthodontics/)
[![Exam Compendium PDF](https://img.shields.io/badge/Exam%20Compendium-Download%20PDF-0369a1?style=for-the-badge&logo=adobeacrobatreader)](https://krrish41.github.io/prosthodontics/Prosthodontics_Master_Notes.pdf)
[![Answer Standard](https://img.shields.io/badge/Answer%20Standard-15--Mark%20Format-38bdf8?style=for-the-badge)](Prosthodontics_Master_Notes.md)

---

## BDS Clinical Vault Multi-Portal Ecosystem

This repository is the **Year IV · Prosthodontics** portal in the BDS Clinical Vault examination ecosystem:

| Portal | Subject / Domain | Live Web Application | Master Monograph PDF | GitHub Repository |
| :--- | :--- | :--- | :--- | :--- |
| **Central Hub** | **BDS Clinical Vault** (Master Directory & Cockpit) | [Launch Hub](https://krrish41.github.io/bds-vault/) | — | [Krrish41/bds-vault](https://github.com/Krrish41/bds-vault) |
| **Paper I** | **General Surgery Pro** (Surgical Principles & Trauma) | [Launch Portal](https://krrish41.github.io/general-surgery/) | [Download PDF](https://krrish41.github.io/general-surgery/General_Surgery_Master_Notes.pdf) | [Krrish41/general-surgery](https://github.com/Krrish41/general-surgery) |
| **Paper II** | **General Medicine Pro** (Internal Medicine & Therapeutics) | [Launch Portal](https://krrish41.github.io/General-Medicine/) | [Download PDF](https://krrish41.github.io/General-Medicine/General_Medicine_Master_Notes.pdf) | [Krrish41/General-Medicine](https://github.com/Krrish41/General-Medicine) |
| **Paper III** | **Oral Pathology Pro** (Maxillofacial Pathology & Spotters) | [Launch Portal](https://krrish41.github.io/Oral-Pathology/) | [Download PDF](https://krrish41.github.io/Oral-Pathology/Oral_Pathology_Master_Notes.pdf) | [Krrish41/Oral-Pathology](https://github.com/Krrish41/Oral-Pathology) |
| **Year IV** *(This)* | **Prosthodontics Pro** (Complete, Partial, Fixed & Maxillofacial Prosthodontics) | [Launch Portal](https://krrish41.github.io/prosthodontics/) | [Download PDF](https://krrish41.github.io/prosthodontics/Prosthodontics_Master_Notes.pdf) | [Krrish41/prosthodontics](https://github.com/Krrish41/prosthodontics) |

---

## Live Interactive Portal & Deliverables

- **Live Study Dashboard & Web App**: [https://krrish41.github.io/prosthodontics/](https://krrish41.github.io/prosthodontics/)
  - Real-time syllabus completion tracker with persistent checkmarks (`localStorage`).
  - Interactive **Audio Walkthrough Player** with speed controls (1x, 1.25x, 1.5x, 2x) and docked mobile bottom sheet.
  - Built-in **Pomodoro Focus Timer** (25m / 50m presets with audio chime).
  - Instant **Command Palette (`Ctrl + K`)** for curriculum search.
  - Timed **University Exam Simulator** with Prosthodontic 15-mark scoring rubric.
  - Active recall viva pearls, classification explorers, comparison pairs, and original vector schematics.
  - Dark Obsidian default (`#090a12`) with Precision Sky (`#38bdf8`) accents and Light mode toggle.
- **Master Exam Monograph (Typeset PDF)**: [`Prosthodontics_Master_Notes.pdf`](https://krrish41.github.io/prosthodontics/Prosthodontics_Master_Notes.pdf)
- **Master Markdown Notes**: [`Prosthodontics_Master_Notes.md`](Prosthodontics_Master_Notes.md)

---

## Prosthodontics 10-Tier University Examination Blueprint

Every topic adheres to the Prosthodontics adaptation of the 15-mark university exam matrix (`TPR Reference`):
1. **Definitions and terminology** (verbatim with source tag)
2. **Classification** (author names and complete class descriptions)
3. **Applied anatomy, landmarks or governing principles**
4. **Objectives, requirements, indications and contraindications**
5. **Armamentarium and materials**
6. **Step-by-step procedure** (clinical and laboratory)
7. **Errors, failures and complications**
8. **Comparison tables**
9. **Viva pearls and rapid review**
10. **Must-draw diagrams** (original labelled SVG schematics)

---

## Current Curriculum Coverage (Pilot)

- **Section 1 — Complete Dentures, Chapter 2: Diagnosis and Treatment Planning**
  - Topic 1: Diagnosis, Patient Evaluation & Case History in Complete Dentures
  - Topic 2: Clinical Examination: Extraoral & Intraoral Evaluation for Complete Dentures
  - Topic 3: Radiographic Examination, Treatment Planning & Prosthodontic Diagnostic Index (PDI)
  - Rapid Revision Master Cheat Sheet: Chapter 2 Numbers, Classifications & Chairside Protocols

---

## Repository Directory Structure

```text
├── content/
│   ├── cd_diagnosis_treatment_planning.py  # Complete Dentures Ch 2 topics
│   ├── cheat_sheet.py                      # Rapid Revision Master Cheat Sheet
│   ├── interactive_data.py                 # Classification presets, spotters, comparison pairs, rubric
│   ├── diagrams_data.py                    # Original inline SVG schematics, analogies & flashcards
│   └── formatter.py                        # Markdown/HTML parser, Precision Sky SVG icon library
├── portal-core/                            # Ecosystem design tokens, core-shell CSS, and engine JS
├── build_master_suite.py                   # Unified compilation script (MD + HTML + PDF + Web App)
├── index.html                              # Interactive study dashboard (GitHub Pages)
├── 404.html                                # Branded ecosystem routing fallback
├── Prosthodontics_Master_Notes.pdf         # Typeset university compendium PDF
├── Prosthodontics_Master_Notes.html        # Print-ready template
├── Prosthodontics_Master_Notes.md          # Complete master markdown text
├── topics.json                             # Topic index for hub aggregation
├── favicon.svg                             # Precision Sky Prosthodontics emblem
└── README.md                               # Repository documentation
```
