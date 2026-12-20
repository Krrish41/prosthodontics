# -*- coding: utf-8 -*-
"""
Interactive data presets, comparison pairs, spotters, and 15-mark exam rubric
for Prosthodontics Pro.
"""

CLASSIFICATION_PRESETS = {
    "cd_ch02_diagnosis_evaluation_history": {
        "title": "M.M. House (1950) Mental Attitude Explorer",
        "types": [
            {
                "name": "Class I: Philosophical",
                "badge": "Best Prognosis",
                "hemodynamics": "Rational | Composed | Rapid Adaptation",
                "summary": "Accepts complete denture treatment as a normal procedure for health and appearance. Learns to adjust rapidly; best attitude for treatment acceptance."
            },
            {
                "name": "Class II: Exacting",
                "badge": "High Expectations",
                "hemodynamics": "Methodical | Precise | Demands Explanation",
                "summary": "Comfortable only when every step is explained in detail. Intelligent/understanding patients can be the best; others require extra education and mutual agreement before starting."
            },
            {
                "name": "Class III: Indifferent",
                "badge": "Questionable / Unfavourable",
                "hemodynamics": "Apathetic | Unmotivated | Blames Dentist",
                "summary": "Lacks concern, ignores instructions, uncooperative. Recommend patient education programme first; refuse treatment if interest cannot be stimulated."
            },
            {
                "name": "Class IV: Hysterical",
                "badge": "Unfavourable",
                "hemodynamics": "Emotionally Unstable | Excitable | Apprehensive",
                "summary": "Symptoms often tied to systemic health rather than dental issues. Requires psychiatric counselling prior to prosthodontic treatment."
            }
        ]
    },
    "cd_ch02_clinical_examination": {
        "title": "Atwood Residual Ridge & Soft Palate Classification Explorer",
        "types": [
            {
                "name": "Atwood Order I & II",
                "badge": "Early Stages",
                "hemodynamics": "Order I: Pre-extraction | Order II: Post-extraction",
                "summary": "Initial socket and pre-extraction ridge states prior to functional remodelling."
            },
            {
                "name": "Atwood Order III (High Well Rounded)",
                "badge": "Favourable",
                "hemodynamics": "High Vertical Height | Rounded Contour",
                "summary": "Provides strong support and lateral stability; ideal ridge has a high, flat crest with nearly parallel sides."
            },
            {
                "name": "Atwood Order IV (Knife-Edge)",
                "badge": "Poorest Prognosis",
                "hemodynamics": "Thin Sharp Crest | High Soreness Risk",
                "summary": "Cannot withstand occlusal forces and easily becomes sore; mandatory relief during final impression making."
            },
            {
                "name": "Atwood Order V & VI",
                "badge": "Advanced Resorption",
                "hemodynamics": "Order V: Low Well Rounded | Order VI: Depressed",
                "summary": "Marked loss of vertical ridge height affording minimal resistance to horizontal denture displacement."
            }
        ]
    },
    "cd_ch02_radiographic_treatment_planning_pdi": {
        "title": "ACP Prosthodontic Diagnostic Index (PDI) Explorer",
        "types": [
            {
                "name": "PDI Class I (Ideal / Minimal)",
                "badge": "Bone >= 21 mm",
                "hemodynamics": "Ideal MM Relation | Resists Movement | Favourable Muscle",
                "summary": "Least mandibular vertical bone height >= 21 mm; treatable by conventional complete dentures."
            },
            {
                "name": "PDI Class II (Moderately Compromised)",
                "badge": "Bone 16-20 mm",
                "hemodynamics": "Appropriate Relation | Limited Muscle Compromise",
                "summary": "Continued physical degradation; maxillary ridge still resists denture base movement; muscle attachments exert limited compromise."
            },
            {
                "name": "PDI Class III (Substantially Compromised)",
                "badge": "Bone 11-15 mm",
                "hemodynamics": "Limited Interarch Space | Minimal Ridge Resistance",
                "summary": "Angle Class I, II, or III relation; limited interarch space; muscle attachments compromise denture base stability and retention."
            },
            {
                "name": "PDI Class IV (Severely Compromised)",
                "badge": "Bone <= 10 mm",
                "hemodynamics": "No Ridge Resistance | Surgical Reconstruction",
                "summary": "Most debilitated complete edentulism; surgical reconstruction usually indicated and specialized prosthodontic techniques required."
            }
        ]
    },
    "cd_ch04_principles_objectives_classifications": {
        "title": "Complete Denture Impression Theories Explorer",
        "types": [
            {
                "name": "Mucostatic (Passive)",
                "badge": "Richardson / Page",
                "hemodynamics": "Resting Mucosa | Plaster | No Border Mould",
                "summary": "Oversized tray with spacer; short flanges; good stability but poor peripheral seal and retention."
            },
            {
                "name": "Mucocompressive (Pressure)",
                "badge": "Carole Jones",
                "hemodynamics": "Compressed Tissue | Rebound Risk",
                "summary": "Compound/wax/soft liners or closed mouth; good initial retention but tissue rebound dislodges at rest and accelerates resorption."
            },
            {
                "name": "Selective Pressure",
                "badge": "Boucher (Preferred)",
                "hemodynamics": "Load Stress Zones | Relieve Weak Zones",
                "summary": "Custom tray contacts primary stress-bearing zones and relieves non-stress areas; maximum physiologic coverage and preservation."
            }
        ]
    },
    "cd_ch04_maxillary_landmarks_pps": {
        "title": "Maxillary PPS Recording Methods Explorer",
        "types": [
            {
                "name": "Functional Cast Scraping",
                "badge": "1-1.5 mm / 0.5-1 mm",
                "hemodynamics": "Master Cast | T-Burnisher + Indelible Pencil",
                "summary": "Deepest 1-1.5 mm at 1/3 anterior to PVL each side; 0.5-1 mm midpalatine raphe; verify with mouth mirror on 'ah'."
            },
            {
                "name": "Fluid Wax Technique",
                "badge": "Physiological",
                "hemodynamics": "FH 30 deg Down | 4-6 min Intraoral",
                "summary": "Painted on ZOE/plaster final impression before master cast pour; glossy = contact, dull = add wax."
            },
            {
                "name": "Low-Fusing Compound",
                "badge": "Greenstick",
                "hemodynamics": "Physiological | Border-Seal Tracing",
                "summary": "Follows same physiological head/tongue position principles as fluid wax."
            },
            {
                "name": "Arbitrary Scraping",
                "badge": "Discouraged",
                "hemodynamics": "Lab Ledge Along Imaginary PVL",
                "summary": "Technician-cut notch without clinical delineation; risks underextension or severe over-postdamming."
            }
        ]
    },
    "cd_ch04_special_tray_prep_tp2_ch06": {
        "title": "Cold-Cure Acrylic Polymerization Stages",
        "types": [
            {
                "name": "1. Wet Sandy & 2. Early Stringy",
                "badge": "Too Wet",
                "hemodynamics": "3:1 P:L by Volume | Fine Filaments",
                "summary": "Initial monomer-polymer wetting; wait before shaping."
            },
            {
                "name": "3. Late Stringy & 4. Dough Stage",
                "badge": "Manipulate Here",
                "hemodynamics": "Long Strings -> Workable 2 mm Sheet",
                "summary": "Optimal window to roll 2 mm sheet and adapt centre-to-periphery over cast."
            },
            {
                "name": "5. Rubbery Stage",
                "badge": "DO NOT TOUCH",
                "hemodynamics": "High Elastic Memory",
                "summary": "Manipulation during rubbery stage causes severe permanent warpage."
            },
            {
                "name": "6. Stiff Stage",
                "badge": "Set Complete",
                "hemodynamics": "Trim to Carved Cast Groove",
                "summary": "Polymerization nearly complete; finish borders and store acrylic tray in water."
            }
        ]
    }
}

COMPARISON_PAIRS = [
    {
        "id": "comp_house_mental_attitude",
        "title": "House Classification of Mental Attitude (Classes I-IV)",
        "table": [
            ["Class I: Philosophical", "Rational, composed, accepts CD as normal", "**Best prognosis**; rapid adjustment"],
            ["Class II: Exacting", "Methodical, precise, demands step-by-step explanation", "Good if intelligent; extra pre-treatment education needed"],
            ["Class III: Indifferent", "Apathetic, unmotivated, blames others", "Questionable/unfavourable; educate first or refuse"],
            ["Class IV: Hysterical", "Emotionally unstable, excitable, apprehensive", "Unfavourable; **psychiatric counselling** first"]
        ]
    },
    {
        "id": "comp_soft_palate",
        "title": "Soft Palate Configurations (Classes I, II, III)",
        "table": [
            ["Class I", "< 10 degrees (nearly horizontal)", "**> 5 mm**", "Most favourable; widest posterior palatal seal"],
            ["Class II", "45 degrees", "3 to 5 mm", "Moderately favourable"],
            ["Class III", "70 degrees", "< 3 mm", "Least favourable; associated with V-shaped palate"]
        ]
    },
    {
        "id": "comp_wright_tongue",
        "title": "Wright's Tongue Positions (Classes I, II, III)",
        "table": [
            ["Class I", "Floor of mouth, tip forwards slightly below lower incisors", "Floor stays high; **best lingual flange seal**"],
            ["Class II", "Flattened and broadened, tip in normal position", "Floor drops; unfavourable seal"],
            ["Class III", "Retracted and depressed, tip curled up/down or assimilated", "Floor drops; poor lingual seal (unfavourable)"]
        ]
    },
    {
        "id": "comp_maxilla_vs_mandible_landmarks",
        "title": "Maxillary vs Mandibular Denture Foundation",
        "table": [
            ["Denture-bearing area", "~24 cm2", "~14 cm2"],
            ["Primary stress-bearing", "Horizontal hard palate slopes (+ posterolateral ridge, TP2)", "Buccal shelf area (cortical bone)"],
            ["Labial frenum", "Passive (no muscle fibers)", "Active & sensitive (orbicularis oris)"],
            ["Posterior border", "Hamular notches + AVL/PVL + fovea", "Retromolar pads (1/2 to 2/3 covered)"]
        ]
    },
    {
        "id": "comp_prelim_materials",
        "title": "Preliminary Impression Materials: Compound vs Alginate vs Putty",
        "table": [
            ["Impression compound", "Nonperforated metal | 5-6 mm", "Easy to refine | Pour 30 min (TP2) / 1 h (TPR)"],
            ["Alginate", "Perforated | 2-3 mm", "Remake if deficient | Snap removal | Pour immediately"],
            ["Silicone putty", "Nonperforated + adhesive", "Hard to refine | Snap removal | Delayed pour OK"]
        ]
    }
]

SPOTTER_HOTSPOTS = [
    {
        "id": "spot_ch02_atwood_iv",
        "title": "Atwood Order IV Knife-Edge Ridge",
        "clue": "Thin, sharp residual ridge crest lacking cortical broad support, easily traumatized under vertical occlusal loading.",
        "diagnosis": "Atwood Order IV (Knife-edge) Residual Alveolar Ridge.",
        "viva_pearl": "Carries the poorest prognosis among ridge contours; requires selective relief during impression making."
    },
    {
        "id": "spot_ch02_soft_palate_iii",
        "title": "Class III Soft Palate & V-Shaped Vault",
        "clue": "Steep 70-degree palatal flexure immediately posterior to a narrow V-shaped hard palate, leaving < 3 mm of compressible seal tissue.",
        "diagnosis": "Class III Soft Palate Configuration.",
        "viva_pearl": "Least favourable for posterior palatal seal development and maxillary denture retention."
    },
    {
        "id": "spot_ch02_wical_swoope",
        "title": "Wical and Swoope Panoramic Bone Ratio",
        "clue": "Measurement D taken from inferior border of mandible to inferior margin of mental foramen on an edentulous OPG.",
        "diagnosis": "Wical and Swoope Mandibular Resorption Assessment (Original height = 3 x D).",
        "viva_pearl": "Class I mild <= 1/3 lost; Class II moderate 1/3-2/3 lost; Class III severe > 2/3 lost."
    },
    {
        "id": "spot_ch04_masseteric_notch",
        "title": "Masseteric Notch on Mandibular Impression",
        "clue": "Rapid inward convergence at the distobuccal border of a lower impression immediately anterior to the retromolar pad.",
        "diagnosis": "Masseteric Notch (formed by anterior masseter fibres pushing buccinator medially).",
        "viva_pearl": "Overextension here causes soreness and lifts the mandibular denture during clenching."
    },
    {
        "id": "spot_ch04_cupids_bow_avl",
        "title": "Cupid's Bow Anterior Vibrating Line",
        "clue": "Double-curved line traced on the anterior soft palate during Valsalva manoeuvre, dipping forward medially at posterior nasal spine.",
        "diagnosis": "Anterior Vibrating Line (AVL) defining anterior boundary of Posterior Palatal Seal.",
        "viva_pearl": "Scraped functionally to 1-1.5 mm deepest at 1/3 anterior to PVL, and 0.5-1 mm across the midpalatine raphe."
    }
]

EXAM_RUBRIC_CRITERIA = [
    {
        "section": "1. Verbatim Definitions & Terminology",
        "weight": "2 Marks",
        "criteria": "Exact textbook/GPT definitions with source tag and page citation, zero paraphrasing."
    },
    {
        "section": "2. Classifications (Authors & Classes)",
        "weight": "3 Marks",
        "criteria": "Named classifications (House, Leon Williams, Atwood, Neil, Wright, ACP PDI) with all classes accurately described."
    },
    {
        "section": "3. Applied Anatomy & Governing Principles",
        "weight": "3 Marks",
        "criteria": "Every landmark stated as what it is followed by its prosthodontic significance (support, retention, stability, seal)."
    },
    {
        "section": "4. Diagnostic Sequence, Materials & Precautions",
        "weight": "3 Marks",
        "criteria": "Systematic history, systemic/medication considerations, facebow-mounted casts, panoramic radiograph, and 5-step mouth preparation."
    },
    {
        "section": "5. Comparisons, Errors & Viva Pearls",
        "weight": "2 Marks",
        "criteria": "Clean comparative matrices, failure prevention, and exact numerical cutoffs (e.g., PDI mm thresholds, 3-5 day diet, <10/45/70 deg)."
    },
    {
        "section": "6. Must-Draw Labelled Schematics",
        "weight": "2 Marks",
        "criteria": "Neat, labelled line drawings (face forms, profiles, Atwood orders, soft palate, lateral throat form, tongue positions, Wical-Swoope)."
    }
]
