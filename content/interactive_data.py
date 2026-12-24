# -*- coding: utf-8 -*-
"""
Interactive data presets, comparison pairs, spotters, and 15-mark exam rubric
for Prosthodontics Pro.
"""

CLASSIFICATION_PRESETS = {
    "cd_ch01_ageing_nutrition": {
        "title": "Factors Affecting Nutritional Intake (TPR p52-53)",
        "types": [
            {
                "name": "Physiologic",
                "badge": "Factor 1",
                "hemodynamics": "Activity, Gut, Taste, Thirst",
                "summary": "Lower metabolic rate and caloric need."
            },
            {
                "name": "Cognitive",
                "badge": "Factor 2",
                "hemodynamics": "Dementia",
                "summary": "Mastication supports cortical blood flow."
            },
            {
                "name": "Oral",
                "badge": "Factor 3",
                "hemodynamics": "Xerostomia, Tooth Loss",
                "summary": "Soft, fat-rich diet preferred."
            },
            {
                "name": "Economic",
                "badge": "Factor 4",
                "hemodynamics": "Access",
                "summary": "Decides variety and adequacy."
            },
            {
                "name": "Psychological",
                "badge": "Factor 5",
                "hemodynamics": "Depression, Loneliness",
                "summary": "No desire to prepare or eat food."
            },
            {
                "name": "Pharmacological",
                "badge": "Factor 6",
                "hemodynamics": "Prescribed Drugs",
                "summary": "Digoxin, phenytoin, calcium channel blockers, H2 antagonists."
            }
        ]
    },
    "cd_ch01_residual_ridge_resorption": {
        "title": "Atwood's Classification of RRR (TPR p45-46)",
        "types": [
            {
                "name": "Order 1",
                "badge": "Pre-extraction",
                "hemodynamics": "Tooth Present",
                "summary": "Tooth in its socket."
            },
            {
                "name": "Order 2",
                "badge": "Post-extraction",
                "hemodynamics": "Empty Socket",
                "summary": "Sharp socket margins."
            },
            {
                "name": "Order 3",
                "badge": "High, Well Rounded",
                "hemodynamics": "Healed",
                "summary": "Good height and width."
            },
            {
                "name": "Order 4",
                "badge": "Knife-edged",
                "hemodynamics": "Width Lost",
                "summary": "Sharp crest."
            },
            {
                "name": "Order 5",
                "badge": "Low, Well Rounded",
                "hemodynamics": "Height Lost",
                "summary": "Short, smooth ridge."
            },
            {
                "name": "Order 6",
                "badge": "Depressed",
                "hemodynamics": "Concave",
                "summary": "Most advanced stage."
            }
        ]
    },
    "cd_ch01_definitions_surfaces_parts": {
        "title": "Surfaces of a Complete Denture (Fish 1948, TPR p55)",
        "types": [
            {
                "name": "Impression Surface",
                "badge": "Intaglio",
                "hemodynamics": "Retention, Stability, Support",
                "summary": "Contour determined by the impression."
            },
            {
                "name": "Occlusal Surface",
                "badge": "Contact",
                "hemodynamics": "Mastication, Stability",
                "summary": "Meets the opposing occlusal surface."
            },
            {
                "name": "Polished Surface",
                "badge": "Cameo",
                "hemodynamics": "Retention, Stability",
                "summary": "Contoured to lips, cheeks and tongue."
            }
        ]
    },
    "cd_ch01_denture_teeth_fabrication_steps": {
        "title": "Denture Teeth by Morphology (TP2 p27-30)",
        "types": [
            {
                "name": "Anatomic",
                "badge": "33 Degrees",
                "hemodynamics": "Balanced Occlusion",
                "summary": "Efficient, natural; magnifies horizontal force."
            },
            {
                "name": "Semi-anatomic",
                "badge": "About 20 Degrees",
                "hemodynamics": "Sears, Avery",
                "summary": "Channel tooth and scissor bite tooth."
            },
            {
                "name": "Non-anatomic",
                "badge": "0 Degrees",
                "hemodynamics": "Hall, Myerson, Nelson, Swenson",
                "summary": "Bruxism, resorbed ridge, neuromuscular disorder."
            },
            {
                "name": "Cross-bite",
                "badge": "Gysi 1927",
                "hemodynamics": "Palatal Cusp Only",
                "summary": "Posterior cross-bite cases."
            },
            {
                "name": "Metal Insert",
                "badge": "Hardy",
                "hemodynamics": "Vitallium Ribbon",
                "summary": "Metal-to-metal contact cuts better."
            }
        ]
    },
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
    "cd_ch03_denture_stomatitis": {
        "title": "Newton's Classification of Denture Stomatitis (TPR p109)",
        "types": [
            {
                "name": "Type 1",
                "badge": "Localized Simple",
                "hemodynamics": "Trauma",
                "summary": "Pin-point hyperaemia."
            },
            {
                "name": "Type 2",
                "badge": "Erythematous",
                "hemodynamics": "Denture Plaque",
                "summary": "Diffuse erythema of part or all of the denture-covered mucosa."
            },
            {
                "name": "Type 3",
                "badge": "Granular",
                "hemodynamics": "Denture Plaque",
                "summary": "Central hard palate and ridges; cryosurgery for crypts."
            }
        ]
    },
    "cd_ch03_hyperplasia_flabby_ulcer_cancer": {
        "title": "Soft Tissue Lesions of Denture Wearers (TPR p114-121)",
        "types": [
            {
                "name": "Epulis Fissuratum",
                "badge": "Hyperplasia",
                "hemodynamics": "Unstable or Long Flange",
                "summary": "Folds along the denture border."
            },
            {
                "name": "Fibroepithelial Polyp",
                "badge": "Hyperplasia",
                "hemodynamics": "Maxillary Denture Trauma",
                "summary": "Leaf-like, on the palate."
            },
            {
                "name": "Flabby Ridge",
                "badge": "Fibrous Replacement",
                "hemodynamics": "Excess Anterior Load",
                "summary": "Poor support; anterior maxilla."
            },
            {
                "name": "Traumatic Ulcer",
                "badge": "1-2 Days",
                "hemodynamics": "Border or Occlusion",
                "summary": "Heals in a few days after correction."
            },
            {
                "name": "Oral Cancer",
                "badge": "Non-healing",
                "hemodynamics": "Alcohol, Tobacco",
                "summary": "Recall every 6 months."
            }
        ]
    },
    "cd_ch03_burning_mouth_functional_indirect": {
        "title": "Aetiology of Burning Mouth Syndrome (TPR p122-123)",
        "types": [
            {
                "name": "Local",
                "badge": "Group 1",
                "hemodynamics": "Friction, Instability, Muscle",
                "summary": "Also parafunctional tongue activity and myofascial pain."
            },
            {
                "name": "Systemic",
                "badge": "Group 2",
                "hemodynamics": "Menopause Most Common",
                "summary": "B12 and iron deficiency, xerostomia, diabetes, medication, Parkinson disease."
            },
            {
                "name": "Psychogenic",
                "badge": "Group 3",
                "hemodynamics": "Depression, Anxiety",
                "summary": "Counselling; psychiatrist if needed."
            }
        ]
    },
    "cd_ch03_mouth_preparation_soft_tissue": {
        "title": "Procedures of Mouth Preparation (TPR p131)",
        "types": [
            {
                "name": "Elimination of Infection",
                "badge": "Step 1",
                "hemodynamics": "Teeth, Candida, Ulcers",
                "summary": "Treat before starting."
            },
            {
                "name": "Elimination of Pathology",
                "badge": "Step 2",
                "hemodynamics": "Tumours, Cysts",
                "summary": "Educate, then treat or excise."
            },
            {
                "name": "Conditioning of Tissues",
                "badge": "Step 3",
                "hemodynamics": "Rest and Soft Liners",
                "summary": "At least 48 hours without the old dentures."
            },
            {
                "name": "Nutritional Counselling",
                "badge": "Step 4",
                "hemodynamics": "Prevent Deficiency",
                "summary": "Important when metabolism is compromised."
            },
            {
                "name": "Preprosthetic Surgery",
                "badge": "Step 5",
                "hemodynamics": "Teeth, Soft Tissue, Bone",
                "summary": "Also enlargement of the denture-bearing area."
            }
        ]
    },
    "cd_ch03_bony_surgery_ridge_enlargement": {
        "title": "Vestibuloplasty Methods (TPR p143)",
        "types": [
            {
                "name": "Mucosal Advancement",
                "badge": "Method 1",
                "hemodynamics": "Surgical Stent",
                "summary": "Mostly maxilla; may relapse."
            },
            {
                "name": "Secondary Epithelialization",
                "badge": "Method 2",
                "hemodynamics": "Secondary Intention",
                "summary": "50% relapse, so overcorrect."
            },
            {
                "name": "Epithelial Graft",
                "badge": "Method 3",
                "hemodynamics": "Primary Intention",
                "summary": "Most successful method."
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
    },
    "cd_ch04_custom_trays": {
        "title": "Custom Tray Types by Ridge Condition (TPR p258-263)",
        "types": [
            {
                "name": "Custom Tray with Spacer",
                "badge": "Ideal Ridge",
                "hemodynamics": "2 mm Spacer | 4 Stops 2 mm",
                "summary": "Uniform pressure; spacer stops at AVL (maxilla) and off the retromolar pad (mandible); medium body or monophase elastomer wash."
            },
            {
                "name": "Custom Tray with Relief (Close Fitting)",
                "badge": "Selective Pressure",
                "hemodynamics": "One Wax Layer on Relief Areas",
                "summary": "Papilla on crest, tender midpalatine suture, sharp mandibular crest; no spacer; ZOE paste wash."
            },
            {
                "name": "Custom Tray with Window",
                "badge": "Flabby Ridge",
                "hemodynamics": "Flabby Area Blocked Out",
                "summary": "Window over displaceable anterior tissue; ZOE under tray, impression plaster injected through window (or light + medium body)."
            }
        ]
    },
    "cd_ch04_border_moulding": {
        "title": "Border Moulding Techniques",
        "types": [
            {
                "name": "Sectional (Incremental)",
                "badge": "Greenstick Compound",
                "hemodynamics": "Section by Section | Temper ~50 deg C",
                "summary": "Each section moulded, chilled and trimmed in turn; best for beginners; soften-place-temper-form-insert-mould-remove-chill-trim."
            },
            {
                "name": "Single-Step (Simultaneous)",
                "badge": "Putty / Heavy Body / Polyether",
                "hemodynamics": "Whole Border at Once | Tray Adhesive",
                "summary": "One insertion; errors do not propagate; needs good tray support; greenstick not usable."
            },
            {
                "name": "Active vs Passive",
                "badge": "Patient vs Dentist",
                "hemodynamics": "Function vs Manual Manipulation",
                "summary": "Active: pucker, smile, tongue movements, open wide. Passive: dentist lifts and pulls lips and cheeks; usually combined."
            }
        ]
    },
    "cd_ch04_final_impressions": {
        "title": "Final Impression Methods (TPR p279-318)",
        "types": [
            {
                "name": "Custom Tray",
                "badge": "Routine",
                "hemodynamics": "Spacer / Relief / Window",
                "summary": "Border mould, cut back 0.5-1 mm, keep PPS material, drill escape holes, wash with ZOE or elastomer."
            },
            {
                "name": "Stock Tray",
                "badge": "Ideal Ridge, Short Time",
                "hemodynamics": "Putty or Compound + Wash",
                "summary": "More for maxilla; borders reduced 0.5 mm; light body after putty, ZOE after compound."
            },
            {
                "name": "Record Base with Occlusal Rims",
                "badge": "Atrophic Ridge",
                "hemodynamics": "Closed-Mouth Conditioner, Open-Mouth Wash",
                "summary": "Mostly mandible; tissue conditioner at least 10 min per application while talking, swallowing, smiling; pour immediately."
            }
        ]
    },
    "cd_ch04_definitive_cast_indexing": {
        "title": "Beading and Boxing Methods",
        "types": [
            {
                "name": "Wax Beading and Boxing",
                "badge": "ZOE (TPR)",
                "hemodynamics": "4 mm Bead | 10-15 mm Wall",
                "summary": "Bead 3-4 mm below border; boxing 10-15 mm (TPR) / at least 13 mm (TP2) above highest point; check leaks with water."
            },
            {
                "name": "Plaster-Pumice Boxing",
                "badge": "All Materials / Rubber Base",
                "hemodynamics": "1:1 Plaster:Pumice",
                "summary": "Investment acts as beading; pumice weakens plaster for easy separation; modelling clay 2-3 mm short of border."
            },
            {
                "name": "Caulking Compound + Paddle",
                "badge": "ZOE (TP2)",
                "hemodynamics": "Metal Strip | Scrap-Wax Paddle",
                "summary": "Compound beading 3-4 mm below flange contour; metal strip with rubber band; table tennis paddle stabilizes on vibrator."
            }
        ]
    },
    "cd_ch05_record_bases": {
        "title": "Record Base Materials (TPR p341-359)",
        "types": [
            {
                "name": "Autopolymerizing Resin",
                "badge": "Temporary | Most Used",
                "hemodynamics": "Sprinkle-on | Dough | Confined",
                "summary": "Stone-mould (Assadzadik and Yarmond 1975, 20 psi 20 min), wax-confined (LaVere and Freda 1974), flask-confined; finger-adapted dough rebounds."
            },
            {
                "name": "Shellac / Wax",
                "badge": "Temporary | Weak",
                "hemodynamics": "Reinforce + Stabilize",
                "summary": "Quick but distort; wire posteriorly (maxilla) and lingual to anterior crest (mandible); stabilize with ZOE, elastomer or resin."
            },
            {
                "name": "Permanent Bases",
                "badge": "Becomes Denture Base",
                "hemodynamics": "Heat-Cure | Fluid Resin | Metal",
                "summary": "Strong and accurate; metal adds weight to mandibular dentures but is costly and hard to reline."
            }
        ]
    },
    "cd_ch05_occlusal_rims": {
        "title": "Occlusal Rim Fabrication Methods (TPR p365-370)",
        "types": [
            {
                "name": "Rolled Wax",
                "badge": "Most Common",
                "hemodynamics": "Roll 1 cm (TPR) | Hot Plate",
                "summary": "Soften, roll without melting, adapt along arch, seal palatally, contour on hot plate, flame and wet-cotton polish."
            },
            {
                "name": "Metal Rim Former / Preformed",
                "badge": "Stock Shapes",
                "hemodynamics": "Pre-shaped Wax",
                "summary": "Wax cylinder compressed in a metal former, or commercial rims; adapted, sealed and shaped on the base."
            },
            {
                "name": "Compound Rim",
                "badge": "Rare",
                "hemodynamics": "Functionally Generated Records",
                "summary": "Impression compound rim made like the rolled wax technique."
            }
        ]
    },
    "cd_ch06_tmj_mandibular_movements": {
        "title": "Determinants of Mandibular Movement (TPR p396-421)",
        "types": [
            {
                "name": "Condylar Path",
                "badge": "Posterior Determinant",
                "hemodynamics": "Cannot Be Altered",
                "summary": "Glenoid fossa slope (S-shaped, TP2), muscles, ligaments, disc, teeth; recorded with protrusive records."
            },
            {
                "name": "Tooth Contact / Anterior Guidance",
                "badge": "Anterior Determinant",
                "hemodynamics": "Dentist Can Alter",
                "summary": "Balanced occlusion prevents deflection; incisal guidance absent in edentulous patients and set arbitrarily."
            },
            {
                "name": "Neuromuscular System",
                "badge": "Coordination",
                "hemodynamics": "Voluntary + Involuntary",
                "summary": "Muscles of mastication and suprahyoids; disorders such as Parkinsonism make movement uncoordinated."
            }
        ]
    },
    "cd_ch06_border_functional_movements": {
        "title": "Mandibular Movements by Extent",
        "types": [
            {
                "name": "Border",
                "badge": "Repeatable",
                "hemodynamics": "Beak | Diamond | Shield",
                "summary": "Limits set by anatomy; envelope of motion (Posselt); used to record jaw relations."
            },
            {
                "name": "Functional",
                "badge": "Within Envelope",
                "hemodynamics": "Tear Drop | 1-2 strokes/s",
                "summary": "Chewing (Murphy's 6 phases), swallowing, speech, yawning; used to verify records."
            },
            {
                "name": "Parafunctional",
                "badge": "Harmful",
                "hemodynamics": "Bruxism | Clenching",
                "summary": "Sustained, hard to control; about 4 h/day (TP2); affects records and prognosis."
            }
        ]
    },
    "cd_ch06_orientation_facebow": {
        "title": "Facebow Types (TPR p427-433; TP2 p144-146)",
        "types": [
            {
                "name": "Earpiece (Ear Bow)",
                "badge": "Arbitrary",
                "hemodynamics": "External Auditory Meatus",
                "summary": "Easier clinically; mounted behind the condylar centre on the articulator."
            },
            {
                "name": "Facia Type",
                "badge": "Arbitrary",
                "hemodynamics": "13 mm Anterior to Tragus",
                "summary": "Rods on the canthotragal point; mounted at the condylar centre; within 5 mm of the true axis."
            },
            {
                "name": "Kinematic (Hinge Bow)",
                "badge": "True Axis",
                "hemodynamics": "Pure Rotation | Opening <= 12 mm",
                "summary": "Mandibular clutch, rods moved until pure rotation; fully adjustable articulator; full mouth rehabilitation."
            }
        ]
    },
    "cd_ch06_vertical_relation": {
        "title": "Methods of Recording VDO (TPR p458-467)",
        "types": [
            {
                "name": "Physiologic: Rest-Based",
                "badge": "Niswonger",
                "hemodynamics": "VDO = VDR - 2-4 mm",
                "summary": "Most commonly used (TPR); verify freeway space by parting the lips at rest."
            },
            {
                "name": "Physiologic: Function-Based",
                "badge": "Phonetics | Power Point",
                "hemodynamics": "1-2 mm on 's' | Boos 1940",
                "summary": "Closest speaking space, swallowing threshold, central bearing tactile sense, bimeter power point, aesthetics."
            },
            {
                "name": "Mechanical",
                "badge": "Records & Landmarks",
                "hemodynamics": "Papilla-Incisor ~4 mm | 5 deg",
                "summary": "Ridge relations, pre-extraction photographs, silhouettes, casts, tattoo marks, former dentures."
            }
        ]
    },
    "cd_ch06_centric_relation_records": {
        "title": "Methods of Recording Centric Relation (TPR p477-485)",
        "types": [
            {
                "name": "Static",
                "badge": "Tentative Record",
                "hemodynamics": "Nick + Notch | Check Record",
                "summary": "Simple, one visit; unequal pressure and hard to verify; check record verifies CR at try-in."
            },
            {
                "name": "Functional (Chew-In)",
                "badge": "VD + CR",
                "hemodynamics": "Needle-House | Patterson | Meyer",
                "summary": "Patient grinds the record to height; needs stable bases and good coordination."
            },
            {
                "name": "Graphic",
                "badge": "Most Accurate",
                "hemodynamics": "Gothic Arch | Pantograph",
                "summary": "Central bearing device; apex of arrow point = CR."
            }
        ]
    },
    "cd_ch06_graphic_eccentric_records": {
        "title": "Eccentric Records (TPR p512-515)",
        "types": [
            {
                "name": "Protrusive",
                "badge": "One Record",
                "hemodynamics": "5-6 mm Forward",
                "summary": "Sets horizontal condylar inclination; gothic arch record only for semi-adjustable articulators."
            },
            {
                "name": "Lateral",
                "badge": "Two Records",
                "hemodynamics": "Right + Left",
                "summary": "Each sets the lateral condylar inclination of the opposite side; else Hanau L = H/8 + 12."
            },
            {
                "name": "Pantographic",
                "badge": "Three Planes",
                "hemodynamics": "Six Flags (TP2)",
                "summary": "Most accurate; transferred to a fully adjustable articulator; mainly full mouth rehabilitation."
            }
        ]
    },
    "cd_ch07_articulators_classification": {
        "title": "Michigan Workshop Classification, 1972 (TPR p524-541)",
        "types": [
            {
                "name": "Class I",
                "badge": "Nonadjustable",
                "hemodynamics": "Vertical Motion Only",
                "summary": "Simple holder, single static registration: slab, hinge (Gariot 1805), barn door hinge."
            },
            {
                "name": "Class II",
                "badge": "Nonadjustable",
                "hemodynamics": "No Facebow | A, B, C",
                "summary": "Eccentric motion not oriented to the TMJ: A average values, B arbitrary theories, C engraved records (House)."
            },
            {
                "name": "Class III",
                "badge": "Semi-adjustable",
                "hemodynamics": "Facebow | A, B",
                "summary": "Part of the condylar motion: A protrusive record only (Hanau H, Dentatus), B protrusive and some lateral records (Panadent)."
            },
            {
                "name": "Class IV",
                "badge": "Fully Adjustable",
                "hemodynamics": "3D Dynamic Records",
                "summary": "A stereographic engraving (TMJ articulator, Swanson 1965), B pantographic tracing (six styli)."
            }
        ]
    },
    "cd_ch07_mounting_programming": {
        "title": "Articulators Used for Complete Dentures (TPR p541-563)",
        "types": [
            {
                "name": "Mean Value",
                "badge": "Centric Balance Only",
                "hemodynamics": "110 mm | 30 deg | 5 deg",
                "summary": "Class II three-point articulator; both casts mounted with the tentative centric record and occlusal plane thread."
            },
            {
                "name": "Dentatus",
                "badge": "Class IIIA Nonarcon",
                "hemodynamics": "Zero: HCI 40 | LCI 20",
                "summary": "Fixed 110 mm intercondylar distance, curved calibrated incisal pin, facebow and protrusive record."
            },
            {
                "name": "Hanau Wide Vue",
                "badge": "Arcon",
                "hemodynamics": "Zero: 30 | 30 (TP2)",
                "summary": "Roll pin behind and orbital indicator in front; adjustable incisal table with lateral wings."
            }
        ]
    },
    "cd_ch08_denture_occlusion_requirements": {
        "title": "Occlusal Units of a Complete Denture (TP2 p203-204)",
        "types": [
            {
                "name": "Incisal Unit",
                "badge": "Four Incisors",
                "hemodynamics": "Contact in Protrusion Only",
                "summary": "Sharp units, shallow incisal guidance, increased horizontal overlap for settling."
            },
            {
                "name": "Working Unit",
                "badge": "Canine + Posteriors",
                "hemodynamics": "Group Function",
                "summary": "Side the mandible moves towards; cusps for efficiency, narrow teeth, centred load."
            },
            {
                "name": "Balancing Unit",
                "badge": "Opposite Side",
                "hemodynamics": "Smooth Gliding Contacts",
                "summary": "Second molars contact in protrusion; contact with the working side at the end of the chewing cycle."
            }
        ]
    },
    "cd_ch08_balanced_occlusion_concepts": {
        "title": "Types of Balanced Occlusion (TP2 p205-206)",
        "types": [
            {
                "name": "Unilateral",
                "badge": "Not for CD",
                "hemodynamics": "One Side Only",
                "summary": "Smooth simultaneous glide on one side; pertains to fixed partial dentures."
            },
            {
                "name": "Bilateral",
                "badge": "Complete Dentures",
                "hemodynamics": "At Least 3 Contacts",
                "summary": "Both sides in centric and eccentric positions; spreads the load across the arch."
            },
            {
                "name": "Protrusive",
                "badge": "Bilateral Type",
                "hemodynamics": "1 Anterior + 2 Posterior",
                "summary": "Contacts kept as the mandible moves forward; depends on condylar path, incisal angle, plane, curve and cusps."
            },
            {
                "name": "Lateral",
                "badge": "Bilateral Type",
                "hemodynamics": "Working + Balancing Side",
                "summary": "Also depends on cuspid lift, Bennett shift, balancing buccal cusps and working lingual cusps."
            }
        ]
    },
    "cd_ch08_factors_balanced_occlusion": {
        "title": "Five Factors of Balanced Occlusion (TPR p573-587)",
        "types": [
            {
                "name": "Condylar Guidance",
                "badge": "Fixed",
                "hemodynamics": "Increases Separation",
                "summary": "The only factor recorded from the patient; not under the dentist's control."
            },
            {
                "name": "Incisal Guidance",
                "badge": "Set at Try-in",
                "hemodynamics": "Increases Separation",
                "summary": "As flat as aesthetics and phonetics allow; never greater than the condylar guidance."
            },
            {
                "name": "Occlusal Plane",
                "badge": "Little Scope",
                "hemodynamics": "Decreases Separation",
                "summary": "Lower canine height in front, retromolar pad behind; tilt not beyond 10 deg (TP2)."
            },
            {
                "name": "Compensating Curve",
                "badge": "Anteroposterior + Lateral",
                "hemodynamics": "Decreases Separation",
                "summary": "Spee for protrusive balance; Wilson, Monson, reverse and pleasure curves for lateral balance."
            },
            {
                "name": "Cuspal Inclination",
                "badge": "Cusp Angle",
                "hemodynamics": "Decreases Separation",
                "summary": "Influenced by the nearer guidance; mesiodistal cusps are reduced to avoid locking."
            }
        ]
    },
    "cd_ch08_monoplane_lingualized": {
        "title": "Types of Complete Denture Occlusion (TPR p570-592)",
        "types": [
            {
                "name": "Balanced",
                "badge": "Anatomic Teeth",
                "hemodynamics": "Centric + Eccentric Contacts",
                "summary": "Bilateral simultaneous anterior and posterior contact; semi-adjustable articulator."
            },
            {
                "name": "Monoplane",
                "badge": "Nonanatomic Teeth",
                "hemodynamics": "Overjet 2 mm | Overbite 0",
                "summary": "For poor records, malrelated jaws and severe resorption; poor appearance and less efficiency."
            },
            {
                "name": "Lingualized",
                "badge": "Mixed Teeth",
                "hemodynamics": "Upper Palatal Cusps Only",
                "summary": "Anatomic maxillary against nonanatomic mandibular teeth; Myerson MC and CC moulds."
            }
        ]
    },
    "cd_ch09_anterior_teeth_size": {
        "title": "Methods of Selecting Anterior Tooth Size (TP2 p189-193)",
        "types": [
            {
                "name": "Pre-extraction Records",
                "badge": "Most Direct",
                "hemodynamics": "Casts | Photos | Teeth",
                "summary": "Preserved extracted teeth are best for size (TP2); never used for colour."
            },
            {
                "name": "Anthropological",
                "badge": "Formulae",
                "hemodynamics": "Bizygomatic / 16 | / 3.3",
                "summary": "Berry, Pound and the cephalic index; face length / 16 gives incisor length."
            },
            {
                "name": "Anatomical Landmarks",
                "badge": "Rim and Cast",
                "hemodynamics": "Papilla | Ala | Mouth Corners",
                "summary": "Corners of the mouth, ala of the nose, incisive papilla, canine eminence, buccal frenum."
            },
            {
                "name": "Theoretical Concepts",
                "badge": "Winkler | Williams",
                "hemodynamics": "Typal Form 1917",
                "summary": "Winkler's three views, typal form, temperamental theory, White's concept of harmony."
            }
        ]
    },
    "cd_ch09_anterior_teeth_form_colour": {
        "title": "Dentogenic Concept: SPA Factors (Frush and Fisher, 1957)",
        "types": [
            {
                "name": "Sex",
                "badge": "S",
                "hemodynamics": "Ovoid F | Square M",
                "summary": "Rounded, curved incisal line in women; angular teeth with prominent canines in men."
            },
            {
                "name": "Personality",
                "badge": "P",
                "hemodynamics": "Vigorous | Delicate",
                "summary": "Square teeth with flat edges for vigorous; ovoid for delicate; small and symmetrical for executives (TP2)."
            },
            {
                "name": "Age",
                "badge": "A",
                "hemodynamics": "Worn | Darker | Squarer",
                "summary": "Incisal and interproximal wear, flatter labial surface, darker shade, gingival recession."
            }
        ]
    },
    "cd_ch09_posterior_teeth": {
        "title": "Posterior Teeth by Cusp Form (TPR p621-624; TP2 p199-201)",
        "types": [
            {
                "name": "Anatomic",
                "badge": "Cusp Teeth",
                "hemodynamics": "33 deg | 30 deg",
                "summary": "Best aesthetics and efficiency, can be balanced; more horizontal force, balance lost on settling."
            },
            {
                "name": "Semi-anatomic",
                "badge": "Low Cusp",
                "hemodynamics": "20 deg | 10 deg",
                "summary": "10 deg = functional or anatoline teeth; for mild jaw discrepancies; less lateral stress."
            },
            {
                "name": "Nonanatomic",
                "badge": "Zero Degree",
                "hemodynamics": "0 deg",
                "summary": "For bruxism, poor ridges, malrelated jaws and poor neuromuscular control; poor aesthetics."
            }
        ]
    },
    "cd_ch09_tooth_materials_forms": {
        "title": "Denture Tooth Materials (TPR p625-627)",
        "types": [
            {
                "name": "Acrylic Resin",
                "badge": "Most Used",
                "hemodynamics": "Chemical Bond",
                "summary": "Monolithic, cross-linked or IPN; easy to grind, kind to opposing teeth; wears and stains."
            },
            {
                "name": "Composite Resin",
                "badge": "Uncommon",
                "hemodynamics": "Greater Wear",
                "summary": "Not commonly used because it wears more than the newer acrylics."
            },
            {
                "name": "Porcelain",
                "badge": "Rare",
                "hemodynamics": "Pins | Diatorics",
                "summary": "When aesthetics are paramount and space is adequate; abrades opposing teeth, clicks and chips."
            }
        ]
    },
    "cd_ch10_arrangement_guidelines": {
        "title": "Arch Form and Anterior Arrangement (TPR p650-651)",
        "types": [
            {
                "name": "Square Arch",
                "badge": "Broad Effect",
                "hemodynamics": "Nearly Straight | Little Rotation",
                "summary": "Teeth almost in a line from canine to canine; full face of all the anterior teeth shows."
            },
            {
                "name": "Tapering Arch",
                "badge": "Pointed",
                "hemodynamics": "Centrals Forward | Rotated",
                "summary": "Centrals far ahead of the canines and rotated distally; canine necks prominent."
            },
            {
                "name": "Ovoid Arch",
                "badge": "Curved",
                "hemodynamics": "Definite Curve | Little Rotation",
                "summary": "Centrals moderately forward; canines not very prominent."
            }
        ]
    },
    "cd_ch10_individual_teeth_class1": {
        "title": "Maxillary Teeth by Contact With the Occlusal Plane",
        "types": [
            {
                "name": "Touching",
                "badge": "Full Contact",
                "hemodynamics": "Central | Canine | Premolar 2",
                "summary": "Incisal edge, cusp tip and both cusps rest on the plane."
            },
            {
                "name": "Partly Touching",
                "badge": "One Cusp",
                "hemodynamics": "Premolar 1 | Molar 1",
                "summary": "Only the buccal cusp of the first premolar and the mesiopalatal cusp of the first molar touch."
            },
            {
                "name": "Not Touching",
                "badge": "Raised",
                "hemodynamics": "Lateral | Molar 2",
                "summary": "Lateral is 1 mm (TPR) or 2 mm (TP2) up; no cusp of the second molar touches."
            }
        ]
    },
    "cd_ch10_class2_class3_balance": {
        "title": "Arrangement by Ridge Relation (TPR p675-698)",
        "types": [
            {
                "name": "Class I",
                "badge": "Normal",
                "hemodynamics": "Overjet 1-2 | Overbite 1-2 mm",
                "summary": "All the teeth are set."
            },
            {
                "name": "Class II",
                "badge": "Retruded Mandible",
                "hemodynamics": "Overjet 5-6 | Overbite 2 mm",
                "summary": "One mandibular premolar is left out."
            },
            {
                "name": "Class III",
                "badge": "Prognathic Mandible",
                "hemodynamics": "0-1 mm | Edge to Edge",
                "summary": "One maxillary premolar is trimmed mesiodistally or removed."
            }
        ]
    },
    "cd_ch10_neutral_zone": {
        "title": "Muscles That Shape the Neutral Zone (TPR p705-706)",
        "types": [
            {
                "name": "Buccinator",
                "badge": "Cheek",
                "hemodynamics": "Posterior Teeth",
                "summary": "From the pterygomandibular raphe to the modiolus; displaces teeth set too buccally."
            },
            {
                "name": "Modiolus",
                "badge": "Angle of Mouth",
                "hemodynamics": "Premolar Region",
                "summary": "Meeting point of the muscles at the corner; guides premolars and polished surface."
            },
            {
                "name": "Orbicularis Oris and Mentalis",
                "badge": "Lower Lip",
                "hemodynamics": "Anterior Teeth",
                "summary": "Lip displaces teeth set too labially; mentalis may push the zone lingually."
            },
            {
                "name": "Tongue",
                "badge": "Lingual Force",
                "hemodynamics": "All Lower Teeth",
                "summary": "Displaces the denture if its space is reduced."
            }
        ]
    },
    "cd_ch10_waxup_characterization": {
        "title": "Features of the Wax-up (TP2 p224-225)",
        "types": [
            {
                "name": "Festooning",
                "badge": "Contour",
                "hemodynamics": "Interdental Depressions",
                "summary": "Made between the teeth after the flange is contoured."
            },
            {
                "name": "Free Gingiva",
                "badge": "Margin",
                "hemodynamics": "Thin Wax",
                "summary": "Wax is thinned near the necks of the teeth."
            },
            {
                "name": "Stippling",
                "badge": "Texture",
                "hemodynamics": "Toothbrush",
                "summary": "Interdental surface marks made before polishing."
            }
        ]
    },
    "cd_ch11_tryin_individual": {
        "title": "Three Approaches to Try-in (TPR p715)",
        "types": [
            {
                "name": "Complete Set-up",
                "badge": "Method 1",
                "hemodynamics": "Balanced Occlusion First",
                "summary": "All teeth are arranged in balanced occlusion and then evaluated."
            },
            {
                "name": "Aesthetic Trial First",
                "badge": "Method 2",
                "hemodynamics": "Anterior, Then Posterior",
                "summary": "Anterior teeth are tried for looks; posterior teeth and a complete try-in follow."
            },
            {
                "name": "Centric First",
                "badge": "Method 3",
                "hemodynamics": "Eccentric Records at Try-in",
                "summary": "Teeth tried in centric occlusion; eccentric records made; balance verified later."
            }
        ]
    },
    "cd_ch11_tryin_both_dentures": {
        "title": "Speech Sounds Used at Try-in (TPR p737-740)",
        "types": [
            {
                "name": "Sibilant",
                "badge": "s",
                "hemodynamics": "Teeth Just Apart",
                "summary": "Upper and lower anterior teeth just out of contact."
            },
            {
                "name": "Labiodental",
                "badge": "f, v",
                "hemodynamics": "Upper Edge on Lower Lip",
                "summary": "Contact at the moist-dry junction of the vermilion border, posterior teeth apart."
            },
            {
                "name": "Bilabial",
                "badge": "p, b",
                "hemodynamics": "Lips Touch",
                "summary": "Space remains between the teeth."
            }
        ]
    },
    "cd_ch12_waxing_flasking": {
        "title": "Separating Media (TPR p762-763; TP2 p233)",
        "types": [
            {
                "name": "Tin Foil",
                "badge": "Older",
                "hemodynamics": "Effective, Slow",
                "summary": "Once the material of choice; laborious and technique sensitive."
            },
            {
                "name": "Sodium Alginate",
                "badge": "Cold Mould Seal",
                "hemodynamics": "Calcium Alginate Film",
                "summary": "2% solution; the most used today."
            },
            {
                "name": "Other Substitutes",
                "badge": "Alternatives",
                "hemodynamics": "Painted Films",
                "summary": "Cellulose lacquers, sodium silicate, calcium oleate, soaps, starches, evaporated milk."
            }
        ]
    },
    "cd_ch12_dewaxing_packing_curing": {
        "title": "Stages of Polymerization (TPR p774)",
        "types": [
            {
                "name": "Sandy",
                "badge": "Stage 1",
                "hemodynamics": "Grainy",
                "summary": "Polymer settles into the monomer."
            },
            {
                "name": "Stringy",
                "badge": "Stage 2",
                "hemodynamics": "Sticky",
                "summary": "Strings form on pulling; TP2 divides it into early and late."
            },
            {
                "name": "Dough",
                "badge": "Stage 3",
                "hemodynamics": "Pack Here",
                "summary": "No longer tacky and pliable."
            },
            {
                "name": "Rubbery",
                "badge": "Stage 4",
                "hemodynamics": "Rebounds",
                "summary": "No longer flows freely."
            },
            {
                "name": "Stiff",
                "badge": "Stage 5",
                "hemodynamics": "Dry",
                "summary": "Resists mechanical deformation."
            }
        ]
    },
    "cd_ch12_remounting_selective_grinding": {
        "title": "Errors in Centric Occlusion (TPR p798-799)",
        "types": [
            {
                "name": "Teeth Too Long",
                "badge": "Error 1",
                "hemodynamics": "Deepen the Fossa",
                "summary": "One pair keeps the other teeth apart."
            },
            {
                "name": "Edge to Edge",
                "badge": "Error 2",
                "hemodynamics": "Outer Inclines",
                "summary": "Lingual incline of the upper palatal and buccal incline of the lower buccal cusp."
            },
            {
                "name": "Excess Overlap",
                "badge": "Error 3",
                "hemodynamics": "Inner Inclines",
                "summary": "Buccal incline of the upper palatal and lingual incline of the lower buccal cusp."
            }
        ]
    },
    "cd_ch12_finishing_polishing": {
        "title": "Three Parts of Finishing and Polishing (TP2 p237)",
        "types": [
            {
                "name": "Trimming",
                "badge": "Step a",
                "hemodynamics": "Arbor Band, Burs",
                "summary": "Borders, frena and palatal thickness."
            },
            {
                "name": "Sandpapering",
                "badge": "Step b",
                "hemodynamics": "Mandrel on Lathe",
                "summary": "Removes even the finest scratches."
            },
            {
                "name": "Pumice Wash",
                "badge": "Step c",
                "hemodynamics": "Rag Wheel",
                "summary": "Intermittent light pressure avoids warpage."
            }
        ]
    },
    "cd_ch13_insertion_fit_function": {
        "title": "Reading Pressure Indicating Paste (TPR p817)",
        "types": [
            {
                "name": "Paste Removed",
                "badge": "Pattern 1",
                "hemodynamics": "Pressure Spot",
                "summary": "Trim the area."
            },
            {
                "name": "Brush Streaks",
                "badge": "Pattern 2",
                "hemodynamics": "No Contact",
                "summary": "Other areas may carry more pressure."
            },
            {
                "name": "Paste, No Streaks",
                "badge": "Pattern 3",
                "hemodynamics": "Proper Contact",
                "summary": "No change needed."
            }
        ]
    },
    "cd_ch13_occlusal_correction_clinical_remount": {
        "title": "Ways to Correct the Occlusion (TPR p820-828)",
        "types": [
            {
                "name": "Articulating Paper",
                "badge": "Intraoral",
                "hemodynamics": "Bilateral Strips",
                "summary": "Marks cusps well and fossae poorly."
            },
            {
                "name": "Occlusal Wax",
                "badge": "Intraoral",
                "hemodynamics": "Wax Penetration",
                "summary": "A better choice than paper."
            },
            {
                "name": "Clinical Remounting",
                "badge": "Extraoral",
                "hemodynamics": "On the Articulator",
                "summary": "The better method: stable bases, clear view, no saliva."
            }
        ]
    },
    "cd_ch13_instructions_recall": {
        "title": "Four Groups of Instructions (TPR p834)",
        "types": [
            {
                "name": "Insertion and Removal",
                "badge": "Group 1",
                "hemodynamics": "Upper In First",
                "summary": "Lower comes out first."
            },
            {
                "name": "What to Expect",
                "badge": "Group 2",
                "hemodynamics": "Normal Reactions",
                "summary": "Fullness, saliva, altered speech."
            },
            {
                "name": "How to Use",
                "badge": "Group 3",
                "hemodynamics": "Tongue, Eating, Speech",
                "summary": "6-8 weeks to chew comfortably."
            },
            {
                "name": "Care",
                "badge": "Group 4",
                "hemodynamics": "Brush and Soak",
                "summary": "Over water, never hot."
            }
        ]
    },
    "cd_ch13_denture_adhesives": {
        "title": "Forms of Denture Adhesive (TPR p844)",
        "types": [
            {
                "name": "Powder",
                "badge": "Soluble",
                "hemodynamics": "Moist Surface",
                "summary": "Acts sooner, cleaner, shorter effect."
            },
            {
                "name": "Cream or Gel",
                "badge": "Soluble",
                "hemodynamics": "Dry Surface",
                "summary": "More retentive and longer lasting."
            },
            {
                "name": "Pads and Cushions",
                "badge": "Insoluble",
                "hemodynamics": "Not Recommended",
                "summary": "Also paper cloth and home repair kits."
            }
        ]
    },
    "cd_ch14_loose_denture": {
        "title": "Causes of a Loose Denture (TPR p851)",
        "types": [
            {
                "name": "Decreased Retentive Forces",
                "badge": "Group 1",
                "hemodynamics": "Seal, Air, Saliva, Muscle",
                "summary": "Short borders, poor fit, dry mouth, poor control."
            },
            {
                "name": "Increased Displacing Forces",
                "badge": "Group 2",
                "hemodynamics": "Borders and Occlusion",
                "summary": "Long borders, prematurities, wrong plane."
            },
            {
                "name": "Support Problems",
                "badge": "Group 3",
                "hemodynamics": "The Ridge Itself",
                "summary": "Fibrous ridge, lack of ridge, bony prominence."
            }
        ]
    },
    "cd_ch14_discomfort_other_complaints": {
        "title": "Causes of Discomfort (TPR p870-873)",
        "types": [
            {
                "name": "Impression Surface",
                "badge": "Surface 1",
                "hemodynamics": "Pressure on Tissue",
                "summary": "Nodule, undercut, overextension, deep postdam."
            },
            {
                "name": "Polished Surface",
                "badge": "Surface 2",
                "hemodynamics": "Coronoid Interference",
                "summary": "Thick upper distobuccal flange."
            },
            {
                "name": "Occlusal Surface",
                "badge": "Surface 3",
                "hemodynamics": "Faulty Contacts",
                "summary": "Prematurity, CR to MIP slide, small overjet, raised height."
            }
        ]
    },
    "cd_ch15_tissue_conditioners": {
        "title": "Uses of Tissue Conditioners (TPR p884-885)",
        "types": [
            {
                "name": "Treat Sore Tissue",
                "badge": "Main Use",
                "hemodynamics": "Equal Pressure",
                "summary": "Chronic soreness from dentures."
            },
            {
                "name": "Temporary Obturator",
                "badge": "Adjunct",
                "hemodynamics": "7-10 Days",
                "summary": "Protects the surgical area."
            },
            {
                "name": "Splints and Record Bases",
                "badge": "Adjunct",
                "hemodynamics": "Stabilization",
                "summary": "Fills undercuts and adapts closely."
            },
            {
                "name": "Impression and Trial",
                "badge": "Adjunct",
                "hemodynamics": "Functional",
                "summary": "Functional impressions; tests the need for a permanent liner."
            }
        ]
    },
    "cd_ch15_resilient_liners": {
        "title": "Soft Liner Materials (TPR p892)",
        "types": [
            {
                "name": "Plasticized Acrylic",
                "badge": "Temporary",
                "hemodynamics": "Tissue Conditioner",
                "summary": "Short-term reline material."
            },
            {
                "name": "Silicone",
                "badge": "Permanent",
                "hemodynamics": "Heat Processed",
                "summary": "Durable; Molloplast B."
            }
        ]
    },
    "cd_ch15_reline_rebase_principles": {
        "title": "What Does the Denture Need? (TPR p894; TP2 p260)",
        "types": [
            {
                "name": "Occlusal Correction",
                "badge": "Option 1",
                "hemodynamics": "Occlusal Fault Only",
                "summary": "No refitting needed."
            },
            {
                "name": "Reline",
                "badge": "Option 2",
                "hemodynamics": "Minimal or Moderate Change",
                "summary": "Thin new layer on the tissue surface."
            },
            {
                "name": "Rebase",
                "badge": "Option 3",
                "hemodynamics": "Extensive Change",
                "summary": "Entire base replaced; vertical dimension changed (TP2)."
            },
            {
                "name": "New Denture",
                "badge": "Option 4",
                "hemodynamics": "Excessive Resorption",
                "summary": "Also poor aesthetics, jaw relation or speech."
            }
        ]
    },
    "cd_ch15_reline_impression_techniques": {
        "title": "Reline Impression Techniques (TPR p896)",
        "types": [
            {
                "name": "Open-Mouth",
                "badge": "Static",
                "hemodynamics": "Boucher 1973",
                "summary": "Tissue stops; new CR record."
            },
            {
                "name": "Closed-Mouth",
                "badge": "Static",
                "hemodynamics": "Closes in Centric",
                "summary": "Techniques A to D in TP2."
            },
            {
                "name": "Functional",
                "badge": "Dynamic",
                "hemodynamics": "Tissue Conditioner",
                "summary": "Moulded over days; heals tissue."
            },
            {
                "name": "Chairside",
                "badge": "Direct",
                "hemodynamics": "Autopolymerizing Resin",
                "summary": "Only for a very small area."
            }
        ]
    },
    "cd_ch15_reline_laboratory": {
        "title": "Laboratory Methods (TPR p905)",
        "types": [
            {
                "name": "Flask Method",
                "badge": "Method 1",
                "hemodynamics": "Mould Keeps the Teeth",
                "summary": "Warm, open, pack and clamp."
            },
            {
                "name": "Articulator Method",
                "badge": "Method 2",
                "hemodynamics": "Plaster Index",
                "summary": "Teeth 2 mm deep in the platform."
            },
            {
                "name": "Jig Method",
                "badge": "Method 3",
                "hemodynamics": "Hooper or Jectron",
                "summary": "Fixed distance between teeth and cast."
            }
        ]
    },
    "cd_ch15_denture_repair": {
        "title": "Causes of Denture Fracture (TPR p918-921)",
        "types": [
            {
                "name": "Base Fracture",
                "badge": "Denture Factor",
                "hemodynamics": "Fit and Tooth Position",
                "summary": "Resorption, warpage, relief, inclusions."
            },
            {
                "name": "Tooth Fracture",
                "badge": "Denture Factor",
                "hemodynamics": "Interference, Overgrinding",
                "summary": "Split, chipped or debonded tooth."
            },
            {
                "name": "Accident",
                "badge": "Patient Factor",
                "hemodynamics": "Impact",
                "summary": "The most common cause."
            },
            {
                "name": "Anatomy and Load",
                "badge": "Patient Factor",
                "hemodynamics": "Frenum, Bruxism",
                "summary": "Deep notch, strong muscles, single denture."
            }
        ]
    },
    "cd_ch16_single_denture_occlusal_plane": {
        "title": "Methods of Occlusal Plane Correction (TPR p942-947)",
        "types": [
            {
                "name": "Swenson",
                "badge": "Method 1",
                "hemodynamics": "Trial Arrangement",
                "summary": "Pencil marks on the mounted cast guide the grinding."
            },
            {
                "name": "Yurkstas",
                "badge": "Method 2",
                "hemodynamics": "U-shaped Metal Template",
                "summary": "Slightly convex on the lower surface."
            },
            {
                "name": "Bruce",
                "badge": "Method 3",
                "hemodynamics": "Acrylic Template",
                "summary": "Natural teeth reduced until it seats."
            },
            {
                "name": "Boucher",
                "badge": "Method 4",
                "hemodynamics": "Porcelain Teeth",
                "summary": "Porcelain grinds the stone teeth."
            }
        ]
    },
    "cd_ch16_single_denture_teeth_balance": {
        "title": "Methods of Balanced Setting (TPR p950-952)",
        "types": [
            {
                "name": "Stansbury",
                "badge": "1928",
                "hemodynamics": "Compound and Carding Wax",
                "summary": "First functional chew-in technique."
            },
            {
                "name": "Vig",
                "badge": "1964",
                "hemodynamics": "Acrylic Fin",
                "summary": "The fin maintains the vertical dimension."
            },
            {
                "name": "Sharry",
                "badge": "Chew-in",
                "hemodynamics": "Soft Wax Rim",
                "summary": "Starts at an increased vertical dimension."
            },
            {
                "name": "Rudd",
                "badge": "Chew-in",
                "hemodynamics": "Two Maxillary Bases",
                "summary": "Baseplate wax with red counter wax."
            },
            {
                "name": "Articulator Equilibration",
                "badge": "Most Used",
                "hemodynamics": "Eccentric Records",
                "summary": "For unstable bases and poor neuromuscular control."
            }
        ]
    },
    "cd_ch16_combination_syndrome": {
        "title": "Kelly's Features of Combination Syndrome (TPR p955-956)",
        "types": [
            {
                "name": "Anterior Maxilla",
                "badge": "Feature 1",
                "hemodynamics": "Bone Loss",
                "summary": "Replaced by flabby fibrous tissue."
            },
            {
                "name": "Hard Palate",
                "badge": "Feature 2",
                "hemodynamics": "Papillary Hyperplasia",
                "summary": "Negative pressure under the denture."
            },
            {
                "name": "Tuberosity",
                "badge": "Feature 3",
                "hemodynamics": "Down Growth",
                "summary": "Fibrous enlargement."
            },
            {
                "name": "Lower Anteriors",
                "badge": "Feature 4",
                "hemodynamics": "Supraeruption",
                "summary": "Periodontal support falls."
            },
            {
                "name": "Posterior Mandible",
                "badge": "Feature 5",
                "hemodynamics": "Bone Loss",
                "summary": "Under the distal extension prosthesis."
            }
        ]
    },
    "cd_ch17_immediate_principles": {
        "title": "Types of Immediate Denture (TPR p965, p993)",
        "types": [
            {
                "name": "Conventional",
                "badge": "Type 1",
                "hemodynamics": "Anterior Teeth Remain",
                "summary": "Relined after healing; one denture."
            },
            {
                "name": "Interim",
                "badge": "Type 2",
                "hemodynamics": "All Teeth Extracted Together",
                "summary": "New dentures after healing; two dentures."
            }
        ]
    },
    "cd_ch17_conventional_immediate_records": {
        "title": "Final Impression Techniques (TPR p968-973)",
        "types": [
            {
                "name": "Single Impression",
                "badge": "One Tray",
                "hemodynamics": "Medium Body Elastomer",
                "summary": "Tray covers the teeth and the ridges."
            },
            {
                "name": "Dual Impression",
                "badge": "Pick-up",
                "hemodynamics": "ZOE, Then Alginate",
                "summary": "Custom tray for the edentulous area, stock tray over it."
            }
        ]
    },
    "cd_ch17_immediate_insertion_care": {
        "title": "Recall Schedule of an Immediate Denture (TPR p983-984)",
        "types": [
            {
                "name": "24 Hours",
                "badge": "Visit 1",
                "hemodynamics": "First Removal",
                "summary": "Pressure spots and gross occlusion."
            },
            {
                "name": "1 Week",
                "badge": "Visit 2",
                "hemodynamics": "Definitive Occlusion",
                "summary": "Tissue conditioner, changed weekly."
            },
            {
                "name": "1 Month",
                "badge": "Visit 3",
                "hemodynamics": "Clinical Remount",
                "summary": "Refine the occlusion."
            },
            {
                "name": "6 Months",
                "badge": "Reline",
                "hemodynamics": "Functional Technique",
                "summary": "Complete healing takes 8-12 months."
            }
        ]
    },
    "cd_ch17_interim_immediate_denture": {
        "title": "The Two Casts of the Interim Method (TPR p985; TP2 p276)",
        "types": [
            {
                "name": "Wax-tooth Cast",
                "badge": "Processing",
                "hemodynamics": "Duplicate Cast in TP2",
                "summary": "Keeps the shape of the natural teeth."
            },
            {
                "name": "Stone Cast",
                "badge": "Records",
                "hemodynamics": "Master Cast in TP2",
                "summary": "Record base and reference for the new denture."
            }
        ]
    },
    "rpd_ch18_definitions_types": {
        "title": "Types of Removable Partial Denture (TPR p999-1003)",
        "types": [
            {
                "name": "Acrylic",
                "badge": "Flipper",
                "hemodynamics": "Tissue Supported",
                "summary": "Temporary only; causes recession."
            },
            {
                "name": "Clasp-retained Cast",
                "badge": "Cast RPD",
                "hemodynamics": "Cast Metal Clasps",
                "summary": "The usual definitive RPD."
            },
            {
                "name": "Attachment-retained Cast",
                "badge": "Cast RPD",
                "hemodynamics": "Prefabricated Attachments",
                "summary": "Retention from attachments on the abutments."
            },
            {
                "name": "Temporary RPD",
                "badge": "Three Types",
                "hemodynamics": "Tissue Changes Expected",
                "summary": "Interim, transitional and treatment dentures."
            }
        ]
    },
    "rpd_ch18_indications_contraindications": {
        "title": "Indications for RPD (TPR p1008)",
        "types": [
            {
                "name": "Extraoral",
                "badge": "Patient",
                "hemodynamics": "Age, Health, Cost",
                "summary": "Also sex, occupation, desires and time."
            },
            {
                "name": "Intraoral: Support",
                "badge": "Teeth and Ridge",
                "hemodynamics": "Free End, Long Span",
                "summary": "Also weak periodontium and cross-arch need."
            },
            {
                "name": "Intraoral: Tissue",
                "badge": "Contour",
                "hemodynamics": "Ridge Loss, Defects",
                "summary": "Also aesthetics and immediate replacement."
            },
            {
                "name": "Avoid",
                "badge": "Caution",
                "hemodynamics": "Dexterity, Hygiene, Epilepsy",
                "summary": "TP2 adds a large tongue."
            }
        ]
    },
    "rpd_ch18_fabrication_steps": {
        "title": "Three Casts in RPD Fabrication (TPR p1013-1014; TP2 p308-309)",
        "types": [
            {
                "name": "Diagnostic Cast",
                "badge": "Plaster",
                "hemodynamics": "Survey and Design",
                "summary": "From an alginate impression."
            },
            {
                "name": "Master Cast",
                "badge": "Stone",
                "hemodynamics": "Relief, Blockout, Beading",
                "summary": "Fits the finished framework."
            },
            {
                "name": "Refractory Cast",
                "badge": "Investment",
                "hemodynamics": "Waxing and Casting",
                "summary": "Poured in a mould duplicated in agar."
            }
        ]
    },
    "rpd_ch18_component_parts_overview": {
        "title": "Four Minor Connectors (TP2 p310)",
        "types": [
            {
                "name": "To the Direct Retainer",
                "badge": "Type 1",
                "hemodynamics": "Clasp",
                "summary": "Joins the clasp to the major connector."
            },
            {
                "name": "To Auxiliary Rests",
                "badge": "Type 2",
                "hemodynamics": "Rest",
                "summary": "Joins the rests to the major connector."
            },
            {
                "name": "To the Denture Base",
                "badge": "Type 3",
                "hemodynamics": "Base",
                "summary": "Joins the base to the major connector."
            },
            {
                "name": "Approach Arm",
                "badge": "Type 4",
                "hemodynamics": "Bar Clasp",
                "summary": "The connector itself is the clasp arm."
            }
        ]
    },
    "rpd_ch19_sequelae_tooth_loss": {
        "title": "Sequelae of Partial Edentulism (TPR p1033)",
        "types": [
            {
                "name": "Patient Notices",
                "badge": "Three",
                "hemodynamics": "Face, Speech, Chewing",
                "summary": "Aesthetics brings most patients."
            },
            {
                "name": "Teeth",
                "badge": "Three",
                "hemodynamics": "Tilt, Extrude, Overload",
                "summary": "Wear and mobility follow."
            },
            {
                "name": "Jaws",
                "badge": "Four",
                "hemodynamics": "Height, Deviation, Bone, Combination",
                "summary": "Bone loss continues for life."
            }
        ]
    },
    "rpd_ch19_tipped_supraerupted_teeth": {
        "title": "Classification of Supraerupted Teeth (TPR p1039-1040)",
        "types": [
            {
                "name": "Class I",
                "badge": "No Problem",
                "hemodynamics": "No Treatment",
                "summary": "No occlusal trauma expected."
            },
            {
                "name": "Class II",
                "badge": "Definite Problem",
                "hemodynamics": "Enameloplasty",
                "summary": "Reduce the incisal edge or cusp tips."
            },
            {
                "name": "Class III",
                "badge": "Moderately Severe",
                "hemodynamics": "Cast Restoration",
                "summary": "Enamel is penetrated."
            },
            {
                "name": "Class IV",
                "badge": "Severe",
                "hemodynamics": "Extract, IV(E) or IV(O)",
                "summary": "Endodontic abutment, or repositioning."
            }
        ]
    },
    "rpd_ch20_need_kennedy": {
        "title": "Kennedy's Classification, 1923 (TPR p1050)",
        "types": [
            {
                "name": "Class I",
                "badge": "Most Common",
                "hemodynamics": "Bilateral Free End",
                "summary": "Posterior to the remaining teeth on both sides."
            },
            {
                "name": "Class II",
                "badge": "Free End",
                "hemodynamics": "Unilateral Free End",
                "summary": "Posterior to the remaining teeth on one side."
            },
            {
                "name": "Class III",
                "badge": "Bounded",
                "hemodynamics": "Teeth Front and Back",
                "summary": "Unilateral; tooth supported."
            },
            {
                "name": "Class IV",
                "badge": "Least Common",
                "hemodynamics": "Anterior, Crosses Midline",
                "summary": "Single space; no modification."
            }
        ]
    },
    "rpd_ch20_applegate_rules": {
        "title": "Applegate-Kennedy Additions and Swenson (TPR p1065-1066, p1110)",
        "types": [
            {
                "name": "Class V",
                "badge": "Applegate 1960",
                "hemodynamics": "Weak Anterior Abutment",
                "summary": "Bounded, but the front tooth cannot support."
            },
            {
                "name": "Class VI",
                "badge": "Applegate 1960",
                "hemodynamics": "Total Tooth Support",
                "summary": "Often a young adult with large pulps."
            },
            {
                "name": "Swenson I",
                "badge": "1955",
                "hemodynamics": "One Free End",
                "summary": "Same as Kennedy Class II."
            },
            {
                "name": "Swenson II",
                "badge": "1955",
                "hemodynamics": "Two Free Ends",
                "summary": "Same as Kennedy Class I."
            },
            {
                "name": "Swenson III",
                "badge": "1955",
                "hemodynamics": "Bounded Posterior Space",
                "summary": "On one or both sides."
            },
            {
                "name": "Swenson IV",
                "badge": "1955",
                "hemodynamics": "Anterior",
                "summary": "Five or more anterior teeth missing."
            }
        ]
    },
    "rpd_ch20_support_based_systems": {
        "title": "Bailyn, 1928, and Godfrey, 1951 (TPR p1071-1072, p1097-1098)",
        "types": [
            {
                "name": "Bailyn I",
                "badge": "Bounded",
                "hemodynamics": "Up to Three Teeth",
                "summary": "Tooth supported."
            },
            {
                "name": "Bailyn II",
                "badge": "Free End",
                "hemodynamics": "No Posterior Abutment",
                "summary": "Tooth-tissue supported."
            },
            {
                "name": "Bailyn III",
                "badge": "Bounded",
                "hemodynamics": "More Than Three Teeth",
                "summary": "Tooth-tissue supported."
            },
            {
                "name": "Godfrey A and B",
                "badge": "Anterior",
                "hemodynamics": "Tooth-borne; Mucosa-borne",
                "summary": "No modifications."
            },
            {
                "name": "Godfrey C and D",
                "badge": "Posterior",
                "hemodynamics": "Tooth-borne; Mucosa-borne",
                "summary": "No modifications."
            }
        ]
    },
    "rpd_ch20_position_based_systems": {
        "title": "Skinner's Classification (TPR p1105-1106)",
        "types": [
            {
                "name": "Class I",
                "badge": "14%",
                "hemodynamics": "Teeth in Front and Behind",
                "summary": "Bounded space."
            },
            {
                "name": "Class II",
                "badge": "8.5%",
                "hemodynamics": "Teeth Behind the Base",
                "summary": "Anterior space."
            },
            {
                "name": "Class III",
                "badge": "72%",
                "hemodynamics": "Teeth in Front of the Base",
                "summary": "Free end; the commonest."
            },
            {
                "name": "Class IV",
                "badge": "3%",
                "hemodynamics": "Base in Front and Behind",
                "summary": "Teeth in the middle."
            },
            {
                "name": "Class V",
                "badge": "2.5%",
                "hemodynamics": "Teeth on One Side",
                "summary": "Unilateral abutments."
            }
        ]
    },
    "rpd_ch20_acp_classification": {
        "title": "ACP Classification, 2002 (TPR p1113-1120)",
        "types": [
            {
                "name": "Class I",
                "badge": "21 mm",
                "hemodynamics": "Minimal Compromise",
                "summary": "One arch; type A maxilla."
            },
            {
                "name": "Class II",
                "badge": "16-20 mm",
                "hemodynamics": "Moderate",
                "summary": "Missing canine; 1-2 sextants; type A or B."
            },
            {
                "name": "Class III",
                "badge": "11-15 mm",
                "hemodynamics": "Substantial",
                "summary": "Three sextants; occlusion rebuilt at the same height."
            },
            {
                "name": "Class IV",
                "badge": "10 mm",
                "hemodynamics": "Severe",
                "summary": "Four or more sextants; vertical dimension changed."
            }
        ]
    },
    "rpd_ch21_major_connector_design": {
        "title": "Classification of Major Connectors (TPR p1125-1126)",
        "types": [
            {
                "name": "Maxillary",
                "badge": "By Arch",
                "hemodynamics": "6 mm Clearance",
                "summary": "Beaded; no relief as a rule."
            },
            {
                "name": "Mandibular",
                "badge": "By Arch",
                "hemodynamics": "3 mm Clearance",
                "summary": "Relieved; never beaded."
            },
            {
                "name": "Acrylic or Metal",
                "badge": "By Material",
                "hemodynamics": "Temporary or Definitive",
                "summary": "Acrylic palate is used in interim dentures."
            },
            {
                "name": "Rigid or Non-rigid",
                "badge": "By Movement",
                "hemodynamics": "Movement of the Base",
                "summary": "Rigid is the requirement."
            }
        ]
    },
    "rpd_ch21_maxillary_major_connectors": {
        "title": "Maxillary Major Connectors (TPR p1137-1149; TP2 p349-354)",
        "types": [
            {
                "name": "Palatal Bar",
                "badge": "Interim",
                "hemodynamics": "Narrow Half Oval",
                "summary": "Class III with one or two teeth a side."
            },
            {
                "name": "Palatal Strap",
                "badge": "8 mm",
                "hemodynamics": "Three Planes",
                "summary": "Most versatile; Class II and III."
            },
            {
                "name": "Broad Plate",
                "badge": "TP2",
                "hemodynamics": "Thin and Broad",
                "summary": "Class I with little resorption."
            },
            {
                "name": "Double Palatal Bar",
                "badge": "Torus",
                "hemodynamics": "Open Ring",
                "summary": "Needs sound abutments."
            },
            {
                "name": "Horseshoe",
                "badge": "Class IV",
                "hemodynamics": "Open Behind",
                "summary": "Flexes; no distal extension."
            },
            {
                "name": "Closed Horseshoe",
                "badge": "Class I, II, IV",
                "hemodynamics": "Two Straps Joined",
                "summary": "Many teeth lost with a torus."
            },
            {
                "name": "Complete Palate",
                "badge": "Class I",
                "hemodynamics": "Whole Hard Palate",
                "summary": "Best rigidity and support."
            }
        ]
    },
    "rpd_ch21_mandibular_major_connectors": {
        "title": "Mandibular Major Connectors (TPR p1152-1166; TP2 p356-360)",
        "types": [
            {
                "name": "Lingual Bar",
                "badge": "Commonest",
                "hemodynamics": "Half Pear",
                "summary": "Needs 8 mm of height."
            },
            {
                "name": "Sublingual Bar",
                "badge": "Deeper",
                "hemodynamics": "Kidney Shape",
                "summary": "Little space for a lingual bar."
            },
            {
                "name": "Lingual Plate",
                "badge": "Most Rigid",
                "hemodynamics": "Pear With a Plate",
                "summary": "No space, weak teeth, tori."
            },
            {
                "name": "Double Lingual Bar",
                "badge": "Kennedy's Bar",
                "hemodynamics": "Pear and Half Oval",
                "summary": "Crowding and diastemas."
            },
            {
                "name": "Cingulum Bar",
                "badge": "TP2",
                "hemodynamics": "On the Cingula",
                "summary": "Alone or with a lingual bar."
            },
            {
                "name": "Labial Bar",
                "badge": "Last Choice",
                "hemodynamics": "Half Pear, Labial",
                "summary": "Lingually inclined teeth."
            }
        ]
    },
    "rpd_ch21_minor_connectors": {
        "title": "Types of Minor Connector (TPR p1167-1179)",
        "types": [
            {
                "name": "Clasp Assembly",
                "badge": "Rigid",
                "hemodynamics": "Proximal or Embrasure",
                "summary": "Thickest at the lingual line angle."
            },
            {
                "name": "Auxiliary Rest",
                "badge": "Rigid",
                "hemodynamics": "Embrasure",
                "summary": "Right angle with a gentle curve."
            },
            {
                "name": "Denture Base",
                "badge": "Rigid",
                "hemodynamics": "Lattice, Mesh or Bead",
                "summary": "Holds the acrylic."
            },
            {
                "name": "Approach Arm",
                "badge": "Flexible",
                "hemodynamics": "Bar Clasp",
                "summary": "Smooth even taper."
            }
        ]
    },
    "rpd_ch21_rests_occlusal_rest": {
        "title": "Classification of Rests (TPR p1181-1182; TP2 p366)",
        "types": [
            {
                "name": "Primary",
                "badge": "Support",
                "hemodynamics": "On the Clasp Assembly",
                "summary": "Prevents tissueward movement."
            },
            {
                "name": "Secondary",
                "badge": "Indirect Retention",
                "hemodynamics": "Away From the Clasp",
                "summary": "Also called auxiliary."
            },
            {
                "name": "Occlusal",
                "badge": "Triangular",
                "hemodynamics": "Posterior Tooth",
                "summary": "Preferred site."
            },
            {
                "name": "Lingual",
                "badge": "Inverted V",
                "hemodynamics": "Maxillary Canine",
                "summary": "Second choice."
            },
            {
                "name": "Incisal",
                "badge": "Notch",
                "hemodynamics": "Mandibular Canine",
                "summary": "Least desirable."
            }
        ]
    },
    "rpd_ch21_canine_lingual_incisal_rests": {
        "title": "Canine Rests (TPR p1192-1203; TP2 p368-370)",
        "types": [
            {
                "name": "Lingual, in Enamel",
                "badge": "Preferred",
                "hemodynamics": "Gradual Slope",
                "summary": "Prominent cingulum, low caries."
            },
            {
                "name": "Lingual, on a Casting",
                "badge": "Very Successful",
                "hemodynamics": "Cut in Wax",
                "summary": "Accentuate the cingulum."
            },
            {
                "name": "Incisal, Mesial Angle",
                "badge": "Bar Clasp",
                "hemodynamics": "2.5 by 1.5 mm",
                "summary": "Notch 1.5 to 2 mm from the angle."
            },
            {
                "name": "Incisal, Distal Angle",
                "badge": "Circumferential or None",
                "hemodynamics": "2.5 by 1.5 mm",
                "summary": "Better appearance."
            }
        ]
    },
    "rpd_ch21_direct_retainers_clasp_assembly": {
        "title": "Direct Retainers (TPR p1204-1205; TP2 p371)",
        "types": [
            {
                "name": "Intracoronal",
                "badge": "By Position",
                "hemodynamics": "Friction",
                "summary": "Matrix in the tooth, patrix on the denture."
            },
            {
                "name": "Extracoronal Attachment",
                "badge": "By Position",
                "hemodynamics": "Prefabricated",
                "summary": "Outside the tooth contour."
            },
            {
                "name": "Circumferential Clasp",
                "badge": "Clasp",
                "hemodynamics": "Occlusal Approach",
                "summary": "Cast, or combination with a wire arm."
            },
            {
                "name": "Bar Clasp",
                "badge": "Clasp",
                "hemodynamics": "Gingival Approach",
                "summary": "Roach, or vertical projection, clasp."
            }
        ]
    },
    "rpd_ch21_clasp_requirements_retention": {
        "title": "Requirements of a Clasp (TPR p1221-1228)",
        "types": [
            {
                "name": "Retention",
                "badge": "Requirement 1",
                "hemodynamics": "Retentive Arm",
                "summary": "Undercut, flexibility and type of clasp."
            },
            {
                "name": "Stability",
                "badge": "Requirement 2",
                "hemodynamics": "All but the Tip",
                "summary": "Best in the cast circumferential clasp."
            },
            {
                "name": "Support",
                "badge": "Requirement 3",
                "hemodynamics": "Rests",
                "summary": "Resists tissueward movement."
            },
            {
                "name": "Reciprocation",
                "badge": "Requirement 4",
                "hemodynamics": "Reciprocal Arm",
                "summary": "Counters the retentive arm."
            },
            {
                "name": "Encirclement",
                "badge": "Requirement 5",
                "hemodynamics": "Over 180 Degrees",
                "summary": "Continuous or broken contact."
            },
            {
                "name": "Passivity",
                "badge": "Requirement 6",
                "hemodynamics": "No Force at Rest",
                "summary": "Acts only against dislodging forces."
            }
        ]
    },
    "rpd_ch21_cast_circumferential_clasps": {
        "title": "Cast Circumferential Clasps (TPR p1231-1244; TP2 p379-383)",
        "types": [
            {
                "name": "Simple Circlet",
                "badge": "Class III",
                "hemodynamics": "Undercut Away From Space",
                "summary": "Most versatile."
            },
            {
                "name": "Reverse Circlet",
                "badge": "Distal Extension",
                "hemodynamics": "Undercut Next to Space",
                "summary": "When a bar clasp is not possible."
            },
            {
                "name": "Multiple Circlet",
                "badge": "Weak Abutment",
                "hemodynamics": "Joined at Reciprocal Arms",
                "summary": "Shares retention."
            },
            {
                "name": "Embrasure",
                "badge": "No Space",
                "hemodynamics": "Joined at the Body",
                "summary": "Cross-arch stabilization."
            },
            {
                "name": "Ring",
                "badge": "Tipped Molar",
                "hemodynamics": "Encircles the Tooth",
                "summary": "Needs a bracing arm."
            },
            {
                "name": "Back Action",
                "badge": "Not Justified",
                "hemodynamics": "Connector on the Arm",
                "summary": "Rest is unsupported."
            },
            {
                "name": "Hairpin",
                "badge": "Distobuccal Undercut",
                "hemodynamics": "Loops Back",
                "summary": "Traps food."
            },
            {
                "name": "Onlay",
                "badge": "Low Abutment",
                "hemodynamics": "Restores Occlusal Plane",
                "summary": "Gold; caries-free mouth."
            },
            {
                "name": "Half and Half",
                "badge": "Unilateral",
                "hemodynamics": "Two Minor Connectors",
                "summary": "Dual retention."
            },
            {
                "name": "Grasso's (TP2)",
                "badge": "High Survey Line",
                "hemodynamics": "VRHR",
                "summary": "Least tooth contact."
            }
        ]
    },
    "rpd_ch21_combination_bar_clasps": {
        "title": "Combination and Bar Clasps (TPR p1244-1253)",
        "types": [
            {
                "name": "Combination",
                "badge": "Mesiobuccal Undercut",
                "hemodynamics": "Wrought Retentive Arm",
                "summary": "Flexes in all planes."
            },
            {
                "name": "T Clasp",
                "badge": "Distobuccal Undercut",
                "hemodynamics": "Two Fingers",
                "summary": "Only one finger enters the undercut."
            },
            {
                "name": "Modified T",
                "badge": "Canine, Premolar",
                "hemodynamics": "Mesial Finger Removed",
                "summary": "No 180-degree encirclement."
            },
            {
                "name": "Y Clasp",
                "badge": "Survey Line",
                "hemodynamics": "High at Line Angles",
                "summary": "Low at the centre."
            },
            {
                "name": "I Clasp",
                "badge": "Maxillary Canine",
                "hemodynamics": "Tip Contact",
                "summary": "2 to 3 mm (TP2)."
            }
        ]
    },
    "rpd_ch21_intracoronal_retainers_attachments": {
        "title": "Attachments (TP2 p385-390)",
        "types": [
            {
                "name": "Internal",
                "badge": "Friction",
                "hemodynamics": "Chayes 1906",
                "summary": "Precision attachment."
            },
            {
                "name": "External",
                "badge": "Resilient",
                "hemodynamics": "Dalbo, Ceka",
                "summary": "Young patient with a large pulp."
            },
            {
                "name": "Stud",
                "badge": "Overdenture",
                "hemodynamics": "Gerber, Dalla Bona",
                "summary": "Stress director."
            },
            {
                "name": "Bar",
                "badge": "Splinting",
                "hemodynamics": "Dolder, Hader",
                "summary": "Bone loss around abutments."
            },
            {
                "name": "Special",
                "badge": "Locking or Not",
                "hemodynamics": "Neurohr, Zest",
                "summary": "Friction or undercut."
            }
        ]
    },
    "rpd_ch21_indirect_retainers": {
        "title": "Types of Indirect Retainers (TPR p1265-1269; TP2 p394-396)",
        "types": [
            {
                "name": "Auxiliary Occlusal Rest",
                "badge": "Commonest",
                "hemodynamics": "First Premolar",
                "summary": "Class I both sides; Class II opposite side."
            },
            {
                "name": "Canine Extension",
                "badge": "Lug Seat",
                "hemodynamics": "From Premolar Rest",
                "summary": "First premolar is the primary abutment."
            },
            {
                "name": "Canine Rest",
                "badge": "Alternative",
                "hemodynamics": "Further Forward",
                "summary": "Premolar too close to the fulcrum line."
            },
            {
                "name": "Bar Retainer and Linguoplate",
                "badge": "Connector",
                "hemodynamics": "End Rests Work",
                "summary": "The connector itself does not."
            },
            {
                "name": "Modification Area",
                "badge": "Class II",
                "hemodynamics": "Anterior Abutment Rest",
                "summary": "Lies near the perpendicular."
            },
            {
                "name": "Rugae Support",
                "badge": "Tissue",
                "hemodynamics": "Horseshoe Connector",
                "summary": "Less effective than teeth."
            },
            {
                "name": "Direct-Indirect",
                "badge": "Palate",
                "hemodynamics": "Six Anterior Teeth Left",
                "summary": "Complete palatal coverage."
            }
        ]
    },
    "rpd_ch21_denture_base": {
        "title": "Types of Denture Base (TPR p1271-1273)",
        "types": [
            {
                "name": "Acrylic",
                "badge": "Interim",
                "hemodynamics": "Acrylic on Tissue",
                "summary": "Temporary dentures."
            },
            {
                "name": "Metal-Acrylic",
                "badge": "Commonest",
                "hemodynamics": "Acrylic on Framework",
                "summary": "Distal extension; can be relined."
            },
            {
                "name": "Metal",
                "badge": "Tooth-Supported",
                "hemodynamics": "Metal on Tissue",
                "summary": "Permanent fit; hard to reline."
            }
        ]
    },
    "rpd_ch21_tooth_replacements": {
        "title": "Tooth Replacements (TPR p1273-1281)",
        "types": [
            {
                "name": "Denture Teeth",
                "badge": "Commonest",
                "hemodynamics": "Acrylic or Porcelain",
                "summary": "Adequate space."
            },
            {
                "name": "Facings",
                "badge": "Deep Bite",
                "hemodynamics": "Metal Backing",
                "summary": "Single anterior tooth."
            },
            {
                "name": "Tube Teeth",
                "badge": "Premolar",
                "hemodynamics": "Cast Post",
                "summary": "Cemented on the framework."
            },
            {
                "name": "RAP",
                "badge": "Restricted Space",
                "hemodynamics": "Metal Loop",
                "summary": "Excellent strength and aesthetics."
            },
            {
                "name": "Metal Pontic",
                "badge": "Posterior",
                "hemodynamics": "Little Space",
                "summary": "Acrylic window for aesthetics."
            }
        ]
    },
    "rpd_ch22_history_examination": {
        "title": "Systemic Diseases That Affect Treatment (TPR p1287-1289)",
        "types": [
            {
                "name": "Diabetes",
                "badge": "Systemic",
                "hemodynamics": "Periodontal Breakdown",
                "summary": "Xerostomia, macroglossia, slow healing."
            },
            {
                "name": "Arthritis",
                "badge": "Systemic",
                "hemodynamics": "Joint Changes",
                "summary": "Jaw relation is hard to record."
            },
            {
                "name": "Anaemia",
                "badge": "Systemic",
                "hemodynamics": "Pale, Sore Mucosa",
                "summary": "Denture is harder to wear."
            },
            {
                "name": "Epilepsy",
                "badge": "Systemic",
                "hemodynamics": "Aspiration Risk",
                "summary": "Radiopaque materials only."
            },
            {
                "name": "Cardiovascular Disease",
                "badge": "Systemic",
                "hemodynamics": "Medical Approval",
                "summary": "Five conditions need consent first."
            },
            {
                "name": "Cancer Therapy",
                "badge": "Systemic",
                "hemodynamics": "Mucosal Irritation",
                "summary": "Xerostomia and infections."
            },
            {
                "name": "Transmissible Disease",
                "badge": "Systemic",
                "hemodynamics": "Blood, Saliva, Aerosol",
                "summary": "Risk to clinic and laboratory."
            }
        ]
    },
    "rpd_ch22_diagnostic_impressions_casts": {
        "title": "Components of Alginate (TPR p1303; TP2 p316)",
        "types": [
            {
                "name": "Soluble Alginate",
                "badge": "15%",
                "hemodynamics": "Gel Former",
                "summary": "Potassium, or sodium (TP2)."
            },
            {
                "name": "Calcium Sulphate",
                "badge": "16%",
                "hemodynamics": "Reactor",
                "summary": "Forms insoluble calcium alginate."
            },
            {
                "name": "Diatomaceous Earth",
                "badge": "60%",
                "hemodynamics": "Filler",
                "summary": "The largest part."
            },
            {
                "name": "Zinc Oxide",
                "badge": "4%",
                "hemodynamics": "Filler",
                "summary": "The second filler."
            },
            {
                "name": "Potassium Titanium Fluoride",
                "badge": "3%",
                "hemodynamics": "Accelerator",
                "summary": "Speeds the set."
            },
            {
                "name": "Sodium Phosphate",
                "badge": "2%",
                "hemodynamics": "Retarder",
                "summary": "Gives working time."
            }
        ]
    },
    "rpd_ch22_treatment_planning": {
        "title": "Phases of Treatment (TPR p1320-1321)",
        "types": [
            {
                "name": "Phase I",
                "badge": "Diagnosis",
                "hemodynamics": "Emergency, Data, Design",
                "summary": "Pain and infection come first."
            },
            {
                "name": "Phase II",
                "badge": "Preparation",
                "hemodynamics": "Mouth Preparation",
                "summary": "Preprosthetic stage in TP2."
            },
            {
                "name": "Phase III",
                "badge": "Preparation",
                "hemodynamics": "Abutments, Final Impression",
                "summary": "TP2 makes the design here."
            },
            {
                "name": "Phase IV",
                "badge": "Laboratory",
                "hemodynamics": "Fabrication",
                "summary": "Phase V in TP2."
            },
            {
                "name": "Phase V",
                "badge": "Clinical",
                "hemodynamics": "Insertion, Instructions",
                "summary": "Phase VI in TP2."
            },
            {
                "name": "Phase VI",
                "badge": "Follow-up",
                "hemodynamics": "Maintenance, Recall",
                "summary": "Its own phase only in TPR."
            }
        ]
    },
    "rpd_ch23_surveyor_parts_uses": {
        "title": "Types of Surveyor (TPR p1326; TP2 p327-330)",
        "types": [
            {
                "name": "Ney",
                "badge": "Most Used",
                "hemodynamics": "Fixed Horizontal Arm",
                "summary": "Passive surveying arm; circular marker."
            },
            {
                "name": "Jelenko (Wills)",
                "badge": "Swivel",
                "hemodynamics": "Spring-Loaded Surveying Arm",
                "summary": "Triangular marker; fan-shaped gauge."
            },
            {
                "name": "Williams",
                "badge": "Jointed",
                "hemodynamics": "Split Horizontal Arm",
                "summary": "Gimbal table; precision attachments."
            }
        ]
    },
    "rpd_ch23_surveying_tripoding": {
        "title": "Methods of Tripoding (TPR p1366-1371)",
        "types": [
            {
                "name": "Tissue Surface Indexing",
                "badge": "Method 1",
                "hemodynamics": "Three Marks",
                "summary": "One horizontal plane; cross in a circle."
            },
            {
                "name": "Art Portion Indexing",
                "badge": "Method 2",
                "hemodynamics": "Three Lines",
                "summary": "One posterior, two lateral, on the base."
            },
            {
                "name": "Anatomic Landmarks",
                "badge": "Transfer",
                "hemodynamics": "Diagnostic to Master Cast",
                "summary": "Marginal ridge, lingual cusp tip, incisal edge."
            }
        ]
    },
    "rpd_ch23_path_of_insertion": {
        "title": "Factors Affecting the Path (TPR p1345; TP2 p342)",
        "types": [
            {
                "name": "Retentive Undercuts",
                "badge": "Factor 1",
                "hemodynamics": "Present at 0 Degrees",
                "summary": "The most important rule."
            },
            {
                "name": "Interferences",
                "badge": "Factor 2",
                "hemodynamics": "Teeth, Soft Tissue, Bone",
                "summary": "Tilt, or rarely surgery."
            },
            {
                "name": "Aesthetics",
                "badge": "Factor 3",
                "hemodynamics": "Hidden Clasp",
                "summary": "Posterior tilt closes an anterior space."
            },
            {
                "name": "Guiding Planes",
                "badge": "Factor 4",
                "hemodynamics": "Parallel to the Path",
                "summary": "More planes, fewer paths."
            },
            {
                "name": "Denture Base",
                "badge": "TP2",
                "hemodynamics": "Extends Anteriorly",
                "summary": "Embraces the abutments."
            },
            {
                "name": "Vertical Minor Connector",
                "badge": "TP2",
                "hemodynamics": "Auxiliary Rest",
                "summary": "Lies parallel to a guide plane."
            },
            {
                "name": "Approach Arm Origin",
                "badge": "TP2",
                "hemodynamics": "Bar Clasp",
                "summary": "May catch on a tissue undercut."
            }
        ]
    },
    "rpd_ch23_guiding_planes": {
        "title": "Types of Guiding Plane (TP2 p346)",
        "types": [
            {
                "name": "Tooth-Supported",
                "badge": "Type 1",
                "hemodynamics": "Both Ends of the Space",
                "summary": "Gives a single path."
            },
            {
                "name": "Distal Extension",
                "badge": "Type 2",
                "hemodynamics": "One End Only",
                "summary": "Needs extra planes."
            },
            {
                "name": "Lingual Surface",
                "badge": "Type 3",
                "hemodynamics": "Auxiliary Rest",
                "summary": "Touches the minor connector."
            },
            {
                "name": "Anterior Abutment",
                "badge": "Type 4",
                "hemodynamics": "Canine or Incisor",
                "summary": "Better aesthetics; no space."
            }
        ]
    },
    "rpd_ch23_survey_lines": {
        "title": "Blatterfein's Survey Lines (TPR p1374-1376)",
        "types": [
            {
                "name": "Medium",
                "badge": "Best",
                "hemodynamics": "Middle to Gingival Third",
                "summary": "Circumferential or bar clasp."
            },
            {
                "name": "Diagonal",
                "badge": "Canine, Premolar",
                "hemodynamics": "Occlusal to Gingival Third",
                "summary": "Reverse circlet, hairpin, T."
            },
            {
                "name": "High",
                "badge": "Inclined Tooth",
                "hemodynamics": "Occlusal Third in Both",
                "summary": "Wrought wire or ring clasp."
            },
            {
                "name": "Low",
                "badge": "Opposite a High Line",
                "hemodynamics": "Gingival Third in Both",
                "summary": "Reciprocal arm; change the contour."
            }
        ]
    },
    "rpd_ch23_master_cast_blockout_relief": {
        "title": "Types of Block Out (TPR p1379-1382)",
        "types": [
            {
                "name": "Parallel",
                "badge": "Type 1",
                "hemodynamics": "0, 2 or 4 Degree Stylus",
                "summary": "Under all rigid parts."
            },
            {
                "name": "Arbitrary",
                "badge": "Type 2",
                "hemodynamics": "Not in the Design",
                "summary": "Less distortion in duplication."
            },
            {
                "name": "Shaped",
                "badge": "Type 3",
                "hemodynamics": "Ledges",
                "summary": "Guides clasp patterns; not essential."
            }
        ]
    },
    "rpd_ch24_biomechanics_fulcrum_lines": {
        "title": "Fulcrum Lines (TPR p1392-1396; TP2 p403)",
        "types": [
            {
                "name": "Horizontal",
                "badge": "Greatest",
                "hemodynamics": "x-axis",
                "summary": "Through both main rests; base moves up and down."
            },
            {
                "name": "Sagittal",
                "badge": "Two in Class I",
                "hemodynamics": "z-axis",
                "summary": "Along the ridge crest; rocking."
            },
            {
                "name": "Vertical",
                "badge": "Midline",
                "hemodynamics": "y-axis",
                "summary": "Lingual to anterior teeth; flat circular movement."
            }
        ]
    },
    "rpd_ch24_stress_factors": {
        "title": "Ridge Forms and Their Support (TPR p1398)",
        "types": [
            {
                "name": "Large, Well Formed",
                "badge": "Best",
                "hemodynamics": "Good Support",
                "summary": "Good stability."
            },
            {
                "name": "Flat",
                "badge": "Mixed",
                "hemodynamics": "Good Support",
                "summary": "Poor stability."
            },
            {
                "name": "Sharp, Spiny",
                "badge": "Poor",
                "hemodynamics": "Poor Support",
                "summary": "Poor to fair stability."
            },
            {
                "name": "Flabby",
                "badge": "Worst",
                "hemodynamics": "Poor Support",
                "summary": "Poor stability."
            }
        ]
    },
    "rpd_ch24_stress_control_clasps": {
        "title": "Clasp Configurations (TPR p1404-1408)",
        "types": [
            {
                "name": "Quadrilateral",
                "badge": "Class III",
                "hemodynamics": "Four Clasps",
                "summary": "Leverage best neutralized."
            },
            {
                "name": "Tripod",
                "badge": "Class II",
                "hemodynamics": "Three Clasps",
                "summary": "Best available for Class II."
            },
            {
                "name": "Bilateral",
                "badge": "Class I",
                "hemodynamics": "Two Clasps",
                "summary": "Little control; use other means."
            }
        ]
    },
    "rpd_ch24_stress_control_components": {
        "title": "Principles of a Rigid Connector (TP2 p410-412)",
        "types": [
            {
                "name": "L-Beam",
                "badge": "Principle 1",
                "hemodynamics": "Parabolic and Quartic Parts",
                "summary": "Bend the bar to shorten the flexing part."
            },
            {
                "name": "Circular",
                "badge": "Principle 2",
                "hemodynamics": "No End",
                "summary": "Closed horseshoe, double palatal bar."
            },
            {
                "name": "Strut",
                "badge": "Principle 3",
                "hemodynamics": "Bent Near the Supports",
                "summary": "Rugae slope in the anterior plate."
            }
        ]
    },
    "rpd_ch24_philosophies_stress_breakers": {
        "title": "Philosophies of Design (TPR p1422-1429; TP2 p412-415)",
        "types": [
            {
                "name": "Conventional Rigid",
                "badge": "TP2 Only",
                "hemodynamics": "Raft Foundation",
                "summary": "Only the retentive tip is flexible."
            },
            {
                "name": "Stress Equalization",
                "badge": "Few Advocates",
                "hemodynamics": "Joint or Flexible Connector",
                "summary": "Saves the tooth, loads the ridge."
            },
            {
                "name": "Physiologic Basing",
                "badge": "Functional Form",
                "hemodynamics": "Compressed Ridge Tissue",
                "summary": "Premature contact at rest."
            },
            {
                "name": "Broad Stress Distribution",
                "badge": "Most Used",
                "hemodynamics": "More Teeth, More Tissue",
                "summary": "Bulky; watch for caries."
            }
        ]
    },
    "rpd_ch24_essentials_design_procedure": {
        "title": "Design by Kennedy Class (TPR p1429-1433)",
        "types": [
            {
                "name": "Class I",
                "badge": "Two Clasps",
                "hemodynamics": "Two Indirect Retainers",
                "summary": "Selective pressure impression."
            },
            {
                "name": "Class II",
                "badge": "Three Clasps",
                "hemodynamics": "Tripod",
                "summary": "Embrasure clasps if no modification."
            },
            {
                "name": "Class III",
                "badge": "Four Clasps",
                "hemodynamics": "No Indirect Retainer",
                "summary": "Undercut position not critical."
            },
            {
                "name": "Class IV",
                "badge": "Four Clasps",
                "hemodynamics": "Tilting Leverage",
                "summary": "Keep labial bone; broad palatal connector."
            }
        ]
    },
    "rpd_ch25_general_nonprosthodontic": {
        "title": "Mouth Preparation (TPR p1449-1450)",
        "types": [
            {
                "name": "Nonprosthodontic",
                "badge": "Mouth",
                "hemodynamics": "No Prosthetic Procedure",
                "summary": "Pain, surgery, tissue, periodontal, endodontic, orthodontic."
            },
            {
                "name": "Prosthodontic",
                "badge": "Mouth",
                "hemodynamics": "May Include Crowns",
                "summary": "Occlusal plane, malalignment, weak teeth."
            },
            {
                "name": "Minor Modification",
                "badge": "Abutment",
                "hemodynamics": "Enameloplasty",
                "summary": "Planes, contour, undercut, rest seat."
            },
            {
                "name": "Cast Restoration",
                "badge": "Abutment",
                "hemodynamics": "Wax Pattern on Surveyor",
                "summary": "Inlay, onlay, crown."
            }
        ]
    },
    "rpd_ch25_occlusal_plane_malalignment": {
        "title": "Correcting the Occlusal Plane (TPR p1456-1459)",
        "types": [
            {
                "name": "Enameloplasty",
                "badge": "Simplest",
                "hemodynamics": "Enamel Only",
                "summary": "Polish and fluoride."
            },
            {
                "name": "Onlay",
                "badge": "Conservative",
                "hemodynamics": "Occlusal Surface Only",
                "summary": "Less retention, metal display."
            },
            {
                "name": "Crown",
                "badge": "Contour Too",
                "hemodynamics": "All Surfaces",
                "summary": "Changes undercut and guiding plane."
            },
            {
                "name": "Endodontics and Coping",
                "badge": "Strategic Tooth",
                "hemodynamics": "2 to 3 mm Stump",
                "summary": "Avoids a distal extension."
            },
            {
                "name": "Extraction",
                "badge": "Last Resort",
                "hemodynamics": "Severe Malposition",
                "summary": "Or blocks the major connector."
            },
            {
                "name": "Surgery",
                "badge": "Complex",
                "hemodynamics": "Jaw Repositioning",
                "summary": "Osteotomies."
            }
        ]
    },
    "rpd_ch25_guiding_planes_undercuts": {
        "title": "Methods of Making an Undercut (TP2 p420-422)",
        "types": [
            {
                "name": "Crown",
                "badge": "Method 1",
                "hemodynamics": "Wax Pattern Surveyed",
                "summary": "For abraded, attrited, submerged teeth."
            },
            {
                "name": "Cast Restoration",
                "badge": "Method 2",
                "hemodynamics": "Onlay",
                "summary": "Tip on sound enamel."
            },
            {
                "name": "Dimpling",
                "badge": "Method 3",
                "hemodynamics": "0.010 Inch",
                "summary": "4 mm by 2 mm gentle depression."
            },
            {
                "name": "Tilting the Cast",
                "badge": "Method 4",
                "hemodynamics": "10 Degrees at Most",
                "summary": "Least advisable."
            }
        ]
    },
    "rpd_ch25_occlusal_rest_seats": {
        "title": "Rest Seat by Surface (TPR p1470-1477)",
        "types": [
            {
                "name": "Enamel",
                "badge": "Standard",
                "hemodynamics": "Small Round Diamond",
                "summary": "Polish and fluoride."
            },
            {
                "name": "New Crown",
                "badge": "Preferred Stage: Wax",
                "hemodynamics": "No. 4 Round Steel",
                "summary": "Extra depression in the tooth."
            },
            {
                "name": "Existing Crown",
                "badge": "Economy",
                "hemodynamics": "As for Enamel",
                "summary": "Warn about perforation."
            },
            {
                "name": "Amalgam",
                "badge": "Least Preferred",
                "hemodynamics": "No. 4 Round Bur",
                "summary": "Flows; may fracture."
            },
            {
                "name": "Embrasure Clasp",
                "badge": "Two Teeth",
                "hemodynamics": "1.5 to 2 mm Wide",
                "summary": "Keep the contact."
            }
        ]
    },
    "rpd_ch25_cingulum_incisal_cast_restorations": {
        "title": "Anterior Rest Seats and Castings (TPR p1478-1487)",
        "types": [
            {
                "name": "Cingulum Seat",
                "badge": "Half Moon",
                "hemodynamics": "Flat-Ended Cylinder",
                "summary": "Best on a cast restoration."
            },
            {
                "name": "Incisal Seat",
                "badge": "Notch",
                "hemodynamics": "1.5 to 2 mm Deep",
                "summary": "Enamel only; 2 to 3 mm from the angle."
            },
            {
                "name": "Inlay",
                "badge": "Casting",
                "hemodynamics": "1 to 1.5 mm of Metal",
                "summary": "Margins beyond the line angles."
            },
            {
                "name": "Crown",
                "badge": "Ideal",
                "hemodynamics": "Complete Coverage",
                "summary": "Resurvey after veneering."
            }
        ]
    },
    "rpd_ch26_anatomic_functional_impressions": {
        "title": "Impression by Support (TPR p1491-1497)",
        "types": [
            {
                "name": "Class III",
                "badge": "Tooth Supported",
                "hemodynamics": "Anatomic",
                "summary": "Single pressure-free impression."
            },
            {
                "name": "Class IV, Short",
                "badge": "Tooth Supported",
                "hemodynamics": "Anatomic",
                "summary": "Most class IV cases."
            },
            {
                "name": "Class IV, Long Span",
                "badge": "Tooth and Tissue",
                "hemodynamics": "Functional",
                "summary": "Long anterior ridge."
            },
            {
                "name": "Lower Class I and II",
                "badge": "Tooth and Tissue",
                "hemodynamics": "Dual Impression",
                "summary": "Teeth anatomic, ridge functional."
            },
            {
                "name": "Upper Class I and II",
                "badge": "Firm Mucosa",
                "hemodynamics": "Books Differ",
                "summary": "TPR often anatomic; TP2 always dual."
            }
        ]
    },
    "rpd_ch26_support_distal_extension": {
        "title": "Stress-Bearing Areas (TPR p1499-1510; TP2 p431)",
        "types": [
            {
                "name": "Upper Crest",
                "badge": "Primary",
                "hemodynamics": "Maximum Support",
                "summary": "Main area of the maxilla."
            },
            {
                "name": "Hard Palate",
                "badge": "Secondary",
                "hemodynamics": "Some Vertical Resistance",
                "summary": "Named secondary in TP2."
            },
            {
                "name": "Buccal Shelf",
                "badge": "Primary",
                "hemodynamics": "Dense Cortical Bone",
                "summary": "At right angles to the load."
            },
            {
                "name": "Ridge Slopes",
                "badge": "Secondary",
                "hemodynamics": "Horizontal Force",
                "summary": "In both arches."
            },
            {
                "name": "Lower Crest",
                "badge": "Relief",
                "hemodynamics": "Cancellous Bone",
                "summary": "Not stress bearing."
            }
        ]
    },
    "rpd_ch26_pickup_mclean_hindels": {
        "title": "Functional Impressions (TPR p1500-1501)",
        "types": [
            {
                "name": "McLean",
                "badge": "Pick-up",
                "hemodynamics": "Biting Force",
                "summary": "Then alginate overimpression."
            },
            {
                "name": "Hindels",
                "badge": "Pick-up",
                "hemodynamics": "Finger Through Holes",
                "summary": "First impression at rest."
            },
            {
                "name": "Functional Reline",
                "badge": "Physiologic",
                "hemodynamics": "Compound and Wash",
                "summary": "New layer on the base."
            },
            {
                "name": "Fluid Wax",
                "badge": "Physiologic",
                "hemodynamics": "Ridge Correction",
                "summary": "Iowa or Korrecta wax."
            },
            {
                "name": "Selective Pressure",
                "badge": "Second Group",
                "hemodynamics": "Crest Relieved",
                "summary": "Loads the buccal shelf."
            }
        ]
    },
    "rpd_ch26_functional_reline_fluid_wax": {
        "title": "Reading a Fluid Wax Impression (TPR p1510)",
        "types": [
            {
                "name": "Glossy",
                "badge": "Correct",
                "hemodynamics": "Good Contact",
                "summary": "No change needed."
            },
            {
                "name": "Dull",
                "badge": "Add Wax",
                "hemodynamics": "Poor Contact",
                "summary": "Paint more and reseat."
            },
            {
                "name": "Wrinkled",
                "badge": "Wait",
                "hemodynamics": "Too Little Time",
                "summary": "Wax has not flowed."
            },
            {
                "name": "Tray Exposed",
                "badge": "Relieve",
                "hemodynamics": "Pressure",
                "summary": "Grind the tray."
            }
        ]
    },
    "rpd_ch26_selective_pressure_altered_cast": {
        "title": "How the Master Cast Is Made (TPR p1514)",
        "types": [
            {
                "name": "Anatomic",
                "badge": "Usual Pour",
                "hemodynamics": "One Cast",
                "summary": "Two-pour technique."
            },
            {
                "name": "Pick-up",
                "badge": "Usual Pour",
                "hemodynamics": "Bead and Box",
                "summary": "McLean and Hindels."
            },
            {
                "name": "Functional Reline",
                "badge": "Altered Cast",
                "hemodynamics": "Ridge Replaced",
                "summary": "Framework carries the impression."
            },
            {
                "name": "Fluid Wax",
                "badge": "Altered Cast",
                "hemodynamics": "Ridge Replaced",
                "summary": "Special tray on the framework."
            },
            {
                "name": "Selective Pressure",
                "badge": "Altered Cast",
                "hemodynamics": "Ridge Replaced",
                "summary": "Tray without spacer."
            }
        ]
    },
    "rpd_ch27_master_cast_duplication": {
        "title": "Types of Block Out (TP2 p447-448)",
        "types": [
            {
                "name": "Parallel",
                "badge": "Teeth",
                "hemodynamics": "Parallel to the Path",
                "summary": "Below the height of contour."
            },
            {
                "name": "Arbitrary",
                "badge": "Soft Tissue",
                "hemodynamics": "Not Parallel",
                "summary": "Ridge and tissue undercuts."
            },
            {
                "name": "Formed",
                "badge": "Clasp",
                "hemodynamics": "Ledge",
                "summary": "Guides the retentive arm pattern."
            }
        ]
    },
    "rpd_ch27_waxing_spruing": {
        "title": "Types of Spruing (TPR p1548)",
        "types": [
            {
                "name": "Single",
                "badge": "Palatal Plate",
                "hemodynamics": "Extra Long Ring",
                "summary": "Posterior entry in TP2."
            },
            {
                "name": "Multiple: Main",
                "badge": "8 to 12 Gauge",
                "hemodynamics": "Through the Cast",
                "summary": "Most often used."
            },
            {
                "name": "Multiple: Auxiliary",
                "badge": "12 to 18 Gauge",
                "hemodynamics": "Branches",
                "summary": "Mesh spans and metal pontics."
            }
        ]
    },
    "rpd_ch27_investing_casting_finishing": {
        "title": "Burnout Stages (TP2 p455-456)",
        "types": [
            {
                "name": "Drying",
                "badge": "100 C",
                "hemodynamics": "1 Hour",
                "summary": "Vaporizes moisture."
            },
            {
                "name": "Expansion",
                "badge": "538 C",
                "hemodynamics": "1 Hour",
                "summary": "Compensates for shrinkage."
            },
            {
                "name": "Elimination",
                "badge": "675 to 710 C",
                "hemodynamics": "1 to 2 Hours",
                "summary": "Removes wax and plastic."
            }
        ]
    },
    "rpd_ch27_framework_try_in": {
        "title": "Fits the Cast, Not the Mouth (TPR p1561; TP2 p456)",
        "types": [
            {
                "name": "Impression",
                "badge": "Cause 1",
                "hemodynamics": "Incorrect",
                "summary": "Repeat it."
            },
            {
                "name": "Cast",
                "badge": "Cause 2",
                "hemodynamics": "Poorly Poured",
                "summary": "Repeat it."
            },
            {
                "name": "Abrasion",
                "badge": "Cause 3",
                "hemodynamics": "Laboratory Fitting",
                "summary": "Use disclosing medium."
            },
            {
                "name": "Moved Teeth",
                "badge": "Cause 4",
                "hemodynamics": "Too Little Healing Time",
                "summary": "After surgery or extraction."
            },
            {
                "name": "Altered Cast",
                "badge": "Cause 5 (TP2)",
                "hemodynamics": "Wrongly Altered",
                "summary": "Dual impression cases."
            }
        ]
    },
    "rpd_ch27_record_bases_occlusal_registration": {
        "title": "Occlusal Registration (TPR p1570-1573)",
        "types": [
            {
                "name": "Hand Articulation",
                "badge": "Few Teeth",
                "hemodynamics": "Class III",
                "summary": "No record needed."
            },
            {
                "name": "Functionally Generated Path",
                "badge": "Wax Rim",
                "hemodynamics": "All Movements",
                "summary": "Chew or wear for 24 hours."
            },
            {
                "name": "Static",
                "badge": "Most Used",
                "hemodynamics": "Maximal Intercuspation",
                "summary": "Zinc oxide eugenol paste."
            },
            {
                "name": "As Complete Denture",
                "badge": "No Natural Contact",
                "hemodynamics": "Opposing Complete Denture",
                "summary": "Usual complete denture records."
            }
        ]
    },
    "rpd_ch27_denture_base_teeth_selection": {
        "title": "Denture Base Materials (TP2 p458-459)",
        "types": [
            {
                "name": "Acrylic",
                "badge": "Relining",
                "hemodynamics": "Distal Extension",
                "summary": "Also for metal allergy."
            },
            {
                "name": "Metal",
                "badge": "Strength",
                "hemodynamics": "Little Space",
                "summary": "Also for acrylic allergy."
            },
            {
                "name": "Metal-Acrylic",
                "badge": "Most Common",
                "hemodynamics": "Aesthetics and Strength",
                "summary": "Lighter than all metal."
            }
        ]
    },
    "rpd_ch27_teeth_arrangement_occlusion_processing": {
        "title": "Occlusion by Class (TPR p1581-1582)",
        "types": [
            {
                "name": "Class III",
                "badge": "Existing Pattern",
                "hemodynamics": "Canine or Mutual",
                "summary": "Do not change it."
            },
            {
                "name": "Lower Class I, II",
                "badge": "Working Side",
                "hemodynamics": "Simultaneous",
                "summary": "Natural and artificial teeth."
            },
            {
                "name": "Upper Class I",
                "badge": "Both Sides",
                "hemodynamics": "Working and Balancing",
                "summary": "Steadies the base."
            },
            {
                "name": "Upper Class II",
                "badge": "Working Side Only",
                "hemodynamics": "Edentulous Side",
                "summary": "No balancing contact."
            },
            {
                "name": "Upper Class IV",
                "badge": "Light Centric",
                "hemodynamics": "No Eccentric",
                "summary": "Prevents supraeruption."
            },
            {
                "name": "Against Complete Denture",
                "badge": "Balanced",
                "hemodynamics": "Bilateral",
                "summary": "In eccentric relations."
            }
        ]
    },
    "rpd_ch28_insertion_fit_extension": {
        "title": "Where the Flange Is Made Thin (TPR p1596)",
        "types": [
            {
                "name": "Distolingual",
                "badge": "Mandible I, II",
                "hemodynamics": "Tongue Space",
                "summary": "Thin extension."
            },
            {
                "name": "Distobuccal",
                "badge": "Maxilla I, II",
                "hemodynamics": "Coronoid Process",
                "summary": "Over the tuberosity."
            },
            {
                "name": "Leading Edge",
                "badge": "Both Arches",
                "hemodynamics": "Posterior Flange",
                "summary": "Front border of the flange."
            }
        ]
    },
    "rpd_ch28_occlusal_correction_clasp_adjustment": {
        "title": "Which Denture to Adjust (TP2 p465)",
        "types": [
            {
                "name": "Tooth vs Tissue",
                "badge": "Tooth First",
                "hemodynamics": "Then Intact",
                "summary": "Tissue-supported one follows."
            },
            {
                "name": "Both Tooth Borne",
                "badge": "Most Natural Teeth",
                "hemodynamics": "First",
                "summary": "Becomes the intact arch."
            },
            {
                "name": "Both Tissue Borne",
                "badge": "Mandibular",
                "hemodynamics": "Final",
                "summary": "It is the moving member."
            }
        ]
    },
    "rpd_ch28_instructions_postinsertion_problems": {
        "title": "Postinsertion Problems (TPR p1608-1613)",
        "types": [
            {
                "name": "Pain",
                "badge": "Most Varied",
                "hemodynamics": "Tissue, Tooth, Cheek",
                "summary": "Mark, trim, correct the bite."
            },
            {
                "name": "Phonetics",
                "badge": "Not Frequent",
                "hemodynamics": "Anterior Palate",
                "summary": "Wait 1 to 2 weeks."
            },
            {
                "name": "Eating",
                "badge": "Lost Skill",
                "hemodynamics": "Food Packing",
                "summary": "Reassure; add sluiceways."
            },
            {
                "name": "Gagging",
                "badge": "Connector",
                "hemodynamics": "Vertical Dimension",
                "summary": "Reline or remake."
            },
            {
                "name": "Looseness",
                "badge": "Poor Fit",
                "hemodynamics": "Clasps, Occlusion",
                "summary": "Repeat, adjust or correct."
            }
        ]
    },
    "rpd_ch29_need_relining": {
        "title": "Impression Material for a Reline (TPR p1619)",
        "types": [
            {
                "name": "Zinc Oxide Eugenol",
                "badge": "Mobile Tissue",
                "hemodynamics": "Free Flowing",
                "summary": "Crest of the ridge."
            },
            {
                "name": "Polysulphide, Silicone, Wax",
                "badge": "Firm Ridge",
                "hemodynamics": "Dense Tissue",
                "summary": "Mouth temperature wax."
            },
            {
                "name": "Tissue Conditioner",
                "badge": "Both",
                "hemodynamics": "Distorts Easily",
                "summary": "Use with care."
            }
        ]
    },
    "rpd_ch29_rebasing_reconstruction": {
        "title": "Levels of Refitting (TPR p1618-1624)",
        "types": [
            {
                "name": "Relining",
                "badge": "Surface",
                "hemodynamics": "Base Is Sound",
                "summary": "Laboratory or chairside."
            },
            {
                "name": "Rebasing",
                "badge": "Whole Base",
                "hemodynamics": "Short, Fractured, Stained",
                "summary": "Laboratory only."
            },
            {
                "name": "Reconstruction",
                "badge": "Base and Teeth",
                "hemodynamics": "Extensive Damage",
                "summary": "Framework is reused."
            }
        ]
    },
    "rpd_ch29_repair": {
        "title": "Types of Repair (TPR p1625)",
        "types": [
            {
                "name": "Simple",
                "badge": "No Impression",
                "hemodynamics": "Base, Teeth, Facings",
                "summary": "Autopolymerizing resin or cement."
            },
            {
                "name": "Complex",
                "badge": "Impression and Cast",
                "hemodynamics": "Clasp, Connector, Rest",
                "summary": "Mostly soldered."
            }
        ]
    },
    "rpd_ch30_interim": {
        "title": "Temporary Partial Dentures (TPR p1636)",
        "types": [
            {
                "name": "Interim",
                "badge": "Limited Time",
                "hemodynamics": "Until Definitive Work",
                "summary": "Young, ill or waiting patient."
            },
            {
                "name": "Transitional",
                "badge": "Teeth Added",
                "hemodynamics": "Poor Prognosis",
                "summary": "Partly to fully edentulous."
            },
            {
                "name": "Treatment",
                "badge": "Tissue or Bite",
                "hemodynamics": "Conditioner, Splint",
                "summary": "Prepares the mouth."
            }
        ]
    },
    "rpd_ch30_transitional": {
        "title": "Holding an Added Tooth (TP2 p487-488)",
        "types": [
            {
                "name": "Acrylic Base",
                "badge": "Simple",
                "hemodynamics": "Resin to Resin",
                "summary": "Autopolymerizing resin."
            },
            {
                "name": "Soldered Loop",
                "badge": "Metal Base",
                "hemodynamics": "Lingual Plate",
                "summary": "Superior retention."
            },
            {
                "name": "Drilled Hole",
                "badge": "Metal Base",
                "hemodynamics": "Through the Plate",
                "summary": "Point of retention."
            }
        ]
    },
    "rpd_ch30_treatment": {
        "title": "Uses of a Treatment Denture (TPR p1658-1663; TP2 p489)",
        "types": [
            {
                "name": "Conditioning",
                "badge": "2 mm",
                "hemodynamics": "Change in 4 to 5 Days",
                "summary": "Abused tissue."
            },
            {
                "name": "Vertical Dimension",
                "badge": "Overlays",
                "hemodynamics": "Adjustable Resin",
                "summary": "Before rehabilitation."
            },
            {
                "name": "Surgical Splint",
                "badge": "Mock Surgery",
                "hemodynamics": "After Tori Removal",
                "summary": "Soothing dressing."
            },
            {
                "name": "Interridge Space",
                "badge": "Bite Plane",
                "hemodynamics": "Young Patients",
                "summary": "TPR only."
            },
            {
                "name": "Night Guard",
                "badge": "Hard Acrylic",
                "hemodynamics": "Bruxism",
                "summary": "TP2 only."
            }
        ]
    },
    "rpd_ch30_immediate": {
        "title": "Immediate Partial Dentures (TPR p1664)",
        "types": [
            {
                "name": "Definitive",
                "badge": "Cast Metal",
                "hemodynamics": "Good Prognosis",
                "summary": "Rarely indicated."
            },
            {
                "name": "Temporary",
                "badge": "Acrylic",
                "hemodynamics": "Reline During Healing",
                "summary": "Most common."
            }
        ]
    },
    "rpd_ch30_guide_plane_swing_lock": {
        "title": "Dentures for Weak Teeth (TPR p1667-1670)",
        "types": [
            {
                "name": "Guide Plane",
                "badge": "Removable Splint",
                "hemodynamics": "Many Rests",
                "summary": "Two retentive clasps per side."
            },
            {
                "name": "Swing-Lock",
                "badge": "Labial Bar",
                "hemodynamics": "Hinge and Latch",
                "summary": "Few or mobile teeth."
            }
        ]
    },
    "rpd_ch30_ibar": {
        "title": "Kratochvil's Components (TPR p1671)",
        "types": [
            {
                "name": "Mesial Rest",
                "badge": "Class II Lever",
                "hemodynamics": "Fulcrum Forward",
                "summary": "Mesial fossa."
            },
            {
                "name": "I-bar",
                "badge": "Minimal Contact",
                "hemodynamics": "Disengages",
                "summary": "Mid-buccal."
            },
            {
                "name": "Proximal Plate",
                "badge": "Long",
                "hemodynamics": "Reciprocation",
                "summary": "2 mm onto the gingiva."
            }
        ]
    },
    "rpd_ch30_rpi_rpa": {
        "title": "RPI Plate Designs (TP2 p480)",
        "types": [
            {
                "name": "Design I",
                "badge": "Upper Two-Thirds",
                "hemodynamics": "Stops Short",
                "summary": "Middle and cervical third junction."
            },
            {
                "name": "Design II",
                "badge": "Full Length",
                "hemodynamics": "Relief",
                "summary": "Relieved at the gingiva."
            },
            {
                "name": "Design III",
                "badge": "1 mm",
                "hemodynamics": "Gingival Third",
                "summary": "Best for gingival health."
            }
        ]
    },
    "rpd_ch30_overdenture_implant": {
        "title": "Overdenture Abutment Criteria (TPR p1682-1683)",
        "types": [
            {
                "name": "Position",
                "badge": "Less Stress",
                "hemodynamics": "Length of Span",
                "summary": "Undercut is not critical."
            },
            {
                "name": "Periodontal",
                "badge": "2 mm",
                "hemodynamics": "Attached Gingiva",
                "summary": "Mobility is acceptable."
            },
            {
                "name": "Endodontic",
                "badge": "2 to 3 mm",
                "hemodynamics": "Root Filled",
                "summary": "Unless calcified."
            },
            {
                "name": "Caries",
                "badge": "Coping",
                "hemodynamics": "Not Rampant",
                "summary": "Watch root caries."
            },
            {
                "name": "Hygiene",
                "badge": "Essential",
                "hemodynamics": "Fluoride",
                "summary": "Decides success."
            }
        ]
    },
    "rpd_ch30_unilateral_two_part_claspless": {
        "title": "Using Proximal Undercuts (TPR p1694-1696; TP2 p495-497)",
        "types": [
            {
                "name": "Two-Part",
                "badge": "Lee",
                "hemodynamics": "Two Paths",
                "summary": "Locked by a bolt."
            },
            {
                "name": "ZA Anchor",
                "badge": "Claspless",
                "hemodynamics": "Spring Nipple",
                "summary": "Nylon or metal."
            }
        ]
    },
    "rpd_ch30_spoon_every_disjunct": {
        "title": "Miscellaneous Dentures (TPR p1691-1698)",
        "types": [
            {
                "name": "Spoon",
                "badge": "Class IV",
                "hemodynamics": "Mucosa Borne",
                "summary": "Children; poor retention."
            },
            {
                "name": "Every",
                "badge": "Class III Modified",
                "hemodynamics": "3 mm Clearance",
                "summary": "Wire stops; poor strength."
            },
            {
                "name": "Disjunct",
                "badge": "Lower I and II",
                "hemodynamics": "Stress Breaker",
                "summary": "Two parts; complex."
            }
        ]
    },
    "fpd_ch31_definitions_indications": {
        "title": "Fixed Restorations (TPR p1704-1705; TP2 p510-511)",
        "types": [
            {
                "name": "Crown",
                "badge": "Extracoronal",
                "hemodynamics": "Full or Partial Veneer",
                "summary": "Surrounds all or part of the tooth."
            },
            {
                "name": "Laminate Veneer",
                "badge": "Facial Surface",
                "hemodynamics": "Etched Enamel",
                "summary": "Thin, bonded, for aesthetics."
            },
            {
                "name": "Resin-Bonded",
                "badge": "Lingual Surface",
                "hemodynamics": "Minimal Preparation",
                "summary": "FPD luted to etched enamel."
            },
            {
                "name": "Radicular Retained",
                "badge": "Post and Core",
                "hemodynamics": "Root Canal Space",
                "summary": "For endodontically treated teeth."
            },
            {
                "name": "Inlay and Onlay",
                "badge": "Intracoronal",
                "hemodynamics": "Onlay Covers Cusps",
                "summary": "Gold alloy or ceramic."
            }
        ]
    },
    "fpd_ch31_classification": {
        "title": "TP2 Sub-divisions: Abutment Condition (TP2 p518-519)",
        "types": [
            {
                "name": "Sub-division I",
                "badge": "Ideal",
                "hemodynamics": "Healthy Tooth",
                "summary": "Good support."
            },
            {
                "name": "Sub-division II",
                "badge": "Tilted",
                "hemodynamics": "Change Design",
                "summary": "Or correct the tilt."
            },
            {
                "name": "Sub-division III",
                "badge": "Weak",
                "hemodynamics": "Periodontal Loss",
                "summary": "Takes less load."
            },
            {
                "name": "Sub-division IV",
                "badge": "Damaged",
                "hemodynamics": "Good Bone",
                "summary": "Inlay, onlay or dowel core."
            },
            {
                "name": "Sub-division V",
                "badge": "Implant",
                "hemodynamics": "Modified Design",
                "summary": "Implant abutment."
            }
        ]
    },
    "fpd_ch31_designs_connector_abutment": {
        "title": "Location of Abutment (TPR p1715)",
        "types": [
            {
                "name": "Conventional",
                "badge": "Both Sides",
                "hemodynamics": "Adjacent",
                "summary": "Majority of FPDs."
            },
            {
                "name": "Cantilever",
                "badge": "One Side",
                "hemodynamics": "Adjacent",
                "summary": "Torque on the abutment."
            },
            {
                "name": "Spring Cantilever",
                "badge": "One Side",
                "hemodynamics": "Not Adjacent",
                "summary": "Palatal bar; diastema cases."
            }
        ]
    },
    "fpd_ch31_fixed_removable_andrews": {
        "title": "Removable Parts in a Bridge (TPR p1717; TP2 p625-626)",
        "types": [
            {
                "name": "Fixed Removable",
                "badge": "Dentist Removes",
                "hemodynamics": "Screws and Copings",
                "summary": "Saves the bridge if one abutment fails."
            },
            {
                "name": "Andrews Bridge",
                "badge": "Bar and Sleeve",
                "hemodynamics": "Teeth With Flange",
                "summary": "For severe vertical ridge loss."
            }
        ]
    },
    "fpd_ch31_types_by_material": {
        "title": "FPDs by Material (TPR p1721-1722)",
        "types": [
            {
                "name": "All Metal",
                "badge": "Posterior",
                "hemodynamics": "Strongest",
                "summary": "Not aesthetic."
            },
            {
                "name": "Metal-Ceramic",
                "badge": "PFM",
                "hemodynamics": "Full or Facing",
                "summary": "Strong with good aesthetics."
            },
            {
                "name": "All Ceramic",
                "badge": "Metal Free",
                "hemodynamics": "Large Connectors",
                "summary": "Best aesthetics, brittle."
            },
            {
                "name": "Resin Facing",
                "badge": "Beads or Loops",
                "hemodynamics": "Metal Edge",
                "summary": "Wears and discolours."
            },
            {
                "name": "Acrylic, Composite, FRC",
                "badge": "Provisional",
                "hemodynamics": "TPR",
                "summary": "TP2 also describes FRC bridges."
            }
        ]
    },
    "fpd_ch31_provisional_splints": {
        "title": "FPDs by Duration (TPR p1725-1726)",
        "types": [
            {
                "name": "Provisional",
                "badge": "Acrylic",
                "hemodynamics": "Temporary Cement",
                "summary": "Until the definitive one is ready."
            },
            {
                "name": "Long-Term Temporary",
                "badge": "Strengthened Acrylic",
                "hemodynamics": "Weeks to Months",
                "summary": "Weak teeth or healing period."
            },
            {
                "name": "Definitive",
                "badge": "Ceramic or Metal",
                "hemodynamics": "Final Phase",
                "summary": "Serves for a longer period."
            }
        ]
    },
    "fpd_ch32_retainers": {
        "title": "Selecting a Retainer (TPR p1739-1742)",
        "types": [
            {
                "name": "Parallel Abutments",
                "badge": "Full Veneer",
                "hemodynamics": "Single Path",
                "summary": "Fixed-fixed bridge is possible."
            },
            {
                "name": "Nonparallel",
                "badge": "Partial Veneer",
                "hemodynamics": "Proximal Half Crown",
                "summary": "Pin-retained crown in TP2."
            },
            {
                "name": "Damaged or Root Filled",
                "badge": "Full Veneer",
                "hemodynamics": "Core or Post First",
                "summary": "Maximum retention."
            },
            {
                "name": "Root Exposed",
                "badge": "Resin-Bonded",
                "hemodynamics": "Conservative",
                "summary": "Periodontally weak abutment."
            },
            {
                "name": "Anterior",
                "badge": "All Ceramic",
                "hemodynamics": "Best Aesthetics",
                "summary": "Metal-ceramic if cost matters."
            }
        ]
    },
    "fpd_ch32_pontics_mucosal_contact": {
        "title": "Pontics by Mucosal Contact (TPR p1743-1754)",
        "types": [
            {
                "name": "Saddle",
                "badge": "Not Recommended",
                "hemodynamics": "Buccal and Lingual",
                "summary": "Aesthetic but cannot be cleaned."
            },
            {
                "name": "Modified Ridge Lap",
                "badge": "Appearance Zone",
                "hemodynamics": "T-Shaped Contact",
                "summary": "Buccal contact only."
            },
            {
                "name": "Ovate",
                "badge": "Fresh Socket",
                "hemodynamics": "Inside the Ridge",
                "summary": "Most aesthetic."
            },
            {
                "name": "Conical",
                "badge": "Knife-Edged Ridge",
                "hemodynamics": "One Point",
                "summary": "Posterior teeth."
            },
            {
                "name": "Sanitary",
                "badge": "Lower Molars",
                "hemodynamics": "No Contact",
                "summary": "More than 3 mm thick."
            },
            {
                "name": "Modified Sanitary",
                "badge": "Perel",
                "hemodynamics": "No Contact",
                "summary": "Concave mesiodistally."
            }
        ]
    },
    "fpd_ch32_pontics_materials_facings": {
        "title": "Pontics by Material (TPR p1755-1760)",
        "types": [
            {
                "name": "All Metal",
                "badge": "Lower Molars",
                "hemodynamics": "Bruxism",
                "summary": "Strong, poor aesthetics."
            },
            {
                "name": "All Ceramic",
                "badge": "Upper Anteriors",
                "hemodynamics": "Alumina, Zirconia",
                "summary": "Not for long spans."
            },
            {
                "name": "Metal-Ceramic",
                "badge": "Most Cases",
                "hemodynamics": "Most Common",
                "summary": "Good looks and strength."
            },
            {
                "name": "Resin Facing",
                "badge": "Provisional",
                "hemodynamics": "Long Term",
                "summary": "Wears and stains."
            },
            {
                "name": "Fibre-Reinforced",
                "badge": "Young Patients",
                "hemodynamics": "Single Anterior",
                "summary": "Minimal preparation."
            }
        ]
    },
    "fpd_ch32_pontic_design_ridge": {
        "title": "Siebert's Ridge Classes (TPR p1764)",
        "types": [
            {
                "name": "Class I",
                "badge": "Width",
                "hemodynamics": "Faciolingual",
                "summary": "Normal height."
            },
            {
                "name": "Class II",
                "badge": "Height",
                "hemodynamics": "Apicocoronal",
                "summary": "Normal width."
            },
            {
                "name": "Class III",
                "badge": "Both",
                "hemodynamics": "Height and Width",
                "summary": "Augmentation is often needed."
            }
        ]
    },
    "fpd_ch32_connectors": {
        "title": "Types of Connector (TPR p1771-1776)",
        "types": [
            {
                "name": "Cast",
                "badge": "Rigid",
                "hemodynamics": "Multiunit Pattern",
                "summary": "No joint alloy."
            },
            {
                "name": "Soldered",
                "badge": "Rigid",
                "hemodynamics": "0.13 mm Gap",
                "summary": "Flat, parallel surfaces (TP2)."
            },
            {
                "name": "Loop",
                "badge": "Diastema",
                "hemodynamics": "Rigid in TPR",
                "summary": "Nonrigid in TP2."
            },
            {
                "name": "Tenon-Mortise",
                "badge": "Nonrigid",
                "hemodynamics": "Key and Keyway",
                "summary": "Parallel to the path."
            },
            {
                "name": "Split Pontic",
                "badge": "Nonrigid",
                "hemodynamics": "Pier Abutment",
                "summary": "Shoe in the mesial half."
            },
            {
                "name": "Cross-Pin and Wing",
                "badge": "Nonrigid",
                "hemodynamics": "Tilted Abutment",
                "summary": "0.7 mm pin (TP2)."
            }
        ]
    },
    "fpd_ch33_history_examination_casts": {
        "title": "Medical History and the FPD (TPR p1786)",
        "types": [
            {
                "name": "Heart Disease",
                "badge": "Pacemaker",
                "hemodynamics": "No Electrosurgery",
                "summary": "Short appointments."
            },
            {
                "name": "Hypertension",
                "badge": "No Adrenaline",
                "hemodynamics": "Injection and Cord",
                "summary": "Also in retraction."
            },
            {
                "name": "Diabetes",
                "badge": "Periodontium",
                "hemodynamics": "Control First",
                "summary": "Raises abutment failure."
            },
            {
                "name": "Xerostomia",
                "badge": "Caries",
                "hemodynamics": "Margins at Risk",
                "summary": "Drugs and radiation."
            },
            {
                "name": "Allergy",
                "badge": "Nickel",
                "hemodynamics": "Impression Materials",
                "summary": "Changes the plan."
            }
        ]
    },
    "fpd_ch33_facebow_records_mounting": {
        "title": "Interocclusal Records (TPR p1804-1812)",
        "types": [
            {
                "name": "Centric Relation",
                "badge": "Diagnosis",
                "hemodynamics": "Condyle Guided",
                "summary": "No stops or new vertical dimension."
            },
            {
                "name": "Maximum Intercuspation",
                "badge": "Small Restorations",
                "hemodynamics": "Tooth Guided",
                "summary": "Three contacts by hand."
            },
            {
                "name": "Eccentric",
                "badge": "Check Bites",
                "hemodynamics": "Protrusive, Lateral",
                "summary": "Sets the condylar guides."
            }
        ]
    },
    "fpd_ch33_treatment_planning": {
        "title": "Choice of Prosthesis (TPR p1834-1835; TP2 p513-514)",
        "types": [
            {
                "name": "Conventional FPD",
                "badge": "Sound Teeth",
                "hemodynamics": "Short Span",
                "summary": "Straight span, good saliva."
            },
            {
                "name": "Resin-Bonded",
                "badge": "One Tooth",
                "hemodynamics": "Under 15 Degrees",
                "summary": "No deep overlap."
            },
            {
                "name": "Implant FPD",
                "badge": "Weak Abutments",
                "hemodynamics": "Distal Extension",
                "summary": "Also single tooth and dry mouth."
            },
            {
                "name": "No Treatment",
                "badge": "Stable Space",
                "hemodynamics": "No Complaint",
                "summary": "No drifting."
            }
        ]
    },
    "fpd_ch33_abutment_selection": {
        "title": "Miller Mobility and Abutment Choice (TPR p1844)",
        "types": [
            {
                "name": "Mobility 1",
                "badge": "Acceptable",
                "hemodynamics": "Use",
                "summary": "Generally acceptable."
            },
            {
                "name": "Mobility 2",
                "badge": "Find the Cause",
                "hemodynamics": "Correct or Splint",
                "summary": "Short span only if periodontal."
            },
            {
                "name": "Mobility 3",
                "badge": "Unsuitable",
                "hemodynamics": "Do Not Use",
                "summary": "Choose another tooth."
            }
        ]
    },
    "fpd_ch33_biomechanics_double_abutments": {
        "title": "Biomechanical Factors (TPR p1858-1862)",
        "types": [
            {
                "name": "Span Length",
                "badge": "Cube Law",
                "hemodynamics": "1, 8, 27",
                "summary": "Taller pontic, rigid alloy."
            },
            {
                "name": "Arch Form",
                "badge": "Lever Arm",
                "hemodynamics": "Tapered Is Worse",
                "summary": "Add double abutments."
            },
            {
                "name": "Dislodging Force",
                "badge": "Mesiodistal",
                "hemodynamics": "Buccal, Lingual Grooves",
                "summary": "Opposite of a crown."
            },
            {
                "name": "Occlusal Force",
                "badge": "26, 54, 150",
                "hemodynamics": "Pounds",
                "summary": "Removable, fixed, natural."
            }
        ]
    },
    "fpd_ch33_pier_cantilever": {
        "title": "Cantilever FPD: Accepted Cases (TPR p1868)",
        "types": [
            {
                "name": "Lateral Incisor",
                "badge": "Canine",
                "hemodynamics": "No Contact",
                "summary": "Rest on the central incisor."
            },
            {
                "name": "First Premolar",
                "badge": "Second Premolar",
                "hemodynamics": "And First Molar",
                "summary": "Two abutments."
            },
            {
                "name": "First Molar",
                "badge": "Both Premolars",
                "hemodynamics": "Light Contact",
                "summary": "Premolar-sized pontic."
            },
            {
                "name": "Pier Situation",
                "badge": "Premolar Pontic",
                "hemodynamics": "Good Support",
                "summary": "Alternative to nonrigid."
            }
        ]
    },
    "fpd_ch33_tilted_damaged_abutments": {
        "title": "Tilted Molar: Which Treatment? (TPR p1851-1857)",
        "types": [
            {
                "name": "Uprighting",
                "badge": "First Choice",
                "hemodynamics": "Orthodontics",
                "summary": "Heals the mesial defect."
            },
            {
                "name": "Proximal Stripping",
                "badge": "Slight",
                "hemodynamics": "Third Molar",
                "summary": "Add grooves."
            },
            {
                "name": "Proximal Half Crown",
                "badge": "To 30 Degrees",
                "hemodynamics": "Level Ridges",
                "summary": "Least cutting."
            },
            {
                "name": "Telescopic Crown",
                "badge": "To 30 Degrees",
                "hemodynamics": "Large Fillings",
                "summary": "Coping changes the path."
            },
            {
                "name": "Nonrigid Connector",
                "badge": "Severe Tilt",
                "hemodynamics": "Post in Premolar",
                "summary": "Keyway in premolar."
            }
        ]
    },
    "fpd_ch34_mandibular_movements_contacts": {
        "title": "Mandibular Movements (TPR p1882-1888)",
        "types": [
            {
                "name": "Opening",
                "badge": "Rotation First",
                "hemodynamics": "12 mm",
                "summary": "Then translation."
            },
            {
                "name": "Protrusion",
                "badge": "Anterior Contact",
                "hemodynamics": "Edge to Edge",
                "summary": "Posteriors separate."
            },
            {
                "name": "Retrusion",
                "badge": "Very Small",
                "hemodynamics": "Ligaments",
                "summary": "Little importance."
            },
            {
                "name": "Lateral",
                "badge": "Working Contact",
                "hemodynamics": "Bennett Shift",
                "summary": "No nonworking contact."
            }
        ]
    },
    "fpd_ch34_determinants_morphology": {
        "title": "Occlusal Arrangement (TP2 p554)",
        "types": [
            {
                "name": "Cusp-Fossa",
                "badge": "One Tooth",
                "hemodynamics": "Axial Force",
                "summary": "Full mouth reconstruction."
            },
            {
                "name": "Cusp-Marginal Ridge",
                "badge": "Two Teeth",
                "hemodynamics": "95% of Adults",
                "summary": "Daily cast restorations."
            }
        ]
    },
    "fpd_ch34_concepts_of_occlusion": {
        "title": "Concepts of Occlusion (TPR p1903-1905)",
        "types": [
            {
                "name": "Bilateral Balanced",
                "badge": "Complete Dentures",
                "hemodynamics": "Both Sides",
                "summary": "Fails in fixed work."
            },
            {
                "name": "Unilateral Balanced",
                "badge": "Group Function",
                "hemodynamics": "Working Posteriors",
                "summary": "Schuyler."
            },
            {
                "name": "Mutually Protected",
                "badge": "Organic",
                "hemodynamics": "Anterior Guidance",
                "summary": "Needs sound anteriors."
            },
            {
                "name": "Canine Guided",
                "badge": "Canine Only",
                "hemodynamics": "Working Side",
                "summary": "A form of mutual protection."
            }
        ]
    },
    "fpd_ch34_interferences_pathogenic": {
        "title": "Types of Interference (TPR p1908-1912)",
        "types": [
            {
                "name": "Centric",
                "badge": "Upper Mesial",
                "hemodynamics": "Lower Distal",
                "summary": "Mandible is deflected."
            },
            {
                "name": "Working",
                "badge": "Lingual-Facing",
                "hemodynamics": "Buccal-Facing",
                "summary": "Anteriors separate."
            },
            {
                "name": "Nonworking",
                "badge": "Buccal-Facing",
                "hemodynamics": "Lingual-Facing",
                "summary": "Leverage; destructive."
            },
            {
                "name": "Protrusive",
                "badge": "Upper Distal",
                "hemodynamics": "Lower Mesial",
                "summary": "Cannot incise."
            }
        ]
    },
    "fpd_ch34_kinematic_pantograph_fmr": {
        "title": "Instruments for Full Mouth Work (TP2 p554-560)",
        "types": [
            {
                "name": "Kinematic Facebow",
                "badge": "Hinge Axis",
                "hemodynamics": "Clutches",
                "summary": "Stylus spins on the axis."
            },
            {
                "name": "Pantograph",
                "badge": "Three Planes",
                "hemodynamics": "Six Grids",
                "summary": "Programmes the articulator."
            },
            {
                "name": "Twin Gothic Arch",
                "badge": "Lateral Centres",
                "hemodynamics": "Needle Point",
                "summary": "Used after the hinge axis."
            }
        ]
    },
    "fpd_ch34_remount_selective_grinding": {
        "title": "Selective Grinding Sites (TP2 p565-566)",
        "types": [
            {
                "name": "Centric",
                "badge": "Fossa",
                "hemodynamics": "Not the Cusp",
                "summary": "Done first."
            },
            {
                "name": "Working Side",
                "badge": "BULL",
                "hemodynamics": "Upper Buccal, Lower Lingual",
                "summary": "Until the pin stays down."
            },
            {
                "name": "Balancing Side",
                "badge": "Lower Buccal",
                "hemodynamics": "Inner Incline",
                "summary": "Lingual slope."
            },
            {
                "name": "Protrusive",
                "badge": "Last",
                "hemodynamics": "Same Manner",
                "summary": "After lateral."
            }
        ]
    },
    "fpd_ch35_biologic_principles": {
        "title": "Principles of Tooth Preparation (TPR p1919)",
        "types": [
            {
                "name": "Biologic",
                "badge": "Health of Tissues",
                "hemodynamics": "Damage, Conservation, Margin",
                "summary": "Protects pulp, neighbour, gingiva."
            },
            {
                "name": "Mechanical",
                "badge": "Holds and Lasts",
                "hemodynamics": "Retention, Resistance, Durability",
                "summary": "Geometry before cement."
            },
            {
                "name": "Aesthetic",
                "badge": "Natural Look",
                "hemodynamics": "Partial, Metal-Ceramic, All-Ceramic",
                "summary": "Never at the cost of health."
            }
        ]
    },
    "fpd_ch35_finish_lines_margins": {
        "title": "Finish Line Configurations (TPR p1938)",
        "types": [
            {
                "name": "Chamfer",
                "badge": "Metal",
                "hemodynamics": "Obtuse, Least Stress",
                "summary": "Most conservative common line."
            },
            {
                "name": "Heavy Chamfer",
                "badge": "All-Ceramic",
                "hemodynamics": "Larger Diamond",
                "summary": "May leave an enamel lip."
            },
            {
                "name": "Shoulder",
                "badge": "Ceramic",
                "hemodynamics": "Right Angle",
                "summary": "Wide ledge; more tooth lost."
            },
            {
                "name": "Shoulder With Bevel",
                "badge": "Inlay, Onlay, Facial",
                "hemodynamics": "Smaller Gap",
                "summary": "Gold can be burnished."
            },
            {
                "name": "Radial Shoulder",
                "badge": "All-Ceramic",
                "hemodynamics": "Rounded Inside",
                "summary": "Less stress."
            },
            {
                "name": "Sloped Shoulder",
                "badge": "Facial, Metal-Ceramic",
                "hemodynamics": "120 Degrees (TP2)",
                "summary": "Obtuse shoulder."
            },
            {
                "name": "Knife-Edge",
                "badge": "Rarely Used",
                "hemodynamics": "Thin",
                "summary": "Tilted or convex teeth."
            }
        ]
    },
    "fpd_ch35_retention_resistance": {
        "title": "Types of Retention (TP2 p587)",
        "types": [
            {
                "name": "Sleeve",
                "badge": "Primary",
                "hemodynamics": "Opposing Walls",
                "summary": "Complete crowns."
            },
            {
                "name": "Wedge",
                "badge": "Primary",
                "hemodynamics": "Intracoronal",
                "summary": "Inlays."
            },
            {
                "name": "Secondary",
                "badge": "Added Features",
                "hemodynamics": "Pins, Boxes, Grooves",
                "summary": "Overtapered or partial preparations."
            }
        ]
    },
    "fpd_ch35_structural_durability_instruments": {
        "title": "Rotary Instruments (TPR p1964)",
        "types": [
            {
                "name": "Diamond Stones",
                "badge": "Cutting",
                "hemodynamics": "Coarse",
                "summary": "Depth grooves, gross reduction."
            },
            {
                "name": "Carbide Burs",
                "badge": "Finishing",
                "hemodynamics": "Fluted",
                "summary": "Grooves, offsets, smooth walls."
            },
            {
                "name": "Twist Drills",
                "badge": "Pinholes",
                "hemodynamics": "0.6 mm",
                "summary": "Small holes only."
            }
        ]
    },
    "fpd_ch35_complete_metal_crown": {
        "title": "Types of Complete Crown (TPR p1968-1970)",
        "types": [
            {
                "name": "All-Metal",
                "badge": "Posterior",
                "hemodynamics": "Chamfer",
                "summary": "Least reduction."
            },
            {
                "name": "Metal-Ceramic",
                "badge": "Anterior and Posterior",
                "hemodynamics": "Shoulder and Chamfer",
                "summary": "Strength with aesthetics."
            },
            {
                "name": "All-Ceramic",
                "badge": "Mostly Anterior",
                "hemodynamics": "Shoulder All Round",
                "summary": "Best aesthetics."
            }
        ]
    },
    "fpd_ch35_metal_ceramic_anterior": {
        "title": "Types of Metal-Ceramic Crown (TPR p1990)",
        "types": [
            {
                "name": "Complete Ceramic Coverage",
                "badge": "Like All-Ceramic",
                "hemodynamics": "More Reduction",
                "summary": "Ceramic on all sides."
            },
            {
                "name": "Ceramic Facing",
                "badge": "Labial Only",
                "hemodynamics": "Wing Present",
                "summary": "Lingual surface in metal."
            }
        ]
    },
    "fpd_ch35_metal_ceramic_posterior": {
        "title": "Facial Finish Lines, Posterior (TPR p2020; TP2 p603)",
        "types": [
            {
                "name": "Shoulder",
                "badge": "Standard",
                "hemodynamics": "1-1.5 mm",
                "summary": "End-cutting diamond."
            },
            {
                "name": "Radial Shoulder",
                "badge": "TP2",
                "hemodynamics": "Rounded Angle",
                "summary": "RS-1 chisel."
            },
            {
                "name": "Shoulder With Bevel",
                "badge": "Optional",
                "hemodynamics": "0.3 mm, 45 Degrees",
                "summary": "Flame diamond tip."
            }
        ]
    },
    "fpd_ch35_all_ceramic": {
        "title": "Causes of Half-Moon Fracture (TP2 p603)",
        "types": [
            {
                "name": "Edge-to-Edge Bite",
                "badge": "Occlusion",
                "hemodynamics": "Labiogingival Stress",
                "summary": "Check before choosing."
            },
            {
                "name": "Cervical Fifth Contact",
                "badge": "Occlusion",
                "hemodynamics": "Lingual Load",
                "summary": "Adjust the contact."
            },
            {
                "name": "Short Crown",
                "badge": "Tooth",
                "hemodynamics": "Little Support",
                "summary": "Choose metal-ceramic."
            },
            {
                "name": "Overshortened Preparation",
                "badge": "Operator",
                "hemodynamics": "Little Support",
                "summary": "Keep the length."
            }
        ]
    },
    "fpd_ch35_partial_veneer_posterior": {
        "title": "Added Features of a Three-Quarter Crown (TPR p2046-2053)",
        "types": [
            {
                "name": "Proximal Groove",
                "badge": "1 mm",
                "hemodynamics": "Retention, Resistance",
                "summary": "Fissure bur."
            },
            {
                "name": "Flare",
                "badge": "Flat Plane",
                "hemodynamics": "Marginal Integrity",
                "summary": "Flame diamond."
            },
            {
                "name": "Occlusal Offset",
                "badge": "1 mm Ledge",
                "hemodynamics": "Durability",
                "summary": "Inverted V."
            },
            {
                "name": "Buccal Bevel",
                "badge": "0.5 mm",
                "hemodynamics": "Marginal Integrity",
                "summary": "Flame diamond."
            }
        ]
    },
    "fpd_ch35_partial_veneer_modifications": {
        "title": "Types of Partial Veneer Crown (TPR p2054-2060)",
        "types": [
            {
                "name": "Three-Quarter",
                "badge": "Buccal Left",
                "hemodynamics": "Mesial and Distal Grooves",
                "summary": "Upper posteriors."
            },
            {
                "name": "Mandibular",
                "badge": "Buccal Cusp Covered",
                "hemodynamics": "Occlusal Shoulder",
                "summary": "Functional cusp."
            },
            {
                "name": "Reverse",
                "badge": "Lingual Left",
                "hemodynamics": "Lingual Tilt",
                "summary": "Lower molar."
            },
            {
                "name": "Seven-Eighths",
                "badge": "Mesiobuccal Left",
                "hemodynamics": "Distobuccal Damage",
                "summary": "Upper molar."
            },
            {
                "name": "Proximal Half",
                "badge": "Distal Left",
                "hemodynamics": "Mesial Tilt",
                "summary": "Good hygiene only."
            }
        ]
    },
    "fpd_ch35_partial_veneer_anterior": {
        "title": "Canine and Incisor Forms (TPR p2065-2072; TP2 p611-613)",
        "types": [
            {
                "name": "Canine",
                "badge": "Two Planes",
                "hemodynamics": "V Offset",
                "summary": "Contrabevel allowed distally."
            },
            {
                "name": "Incisor",
                "badge": "One Concave Plane",
                "hemodynamics": "Straight Offset",
                "summary": "No contrabevel."
            }
        ]
    },
    "fpd_ch35_pin_pinledge": {
        "title": "Pinledge Designs (TPR p2081)",
        "types": [
            {
                "name": "Conventional",
                "badge": "Single Tooth",
                "hemodynamics": "Three Pinholes",
                "summary": "No proximal cut."
            },
            {
                "name": "Proximal Slice",
                "badge": "Retainer",
                "hemodynamics": "Connector Space",
                "summary": "Slice is cut first."
            },
            {
                "name": "Proximal Groove",
                "badge": "Retainer",
                "hemodynamics": "Most Retention",
                "summary": "Groove replaces a pinhole."
            }
        ]
    },
    "fpd_ch36_fluid_control": {
        "title": "Methods of Fluid Control (TP2 p642)",
        "types": [
            {
                "name": "Mechanical",
                "badge": "Dam and Suction",
                "hemodynamics": "Physical removal",
                "summary": "Barnum; Svedopter."
            },
            {
                "name": "Chemical",
                "badge": "Drugs",
                "hemodynamics": "1 hour before",
                "summary": "Antisialogogues; local anaesthetic."
            },
            {
                "name": "Other",
                "badge": "Absorbents",
                "hemodynamics": "Cotton rolls",
                "summary": "Also cellulose wafers and throat shields."
            }
        ]
    },
    "fpd_ch36_displacement_principles_methods": {
        "title": "Gingival Displacement (TPR p2115-2147)",
        "types": [
            {
                "name": "Mechanical",
                "badge": "Push Only",
                "hemodynamics": "Little haemostasis",
                "summary": "Copper band, dam, thread, foam."
            },
            {
                "name": "Mechanical-Chemical",
                "badge": "Push and Shrink",
                "hemodynamics": "8-10 min",
                "summary": "Medicated cord."
            },
            {
                "name": "Chemical",
                "badge": "Paste",
                "hemodynamics": "3-4 min",
                "summary": "Expasyl."
            },
            {
                "name": "Surgical",
                "badge": "Remove Tissue",
                "hemodynamics": "Trough",
                "summary": "Gingettage, electrosurgery, laser."
            }
        ]
    },
    "fpd_ch36_retraction_cords": {
        "title": "Types of Cord (TPR p2120-2123)",
        "types": [
            {
                "name": "Knitted",
                "badge": "Preferred",
                "hemodynamics": "Most chemical",
                "summary": "Compressible interlocking chains."
            },
            {
                "name": "Braided",
                "badge": "Preferred",
                "hemodynamics": "Does not unravel",
                "summary": "Stays together on insertion."
            },
            {
                "name": "Twisted",
                "badge": "Third type",
                "hemodynamics": "Not preferred",
                "summary": "Twisted strands."
            }
        ]
    },
    "fpd_ch36_surgical_methods": {
        "title": "Electrosurgical Currents (TP2 p648-649)",
        "types": [
            {
                "name": "Unrectified, Damped",
                "badge": "Avoid",
                "hemodynamics": "Rapidly falling peaks",
                "summary": "Necrosis; slow, painful healing."
            },
            {
                "name": "Partially Rectified, Damped",
                "badge": "Half-Wave",
                "hemodynamics": "Intermittent",
                "summary": "Good coagulation; tissue destruction."
            },
            {
                "name": "Fully Rectified",
                "badge": "Full-Wave",
                "hemodynamics": "Continuous",
                "summary": "Good cutting and haemostasis."
            },
            {
                "name": "Fully Rectified, Filtered",
                "badge": "Preferred",
                "hemodynamics": "No dip",
                "summary": "Excellent cutting."
            }
        ]
    },
    "fpd_ch37_objectives_agar": {
        "title": "Agar Conditioning (TPR p2155)",
        "types": [
            {
                "name": "Liquefying Bath",
                "badge": "Bath 1",
                "hemodynamics": "Boiling water",
                "summary": "Gel to sol at 99 degrees C."
            },
            {
                "name": "Storage Bath",
                "badge": "Bath 2",
                "hemodynamics": "63-66 degrees C",
                "summary": "Holds the sol."
            },
            {
                "name": "Tempering Bath",
                "badge": "Bath 3",
                "hemodynamics": "44-46 degrees C",
                "summary": "Safe for the mouth."
            },
            {
                "name": "Water Cooled Tray",
                "badge": "Mouth",
                "hemodynamics": "Gelation",
                "summary": "Sets from tray to tissue."
            }
        ]
    },
    "fpd_ch37_elastomers": {
        "title": "Elastomers (TPR p2157-2162)",
        "types": [
            {
                "name": "Polysulphide",
                "badge": "1950s",
                "hemodynamics": "Almost 10 min",
                "summary": "Odour; pour in 1 hour."
            },
            {
                "name": "Condensation Silicone",
                "badge": "Alcohol",
                "hemodynamics": "6-8 min",
                "summary": "Low stability."
            },
            {
                "name": "Polyether",
                "badge": "1960s",
                "hemodynamics": "5 min",
                "summary": "Very stiff; stable."
            },
            {
                "name": "Addition Silicone",
                "badge": "1970s",
                "hemodynamics": "Short",
                "summary": "Most stable; latex inhibits."
            }
        ]
    },
    "fpd_ch37_trays_triple_tray": {
        "title": "Impression Trays (TPR p2166-2168)",
        "types": [
            {
                "name": "Stock",
                "badge": "Ready-Made",
                "hemodynamics": "Uneven thickness",
                "summary": "Metal is rigid."
            },
            {
                "name": "Custom",
                "badge": "Made for One",
                "hemodynamics": "Uniform thickness",
                "summary": "Less distortion."
            },
            {
                "name": "Triple",
                "badge": "Closed Mouth",
                "hemodynamics": "Three records",
                "summary": "One unit only."
            }
        ]
    },
    "fpd_ch37_single_double_techniques": {
        "title": "Impression Techniques (TPR p2170)",
        "types": [
            {
                "name": "Single, Single Mix",
                "badge": "One Trip",
                "hemodynamics": "Monophase",
                "summary": "Custom tray compulsory."
            },
            {
                "name": "Single, Double Mix",
                "badge": "One Trip",
                "hemodynamics": "Heavy with light",
                "summary": "Custom or triple tray."
            },
            {
                "name": "Double Impression",
                "badge": "Two Trips",
                "hemodynamics": "Putty, then wash",
                "summary": "Sheet or scraping."
            }
        ]
    },
    "fpd_ch37_special_techniques_disinfection": {
        "title": "Special Techniques (TPR p2196-2209)",
        "types": [
            {
                "name": "Copper Band",
                "badge": "Rescue",
                "hemodynamics": "One abutment",
                "summary": "Die is hard to orient."
            },
            {
                "name": "H and H",
                "badge": "Hoos",
                "hemodynamics": "Closed mouth",
                "summary": "No cord."
            },
            {
                "name": "Matrix",
                "badge": "Livaditis 1998",
                "hemodynamics": "Three layers",
                "summary": "Controls the sulcus."
            },
            {
                "name": "Pin",
                "badge": "Lentulo or Bristle",
                "hemodynamics": "Pinhole",
                "summary": "Wire stabilizes."
            }
        ]
    },
    "fpd_ch38_requirements_classification": {
        "title": "Classification of Provisionals (TPR p2218-2221)",
        "types": [
            {
                "name": "Method",
                "badge": "Basis 1",
                "hemodynamics": "Preformed or custom",
                "summary": "Preformed: single tooth only."
            },
            {
                "name": "Material",
                "badge": "Basis 2",
                "hemodynamics": "Resin or metal",
                "summary": "Both can be preformed."
            },
            {
                "name": "Duration",
                "badge": "Basis 3",
                "hemodynamics": "2 weeks divides",
                "summary": "Long-term: cast metal."
            },
            {
                "name": "Technique",
                "badge": "Basis 4",
                "hemodynamics": "Three types",
                "summary": "Direct, indirect, direct-indirect."
            }
        ]
    },
    "fpd_ch38_materials_preformed": {
        "title": "Preformed Crowns (TPR p2226-2230)",
        "types": [
            {
                "name": "Polycarbonate",
                "badge": "Best Aesthetics",
                "hemodynamics": "Bonds to resin",
                "summary": "Incisor, canine, premolar."
            },
            {
                "name": "Cellulose Acetate",
                "badge": "Transparent",
                "hemodynamics": "Peeled off",
                "summary": "All teeth."
            },
            {
                "name": "Aluminium, Tin-Silver",
                "badge": "Posterior",
                "hemodynamics": "Soft, ductile",
                "summary": "Can perforate."
            },
            {
                "name": "Nickel-Chromium",
                "badge": "Primary Teeth",
                "hemodynamics": "Very hard",
                "summary": "Not relined."
            }
        ]
    },
    "fpd_ch38_direct_technique": {
        "title": "Direct Technique (TPR p2233-2243; TP2 p662)",
        "types": [
            {
                "name": "Polycarbonate Crown",
                "badge": "Preformed",
                "hemodynamics": "2 min, then 5 min",
                "summary": "Trim cervically."
            },
            {
                "name": "Putty Index",
                "badge": "Custom",
                "hemodynamics": "Bis-acryl preferred",
                "summary": "Out before the heat."
            },
            {
                "name": "Overimpression",
                "badge": "TP2",
                "hemodynamics": "10 min in the mouth",
                "summary": "Addition silicone."
            }
        ]
    },
    "fpd_ch38_indirect_direct_indirect": {
        "title": "Indirect and Combined (TPR p2243-2261)",
        "types": [
            {
                "name": "Nickel-Chromium",
                "badge": "Preformed",
                "hemodynamics": "On a cast",
                "summary": "Stretch, trim, contour."
            },
            {
                "name": "Vacuum Template",
                "badge": "Custom",
                "hemodynamics": "Thermoformed sheet",
                "summary": "Putty, not wax."
            },
            {
                "name": "Alginate Overimpression",
                "badge": "TP2",
                "hemodynamics": "Rubber band",
                "summary": "Do not overseat."
            },
            {
                "name": "Direct-Indirect",
                "badge": "Shell and Reline",
                "hemodynamics": "Same acrylic",
                "summary": "Minimal cast preparation."
            }
        ]
    },
    "fpd_ch38_cementation_removal_limitations": {
        "title": "Provisional Cements (TPR p2263-2264)",
        "types": [
            {
                "name": "Zinc Oxide Eugenol",
                "badge": "Obtundent",
                "hemodynamics": "Antimicrobial",
                "summary": "Not before resin cement."
            },
            {
                "name": "Reinforced ZOE",
                "badge": "Stronger",
                "hemodynamics": "Keeps eugenol",
                "summary": "For sensitive teeth."
            },
            {
                "name": "Noneugenol",
                "badge": "Resin Safe",
                "hemodynamics": "No interference",
                "summary": "Before a resin cement."
            },
            {
                "name": "GIC, Phosphate",
                "badge": "Avoid",
                "hemodynamics": "Too strong",
                "summary": "Hard to remove."
            }
        ]
    },
    "fpd_ch39_colour_science": {
        "title": "Dimensions of Colour (TPR p2273-2277)",
        "types": [
            {
                "name": "Hue",
                "badge": "Which Colour",
                "hemodynamics": "10 families",
                "summary": "Set by wavelength."
            },
            {
                "name": "Chroma",
                "badge": "How Strong",
                "hemodynamics": "Starts at 0",
                "summary": "Weak, moderate, strong."
            },
            {
                "name": "Value",
                "badge": "How Light",
                "hemodynamics": "Black 0, white 10",
                "summary": "Most important in matching."
            }
        ]
    },
    "fpd_ch39_perception_shade_guides": {
        "title": "Shade Guides (TPR p2283-2285)",
        "types": [
            {
                "name": "Vita Lumin",
                "badge": "16 Tabs",
                "hemodynamics": "Hue A-D",
                "summary": "First guide, 1956."
            },
            {
                "name": "Chromascop",
                "badge": "20 Tabs",
                "hemodynamics": "5 hue groups",
                "summary": "Chroma 10-40."
            },
            {
                "name": "Vita 3D-Master",
                "badge": "26 Tabs",
                "hemodynamics": "5 value groups",
                "summary": "Value, hue, chroma."
            }
        ]
    },
    "fpd_ch39_selection_lab_communication": {
        "title": "Regions Matched Separately (TPR p2288)",
        "types": [
            {
                "name": "Cervical",
                "badge": "Neck",
                "hemodynamics": "Matched first if no tab fits",
                "summary": "Gingival portion."
            },
            {
                "name": "Middle",
                "badge": "Body",
                "hemodynamics": "Main shade",
                "summary": "Dentine shows with age."
            },
            {
                "name": "Incisal",
                "badge": "Edge",
                "hemodynamics": "Translucent when young",
                "summary": "Lost with wear."
            }
        ]
    },
    "fpd_ch40_casts_die_materials": {
        "title": "Die Materials (TPR p2303-2305)",
        "types": [
            {
                "name": "Gypsum",
                "badge": "Type IV",
                "hemodynamics": "Type V expands more",
                "summary": "Poor abrasion resistance."
            },
            {
                "name": "Resin",
                "badge": "Epoxy, Urethane",
                "hemodynamics": "High strength",
                "summary": "Shrinks; costly."
            },
            {
                "name": "Electroformed",
                "badge": "Silver, Copper",
                "hemodynamics": "Plated impression",
                "summary": "Cyanide with silver."
            },
            {
                "name": "Divestment",
                "badge": "Two in One",
                "hemodynamics": "Gypsum-bonded",
                "summary": "Conventional gold only."
            }
        ]
    },
    "fpd_ch40_removable_dies": {
        "title": "Removable Die Systems (TPR p2310-2331)",
        "types": [
            {
                "name": "Prepour",
                "badge": "Before Pouring",
                "hemodynamics": "Bobby pin",
                "summary": "Pins may move."
            },
            {
                "name": "Postpour",
                "badge": "After Pouring",
                "hemodynamics": "Cemented pins",
                "summary": "Pour at once."
            },
            {
                "name": "Pindex",
                "badge": "Machine",
                "hemodynamics": "Parallel holes",
                "summary": "Red light guide."
            },
            {
                "name": "Di-Lok",
                "badge": "Tray",
                "hemodynamics": "No pins",
                "summary": "Grooves hold the cast."
            }
        ]
    },
    "fpd_ch40_wax_coping_axial": {
        "title": "Waxing Instruments (TPR p2338-2339)",
        "types": [
            {
                "name": "PKT 1 and 2",
                "badge": "Add",
                "hemodynamics": "Wax adding",
                "summary": "Cones and pits."
            },
            {
                "name": "PKT 3",
                "badge": "Burnish",
                "hemodynamics": "Grooves",
                "summary": "Secondary grooves."
            },
            {
                "name": "PKT 4 and 5",
                "badge": "Carve",
                "hemodynamics": "Axial, margin",
                "summary": "Not sharp at the margin."
            },
            {
                "name": "No. 7 Spatula",
                "badge": "Bulk",
                "hemodynamics": "Large amounts",
                "summary": "Coping."
            }
        ]
    },
    "fpd_ch40_occlusal_waxing_margins": {
        "title": "Occlusal Schemes (TPR p2360-2361)",
        "types": [
            {
                "name": "Cusp-Marginal Ridge",
                "badge": "Payne",
                "hemodynamics": "One to two teeth",
                "summary": "95% of adults."
            },
            {
                "name": "Cusp-Fossa",
                "badge": "Thomas",
                "hemodynamics": "One to one tooth",
                "summary": "Full mouth reconstruction."
            }
        ]
    },
    "fpd_ch40_anterior_cutback_pontic": {
        "title": "Cutback Designs (TPR p2375)",
        "types": [
            {
                "name": "Ceramic Facing",
                "badge": "Partial",
                "hemodynamics": "Visible area",
                "summary": "Metal lingual."
            },
            {
                "name": "Complete Ceramic",
                "badge": "Full",
                "hemodynamics": "All surfaces",
                "summary": "Metal coping only."
            },
            {
                "name": "Resin Facing",
                "badge": "Labial",
                "hemodynamics": "Undercut",
                "summary": "Metal incisal edge."
            }
        ]
    },
    "fpd_ch40_spruing_rings": {
        "title": "Sprue Formers (TPR p2379-2380)",
        "types": [
            {
                "name": "Wax",
                "badge": "Preferred",
                "hemodynamics": "Melts with the pattern",
                "summary": "Easy escape."
            },
            {
                "name": "Plastic",
                "badge": "Rigid",
                "hemodynamics": "Use hollow form",
                "summary": "Solid blocks wax."
            },
            {
                "name": "Metal",
                "badge": "Hollow",
                "hemodynamics": "Noncorroding",
                "summary": "Remove before casting."
            }
        ]
    },
    "fpd_ch40_investing_burnout_casting": {
        "title": "Investments (TPR p2397)",
        "types": [
            {
                "name": "Gypsum-Bonded",
                "badge": "Noble",
                "hemodynamics": "480 or 650 degrees C",
                "summary": "Limit 700 degrees C."
            },
            {
                "name": "Phosphate-Bonded",
                "badge": "Base Metal",
                "hemodynamics": "815 degrees C",
                "summary": "Also metal-ceramic."
            },
            {
                "name": "Silica-Bonded",
                "badge": "Cast RPD",
                "hemodynamics": "High heat",
                "summary": "High heat alloys."
            }
        ]
    },
    "fpd_ch40_recovery_finishing_defects": {
        "title": "Porosity in Castings (TPR p2380-2385; TP2 p684)",
        "types": [
            {
                "name": "Shrinkage",
                "badge": "Thin or Long Sprue",
                "hemodynamics": "No feeding metal",
                "summary": "Reservoir."
            },
            {
                "name": "Back Pressure",
                "badge": "Short Sprue",
                "hemodynamics": "Gas trapped",
                "summary": "6 mm, vent."
            },
            {
                "name": "Suck Back",
                "badge": "Wrong Angle",
                "hemodynamics": "Hot metal at one spot (extra)",
                "summary": "45 degrees."
            }
        ]
    },
    "fpd_ch40_veneering": {
        "title": "Veneering Materials (TPR p2426-2432)",
        "types": [
            {
                "name": "Ceramic",
                "badge": "Chemical Bond",
                "hemodynamics": "Oxide layer",
                "summary": "Wears opposing tooth."
            },
            {
                "name": "Resin",
                "badge": "Mechanical",
                "hemodynamics": "Loops, beads",
                "summary": "Labial only."
            }
        ]
    },
    "fpd_ch40_soldering": {
        "title": "Types of Soldering (TPR p2435; TP2 p687-688)",
        "types": [
            {
                "name": "Torch",
                "badge": "Most Common",
                "hemodynamics": "Reducing flame",
                "summary": "Keep it moving."
            },
            {
                "name": "Oven",
                "badge": "Strong Joint",
                "hemodynamics": "Vacuum or air",
                "summary": "Solder not seen."
            },
            {
                "name": "Infrared",
                "badge": "Accurate",
                "hemodynamics": "Low-fusing joints",
                "summary": "Eyewear."
            },
            {
                "name": "Laser",
                "badge": "Titanium",
                "hemodynamics": "Low heat",
                "summary": "2.5 mm deep."
            }
        ]
    },
    "fpd_ch41_cast_evaluation_seating": {
        "title": "Margin Faults (TPR p2459-2461)",
        "types": [
            {
                "name": "Overhang",
                "badge": "Over, Depth",
                "hemodynamics": "Gingival harm",
                "summary": "Trim."
            },
            {
                "name": "Positive ledge",
                "badge": "Over, Width",
                "hemodynamics": "Gingival harm",
                "summary": "Trim."
            },
            {
                "name": "Negative ledge",
                "badge": "Under, Width",
                "hemodynamics": "Recurrent caries",
                "summary": "Remake."
            },
            {
                "name": "Open margin",
                "badge": "Under, Depth",
                "hemodynamics": "Recurrent caries",
                "summary": "Remake."
            }
        ]
    },
    "fpd_ch41_occlusion_aesthetics_finishing": {
        "title": "Order of Try-in Checks (TPR p2454)",
        "types": [
            {
                "name": "Seating",
                "badge": "1",
                "hemodynamics": "Fit",
                "summary": "Before all else."
            },
            {
                "name": "Proximal contact",
                "badge": "2",
                "hemodynamics": "Floss",
                "summary": "Snaps through."
            },
            {
                "name": "Margin",
                "badge": "3",
                "hemodynamics": "Explorer",
                "summary": "50 microns."
            },
            {
                "name": "Occlusion",
                "badge": "4",
                "hemodynamics": "Shim stock",
                "summary": "MIP, then eccentric."
            },
            {
                "name": "Contour, aesthetics",
                "badge": "5",
                "hemodynamics": "Embrasure, shade",
                "summary": "Stain, recontour."
            },
            {
                "name": "Finish",
                "badge": "6",
                "hemodynamics": "Polish",
                "summary": "Reglaze porcelain."
            }
        ]
    },
    "fpd_ch41_luting_zinc_cements": {
        "title": "Mechanisms of Cementation (TPR p2471)",
        "types": [
            {
                "name": "Nonadhesive",
                "badge": "Mechanical",
                "hemodynamics": "20-100 microns",
                "summary": "Zinc phosphate."
            },
            {
                "name": "Micromechanical",
                "badge": "Etched",
                "hemodynamics": "Under 2 microns",
                "summary": "Resin."
            },
            {
                "name": "Chemical",
                "badge": "Molecular",
                "hemodynamics": "Carboxyl to calcium",
                "summary": "GIC, polycarboxylate."
            }
        ]
    },
    "fpd_ch41_luting_gic_resin": {
        "title": "Resin Cements by Activation (TPR p2482)",
        "types": [
            {
                "name": "Chemical",
                "badge": "Two Parts",
                "hemodynamics": "Peroxide and amine",
                "summary": "Mix 20-30 s."
            },
            {
                "name": "Light",
                "badge": "One Part",
                "hemodynamics": "At least 40 s",
                "summary": "Light through ceramic."
            },
            {
                "name": "Dual",
                "badge": "Two Parts",
                "hemodynamics": "Slow, then rapid",
                "summary": "Long working time."
            }
        ]
    },
    "fpd_ch41_cementation_procedure": {
        "title": "Cements by Purpose (TPR p2472)",
        "types": [
            {
                "name": "Provisional",
                "badge": "Soft",
                "hemodynamics": "Provisional crowns",
                "summary": "Easy to remove."
            },
            {
                "name": "Definitive",
                "badge": "Hard",
                "hemodynamics": "Permanent crowns",
                "summary": "Five types in TPR."
            }
        ]
    },
    "fpd_ch42_classification_caries_pulp_perio": {
        "title": "FPD Failures (TPR p2490)",
        "types": [
            {
                "name": "Biologic",
                "badge": "Nine Kinds",
                "hemodynamics": "Caries is commonest",
                "summary": "Tooth and tissue."
            },
            {
                "name": "Mechanical",
                "badge": "Five Kinds",
                "hemodynamics": "Loose or broken",
                "summary": "Metal, tooth, porcelain."
            },
            {
                "name": "Aesthetic",
                "badge": "Two Kinds",
                "hemodynamics": "Immediate, delayed",
                "summary": "Looks wrong."
            },
            {
                "name": "Psychogenic",
                "badge": "Rare",
                "hemodynamics": "Patient uncomfortable",
                "summary": "Counsel."
            }
        ]
    },
    "fpd_ch42_perforation_pontic_occlusion": {
        "title": "Perforation by Level (TPR p2506)",
        "types": [
            {
                "name": "Into pulp chamber",
                "badge": "Pin",
                "hemodynamics": "Pulp exposed",
                "summary": "Endodontics."
            },
            {
                "name": "Above the crest",
                "badge": "Reachable",
                "hemodynamics": "Supracrestal",
                "summary": "Extend preparation."
            },
            {
                "name": "Below, accessible",
                "badge": "Surgery",
                "hemodynamics": "Infracrestal",
                "summary": "Seal."
            },
            {
                "name": "Inaccessible",
                "badge": "Lost",
                "hemodynamics": "Deep",
                "summary": "Extract."
            }
        ]
    },
    "fpd_ch42_retention_connector_fracture": {
        "title": "Fracture of the Abutment Crown (TPR p2518-2519)",
        "types": [
            {
                "name": "Small",
                "badge": "Coronal",
                "hemodynamics": "Round inlay or partial veneer",
                "summary": "Restore."
            },
            {
                "name": "Large",
                "badge": "Coronal",
                "hemodynamics": "Pulp not exposed",
                "summary": "Build-up, full crown."
            },
            {
                "name": "Pulp exposed",
                "badge": "Coronal",
                "hemodynamics": "Partial veneer crown",
                "summary": "Endodontics, post, core."
            },
            {
                "name": "At the finish line",
                "badge": "Horizontal",
                "hemodynamics": "Full crown",
                "summary": "Endodontics, core, new prosthesis."
            },
            {
                "name": "Finish line intact",
                "badge": "Horizontal",
                "hemodynamics": "Crown intact",
                "summary": "Retrofit."
            }
        ]
    },
    "fpd_ch42_porcelain_fracture_repair": {
        "title": "All-Ceramic Fractures (TPR p2537-2538)",
        "types": [
            {
                "name": "Vertical",
                "badge": "Lengthwise",
                "hemodynamics": "Sharp, feather-edge, round",
                "summary": "Better preparation."
            },
            {
                "name": "Facial-cervical",
                "badge": "Half-Moon (extra)",
                "hemodynamics": "Short tooth",
                "summary": "Keep height."
            },
            {
                "name": "Lingual",
                "badge": "Behind",
                "hemodynamics": "Thin ceramic",
                "summary": "Reduce more."
            }
        ]
    },
    "fpd_ch42_aesthetic_psychogenic_removal": {
        "title": "Crown Removers (TPR p2541)",
        "types": [
            {
                "name": "Back action",
                "badge": "Weight",
                "hemodynamics": "Backward force",
                "summary": "Tip pulls occlusally."
            },
            {
                "name": "Spring loaded",
                "badge": "Spring",
                "hemodynamics": "Sudden force",
                "summary": "Hand held."
            },
            {
                "name": "Pneumatic",
                "badge": "Air",
                "hemodynamics": "Controlled force",
                "summary": "Compressed air."
            }
        ]
    },
    "fpd_ch43_history_classification": {
        "title": "Ceramics by Glass Content (TPR p2562-2563)",
        "types": [
            {
                "name": "Predominantly glass",
                "badge": "Feldspathic",
                "hemodynamics": "Veneer",
                "summary": "Best light."
            },
            {
                "name": "Glass ceramic, high glass",
                "badge": "Leucite",
                "hemodynamics": "150 MPa",
                "summary": "Etch and bond."
            },
            {
                "name": "Glass ceramic, low glass",
                "badge": "Disilicate, In-Ceram",
                "hemodynamics": "350-500 MPa",
                "summary": "Stronger."
            },
            {
                "name": "Polycrystalline",
                "badge": "Alumina, Zirconia",
                "hemodynamics": "600-1200 MPa",
                "summary": "Core only."
            }
        ]
    },
    "fpd_ch43_strengthening_materials": {
        "title": "Reinforcing Materials (TPR p2554-2557)",
        "types": [
            {
                "name": "Leucite",
                "badge": "150 MPa",
                "hemodynamics": "Highly translucent",
                "summary": "Inlay, veneer, anterior crown."
            },
            {
                "name": "Lithium disilicate",
                "badge": "400 MPa",
                "hemodynamics": "Good translucency",
                "summary": "Also posterior crown, anterior FPD."
            },
            {
                "name": "Spinel",
                "badge": "350 MPa",
                "hemodynamics": "Core",
                "summary": "Anterior crown."
            },
            {
                "name": "Alumina",
                "badge": "To 600 MPa",
                "hemodynamics": "Core",
                "summary": "Crowns, anterior FPD."
            },
            {
                "name": "Zirconia",
                "badge": "To 1200 MPa",
                "hemodynamics": "Core",
                "summary": "Crowns, any FPD."
            }
        ]
    },
    "fpd_ch43_fabrication_cadcam": {
        "title": "Methods of Fabrication (TPR p2564-2583)",
        "types": [
            {
                "name": "Powder slurry",
                "badge": "Not Used",
                "hemodynamics": "Hi-Ceram",
                "summary": "Fired core."
            },
            {
                "name": "Castable",
                "badge": "Obsolete",
                "hemodynamics": "Dicor",
                "summary": "Cast glass, cerammed."
            },
            {
                "name": "Slip-cast",
                "badge": "Infiltrated",
                "hemodynamics": "In-Ceram",
                "summary": "Two firings."
            },
            {
                "name": "Heat-pressed",
                "badge": "Pressable",
                "hemodynamics": "Empress, e.max",
                "summary": "Lost wax."
            },
            {
                "name": "CAD-CAM",
                "badge": "Digital",
                "hemodynamics": "Procera, Lava",
                "summary": "Pressed or milled."
            }
        ]
    },
    "fpd_ch43_fpd_adhesive_cementation": {
        "title": "Ceramic and Its Cement (TPR p2586)",
        "types": [
            {
                "name": "Leucite",
                "badge": "Etch",
                "hemodynamics": "HF, silane",
                "summary": "Resin is critical."
            },
            {
                "name": "Lithium disilicate",
                "badge": "Etch",
                "hemodynamics": "HF, silane",
                "summary": "Resin is critical."
            },
            {
                "name": "Alumina",
                "badge": "Sandblast",
                "hemodynamics": "Not etched",
                "summary": "Resin optional."
            },
            {
                "name": "Zirconia",
                "badge": "Sandblast, Silicoat",
                "hemodynamics": "Not etched",
                "summary": "Resin optional."
            }
        ]
    },
    "fpd_ch44_intro_case_selection": {
        "title": "Case Selection (TPR p2597)",
        "types": [
            {
                "name": "Good abutment",
                "badge": "Indicated",
                "hemodynamics": "Sound enamel",
                "summary": "Long, thick crown."
            },
            {
                "name": "Poor enamel",
                "badge": "Avoid",
                "hemodynamics": "Caries, hypoplasia",
                "summary": "Nothing to etch."
            },
            {
                "name": "Heavy load",
                "badge": "Avoid",
                "hemodynamics": "Deep overlap, habits",
                "summary": "Debonds."
            },
            {
                "name": "Special use",
                "badge": "Indicated",
                "hemodynamics": "Splint, retention",
                "summary": "Also long-term temporary."
            }
        ]
    },
    "fpd_ch44_types_retention": {
        "title": "Classification of RBFPDs (TPR p2599-2604)",
        "types": [
            {
                "name": "Mechanical",
                "badge": "1973",
                "hemodynamics": "Rochette",
                "summary": "Perforations."
            },
            {
                "name": "Micromechanical",
                "badge": "1981",
                "hemodynamics": "Maryland",
                "summary": "Etched base metal."
            },
            {
                "name": "Macromechanical",
                "badge": "1983",
                "hemodynamics": "Virginia, Cast mesh",
                "summary": "Voids or mesh."
            },
            {
                "name": "Chemical",
                "badge": "Current",
                "hemodynamics": "Panavia, Superbond, Rocatec",
                "summary": "Primer or silica."
            }
        ]
    },
    "fpd_ch44_tooth_preparation": {
        "title": "What Each Part Resists (TP2 p637-638)",
        "types": [
            {
                "name": "Occlusal rest",
                "badge": "Support",
                "hemodynamics": "Gingival displacement",
                "summary": "Spoon-shaped."
            },
            {
                "name": "Retentive surface",
                "badge": "Retention",
                "hemodynamics": "Occlusal displacement",
                "summary": "Low height of contour."
            },
            {
                "name": "Proximal wrap",
                "badge": "Resistance",
                "hemodynamics": "Torque",
                "summary": "180 degrees."
            }
        ]
    },
    "fpd_ch44_bonding_failures": {
        "title": "Causes of Failure (TPR p2617)",
        "types": [
            {
                "name": "Patient selection",
                "badge": "Case",
                "hemodynamics": "Short, thin, malaligned",
                "summary": "Also poor enamel."
            },
            {
                "name": "Tooth preparation",
                "badge": "Design",
                "hemodynamics": "Under 180 degrees",
                "summary": "No protrusive clearance."
            },
            {
                "name": "Bonding",
                "badge": "Technique",
                "hemodynamics": "Contamination",
                "summary": "Prolonged mixing."
            }
        ]
    },
    "fpd_ch45_principles_rationale": {
        "title": "Restoration by Damage (TPR p2620-2621)",
        "types": [
            {
                "name": "Anterior, access only",
                "badge": "Composite",
                "hemodynamics": "No discolouration",
                "summary": "Fill the access."
            },
            {
                "name": "Anterior, under 25%",
                "badge": "Crown",
                "hemodynamics": "Small loss",
                "summary": "No post."
            },
            {
                "name": "Anterior, over 25%",
                "badge": "Post",
                "hemodynamics": "Large loss",
                "summary": "Post, core and crown."
            },
            {
                "name": "Posterior, under 50%",
                "badge": "Core",
                "hemodynamics": "Half remains",
                "summary": "Core and crown."
            },
            {
                "name": "Posterior, over 50%",
                "badge": "Post",
                "hemodynamics": "Large loss",
                "summary": "Post, core and crown."
            }
        ]
    },
    "fpd_ch45_post_classification": {
        "title": "Classification of Posts (TPR p2625-2630)",
        "types": [
            {
                "name": "Rigid metal",
                "badge": "Steel, titanium, cast",
                "hemodynamics": "Tapered or parallel",
                "summary": "Smooth, serrated or threaded."
            },
            {
                "name": "Rigid ceramic",
                "badge": "Zirconia",
                "hemodynamics": "Stiffest",
                "summary": "Aesthetic."
            },
            {
                "name": "Nonrigid carbon",
                "badge": "FRC",
                "hemodynamics": "Posterior",
                "summary": "Bonded."
            },
            {
                "name": "Nonrigid glass",
                "badge": "FRC",
                "hemodynamics": "Smooth or serrated",
                "summary": "Under all-ceramic crowns."
            }
        ]
    },
    "fpd_ch45_selection_preparation": {
        "title": "Best Root for a Post (TPR p2635)",
        "types": [
            {
                "name": "Anterior tooth",
                "badge": "Single root",
                "hemodynamics": "Circular section",
                "summary": "Round, straight, long."
            },
            {
                "name": "Maxillary premolar",
                "badge": "Palatal",
                "hemodynamics": "Proximal concavities",
                "summary": "Beware perforation."
            },
            {
                "name": "Maxillary molar",
                "badge": "Palatal",
                "hemodynamics": "Longest straight root",
                "summary": "One main post."
            },
            {
                "name": "Mandibular molar",
                "badge": "Distal",
                "hemodynamics": "Wide canal",
                "summary": "One main post."
            }
        ]
    },
    "fpd_ch45_cast_post_richmond": {
        "title": "Custom Cast Posts (TPR p2644-2654, p2712)",
        "types": [
            {
                "name": "Direct",
                "badge": "In the mouth",
                "hemodynamics": "14-gauge sprue and resin",
                "summary": "More chair time."
            },
            {
                "name": "Indirect",
                "badge": "On a cast",
                "hemodynamics": "Putty and light body",
                "summary": "Multirooted teeth."
            },
            {
                "name": "Two-piece",
                "badge": "Divergent canals",
                "hemodynamics": "Distal post separate",
                "summary": "Seated last."
            },
            {
                "name": "Richmond crown",
                "badge": "Post crown",
                "hemodynamics": "Deep overbite",
                "summary": "One piece."
            }
        ]
    },
    "fpd_ch45_prefabricated_cementation_cores": {
        "title": "Core Materials (TPR p2689-2690)",
        "types": [
            {
                "name": "Cast",
                "badge": "One piece",
                "hemodynamics": "Never separates",
                "summary": "Not under all-ceramic."
            },
            {
                "name": "Amalgam",
                "badge": "Strong",
                "hemodynamics": "Corrodes",
                "summary": "Use declining."
            },
            {
                "name": "Glass ionomer",
                "badge": "Weak",
                "hemodynamics": "Fluoride",
                "summary": "Small build-ups."
            },
            {
                "name": "Composite",
                "badge": "Bonded",
                "hemodynamics": "Good strength",
                "summary": "Most popular (TP2)."
            }
        ]
    },
    "misc_ch46_intro_indications": {
        "title": "Case Selection (TPR p2702-2703)",
        "types": [
            {
                "name": "Colour",
                "badge": "Indicated",
                "hemodynamics": "Tetracycline, fluorosis",
                "summary": "When bleaching will not work."
            },
            {
                "name": "Form",
                "badge": "Indicated",
                "hemodynamics": "Peg lateral, diastema",
                "summary": "Also rotation."
            },
            {
                "name": "Defect",
                "badge": "Indicated",
                "hemodynamics": "Hypoplasia, incisal third fracture",
                "summary": "Also small cracks."
            },
            {
                "name": "Weak tooth",
                "badge": "Avoid",
                "hemodynamics": "Over one-third lost, root-treated",
                "summary": "Crown instead."
            },
            {
                "name": "Heavy load",
                "badge": "Avoid",
                "hemodynamics": "Bruxism",
                "summary": "Also crowding."
            }
        ]
    },
    "misc_ch46_tooth_preparation": {
        "title": "Types of Preparation (TPR p2706-2707)",
        "types": [
            {
                "name": "Type I",
                "badge": "Contact lens",
                "hemodynamics": "Edge not covered",
                "summary": "Conservative."
            },
            {
                "name": "Type II",
                "badge": "Classic",
                "hemodynamics": "Ends lingually",
                "summary": "Most commonly used."
            },
            {
                "name": "Type III",
                "badge": "Wrap-around",
                "hemodynamics": "Almost full coverage",
                "summary": "Extensive change."
            }
        ]
    },
    "misc_ch46_impression_tryin": {
        "title": "Provisional Methods (TPR p2723-2727)",
        "types": [
            {
                "name": "Composite",
                "badge": "Direct",
                "hemodynamics": "Spot etch",
                "summary": "Easily removed."
            },
            {
                "name": "Acrylic",
                "badge": "Direct",
                "hemodynamics": "Putty index",
                "summary": "Remove at initial set."
            },
            {
                "name": "Acrylic on a cast",
                "badge": "Indirect",
                "hemodynamics": "Putty index",
                "summary": "Trimmed on the cast."
            }
        ]
    },
    "misc_ch46_bonding_failures": {
        "title": "Failures of Veneers (TPR p2747)",
        "types": [
            {
                "name": "Mechanical",
                "badge": "Fracture, debonding",
                "hemodynamics": "Margin, cement",
                "summary": "Incisal position matters."
            },
            {
                "name": "Biological",
                "badge": "Sensitivity, leakage",
                "hemodynamics": "Curing, fit",
                "summary": "Seal fails."
            },
            {
                "name": "Aesthetic",
                "badge": "Shade, margin, recession",
                "hemodynamics": "Selection, contour",
                "summary": "Overcontour harms gingiva."
            }
        ]
    },
    "misc_ch51_components_facial_gingival": {
        "title": "Components of Smile Aesthetics (TPR p3113)",
        "types": [
            {
                "name": "Facial",
                "badge": "First",
                "hemodynamics": "Height, shape, profile",
                "summary": "Also age and gender."
            },
            {
                "name": "Gingival",
                "badge": "Second",
                "hemodynamics": "Health, architecture, symmetry",
                "summary": "Zenith points."
            },
            {
                "name": "Macroaesthetics",
                "badge": "Third",
                "hemodynamics": "Lips and tooth group",
                "summary": "Smile line, midline."
            },
            {
                "name": "Microaesthetics",
                "badge": "Fourth",
                "hemodynamics": "Single tooth",
                "summary": "Translucency, shade."
            }
        ]
    },
    "misc_ch51_macroaesthetics": {
        "title": "Elements of Macroaesthetics (TPR p3116-3126)",
        "types": [
            {
                "name": "Lips",
                "badge": "Frame",
                "hemodynamics": "Width, fullness, symmetry",
                "summary": "Rest and smile."
            },
            {
                "name": "Smile line",
                "badge": "Curve",
                "hemodynamics": "Parallel to the lower lip",
                "summary": "And to the interpupillary axis."
            },
            {
                "name": "Midline",
                "badge": "Focus",
                "hemodynamics": "Philtrum as a guide",
                "summary": "Balance on both sides."
            },
            {
                "name": "Embrasures",
                "badge": "Edges",
                "hemodynamics": "Larger distally",
                "summary": "Lost with wear."
            },
            {
                "name": "Buccal corridor",
                "badge": "Space",
                "hemodynamics": "Small, symmetric",
                "summary": "Gives depth."
            }
        ]
    },
    "misc_ch51_micro_golden_proportion": {
        "title": "Proportions in Smile Design (TPR p3129-3133)",
        "types": [
            {
                "name": "Golden proportion",
                "badge": "1:1.618",
                "hemodynamics": "Lombardi, Levin",
                "summary": "Lateral is 62% of central."
            },
            {
                "name": "Golden percentage",
                "badge": "25-15-10",
                "hemodynamics": "Snow",
                "summary": "Of six anteriors."
            },
            {
                "name": "Facial thirds",
                "badge": "Three equal parts",
                "hemodynamics": "Trichion to menton",
                "summary": "Incisal plane in the lower third."
            },
            {
                "name": "One-sixteenth",
                "badge": "Central incisor",
                "hemodynamics": "Face height, face width",
                "summary": "Ideal size."
            }
        ]
    },
    "misc_ch47_attachment_classification": {
        "title": "Functional Classes of Attachments (TPR p2758-2766)",
        "types": [
            {
                "name": "Class Ia",
                "badge": "Rigid",
                "hemodynamics": "No movement",
                "summary": "Beyeler."
            },
            {
                "name": "Class Ib",
                "badge": "Rigid, lockable",
                "hemodynamics": "U-pin or screw",
                "summary": "Score-PD."
            },
            {
                "name": "Class II",
                "badge": "Resilient",
                "hemodynamics": "Vertical",
                "summary": "TSE, Allegra."
            },
            {
                "name": "Class III",
                "badge": "Resilient",
                "hemodynamics": "Hinge",
                "summary": "AI Hinge."
            },
            {
                "name": "Class IV",
                "badge": "Resilient",
                "hemodynamics": "Vertical and hinge",
                "summary": "Dalbo."
            },
            {
                "name": "Class V",
                "badge": "Resilient",
                "hemodynamics": "Rotational and vertical",
                "summary": "Ceka, ASC 52."
            },
            {
                "name": "Class VI",
                "badge": "Resilient",
                "hemodynamics": "Universal",
                "summary": "Stud."
            }
        ]
    },
    "misc_ch47_intracoronal_extracoronal": {
        "title": "Attachments by Location (TPR p2771-2784)",
        "types": [
            {
                "name": "Intracoronal",
                "badge": "Coronal",
                "hemodynamics": "Within the contour",
                "summary": "5 mm each way."
            },
            {
                "name": "Extracoronal",
                "badge": "Coronal",
                "hemodynamics": "Outside the contour",
                "summary": "Distal extension."
            },
            {
                "name": "Radicular",
                "badge": "Root",
                "hemodynamics": "Studs, bars, magnets",
                "summary": "Overdentures."
            },
            {
                "name": "Auxiliary",
                "badge": "Accessory",
                "hemodynamics": "Plungers, hinges, screws",
                "summary": "Added retention."
            }
        ]
    },
    "misc_ch48_overdenture_rationale": {
        "title": "Overdenture at a Glance (TPR p2791-2799)",
        "types": [
            {
                "name": "Tooth-supported",
                "badge": "Roots",
                "hemodynamics": "Canines, 2-3 mm",
                "summary": "Keeps the ridge."
            },
            {
                "name": "Implant-supported",
                "badge": "Implants",
                "hemodynamics": "Chapter 49",
                "summary": "For mal-adaptive patients."
            },
            {
                "name": "Group 1 patient",
                "badge": "TP2 p279",
                "hemodynamics": "Few remaining teeth",
                "summary": "Healthy or involved."
            },
            {
                "name": "Group 2 patient",
                "badge": "TP2 p279",
                "hemodynamics": "Severely compromised",
                "summary": "Selective extraction."
            }
        ]
    },
    "misc_ch48_abutment_selection_planning": {
        "title": "Abutment Selection (TPR p2800-2803)",
        "types": [
            {
                "name": "Location",
                "badge": "Both sides",
                "hemodynamics": "Canine, then bicuspid",
                "summary": "Straight fulcrum."
            },
            {
                "name": "Number",
                "badge": "One each side",
                "hemodynamics": "Canine regions",
                "summary": "More complicates."
            },
            {
                "name": "Space",
                "badge": "Vertical",
                "hemodynamics": "Between roots too",
                "summary": "Do not splint neighbours."
            },
            {
                "name": "Endodontic",
                "badge": "Well filled",
                "hemodynamics": "Single root easier",
                "summary": "Wait 2-4 weeks."
            },
            {
                "name": "Periodontal",
                "badge": "Over 5 mm",
                "hemodynamics": "3 mm attached gingiva",
                "summary": "One-third root in bone."
            }
        ]
    },
    "misc_ch48_copings_studs": {
        "title": "Types of Tooth-Supported Overdenture (TPR p2804-2822)",
        "types": [
            {
                "name": "Bare root",
                "badge": "2-3 mm",
                "hemodynamics": "Domed, polished",
                "summary": "Cheapest."
            },
            {
                "name": "Dome coping",
                "badge": "2-3 mm",
                "hemodynamics": "Post, chamfer",
                "summary": "Negligible retention."
            },
            {
                "name": "Thimble coping",
                "badge": "5-8 mm",
                "hemodynamics": "Telescopic crown",
                "summary": "Needs bone and space."
            },
            {
                "name": "Extraradicular stud",
                "badge": "Male on root",
                "hemodynamics": "Ceka, ORS-OD",
                "summary": "Needs height."
            },
            {
                "name": "Intraradicular stud",
                "badge": "Female in root",
                "hemodynamics": "Zest, Logic",
                "summary": "Reduced space."
            }
        ]
    },
    "misc_ch48_bars_magnets": {
        "title": "Bars and Magnets (TPR p2830-2842)",
        "types": [
            {
                "name": "Hader bar",
                "badge": "Keyhole",
                "hemodynamics": "1.8 mm, plastic sleeve",
                "summary": "Mechanical."
            },
            {
                "name": "Dolder bar",
                "badge": "Pear-shaped",
                "hemodynamics": "1.6 and 2.2 mm",
                "summary": "Friction only."
            },
            {
                "name": "Ackermann, CM bar",
                "badge": "Round",
                "hemodynamics": "1.8 mm, gold sleeve",
                "summary": "Resilient."
            },
            {
                "name": "Magnet",
                "badge": "Co-Sm",
                "hemodynamics": "Steel keeper",
                "summary": "Reseats within 3 mm."
            }
        ]
    },
    "misc_ch50_intro_classification": {
        "title": "Defects and Prostheses (TPR p3023-3024)",
        "types": [
            {
                "name": "Intraoral",
                "badge": "Congenital, acquired",
                "hemodynamics": "Cleft; trauma, tumour",
                "summary": "Maxilla, mandible, tongue."
            },
            {
                "name": "Extraoral",
                "badge": "Congenital, acquired",
                "hemodynamics": "Ear, eye, orbit, nose",
                "summary": "Mainly aesthetic."
            },
            {
                "name": "Tooth retained",
                "badge": "Prosthesis",
                "hemodynamics": "Obturator, resection device",
                "summary": "Uses remaining teeth."
            },
            {
                "name": "Implant retained",
                "badge": "Prosthesis",
                "hemodynamics": "Orbital, facial, auricular",
                "summary": "Also obturators."
            }
        ]
    },
    "misc_ch50_cleft_lip_palate": {
        "title": "Veau's Classification (TPR p3030)",
        "types": [
            {
                "name": "Class I",
                "badge": "Soft palate",
                "hemodynamics": "May be submucous (TP2)",
                "summary": "Posterior cleft."
            },
            {
                "name": "Class II",
                "badge": "Hard and soft",
                "hemodynamics": "Posterior palate",
                "summary": "Lip intact."
            },
            {
                "name": "Class III",
                "badge": "Unilateral",
                "hemodynamics": "Lip and palate",
                "summary": "One suture (TP2)."
            },
            {
                "name": "Class IV",
                "badge": "Bilateral",
                "hemodynamics": "Lip and palate",
                "summary": "Both sutures (TP2)."
            }
        ]
    },
    "misc_ch50_acquired_maxillary_aramany": {
        "title": "Aramany's Classification (TPR p3038-3042)",
        "types": [
            {
                "name": "Class I",
                "badge": "Midline",
                "hemodynamics": "Half the arch",
                "summary": "Most frequent."
            },
            {
                "name": "Class II",
                "badge": "Unilateral",
                "hemodynamics": "Anterior teeth kept",
                "summary": "Like Kennedy II."
            },
            {
                "name": "Class III",
                "badge": "Central",
                "hemodynamics": "All teeth present",
                "summary": "Simple design."
            },
            {
                "name": "Class IV",
                "badge": "Crosses midline",
                "hemodynamics": "Teeth in a line",
                "summary": "Linear design."
            },
            {
                "name": "Class V",
                "badge": "Posterior",
                "hemodynamics": "Front teeth remain",
                "summary": "Swing-lock."
            },
            {
                "name": "Class VI",
                "badge": "Anterior",
                "hemodynamics": "Back teeth remain",
                "summary": "Rare."
            }
        ]
    },
    "misc_ch50_velopharyngeal": {
        "title": "Velopharyngeal Defects (TP2 p713-714)",
        "types": [
            {
                "name": "Incompetence",
                "badge": "Structure normal",
                "hemodynamics": "No movement",
                "summary": "Palatal lift."
            },
            {
                "name": "Insufficiency",
                "badge": "Movement normal",
                "hemodynamics": "Short palate",
                "summary": "Obturator or bulb."
            },
            {
                "name": "Extensive soft palate loss",
                "badge": "Defect",
                "hemodynamics": "Meatal obturator",
                "summary": "No muscle control of air."
            }
        ]
    },
    "misc_ch50_obturators": {
        "title": "Types of Obturator (TPR p3045-3068; TP2 p726)",
        "types": [
            {
                "name": "Surgical",
                "badge": "Immediate, delayed",
                "hemodynamics": "2 mm, no teeth",
                "summary": "Holds the pack."
            },
            {
                "name": "Interim",
                "badge": "3-4 weeks",
                "hemodynamics": "Front teeth, bulb",
                "summary": "No posterior occlusion."
            },
            {
                "name": "Definitive",
                "badge": "After healing",
                "hemodynamics": "Cast metal",
                "summary": "With or without bulb."
            },
            {
                "name": "Hollow bulb",
                "badge": "Open, closed",
                "hemodynamics": "One or two piece",
                "summary": "Closed is better."
            }
        ]
    },
    "misc_ch50_obturator_design": {
        "title": "Design by Aramany Class (TPR p3053-3059)",
        "types": [
            {
                "name": "Class I",
                "badge": "I-bar",
                "hemodynamics": "Indirect retainer on canine",
                "summary": "Fulcrum line."
            },
            {
                "name": "Class II and V",
                "badge": "Tripodal",
                "hemodynamics": "V: swing-lock",
                "summary": "Broad palate."
            },
            {
                "name": "Class III and VI",
                "badge": "Quadrilateral",
                "hemodynamics": "Four corners",
                "summary": "Tooth support."
            },
            {
                "name": "Class IV",
                "badge": "Linear",
                "hemodynamics": "Buccal and palatal",
                "summary": "Retention difficult."
            }
        ]
    },
    "misc_ch50_mandibular_defects": {
        "title": "Cantor and Curtis: TPR (TP2) (TPR p3074; TP2 p711)",
        "types": [
            {
                "name": "Class I",
                "badge": "Alveolar (marginal)",
                "hemodynamics": "Continuity kept",
                "summary": "No deviation."
            },
            {
                "name": "Class II",
                "badge": "Distal to canine (free end)",
                "hemodynamics": "Not past the midline",
                "summary": "TP2: a, b, c."
            },
            {
                "name": "Class III",
                "badge": "To the midline (or across)",
                "hemodynamics": "Continuity lost",
                "summary": "Large loss."
            },
            {
                "name": "Class IV",
                "badge": "Lateral, augmented",
                "hemodynamics": "TP2: III plus TMJ",
                "summary": "Books differ."
            },
            {
                "name": "Class V",
                "badge": "Midline, augmented",
                "hemodynamics": "TP2: anterior bounded",
                "summary": "Books differ."
            },
            {
                "name": "Class VI",
                "badge": "V without augmentation",
                "hemodynamics": "TPR only",
                "summary": "Not in TP2."
            }
        ]
    },
    "misc_ch50_retention": {
        "title": "Methods of Retention (TPR p3080)",
        "types": [
            {
                "name": "Anatomic",
                "badge": "Both",
                "hemodynamics": "Undercuts",
                "summary": "Depends on size and site."
            },
            {
                "name": "Tooth",
                "badge": "Intraoral",
                "hemodynamics": "Clasps, attachments",
                "summary": "Most used."
            },
            {
                "name": "Mechanical",
                "badge": "Extraoral",
                "hemodynamics": "Glass frames, hair band",
                "summary": "Large defects."
            },
            {
                "name": "Adhesive",
                "badge": "Extraoral",
                "hemodynamics": "Paste, tape",
                "summary": "Daily removal."
            },
            {
                "name": "Implant",
                "badge": "Both",
                "hemodynamics": "3-5 mm outside the mouth",
                "summary": "Best margins."
            }
        ]
    },
    "misc_ch50_extraoral_radiation": {
        "title": "Radiation Appliances (TP2 p730-732)",
        "types": [
            {
                "name": "Positioning stent",
                "badge": "Moves tissue",
                "hemodynamics": "Tongue down",
                "summary": "Spares glands."
            },
            {
                "name": "Cone positioner",
                "badge": "Aims beam",
                "hemodynamics": "Acrylic cylinder",
                "summary": "Small superficial lesion."
            },
            {
                "name": "Shield",
                "badge": "Blocks",
                "hemodynamics": "Cerrobend, 1 cm",
                "summary": "95% of 18 MeV."
            },
            {
                "name": "Carrier",
                "badge": "Holds source",
                "hemodynamics": "Pre- or afterloaded",
                "summary": "Brachytherapy."
            },
            {
                "name": "Bolus",
                "badge": "Evens dose",
                "hemodynamics": "Saline, wax, acrylic",
                "summary": "No hot spots."
            }
        ]
    },
    "misc_ch50_materials": {
        "title": "Facial Materials (TPR p3099-3106)",
        "types": [
            {
                "name": "Acrylic",
                "badge": "Rigid",
                "hemodynamics": "2 years",
                "summary": "Eye."
            },
            {
                "name": "Vinyl",
                "badge": "Flexible",
                "hemodynamics": "1-6 months",
                "summary": "Edges harden."
            },
            {
                "name": "Polyurethane",
                "badge": "Elastic",
                "hemodynamics": "Epithane 3",
                "summary": "Moisture sensitive."
            },
            {
                "name": "HTV silicone",
                "badge": "Heat",
                "hemodynamics": "Metal mould",
                "summary": "Strong, opaque."
            },
            {
                "name": "RTV silicone",
                "badge": "Room temperature",
                "hemodynamics": "Stone mould",
                "summary": "Weak edge."
            }
        ]
    },
    "misc_ch49_intro_indications": {
        "title": "Contraindications to Implants (TPR p2854)",
        "types": [
            {
                "name": "High dose irradiation",
                "badge": "Absolute",
                "hemodynamics": "Tumour site radiation",
                "summary": "Do not place."
            },
            {
                "name": "Haematologic disorder",
                "badge": "Absolute",
                "hemodynamics": "Bleeding, infection",
                "summary": "Do not place."
            },
            {
                "name": "Psychosis",
                "badge": "Absolute",
                "hemodynamics": "Dysmorphophobia",
                "summary": "Do not place."
            },
            {
                "name": "Diabetes",
                "badge": "Relative",
                "hemodynamics": "Healing impaired",
                "summary": "Control first."
            },
            {
                "name": "Smoking, alcohol",
                "badge": "Relative",
                "hemodynamics": "Poor blood supply",
                "summary": "Stop first."
            },
            {
                "name": "Under 18 years",
                "badge": "Relative",
                "hemodynamics": "Jaw still growing",
                "summary": "Wait."
            }
        ]
    },
    "misc_ch49_classification": {
        "title": "Implants by Location (TPR p2856-2871)",
        "types": [
            {
                "name": "Endosteal",
                "badge": "One plate",
                "hemodynamics": "In the bone",
                "summary": "Root form is most popular."
            },
            {
                "name": "Transosteal",
                "badge": "Two plates",
                "hemodynamics": "Through the bone",
                "summary": "Supports an overdenture."
            },
            {
                "name": "Subperiosteal",
                "badge": "No plate",
                "hemodynamics": "On the bone",
                "summary": "Cast frame for poor bone."
            },
            {
                "name": "Mucosal",
                "badge": "Button",
                "hemodynamics": "In the mucosa",
                "summary": "Fixed to the denture."
            }
        ]
    },
    "misc_ch49_osseointegration": {
        "title": "Theories of Integration (TPR p2874-2878)",
        "types": [
            {
                "name": "Fibro-osseous",
                "badge": "Weiss",
                "hemodynamics": "Collagen membrane",
                "summary": "Failure in root forms."
            },
            {
                "name": "Osseointegration",
                "badge": "Branemark",
                "hemodynamics": "Direct bone contact",
                "summary": "Accepted."
            },
            {
                "name": "Biointegration",
                "badge": "Putter",
                "hemodynamics": "Bonds to hydroxyapatite",
                "summary": "Bioactive retention."
            }
        ]
    },
    "misc_ch49_fixture_design": {
        "title": "Parts of the Fixture (TPR p2880-2887)",
        "types": [
            {
                "name": "Body",
                "badge": "In bone",
                "hemodynamics": "Threads, vents",
                "summary": "Anchors and spreads load."
            },
            {
                "name": "Crest module",
                "badge": "Top",
                "hemodynamics": "Platform, antirotation",
                "summary": "Holds the abutment."
            },
            {
                "name": "Collar",
                "badge": "Smooth band",
                "hemodynamics": "0.5-1 or 3-5 mm",
                "summary": "Fixes the bone level."
            }
        ]
    },
    "misc_ch49_abutments_superstructure": {
        "title": "Misch Prosthetic Options (TPR p2904-2906)",
        "types": [
            {
                "name": "FP-1",
                "badge": "Fixed",
                "hemodynamics": "Crown only",
                "summary": "Looks natural."
            },
            {
                "name": "FP-2",
                "badge": "Fixed",
                "hemodynamics": "Crown and part of root",
                "summary": "Long gingival half."
            },
            {
                "name": "FP-3",
                "badge": "Fixed",
                "hemodynamics": "Teeth and soft tissue",
                "summary": "Hybrid."
            },
            {
                "name": "RP-4",
                "badge": "Removable",
                "hemodynamics": "Implants only",
                "summary": "Rigid."
            },
            {
                "name": "RP-5",
                "badge": "Removable",
                "hemodynamics": "Implants and soft tissue",
                "summary": "Moves."
            }
        ]
    },
    "misc_ch49_diagnosis_bone": {
        "title": "Misch Bone Density (TPR p2928-2929)",
        "types": [
            {
                "name": "D1",
                "badge": "Over 1250 HU",
                "hemodynamics": "Dense cortical",
                "summary": "Anterior mandible."
            },
            {
                "name": "D2",
                "badge": "850-1250 HU",
                "hemodynamics": "Thick cortex, coarse trabeculae",
                "summary": "Mandible, anterior maxilla."
            },
            {
                "name": "D3",
                "badge": "350-850 HU",
                "hemodynamics": "Thin cortex, fine trabeculae",
                "summary": "Maxilla, posterior mandible."
            },
            {
                "name": "D4",
                "badge": "130-350 HU",
                "hemodynamics": "Fine trabecular",
                "summary": "Posterior maxilla."
            }
        ]
    },
    "misc_ch49_preimplant_stents": {
        "title": "Stents and Mapping (TPR p2938-2945)",
        "types": [
            {
                "name": "Radiographic stent",
                "badge": "Imaging",
                "hemodynamics": "Steel ball or gutta-percha",
                "summary": "Measures bone height."
            },
            {
                "name": "Surgical guide",
                "badge": "Surgery",
                "hemodynamics": "Hole in clear acrylic",
                "summary": "Shows the site."
            },
            {
                "name": "CT guide",
                "badge": "Surgery",
                "hemodynamics": "Metal sleeves",
                "summary": "Site and angle."
            },
            {
                "name": "Bone mapping",
                "badge": "Chairside",
                "hemodynamics": "File through a template",
                "summary": "Shows bone width."
            }
        ]
    },
    "misc_ch49_single_tooth": {
        "title": "Subantral Plans (TPR p2959)",
        "types": [
            {
                "name": "SA-1",
                "badge": "Over 12 mm",
                "hemodynamics": "Implant directly",
                "summary": "4-6 months."
            },
            {
                "name": "SA-2",
                "badge": "10-12 mm",
                "hemodynamics": "Sinus lift with implant",
                "summary": "6-8 months."
            },
            {
                "name": "SA-3",
                "badge": "5-10 mm",
                "hemodynamics": "Sinus graft with implant",
                "summary": "6-8 months."
            },
            {
                "name": "SA-4",
                "badge": "Under 5 mm",
                "hemodynamics": "Graft, delayed implant",
                "summary": "10-20 months."
            }
        ]
    },
    "misc_ch49_partially_edentulous": {
        "title": "Plan by Division, Posterior Mandible (TPR p2963-2966)",
        "types": [
            {
                "name": "Division A",
                "badge": "Abundant",
                "hemodynamics": "Over 4 mm wide implants",
                "summary": "Separate crowns or bridge."
            },
            {
                "name": "Division B",
                "badge": "Barely enough",
                "hemodynamics": "Under 4 mm, splinted",
                "summary": "No cantilever."
            },
            {
                "name": "Division C",
                "badge": "Compromised",
                "hemodynamics": "Subperiosteal",
                "summary": "Or nerve repositioning."
            },
            {
                "name": "Division D",
                "badge": "Deficient",
                "hemodynamics": "Graft first",
                "summary": "Then as A or B."
            }
        ]
    },
    "misc_ch49_edentulous_overdenture": {
        "title": "Mandibular Overdenture Options (TPR p2978)",
        "types": [
            {
                "name": "OD-1",
                "badge": "B, D free",
                "hemodynamics": "PM6",
                "summary": "Retention only."
            },
            {
                "name": "OD-2",
                "badge": "B, D bar",
                "hemodynamics": "PM3-PM6",
                "summary": "Minor stability."
            },
            {
                "name": "OD-3A",
                "badge": "A, C, E bar",
                "hemodynamics": "PM2-PM6",
                "summary": "Good posterior ridge."
            },
            {
                "name": "OD-3B",
                "badge": "B, C, D bar",
                "hemodynamics": "PM3-PM6",
                "summary": "Poor posterior ridge."
            },
            {
                "name": "OD-4",
                "badge": "A, B, D, E bar",
                "hemodynamics": "PM2-PM6",
                "summary": "10 mm cantilever."
            },
            {
                "name": "OD-5",
                "badge": "A to E bar",
                "hemodynamics": "PM0",
                "summary": "15 mm cantilever."
            }
        ]
    },
    "misc_ch49_surgical_phase": {
        "title": "Implant Incisions (TP2 p755)",
        "types": [
            {
                "name": "Crestal",
                "badge": "Along the crest",
                "hemodynamics": "Vertical releases",
                "summary": "Usual choice."
            },
            {
                "name": "Extended crestal",
                "badge": "Near the mental foramen",
                "hemodynamics": "Buccal release only",
                "summary": "Spares the nerve."
            },
            {
                "name": "Arcuate vestibular",
                "badge": "Half circle",
                "hemodynamics": "Reflected in two stages",
                "summary": "Up to the canine."
            },
            {
                "name": "Single tooth",
                "badge": "Away from the tooth",
                "hemodynamics": "Saves the papilla",
                "summary": "Best aesthetics."
            }
        ]
    },
    "misc_ch49_prosthetic_phase": {
        "title": "Loading Protocols (TPR p3011)",
        "types": [
            {
                "name": "Delayed",
                "badge": "After healing",
                "hemodynamics": "3 or 4-6 months",
                "summary": "Definitive prosthesis."
            },
            {
                "name": "Progressive",
                "badge": "Carl Misch",
                "hemodynamics": "Provisional, soft diet",
                "summary": "For soft bone."
            },
            {
                "name": "Immediate",
                "badge": "At placement",
                "hemodynamics": "35 N, splinted",
                "summary": "Good bone only."
            }
        ]
    },
    "misc_ch49_maintenance_failures": {
        "title": "Implant Quality Scale (TP2 p754)",
        "types": [
            {
                "name": "I Optimum",
                "badge": "Rigid",
                "hemodynamics": "Loss under 1.5 mm",
                "summary": "Maintain."
            },
            {
                "name": "II Satisfactory",
                "badge": "Rigid",
                "hemodynamics": "Loss 1.5-3 mm",
                "summary": "Reduce stress."
            },
            {
                "name": "III Compromised",
                "badge": "0-0.5 mm mobility",
                "hemodynamics": "Loss over 3 mm",
                "summary": "Treat or revise."
            },
            {
                "name": "IV Failure",
                "badge": "Vertical mobility",
                "hemodynamics": "Over half the bone lost",
                "summary": "Remove."
            },
            {
                "name": "V Absolute failure",
                "badge": "Lost",
                "hemodynamics": "Removed or exfoliated",
                "summary": "Bone graft."
            }
        ]
    },
    "misc_ch49_materials": {
        "title": "Biologic Classification (TPR p3015-3016)",
        "types": [
            {
                "name": "Biotolerant",
                "badge": "Tolerated",
                "hemodynamics": "Gold, stainless steel",
                "summary": "May not induce bone."
            },
            {
                "name": "Bioinert",
                "badge": "Osteoconductive",
                "hemodynamics": "Titanium, alumina",
                "summary": "No degradation."
            },
            {
                "name": "Bioactive",
                "badge": "Osteoconductive",
                "hemodynamics": "Hydroxyapatite",
                "summary": "May degrade."
            }
        ]
    }
}

COMPARISON_PAIRS = [
    {
        "id": "comp_rrr_maxilla_vs_mandible",
        "title": "Ridge Resorption: Maxilla vs Mandible",
        "table": [
            [
                "Maxilla",
                "First year 2-3 mm; centripetal",
                "Arch becomes smaller | Denture moves up and back (TP2)"
            ],
            [
                "Mandible",
                "First year 4-5 mm; centrifugal",
                "Wider posteriorly | Later 0.1-0.2 mm a year, four times the maxilla"
            ]
        ]
    },
    {
        "id": "comp_acrylic_vs_metal_base",
        "title": "Acrylic vs Metal Denture Base",
        "table": [
            [
                "Acrylic",
                "Cheap, easy, rebased easily",
                "Thick, affects speech | Poor heat conduction"
            ],
            [
                "Metal",
                "Thin, strong, conducts heat",
                "Expensive | Cannot be rebased"
            ]
        ]
    },
    {
        "id": "comp_channel_vs_scissor",
        "title": "Channel Tooth vs Scissor Bite Tooth",
        "table": [
            [
                "Channel tooth (Sears)",
                "Mesiodistal groove",
                "Protrusive free | Lateral limited"
            ],
            [
                "Scissor bite (Avery Brothers)",
                "Buccolingual grooves",
                "Lateral free | Protrusive limited"
            ]
        ]
    },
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
        "id": "comp_bms_vs_sensation",
        "title": "Burning Mouth Syndrome vs Burning Mouth Sensations",
        "table": [
            [
                "Burning mouth syndrome",
                "Healthy mucosa, normal findings",
                "Lasts at least 4-6 months | Counselling"
            ],
            [
                "Burning mouth sensations",
                "Inflamed mucosa",
                "Friction, infection, allergy | Remove the cause"
            ]
        ]
    },
    {
        "id": "comp_epulis_vs_polyp",
        "title": "Epulis Fissuratum vs Fibroepithelial Polyp",
        "table": [
            [
                "Epulis fissuratum",
                "Vestibule, along the border",
                "Folds with fissures | Correct the border, excise"
            ],
            [
                "Fibroepithelial polyp",
                "Palate, on a peduncle",
                "Lifts with a probe | Excise, reline or remake"
            ]
        ]
    },
    {
        "id": "comp_torus_palatinus_vs_mandibularis",
        "title": "Torus Palatinus vs Torus Mandibularis",
        "table": [
            [
                "Torus palatinus",
                "Midline of the palate",
                "Relieve if small | Remove for speech, seal, fulcrum, food trap"
            ],
            [
                "Torus mandibularis",
                "Lingual, premolar area",
                "Remove all | Sore spots, no border seal"
            ]
        ]
    },
    {
        "id": "comp_secondary_vs_graft_vestibuloplasty",
        "title": "Secondary Epithelialization vs Epithelial Graft",
        "table": [
            [
                "Secondary epithelialization",
                "Raw area left to heal",
                "50% relapse | Overcorrect"
            ],
            [
                "Epithelial graft",
                "Skin or mucosal graft",
                "Primary healing | Most successful"
            ]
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
    },
    {
        "id": "comp_sectional_vs_single_step_bm",
        "title": "Sectional vs Single-Step Border Moulding",
        "table": [
            ["Sectional", "Greenstick compound", "Many insertions | Best for beginners"],
            ["Single-step", "Putty / heavy body (TPR); polyether (TP2)", "One insertion | Errors do not propagate | Needs adhesive"]
        ]
    },
    {
        "id": "comp_conventional_vs_fluid_wax_pps",
        "title": "Conventional (Cast Scraping) vs Fluid Wax PPS (TP2)",
        "table": [
            ["Conventional", "After master cast poured", "Not physiological | Risk of overcompression"],
            ["Fluid wax", "After wash, before pouring", "Physiological | Difficult handling, more chair time"]
        ]
    },
    {
        "id": "comp_cast_indexing",
        "title": "Groove vs Notch vs Split Remounting Plate Indexing",
        "table": [
            ["Groove", "2 perpendicular V grooves 5 mm deep", "Works after trimming"],
            ["Notch", "3 V/C corner notches", "Lost if cast trimmed | Deep sulci"],
            ["Split plates", "Male + female + locking pin", "Precise, fast | Expensive, slower"]
        ]
    },
    {
        "id": "comp_temporary_vs_permanent_base",
        "title": "Temporary vs Permanent Record Base",
        "table": [
            ["Temporary", "Resin, shellac, wax, stabilized", "Discarded before processing | Quick, cheap"],
            ["Permanent", "Heat-cure, fluid resin, metal", "Becomes denture base | Rigid, costly, slower"]
        ]
    },
    {
        "id": "comp_low_vs_high_lip_line",
        "title": "Low Lip Line vs High Lip Line",
        "table": [
            ["Low lip line", "Upper lip at rest", "Vertical length of incisors"],
            ["High lip line", "Upper lip raised (smile)", "Display of teeth and gums"]
        ]
    },
    {
        "id": "comp_arbitrary_vs_kinematic_facebow",
        "title": "Arbitrary vs Kinematic Facebow",
        "table": [
            ["Arbitrary", "Average axis, within 5 mm", "Complete dentures | Semi-adjustable"],
            ["Kinematic", "True hinge axis by pure rotation", "Full mouth rehabilitation | Fully adjustable"]
        ]
    },
    {
        "id": "comp_increased_vs_decreased_vd",
        "title": "Increased vs Decreased Vertical Dimension",
        "table": [
            ["Increased", "Clicking, trauma, resorption, strained lips", "TP2 also lists cheek biting"],
            ["Decreased", "Angular cheilitis, nose near chin, inefficiency", "TPR lists cheek biting here"]
        ]
    },
    {
        "id": "comp_cr_vs_co",
        "title": "Centric Relation vs Centric Occlusion",
        "table": [
            ["Centric relation", "Bone-to-bone, independent of teeth", "Reference position, repeatable"],
            ["Centric occlusion", "Tooth-to-tooth in CR", "Must coincide with CR in dentures"]
        ]
    },
    {
        "id": "comp_intraoral_vs_extraoral_tracer",
        "title": "Intraoral vs Extraoral Gothic Arch Tracer",
        "table": [
            ["Intraoral (Coble)", "Hidden, small tracing", "No lip or cheek interference"],
            ["Extraoral (Hight)", "Visible, larger tracing", "Lips and cheeks may interfere"]
        ]
    },
    {
        "id": "comp_arcon_vs_nonarcon",
        "title": "Arcon vs Nonarcon Articulator",
        "table": [
            ["Arcon", "Condylar element on lower member, guidance on upper", "Like the TMJ | Hanau Wide Vue, Whip-Mix"],
            ["Nonarcon", "Condylar element on upper member, guidance on lower", "Reverse of the TMJ | Dentatus, Hanau H"]
        ]
    },
    {
        "id": "comp_mean_value_vs_semiadjustable",
        "title": "Mean Value vs Semi-adjustable Articulator",
        "table": [
            ["Mean value", "Fixed average values, no facebow", "Centric balance only"],
            ["Semi-adjustable", "Facebow, protrusive and some lateral records", "Eccentric balance"]
        ]
    },
    {
        "id": "comp_stereographic_vs_pantographic",
        "title": "Stereographic vs Pantographic Recording",
        "table": [
            ["Stereographic", "Movement engraved in resin by studs", "Class IVA | TMJ articulator"],
            ["Pantographic", "Movement traced graphically by six styli", "Class IVB | Stuart gnathoscope (TP2)"]
        ]
    },
    {
        "id": "comp_natural_vs_denture_occlusion",
        "title": "Natural vs Complete Denture Occlusion",
        "table": [
            ["Natural", "Teeth act individually, proprioception present", "Chewing centre: second molar"],
            ["Complete denture", "Teeth act as one unit on a moving base", "Chewing centre: second premolar and first molar"]
        ]
    },
    {
        "id": "comp_condylar_vs_incisal_guidance",
        "title": "Condylar vs Incisal Guidance",
        "table": [
            ["Condylar guidance", "Recorded from the patient, cannot be changed", "Farther from the teeth, less influence (TP2)"],
            ["Incisal guidance", "Set by the dentist at try-in", "Closer to the teeth, more influence (TP2)"]
        ]
    },
    {
        "id": "comp_monoplane_vs_lingualized",
        "title": "Monoplane vs Lingualized Occlusion",
        "table": [
            ["Monoplane", "Nonanatomic teeth in both arches", "For difficult ridges and records | Poor appearance"],
            ["Lingualized", "Upper anatomic, lower nonanatomic", "Needs fair ridges and records | Natural premolars"]
        ]
    },
    {
        "id": "comp_wilson_vs_reverse_curve",
        "title": "Curve of Wilson vs Reverse Curve (TPR)",
        "table": [
            ["Wilson", "Convex downwards", "Used to arrange molars"],
            ["Reverse, anti-Monson", "Convex upwards", "Used to arrange first premolars"]
        ]
    },
    {
        "id": "comp_resin_vs_porcelain",
        "title": "Resin vs Porcelain Teeth",
        "table": [
            ["Resin", "Chemical bond, easy to grind, wears and stains", "Safe against natural teeth | Difficult to rebase"],
            ["Porcelain", "Mechanical retention, wear and stain resistant", "Abrades opposing teeth | Easy to rebase"]
        ]
    },
    {
        "id": "comp_anatomic_vs_nonanatomic",
        "title": "Anatomic vs Nonanatomic Teeth",
        "table": [
            ["Anatomic", "33 deg cusps, aesthetic, efficient", "More horizontal force | Balance lost on settling"],
            ["Nonanatomic", "0 deg, less horizontal force", "Poor looks | For poor ridges and malrelated jaws"]
        ]
    },
    {
        "id": "comp_female_vs_male_teeth",
        "title": "Female vs Male Anterior Teeth",
        "table": [
            ["Female", "Ovoid, rounded, follows the lower lip", "Laterals rotated forward | Mesial third of canine shows"],
            ["Male", "Square, angular, laterals above the plane", "Laterals tucked behind centrals | Canine prominent"]
        ]
    },
    {
        "id": "comp_soft_vs_hard_lateral",
        "title": "Soft vs Hard Lateral Incisor",
        "table": [
            ["Soft lateral", "Mesiolabial rotation, looks narrower", "Female or delicate | Larger embrasures"],
            ["Hard lateral", "Mesiolingual rotation, looks wider", "Male or vigorous | Central distal angle prominent"]
        ]
    },
    {
        "id": "comp_class2_vs_class3_arrangement",
        "title": "Class II vs Class III Arrangement",
        "table": [
            ["Class II", "Overjet 5-6 mm, overbite 2 mm", "One mandibular premolar left out | Lower ridge short"],
            ["Class III", "Overjet and overbite 0-1 mm", "One maxillary premolar trimmed or removed | Upper ridge short"]
        ]
    },
    {
        "id": "comp_groove_vs_buccal_ridge",
        "title": "Aligned Groove vs Aligned Buccal Ridge Concept",
        "table": [
            ["Occlusal groove", "Central grooves in line with the canine", "Straight to the midpoint of the rim | TP2"],
            ["Buccal ridge", "Buccal ridges in line, grooves lingual to the canine", "Slight medial curve at first molar | TP2"]
        ]
    },
    {
        "id": "comp_tongue_space_vs_lingual_overextension",
        "title": "Lack of Tongue Space vs Lingual Overextension",
        "table": [
            ["Lack of tongue space", "Denture moves at once when the tongue rises", "Teeth lingual, broad or tilted | Reset teeth"],
            ["Lingual overextension", "Denture moves after the tongue rises some distance", "Flange too long | Trim the border"]
        ]
    },
    {
        "id": "comp_mylar_vs_wax_knife",
        "title": "Mylar Strip vs Wax Knife Test",
        "table": [
            ["Mylar strip", "Molar then premolar region, both sides", "Compares contact pressure | Similar force is normal"],
            ["Wax knife", "Wedged between the incisors", "Movement means heavy molar contact | Correct the contact"]
        ]
    },
    {
        "id": "comp_two_vs_three_pour",
        "title": "Two-Pour vs Three-Pour Flasking",
        "table": [
            ["Two-pour", "Body filled in a single pour", "Harder to deflask | Fewer steps"],
            ["Three-pour", "Second pour to the occlusal surfaces, third to the lid", "Easier to deflask | Recommended"]
        ]
    },
    {
        "id": "comp_long_vs_short_cure",
        "title": "Long vs Short Curing Cycle",
        "table": [
            ["Long cycle", "70 degrees C for 9 hours (TP2: 60-70)", "No terminal boil described | Slow"],
            ["Short cycle", "74 degrees C for 2 hours, then 100 for 1 hour (TP2: 65 for 90 min, boil 1 hour)", "Boil cures thin portions | Faster"]
        ]
    },
    {
        "id": "comp_edge_vs_overlap_grinding",
        "title": "Edge-to-Edge vs Excess Overlap Correction",
        "table": [
            ["Edge to edge", "Outer inclines of the functional cusps", "Upper cusps move buccally, lower lingually | Height kept"],
            ["Excess overlap", "Inner inclines of the functional cusps", "Palatal cusp narrows, lower buccal cusp moves buccally | Fossae widen"]
        ]
    },
    {
        "id": "comp_lab_vs_clinical_remount",
        "title": "Laboratory vs Clinical Remounting",
        "table": [
            ["Laboratory", "After processing, on index keys", "Corrects processing error | Original mounting"],
            ["Clinical", "At insertion, with a new check record", "Corrects remaining errors | Remount casts if needed"]
        ]
    },
    {
        "id": "comp_labial_vs_buccal_frenum_relief",
        "title": "Labial vs Buccal Frenal Relief",
        "table": [
            ["Labial frenum", "Thin, sensitive to compression", "Deep notch | Midline"],
            ["Buccal frenum", "Compressible, often multiple", "Shallow notch | Active muscle fibres"]
        ]
    },
    {
        "id": "comp_powder_vs_cream_adhesive",
        "title": "Powder vs Cream Adhesive",
        "table": [
            ["Powder", "Moist denture, thin even coat", "Quick and clean | Shorter effect"],
            ["Cream", "Dry denture, 1 cm beads", "Stronger and longer lasting | Messier"]
        ]
    },
    {
        "id": "comp_retentive_vs_displacing",
        "title": "Decreased Retentive vs Increased Displacing Forces",
        "table": [
            [
                "Decreased retention",
                "Short borders, air, xerostomia, poor control",
                "Add material or reline | TP2: decreased retention"
            ],
            [
                "Increased displacement",
                "Long borders, poor fit, occlusal faults",
                "Trim or grind | TP2: decreased stability"
            ]
        ]
    },
    {
        "id": "comp_ulcer_labial_vs_lingual",
        "title": "Labial vs Lingual Ulcer, Lower Anterior Ridge",
        "table": [
            [
                "Labial ulcer",
                "Insufficient incisal overjet",
                "Trim the lower anterior teeth labially | Incisive papilla also sore"
            ],
            [
                "Lingual ulcer",
                "CR and MIP do not coincide",
                "Selective grinding | Slide on closing"
            ]
        ]
    },
    {
        "id": "comp_cheek_vs_tongue_biting",
        "title": "Cheek Biting vs Tongue Biting",
        "table": [
            [
                "Cheek biting",
                "Small posterior overjet or low vertical height",
                "Round or reset the buccal cusps | Lip: correct the lower incisors"
            ],
            [
                "Tongue biting",
                "Teeth lingual to the lower ridge",
                "Remove the lower lingual cusps | Or reset the teeth"
            ]
        ]
    },
    {
        "id": "comp_reline_vs_rebase",
        "title": "Relining vs Rebasing",
        "table": [
            [
                "Relining",
                "Minimal to moderate change",
                "Thin layer added | Old base stays"
            ],
            [
                "Rebasing",
                "Extensive change",
                "Entire base replaced | Teeth and 2 mm of resin stay"
            ]
        ]
    },
    {
        "id": "comp_conditioner_vs_liner",
        "title": "Tissue Conditioner vs Permanent Soft Liner",
        "table": [
            [
                "Tissue conditioner",
                "Plasticized acrylic, gels in the mouth",
                "Treats soreness | Changed every 3-4 days"
            ],
            [
                "Permanent soft liner",
                "Silicone, heat processed",
                "Prevents soreness | 6 months to 5 years"
            ]
        ]
    },
    {
        "id": "comp_open_vs_closed_reline",
        "title": "Open-Mouth vs Closed-Mouth Reline",
        "table": [
            [
                "Open-mouth",
                "Tissue stops, 1 mm trim, no closure",
                "New CR record after | Height may rise, denture may move forward"
            ],
            [
                "Closed-mouth",
                "1-2 mm trim, closes in centric",
                "Quicker | Centric errors give pressure points"
            ]
        ]
    },
    {
        "id": "comp_hooper_vs_jectron",
        "title": "Hooper's Duplicator vs Jectron Jig",
        "table": [
            [
                "Hooper's duplicator",
                "Two triangular parts",
                "Three pillars | One at each corner"
            ],
            [
                "Jectron jig",
                "Same function",
                "Two pillars | Keeps the occlusomucosal relation"
            ]
        ]
    },
    {
        "id": "comp_chewin_vs_articulator",
        "title": "Functional Chew-in vs Articulator Equilibration",
        "table": [
            [
                "Functional chew-in",
                "Most accurate",
                "Stable base and good control | Stansbury, Vig, Sharry, Rudd"
            ],
            [
                "Articulator equilibration",
                "Most commonly used",
                "Unstable base, poor control | Eccentric records"
            ]
        ]
    },
    {
        "id": "comp_yurkstas_vs_bruce",
        "title": "Yurkstas vs Bruce Template",
        "table": [
            [
                "Yurkstas",
                "U-shaped metal, ready made shape",
                "Finds the high cusps | Cast then marked"
            ],
            [
                "Bruce",
                "Acrylic, made on the altered cast",
                "Checks the reduction | Grind until it seats"
            ]
        ]
    },
    {
        "id": "comp_combination_seq1_vs_seq2",
        "title": "Combination Syndrome: Sequence 1 vs Sequence 2",
        "table": [
            [
                "Sequence 1",
                "Starts in the anterior maxilla",
                "Load on the lower anteriors | Proprioception"
            ],
            [
                "Sequence 2 (Craddock)",
                "Starts in the posterior mandible",
                "Distal extension ridge resorbs | Same cycle follows"
            ]
        ]
    },
    {
        "id": "comp_conventional_vs_interim_immediate",
        "title": "Conventional vs Interim Immediate Denture",
        "table": [
            [
                "Conventional",
                "Anterior teeth remain",
                "Relined | One denture, costs less"
            ],
            [
                "Interim",
                "All teeth extracted together",
                "Replaced | Two dentures, costs more"
            ]
        ]
    },
    {
        "id": "comp_single_vs_dual_impression",
        "title": "Single vs Dual Impression for Immediate Dentures",
        "table": [
            [
                "Single",
                "Tray covers teeth and ridges",
                "Medium body elastomer | Entire border moulded"
            ],
            [
                "Dual",
                "Tray covers the edentulous area",
                "ZOE or elastomer, then alginate | Pick-up"
            ]
        ]
    },
    {
        "id": "comp_same_vs_new_arrangement",
        "title": "Copying vs Changing the Anterior Arrangement",
        "table": [
            [
                "Copy",
                "Alternate teeth cut",
                "One at a time | Neighbours guide the position"
            ],
            [
                "Change",
                "Cast made edentulous",
                "Teeth set freely | Natural position ignored"
            ]
        ]
    },
    {
        "id": "comp_rpd_acrylic_vs_cast",
        "title": "Acrylic vs Cast Partial Denture",
        "table": [
            [
                "Acrylic",
                "Tissue supported, wrought clasps",
                "Temporary | Gum stripper"
            ],
            [
                "Cast",
                "Metal framework, cast clasps",
                "Definitive | Teeth share the load"
            ]
        ]
    },
    {
        "id": "comp_rpd_vs_fpd",
        "title": "Removable vs Fixed Partial Denture",
        "table": [
            [
                "Removable",
                "Teeth and ridge support",
                "Free end, long span | Cross-arch stability"
            ],
            [
                "Fixed",
                "Abutment teeth only",
                "First choice if favourable | Limited lateral stability"
            ]
        ]
    },
    {
        "id": "comp_rpd_master_vs_refractory",
        "title": "Master Cast vs Refractory Cast",
        "table": [
            [
                "Master",
                "Dental stone",
                "Blockout, fitting | From the final impression"
            ],
            [
                "Refractory",
                "Investment material",
                "Waxing, casting | From an agar mould"
            ]
        ]
    },
    {
        "id": "comp_rpd_direct_vs_indirect_retainer",
        "title": "Direct vs Indirect Retainer",
        "table": [
            [
                "Direct",
                "Clasp or attachment on the abutment",
                "Stops lifting | Most critical part"
            ],
            [
                "Indirect",
                "Opposite side of the fulcrum line",
                "Stops rotation | Must in distal extension"
            ]
        ]
    },
    {
        "id": "comp_class4e_vs_4o",
        "title": "Class IV(E) vs Class IV(O) Supraerupted Tooth",
        "table": [
            [
                "IV(E)",
                "Desirable for support only",
                "Endodontic therapy | Overdenture abutment"
            ],
            [
                "IV(O)",
                "Essential for bracing, retention, support",
                "Surgery or surgical orthodontics | Repositioned"
            ]
        ]
    },
    {
        "id": "comp_anterior_vs_posterior_loss",
        "title": "Anterior vs Posterior Tooth Loss",
        "table": [
            [
                "Anterior",
                "Lip support and speech lost",
                "s, sh, f, v | Main aesthetic complaint"
            ],
            [
                "Posterior",
                "Chewing and height lost",
                "Molars matter most | Occlusal plane defect"
            ]
        ]
    },
    {
        "id": "comp_kennedy1_vs_2",
        "title": "Kennedy Class I vs Class II",
        "table": [
            [
                "Class I",
                "Free end on both sides",
                "Most common | Swenson Class II"
            ],
            [
                "Class II",
                "Free end on one side",
                "Tooth-tissue support | Swenson Class I"
            ]
        ]
    },
    {
        "id": "comp_applegate5_vs_6",
        "title": "Applegate Class V vs Class VI",
        "table": [
            [
                "Class V",
                "Anterior abutment unsuitable",
                "Bilateral design | Long space"
            ],
            [
                "Class VI",
                "Both abutments strong",
                "Fully tooth borne | Young adult"
            ]
        ]
    },
    {
        "id": "comp_kennedy_vs_acp",
        "title": "Kennedy vs ACP Classification",
        "table": [
            [
                "Kennedy",
                "Location of spaces, 1923",
                "Simple | Abutments not assessed"
            ],
            [
                "ACP",
                "Diagnostic findings, 2002",
                "Abutments, ridge, occlusion | Shows complexity"
            ]
        ]
    },
    {
        "id": "comp_cummer_vs_kennedy",
        "title": "Cummer vs Kennedy",
        "table": [
            [
                "Cummer",
                "Position of direct retainers, 1920",
                "First system | Classifies the denture"
            ],
            [
                "Kennedy",
                "Position of spaces, 1923",
                "Most used | Classifies the arch"
            ]
        ]
    },
    {
        "id": "comp_strap_vs_palatal_bar",
        "title": "Palatal Strap vs Palatal Bar",
        "table": [
            [
                "Palatal strap",
                "Wide and thin, 8 mm",
                "Three planes | Class II and III"
            ],
            [
                "Palatal bar",
                "Narrow half oval",
                "Bulky | Interim or short Class III"
            ]
        ]
    },
    {
        "id": "comp_lingual_bar_vs_plate",
        "title": "Lingual Bar vs Lingual Plate",
        "table": [
            [
                "Lingual bar",
                "Needs 8 mm of height",
                "No tooth contact | Not with tori"
            ],
            [
                "Lingual plate",
                "Used when space is short",
                "Most rigid | Decalcification"
            ]
        ]
    },
    {
        "id": "comp_horseshoe_open_vs_closed",
        "title": "Horseshoe vs Closed Horseshoe",
        "table": [
            [
                "Horseshoe",
                "Open behind",
                "Class IV | Flexes"
            ],
            [
                "Closed horseshoe",
                "Posterior strap added",
                "Class I and II with anterior loss | Rigid"
            ]
        ]
    },
    {
        "id": "comp_lattice_vs_bead",
        "title": "Latticework vs Bead Type",
        "table": [
            [
                "Latticework",
                "Relief, acrylic all round",
                "Strongest | Easy to reline"
            ],
            [
                "Bead, wire or nail head",
                "Metal on the ridge",
                "Weakest | Cannot be relined"
            ]
        ]
    },
    {
        "id": "comp_internal_vs_external_finish",
        "title": "Internal vs External Finish Line",
        "table": [
            [
                "Internal",
                "Tissue surface",
                "From relief wax | Absent in bead type"
            ],
            [
                "External",
                "Polished surface",
                "Less than 90 degrees | Always present"
            ]
        ]
    },
    {
        "id": "comp_lingual_vs_incisal_rest",
        "title": "Lingual vs Incisal Rest",
        "table": [
            [
                "Lingual rest",
                "Low on the tooth",
                "Maxillary canine | Aesthetic"
            ],
            [
                "Incisal rest",
                "High on the tooth",
                "Mandibular canine | Tips the tooth"
            ]
        ]
    },
    {
        "id": "comp_ch21_retentive_vs_reciprocal",
        "title": "Retentive vs Reciprocal Arm",
        "table": [
            [
                "Retentive arm",
                "Tip below the height of contour",
                "Flexible terminal | Tapered"
            ],
            [
                "Reciprocal arm",
                "Above the height of contour",
                "Rigid | Touches first"
            ]
        ]
    },
    {
        "id": "comp_ch21_cast_vs_wrought",
        "title": "Cast vs Wrought Clasp",
        "table": [
            [
                "Cast",
                "Half round, one plane",
                "0.010 chrome, 0.015 gold | Stable"
            ],
            [
                "Wrought",
                "Round, all planes",
                "0.020 inch | Easy to adjust"
            ]
        ]
    },
    {
        "id": "comp_ch21_circumferential_vs_bar",
        "title": "Circumferential vs Bar Clasp",
        "table": [
            [
                "Circumferential",
                "Occlusal approach",
                "Pull type | More stable"
            ],
            [
                "Bar",
                "Gingival approach",
                "Push type | More aesthetic"
            ]
        ]
    },
    {
        "id": "comp_ch21_simple_vs_reverse_circlet",
        "title": "Simple vs Reverse Circlet",
        "table": [
            [
                "Simple circlet",
                "Undercut away from the space",
                "Class III | Versatile"
            ],
            [
                "Reverse circlet",
                "Undercut next to the space",
                "Distal extension | Needs extra rest"
            ]
        ]
    },
    {
        "id": "comp_ch21_multiple_vs_embrasure",
        "title": "Multiple Circlet vs Embrasure",
        "table": [
            [
                "Multiple circlet",
                "Joined at the reciprocal arms",
                "Weak abutment | Shares retention"
            ],
            [
                "Embrasure",
                "Joined at the body",
                "No space | Cross-arch support"
            ]
        ]
    },
    {
        "id": "comp_ch21_direct_vs_indirect_retainer",
        "title": "Direct vs Indirect Retainer",
        "table": [
            [
                "Direct",
                "Undercut or friction",
                "Prevents displacement | Every denture"
            ],
            [
                "Indirect",
                "Lever action",
                "Prevents rotation | Distal extension"
            ]
        ]
    },
    {
        "id": "comp_ch21_acrylic_vs_metal_base",
        "title": "Acrylic vs Metal Base",
        "table": [
            [
                "Acrylic on framework",
                "Can be relined",
                "Distal extension | Needs bulk"
            ],
            [
                "Metal",
                "Hard to reline",
                "Tooth-supported | Thin and permanent"
            ]
        ]
    },
    {
        "id": "comp_ch21_tube_tooth_vs_facing",
        "title": "Tube Tooth vs Facing",
        "table": [
            [
                "Tube tooth",
                "Channel on a cast post",
                "Single premolar | Better aesthetics"
            ],
            [
                "Facing",
                "Cemented to a metal backing",
                "Anterior deep bite | Strongest"
            ]
        ]
    },
    {
        "id": "comp_ch22_clinical_vs_derived",
        "title": "Clinical vs Derived Diagnosis",
        "table": [
            [
                "Clinical",
                "Examines the patient",
                "Personality, clinical, radiographs | Probe and tester"
            ],
            [
                "Derived",
                "Analyses collected data",
                "Diagnostic cast | Surveyor and articulator"
            ]
        ]
    },
    {
        "id": "comp_ch22_maxillary_vs_mandibular_cast",
        "title": "Maxillary vs Mandibular Dentulous Cast",
        "table": [
            [
                "Maxillary",
                "Seven sides",
                "Two front surfaces | 10 mm at the palate"
            ],
            [
                "Mandibular",
                "Six sides",
                "One front curve | 10 mm at the lingual sulcus"
            ]
        ]
    },
    {
        "id": "comp_ch22_diagnostic_vs_primary_cast",
        "title": "Diagnostic vs Primary Cast",
        "table": [
            [
                "Diagnostic",
                "Before the plan",
                "Diagnosis, mock surgery | Dental stone"
            ],
            [
                "Primary",
                "After preprosthetic preparation",
                "Design of the RPD | Dental plaster"
            ]
        ]
    },
    {
        "id": "comp_ch23_ney_vs_jelenko",
        "title": "Ney vs Jelenko Surveyor",
        "table": [
            [
                "Ney",
                "Fixed horizontal arm",
                "Passive surveying arm | Circular marker"
            ],
            [
                "Jelenko (Wills)",
                "Swivelling horizontal arm",
                "Spring loaded | Triangular marker"
            ]
        ]
    },
    {
        "id": "comp_ch23_rod_vs_carbon",
        "title": "Analysing Rod vs Carbon Marker",
        "table": [
            [
                "Analysing rod",
                "First tool",
                "Finds undercuts | Leaves no mark"
            ],
            [
                "Carbon marker",
                "Used after the tilt is fixed",
                "Draws the survey line | May smudge"
            ]
        ]
    },
    {
        "id": "comp_ch23_tissue_vs_art",
        "title": "Tissue Surface vs Art Portion Indexing",
        "table": [
            [
                "Tissue surface",
                "Three marks in one plane",
                "Undercut gauge | Outside the design"
            ],
            [
                "Art portion",
                "Three lines on the base",
                "Analysing rod | Parallel to the blade"
            ]
        ]
    },
    {
        "id": "comp_ch23_single_vs_multiple_paths",
        "title": "Single vs Multiple Paths of Insertion",
        "table": [
            [
                "Single",
                "Guide planes at both ends",
                "Class III, II with modification, usually IV"
            ],
            [
                "Multiple",
                "One end is open",
                "Class I | Add lingual guide planes"
            ]
        ]
    },
    {
        "id": "comp_ch23_guide_plane_vs_proximal_plate",
        "title": "Guiding Plane vs Proximal Plate",
        "table": [
            [
                "Guiding plane",
                "On the tooth",
                "Flat | 2-3 mm high"
            ],
            [
                "Proximal plate",
                "On the denture",
                "Clasp body or minor connector"
            ]
        ]
    },
    {
        "id": "comp_ch23_high_vs_low_line",
        "title": "High vs Low Survey Line",
        "table": [
            [
                "High",
                "Occlusal third in both zones",
                "Deep undercut | Wrought wire or ring clasp"
            ],
            [
                "Low",
                "Gingival third in both zones",
                "Near the gingiva | Reciprocal arm"
            ]
        ]
    },
    {
        "id": "comp_ch23_near_vs_far_zone",
        "title": "Near Zone vs Far Zone",
        "table": [
            [
                "Near zone",
                "Next to the edentulous space",
                "High in a diagonal line"
            ],
            [
                "Far zone",
                "Next to the adjacent tooth",
                "Low in a diagonal line"
            ]
        ]
    },
    {
        "id": "comp_ch23_blockout_vs_relief",
        "title": "Block Out vs Relief",
        "table": [
            [
                "Block out",
                "Fills undesirable undercuts",
                "Parallel, arbitrary, shaped"
            ],
            [
                "Relief",
                "Removes pressure or makes space",
                "Under mesh, lingual bar, thin mucosa"
            ]
        ]
    },
    {
        "id": "comp_ch24_class1_vs_class2_lever",
        "title": "Class I vs Class II Lever",
        "table": [
            [
                "Class I",
                "Fulcrum in the middle",
                "Distal extension denture"
            ],
            [
                "Class II",
                "Resistance in the middle",
                "Indirect retention"
            ]
        ]
    },
    {
        "id": "comp_ch24_horizontal_vs_sagittal",
        "title": "Horizontal vs Sagittal Fulcrum Line",
        "table": [
            [
                "Horizontal",
                "Joins the two main rests",
                "Greatest movement | Hard to control"
            ],
            [
                "Sagittal",
                "Along one ridge crest",
                "Rocking | Easier to control"
            ]
        ]
    },
    {
        "id": "comp_ch24_flexible_vs_rigid_clasp",
        "title": "Flexible vs Rigid Clasp",
        "table": [
            [
                "Flexible",
                "Spares the abutment",
                "Loads the ridge | Poor horizontal stability"
            ],
            [
                "Rigid",
                "Stresses the abutment",
                "For sound teeth"
            ]
        ]
    },
    {
        "id": "comp_ch24_quadrilateral_vs_bilateral",
        "title": "Quadrilateral vs Bilateral Clasping",
        "table": [
            [
                "Quadrilateral",
                "Class III, four clasps",
                "Leverage neutralized"
            ],
            [
                "Bilateral",
                "Class I, two clasps",
                "Little control"
            ]
        ]
    },
    {
        "id": "comp_ch24_direct_vs_indirect_retention",
        "title": "Direct vs Indirect Retention",
        "table": [
            [
                "Direct",
                "Clasp in an undercut",
                "Resists displacement"
            ],
            [
                "Indirect",
                "Rest beyond the fulcrum line",
                "Resists rotation | Assists the direct retainer"
            ]
        ]
    },
    {
        "id": "comp_ch24_fixed_vs_removable_splint",
        "title": "Fixed vs Removable Splinting",
        "table": [
            [
                "Fixed",
                "Joined crowns",
                "Better prognosis"
            ],
            [
                "Removable",
                "Many clasps and rests",
                "Compromise | Cross-arch stabilization"
            ]
        ]
    },
    {
        "id": "comp_ch24_equalization_vs_broad",
        "title": "Stress Equalization vs Broad Stress Distribution",
        "table": [
            [
                "Stress equalization",
                "Movable joint",
                "Ridge resorption | Few advocates"
            ],
            [
                "Broad stress",
                "More rests and coverage",
                "Bulky | Most widely used"
            ]
        ]
    },
    {
        "id": "comp_ch25_preprosthetic_vs_prosthetic",
        "title": "Preprosthetic vs Prosthetic Mouth Preparation",
        "table": [
            [
                "Preprosthetic",
                "Phase II",
                "Removes hindrances | Tori, freni"
            ],
            [
                "Prosthetic",
                "Phase V",
                "Rest seats, guiding planes"
            ]
        ]
    },
    {
        "id": "comp_ch25_onlay_vs_crown",
        "title": "Onlay vs Crown for the Occlusal Plane",
        "table": [
            [
                "Onlay",
                "Occlusal surface only",
                "Conservative | Less retentive"
            ],
            [
                "Crown",
                "All surfaces",
                "Changes contour and undercut"
            ]
        ]
    },
    {
        "id": "comp_ch25_plane_ts_vs_de",
        "title": "Guiding Plane: Tooth-Supported vs Distal Extension",
        "table": [
            [
                "Tooth supported",
                "2 to 4 mm",
                "Resists rotation"
            ],
            [
                "Distal extension",
                "1.5 to 2 mm",
                "Allows slight rotation"
            ]
        ]
    },
    {
        "id": "comp_ch25_dimple_vs_pit",
        "title": "Dimple vs Pit",
        "table": [
            [
                "Dimple",
                "Gentle, 4 x 2 mm",
                "0.010 inch | Correct"
            ],
            [
                "Pit",
                "Steep hole",
                "Wrong"
            ]
        ]
    },
    {
        "id": "comp_ch25_enamel_vs_amalgam_seat",
        "title": "Rest Seat: Enamel vs Amalgam",
        "table": [
            [
                "Enamel",
                "Small round diamond",
                "Polish and fluoride"
            ],
            [
                "Amalgam",
                "No. 4 round bur",
                "Flows under pressure | Least preferred"
            ]
        ]
    },
    {
        "id": "comp_ch25_cingulum_vs_incisal_seat",
        "title": "Cingulum vs Incisal Seat Preparation",
        "table": [
            [
                "Cingulum",
                "Half moon",
                "Enamel or casting"
            ],
            [
                "Incisal",
                "Notch, 1.5 to 2 mm deep",
                "Enamel only"
            ]
        ]
    },
    {
        "id": "comp_ch26_anatomic_vs_functional",
        "title": "Anatomic vs Functional Impression",
        "table": [
            [
                "Anatomic",
                "Ridge at rest",
                "Class III, most class IV"
            ],
            [
                "Functional",
                "Ridge compressed",
                "Lower class I and II | Long-span class IV"
            ]
        ]
    },
    {
        "id": "comp_ch26_mclean_vs_hindels",
        "title": "McLean vs Hindels Technique",
        "table": [
            [
                "McLean",
                "First impression functional",
                "Finger force through alginate"
            ],
            [
                "Hindels",
                "First impression anatomic",
                "Direct force through holes"
            ]
        ]
    },
    {
        "id": "comp_ch26_reline_vs_fluid_wax",
        "title": "Functional Reline vs Fluid Wax",
        "table": [
            [
                "Functional reline",
                "Framework used directly",
                "Green stick and wash"
            ],
            [
                "Fluid wax",
                "Framework made into a tray",
                "Iowa or Korrecta wax"
            ]
        ]
    },
    {
        "id": "comp_ch26_physiologic_vs_selective",
        "title": "Physiologic vs Selective Pressure",
        "table": [
            [
                "Physiologic",
                "Generalized compression",
                "Crest also loaded"
            ],
            [
                "Selective pressure",
                "Buccal shelf loaded",
                "Crest relieved 1 mm"
            ]
        ]
    },
    {
        "id": "comp_ch26_pickup_vs_altered_cast",
        "title": "Pick-up vs Altered Cast",
        "table": [
            [
                "Pick-up",
                "Impressions joined in the mouth",
                "Framework made later"
            ],
            [
                "Altered cast",
                "Joined on the cut master cast",
                "Framework made first"
            ]
        ]
    },
    {
        "id": "comp_ch27_master_vs_refractory",
        "title": "Master Cast vs Refractory Cast",
        "table": [
            [
                "Master cast",
                "Dental stone",
                "Undercuts filled with wax"
            ],
            [
                "Refractory cast",
                "Investment",
                "Undercuts absent | Relief raised"
            ]
        ]
    },
    {
        "id": "comp_ch27_gypsum_vs_phosphate",
        "title": "Gypsum- vs Phosphate-Bonded Investment",
        "table": [
            [
                "Gypsum-bonded",
                "Type IV gold",
                "Low heat"
            ],
            [
                "Phosphate-bonded",
                "Chrome-cobalt, base metals",
                "High heat"
            ]
        ]
    },
    {
        "id": "comp_ch27_single_vs_multiple_sprue",
        "title": "Single vs Multiple Sprues",
        "table": [
            [
                "Single",
                "Palatal plate",
                "Extra long ring"
            ],
            [
                "Multiple",
                "Most frameworks",
                "Main and auxiliary sprues"
            ]
        ]
    },
    {
        "id": "comp_ch27_induction_vs_flame",
        "title": "Induction vs Flame Casting",
        "table": [
            [
                "Induction",
                "Electric coil",
                "Safe | Expensive"
            ],
            [
                "Flame",
                "Torch",
                "Open flame | Flux"
            ]
        ]
    },
    {
        "id": "comp_ch27_fgp_vs_static",
        "title": "Functionally Generated Path vs Static Record",
        "table": [
            [
                "Functional path",
                "All movements in wax",
                "0.5 to 0.75 mm high rim"
            ],
            [
                "Static",
                "One position in paste",
                "Rim just out of contact"
            ]
        ]
    },
    {
        "id": "comp_ch27_upper_vs_lower_class1",
        "title": "Occlusion: Upper vs Lower Class I",
        "table": [
            [
                "Upper class I",
                "Working and balancing",
                "Both together"
            ],
            [
                "Lower class I",
                "Working side",
                "Natural and artificial teeth"
            ]
        ]
    },
    {
        "id": "comp_ch28_bullseye_vs_solid",
        "title": "Bull's Eye vs Solid Mark",
        "table": [
            [
                "Bull's eye",
                "Small ring",
                "Interference"
            ],
            [
                "Solid",
                "Paper's colour",
                "Normal contact"
            ]
        ]
    },
    {
        "id": "comp_ch28_139_vs_200",
        "title": "Plier No. 139 vs No. 200",
        "table": [
            [
                "No. 139",
                "Round and triangular beaks",
                "Wrought and cast clasps"
            ],
            [
                "No. 200",
                "Three beaks",
                "T finger | Rarely"
            ]
        ]
    },
    {
        "id": "comp_ch28_cheek_vs_tongue",
        "title": "Cheek Biting vs Tongue Biting",
        "table": [
            [
                "Cheek",
                "Teeth too facial",
                "Round lower buccal cusps"
            ],
            [
                "Tongue",
                "Teeth too lingual",
                "Recontour lingual surfaces"
            ]
        ]
    },
    {
        "id": "comp_ch28_over_vs_under",
        "title": "Overextended vs Underextended Flange",
        "table": [
            [
                "Overextended",
                "Ulcer | Gagging",
                "Trim"
            ],
            [
                "Underextended",
                "Food packs",
                "Add resin"
            ]
        ]
    },
    {
        "id": "comp_ch29_lab_vs_chairside",
        "title": "Laboratory vs Chairside Reline",
        "table": [
            [
                "Laboratory",
                "Heat cure resin",
                "Better quality"
            ],
            [
                "Chairside",
                "Autopolymerizing",
                "Porous | Temporary"
            ]
        ]
    },
    {
        "id": "comp_ch29_reline_vs_rebase",
        "title": "Relining vs Rebasing of an RPD",
        "table": [
            [
                "Relining",
                "Tissue surface",
                "Base is sound"
            ],
            [
                "Rebasing",
                "Whole base",
                "Short, fractured or stained"
            ]
        ]
    },
    {
        "id": "comp_ch29_rebase_vs_reconstruct",
        "title": "Rebasing vs Reconstruction",
        "table": [
            [
                "Rebasing",
                "Teeth kept",
                "Border moulding"
            ],
            [
                "Reconstruction",
                "Teeth replaced",
                "Framework picked up in alginate"
            ]
        ]
    },
    {
        "id": "comp_ch29_simple_vs_complex",
        "title": "Simple vs Complex Repair",
        "table": [
            [
                "Simple",
                "No impression",
                "Base and teeth"
            ],
            [
                "Complex",
                "Impression and cast",
                "Metal parts"
            ]
        ]
    },
    {
        "id": "comp_ch30_interim_vs_transitional",
        "title": "Interim vs Transitional Denture",
        "table": [
            [
                "Interim",
                "Waits for treatment",
                "Teeth not added"
            ],
            [
                "Transitional",
                "Teeth are being lost",
                "Teeth added in stages"
            ]
        ]
    },
    {
        "id": "comp_ch30_definitive_vs_temporary_immediate",
        "title": "Definitive vs Temporary Immediate Denture",
        "table": [
            [
                "Definitive",
                "Cast metal",
                "Rare"
            ],
            [
                "Temporary",
                "Acrylic",
                "Common | Relined"
            ]
        ]
    },
    {
        "id": "comp_ch30_guide_plane_vs_swing_lock",
        "title": "Guide Plane vs Swing-Lock Denture",
        "table": [
            [
                "Guide plane",
                "Rests and clasps",
                "Two retentive clasps per side"
            ],
            [
                "Swing-lock",
                "Hinged labial bar",
                "Few or mobile teeth"
            ]
        ]
    },
    {
        "id": "comp_ch30_mesial_vs_distal_rest",
        "title": "Mesial vs Distal Rest",
        "table": [
            [
                "Mesial",
                "Class II lever",
                "Tip disengages"
            ],
            [
                "Distal",
                "Class I lever",
                "Tip wrenches the tooth"
            ]
        ]
    },
    {
        "id": "comp_ch30_ibar_vs_rpi",
        "title": "I-bar Denture vs RPI",
        "table": [
            [
                "I-bar (Kratochvil)",
                "Long plate",
                "2 mm onto gingiva"
            ],
            [
                "RPI (Krol)",
                "1 mm contact",
                "Relieved | Pod tip"
            ]
        ]
    },
    {
        "id": "comp_ch30_rpi_vs_rpa",
        "title": "RPI vs RPA",
        "table": [
            [
                "RPI",
                "I-bar",
                "Disengages"
            ],
            [
                "RPA",
                "Akers clasp",
                "Flexes | Tissue undercut"
            ]
        ]
    },
    {
        "id": "comp_ch30_spoon_vs_every",
        "title": "Spoon vs Every Denture",
        "table": [
            [
                "Spoon",
                "Class IV",
                "3 to 4 mm | Poor retention"
            ],
            [
                "Every",
                "Class III modified",
                "3 mm | Poor strength"
            ]
        ]
    },
    {
        "id": "comp_ch31_fixedfixed_vs_movable",
        "title": "Fixed-Fixed vs Fixed-Movable FPD",
        "table": [
            [
                "Fixed-fixed",
                "All connectors rigid",
                "Parallel preparations | Not on a pier"
            ],
            [
                "Fixed-movable",
                "One or more nonrigid",
                "Pier, tilted, weak abutments"
            ]
        ]
    },
    {
        "id": "comp_ch31_cantilever_vs_spring",
        "title": "Cantilever vs Spring Cantilever",
        "table": [
            [
                "Cantilever",
                "Abutment beside the space",
                "Torque on the abutment"
            ],
            [
                "Spring cantilever",
                "Abutment away from the space",
                "Palatal bar | Diastema"
            ]
        ]
    },
    {
        "id": "comp_ch31_ceramic_vs_resin_facing",
        "title": "Ceramic Facing vs Resin Facing",
        "table": [
            [
                "Ceramic",
                "Chemical bond",
                "Can cover the incisal edge"
            ],
            [
                "Resin",
                "Beads or loops",
                "Metal incisal edge | Wears"
            ]
        ]
    },
    {
        "id": "comp_ch31_unilateral_vs_crossarch",
        "title": "Unilateral vs Cross-Arch Splint",
        "table": [
            [
                "Unilateral",
                "One segment",
                "Poor against buccolingual force"
            ],
            [
                "Cross-arch",
                "Crosses the midline",
                "Resists all directions"
            ]
        ]
    },
    {
        "id": "comp_ch31_inlay_vs_onlay",
        "title": "Inlay vs Onlay",
        "table": [
            [
                "Inlay",
                "Medium lesion",
                "Within the crown"
            ],
            [
                "Onlay",
                "Wide MOD lesion",
                "Inlay plus occlusal veneer"
            ]
        ]
    },
    {
        "id": "comp_ch32_full_vs_partial_veneer",
        "title": "Full Veneer vs Partial Veneer Retainer",
        "table": [
            [
                "Full veneer",
                "Maximum retention",
                "More reduction"
            ],
            [
                "Partial veneer",
                "Less retention",
                "Conservative | Metal may show"
            ]
        ]
    },
    {
        "id": "comp_ch32_saddle_vs_modified",
        "title": "Saddle vs Modified Ridge Lap Pontic",
        "table": [
            [
                "Saddle",
                "Buccal and lingual contact",
                "Cannot be cleaned"
            ],
            [
                "Modified ridge lap",
                "Buccal T-shaped contact",
                "Can be cleaned"
            ]
        ]
    },
    {
        "id": "comp_ch32_ovate_vs_conical",
        "title": "Ovate vs Conical Pontic",
        "table": [
            [
                "Ovate",
                "Inside the ridge",
                "Broad ridge | Anterior"
            ],
            [
                "Conical",
                "One point",
                "Knife-edged ridge | Posterior"
            ]
        ]
    },
    {
        "id": "comp_ch32_fishbelly_vs_perel",
        "title": "Fish Belly vs Perel Pontic",
        "table": [
            [
                "Fish belly",
                "Convex both ways",
                "Smaller connector"
            ],
            [
                "Perel",
                "Concave mesiodistally",
                "Larger, stronger connector"
            ]
        ]
    },
    {
        "id": "comp_ch32_modified_pin_vs_harmony",
        "title": "Modified Pin vs Harmony Facing",
        "table": [
            [
                "Modified pin",
                "Whole gingival bulk custom made",
                "Low height"
            ],
            [
                "Harmony",
                "Part of the gingival bulk custom made",
                "Not in low height"
            ]
        ]
    },
    {
        "id": "comp_ch32_rigid_vs_nonrigid",
        "title": "Rigid vs Nonrigid Connector",
        "table": [
            [
                "Rigid",
                "No movement",
                "Full load to abutments"
            ],
            [
                "Nonrigid",
                "Limited movement",
                "Pier, tilted, weak abutments"
            ]
        ]
    },
    {
        "id": "comp_ch33_cr_vs_mip_record",
        "title": "Centric Relation vs Maximum Intercuspation Record",
        "table": [
            [
                "Centric relation",
                "Condyle guided",
                "Diagnosis | No stops"
            ],
            [
                "Maximum intercuspation",
                "Tooth guided",
                "Single crown | Small FPD"
            ]
        ]
    },
    {
        "id": "comp_ch33_custom_vs_mechanical_guidance",
        "title": "Custom vs Mechanical Anterior Guidance",
        "table": [
            [
                "Custom",
                "Acrylic resin",
                "Exact path copied"
            ],
            [
                "Mechanical",
                "Adjustable table",
                "Angle set by wings"
            ]
        ]
    },
    {
        "id": "comp_ch33_augmentation_vs_onlay",
        "title": "Ridge Augmentation vs Onlay Graft",
        "table": [
            [
                "Augmentation",
                "Class I, width",
                "Graft under a flap"
            ],
            [
                "Onlay graft",
                "Class II, height",
                "Graft on bleeding surface"
            ]
        ]
    },
    {
        "id": "comp_ch33_tylman_vs_ante",
        "title": "Tylman vs Ante",
        "table": [
            [
                "Tylman",
                "Counts teeth",
                "Two abutments, two pontics"
            ],
            [
                "Ante",
                "Measures root area",
                "Equal or greater"
            ]
        ]
    },
    {
        "id": "comp_ch33_primary_vs_secondary",
        "title": "Primary vs Secondary Abutment",
        "table": [
            [
                "Primary",
                "Next to the space",
                "Main support"
            ],
            [
                "Secondary",
                "Next to the primary",
                "Must be as strong"
            ]
        ]
    },
    {
        "id": "comp_ch33_crown_vs_fpd_grooves",
        "title": "Grooves: Single Crown vs FPD",
        "table": [
            [
                "Single crown",
                "Buccolingual force",
                "Proximal grooves"
            ],
            [
                "FPD",
                "Mesiodistal force",
                "Buccal and lingual grooves"
            ]
        ]
    },
    {
        "id": "comp_ch33_rigid_vs_nonrigid_pier",
        "title": "Pier Abutment: Rigid vs Nonrigid",
        "table": [
            [
                "Rigid",
                "Pier is a fulcrum",
                "Only if pier is mobile"
            ],
            [
                "Nonrigid",
                "Stress broken",
                "Keyway distal of pier"
            ]
        ]
    },
    {
        "id": "comp_ch33_telescopic_vs_nonrigid",
        "title": "Telescopic Crown vs Nonrigid Connector",
        "table": [
            [
                "Telescopic crown",
                "Coping corrects path",
                "Molar with large filling"
            ],
            [
                "Nonrigid connector",
                "Keyway in premolar",
                "Premolar with post"
            ]
        ]
    },
    {
        "id": "comp_ch34_cr_co_mi",
        "title": "CR vs CO vs Maximal Intercuspation",
        "table": [
            [
                "Centric relation",
                "Condyle position",
                "No teeth needed"
            ],
            [
                "Centric occlusion",
                "Teeth meet in CR",
                "May equal MI"
            ],
            [
                "Maximal intercuspation",
                "Best fit of teeth",
                "Any condylar position"
            ]
        ]
    },
    {
        "id": "comp_ch34_latero_vs_medio",
        "title": "Laterotrusive vs Mediotrusive Contact",
        "table": [
            [
                "Laterotrusive",
                "Working side",
                "Normal"
            ],
            [
                "Mediotrusive",
                "Nonworking side",
                "Interference"
            ]
        ]
    },
    {
        "id": "comp_ch34_bruxism_vs_clenching",
        "title": "Bruxism vs Clenching",
        "table": [
            [
                "Bruxism",
                "Grinding",
                "Extensive wear"
            ],
            [
                "Clenching",
                "Pressing",
                "Abfraction | Muscle pain"
            ]
        ]
    },
    {
        "id": "comp_ch34_ant_vs_post_determinants",
        "title": "Anterior vs Posterior Determinants",
        "table": [
            [
                "Anterior",
                "Teeth",
                "Dentist can change"
            ],
            [
                "Posterior",
                "TMJ",
                "Cannot be controlled"
            ]
        ]
    },
    {
        "id": "comp_ch34_fossa_vs_ridge",
        "title": "Cusp-Fossa vs Cusp-Marginal Ridge",
        "table": [
            [
                "Cusp-fossa",
                "One tooth",
                "Axial force"
            ],
            [
                "Cusp-marginal ridge",
                "Two teeth",
                "Food impaction"
            ]
        ]
    },
    {
        "id": "comp_ch34_group_vs_canine",
        "title": "Group Function vs Canine Guidance",
        "table": [
            [
                "Group function",
                "Several posterior teeth",
                "Load shared"
            ],
            [
                "Canine guidance",
                "Canine alone",
                "Needs a sound canine"
            ]
        ]
    },
    {
        "id": "comp_ch34_centric_vs_protrusive",
        "title": "Centric vs Protrusive Interference",
        "table": [
            [
                "Centric",
                "Upper mesial",
                "Lower distal"
            ],
            [
                "Protrusive",
                "Upper distal",
                "Lower mesial"
            ]
        ]
    },
    {
        "id": "comp_ch34_kinematic_vs_pantograph",
        "title": "Kinematic Facebow vs Pantograph",
        "table": [
            [
                "Kinematic facebow",
                "Hinge axis",
                "One grid each side"
            ],
            [
                "Pantograph",
                "Movement paths",
                "Six grids"
            ]
        ]
    },
    {
        "id": "comp_ch35_chamfer_shoulder",
        "title": "Chamfer vs Shoulder",
        "table": [
            [
                "Chamfer",
                "Metal margin",
                "Half the diamond"
            ],
            [
                "Shoulder",
                "Ceramic margin",
                "The whole diamond"
            ]
        ]
    },
    {
        "id": "comp_ch35_supra_sub",
        "title": "Supragingival vs Subgingival Margin",
        "table": [
            [
                "Supragingival",
                "Preferred",
                "Easy to finish and clean"
            ],
            [
                "Subgingival",
                "Only if indicated",
                "Gingival inflammation"
            ]
        ]
    },
    {
        "id": "comp_ch35_retention_resistance",
        "title": "Retention vs Resistance",
        "table": [
            [
                "Retention",
                "Along the path",
                "Taper"
            ],
            [
                "Resistance",
                "Any other axis",
                "Wall length"
            ]
        ]
    },
    {
        "id": "comp_ch35_band_lip",
        "title": "Matrix Band vs Lip of Enamel",
        "table": [
            [
                "Matrix band",
                "Metal",
                "May perforate"
            ],
            [
                "Lip of enamel",
                "Own tooth",
                "Preferred"
            ]
        ]
    },
    {
        "id": "comp_ch35_mc_ac",
        "title": "Metal-Ceramic vs All-Ceramic Incisor",
        "table": [
            [
                "Metal-ceramic",
                "Shoulder and chamfer",
                "Wing present"
            ],
            [
                "All-ceramic",
                "Shoulder all round",
                "No wing"
            ]
        ]
    },
    {
        "id": "comp_ch35_full_partial",
        "title": "Full vs Partial Veneer Crown",
        "table": [
            [
                "Full veneer",
                "1080",
                "Most tooth lost"
            ],
            [
                "Partial veneer",
                "409-507",
                "Pulp test possible"
            ]
        ]
    },
    {
        "id": "comp_ch35_groove_box",
        "title": "Proximal Groove vs Proximal Box",
        "table": [
            [
                "Groove",
                "1 mm wide",
                "Conservative"
            ],
            [
                "Box",
                "1.3-1.7 mm wide",
                "Damaged surface"
            ]
        ]
    },
    {
        "id": "comp_ch35_offset_bevel",
        "title": "Occlusal Offset vs Buccal Bevel",
        "table": [
            [
                "Offset",
                "1 mm ledge",
                "Structural durability"
            ],
            [
                "Bevel",
                "0.5 mm",
                "Marginal integrity"
            ]
        ]
    },
    {
        "id": "comp_ch35_reverse_half",
        "title": "Reverse Three-Quarter vs Proximal Half",
        "table": [
            [
                "Reverse",
                "Lingual tilt",
                "Lingual surface left"
            ],
            [
                "Proximal half",
                "Mesial tilt",
                "Distal surface left"
            ]
        ]
    },
    {
        "id": "comp_ch35_canine_incisor",
        "title": "Canine vs Incisor Three-Quarter",
        "table": [
            [
                "Canine",
                "V offset",
                "Two lingual planes"
            ],
            [
                "Incisor",
                "Straight offset",
                "One concave plane"
            ]
        ]
    },
    {
        "id": "comp_ch35_slice_groove",
        "title": "Pinledge: Slice vs Groove",
        "table": [
            [
                "Slice",
                "Connector space",
                "Three pinholes"
            ],
            [
                "Groove",
                "More retention",
                "Groove replaces a pinhole"
            ]
        ]
    },
    {
        "id": "comp_ch36_vacuum_vs_ejector",
        "title": "High Vacuum vs Saliva Ejector",
        "table": [
            [
                "High vacuum",
                "Tooth preparation",
                "Assistant needed"
            ],
            [
                "Saliva ejector",
                "Impression, cementation",
                "No assistant"
            ]
        ]
    },
    {
        "id": "comp_ch36_anticholinergic_vs_clonidine",
        "title": "Anticholinergic vs Clonidine",
        "table": [
            [
                "Anticholinergic",
                "Glaucoma, asthma",
                "Contraindicated"
            ],
            [
                "Clonidine",
                "Antihypertensive",
                "Drowsiness"
            ]
        ]
    },
    {
        "id": "comp_ch36_foam_vs_expasyl",
        "title": "Magic Foam vs Expasyl",
        "table": [
            [
                "Magic foam",
                "Polyvinyl siloxane",
                "Haemostasis first"
            ],
            [
                "Expasyl",
                "Aluminium chloride",
                "Gives haemostasis"
            ]
        ]
    },
    {
        "id": "comp_ch36_single_vs_double_cord",
        "title": "Single vs Double Cord",
        "table": [
            [
                "Single cord",
                "1-3 healthy teeth",
                "Removed before impression"
            ],
            [
                "Double cord",
                "Many teeth, bleeding",
                "Thin cord stays"
            ]
        ]
    },
    {
        "id": "comp_ch36_gingettage_vs_electro",
        "title": "Gingettage vs Electrosurgery",
        "table": [
            [
                "Gingettage",
                "Torpedo diamond",
                "Healthy gingiva only"
            ],
            [
                "Electrosurgery",
                "Small straight electrode",
                "Not with a pacemaker"
            ]
        ]
    },
    {
        "id": "comp_ch37_syneresis_vs_imbibition",
        "title": "Syneresis vs Imbibition",
        "table": [
            [
                "Syneresis",
                "Water lost",
                "Shrinks"
            ],
            [
                "Imbibition",
                "Water absorbed",
                "Swells"
            ]
        ]
    },
    {
        "id": "comp_ch37_condensation_vs_addition",
        "title": "Condensation vs Addition Silicone",
        "table": [
            [
                "Condensation",
                "Ethyl alcohol",
                "Low stability"
            ],
            [
                "Addition",
                "Hydrogen in some",
                "Excellent stability"
            ]
        ]
    },
    {
        "id": "comp_ch37_polyether_vs_addition",
        "title": "Polyether vs Addition Silicone",
        "table": [
            [
                "Polyether",
                "Very stiff",
                "Imbibes water"
            ],
            [
                "Addition silicone",
                "Less rigid",
                "Hydrophobic"
            ]
        ]
    },
    {
        "id": "comp_ch37_stock_vs_custom",
        "title": "Stock vs Custom Tray",
        "table": [
            [
                "Stock",
                "Reusable",
                "Uneven thickness"
            ],
            [
                "Custom",
                "One patient",
                "Uniform thickness"
            ]
        ]
    },
    {
        "id": "comp_ch37_single_vs_double",
        "title": "Single vs Double Impression",
        "table": [
            [
                "Single",
                "Tray in once",
                "Custom or triple tray"
            ],
            [
                "Double",
                "Tray in twice",
                "Stock tray, putty-wash"
            ]
        ]
    },
    {
        "id": "comp_ch37_hh_vs_matrix",
        "title": "H and H vs Matrix",
        "table": [
            [
                "H and H",
                "Hoos | Closed mouth",
                "No cord"
            ],
            [
                "Matrix",
                "Livaditis 1998",
                "Medium body inside"
            ]
        ]
    },
    {
        "id": "comp_ch37_soak_vs_spray",
        "title": "Soak vs Spray",
        "table": [
            [
                "Soak",
                "2% glutaraldehyde",
                "Silicone, polysulphide"
            ],
            [
                "Spray",
                "1:10 hypochlorite",
                "Polyether, hydrocolloid"
            ]
        ]
    },
    {
        "id": "comp_ch38_short_vs_long",
        "title": "Short-Term vs Long-Term",
        "table": [
            [
                "Short-term",
                "Up to 2 weeks",
                "Resin or preformed"
            ],
            [
                "Long-term",
                "A few months",
                "Cast metal"
            ]
        ]
    },
    {
        "id": "comp_ch38_preformed_vs_custom",
        "title": "Preformed vs Custom-Made",
        "table": [
            [
                "Preformed",
                "Single tooth",
                "Less time"
            ],
            [
                "Custom-made",
                "Any case, FPD",
                "Better fit"
            ]
        ]
    },
    {
        "id": "comp_ch38_pmma_vs_bisacryl",
        "title": "PMMA vs Bis-Acryl",
        "table": [
            [
                "PMMA",
                "8% shrinkage | Heat",
                "Radiolucent"
            ],
            [
                "Bis-acryl",
                "Little heat",
                "Radiopaque | Brittle"
            ]
        ]
    },
    {
        "id": "comp_ch38_polycarbonate_vs_cellulose",
        "title": "Polycarbonate vs Cellulose Acetate",
        "table": [
            [
                "Polycarbonate",
                "Bonds to resin",
                "One shade"
            ],
            [
                "Cellulose acetate",
                "Peels off",
                "Shade from the resin"
            ]
        ]
    },
    {
        "id": "comp_ch38_direct_vs_indirect",
        "title": "Direct vs Indirect",
        "table": [
            [
                "Direct",
                "In the mouth",
                "Heat and odour"
            ],
            [
                "Indirect",
                "On a cast",
                "Preferred for FPD"
            ]
        ]
    },
    {
        "id": "comp_ch38_eugenol_vs_noneugenol",
        "title": "Eugenol vs Noneugenol",
        "table": [
            [
                "Eugenol",
                "Soothes the pulp",
                "Disturbs resin"
            ],
            [
                "Noneugenol",
                "No interference",
                "Before resin cement"
            ]
        ]
    },
    {
        "id": "comp_ch39_additive_vs_subtractive",
        "title": "Additive vs Subtractive",
        "table": [
            [
                "Additive",
                "Light | Red, green, blue",
                "All give white"
            ],
            [
                "Subtractive",
                "Pigment | Yellow, cyan, magenta",
                "All give black"
            ]
        ]
    },
    {
        "id": "comp_ch39_munsell_vs_cielab",
        "title": "Munsell vs CIELAB",
        "table": [
            [
                "Munsell",
                "1915 | Hue, chroma, value",
                "Descriptive"
            ],
            [
                "CIELAB",
                "1976 | L∗, a∗, b∗",
                "Quantitative"
            ]
        ]
    },
    {
        "id": "comp_ch39_lumin_vs_3dmaster",
        "title": "Vita Lumin vs 3D-Master",
        "table": [
            [
                "Vita Lumin",
                "16 tabs",
                "Hue first"
            ],
            [
                "3D-Master",
                "26 tabs",
                "Value first"
            ]
        ]
    },
    {
        "id": "comp_ch39_colourimeter_vs_spectro",
        "title": "Colourimeter vs Spectrophotometer",
        "table": [
            [
                "Colourimeter",
                "Absorbance through filters",
                "Shade Eye"
            ],
            [
                "Spectrophotometer",
                "Reflection or transmission",
                "Easyshade"
            ]
        ]
    },
    {
        "id": "comp_ch39_young_vs_old",
        "title": "Young vs Older Tooth",
        "table": [
            [
                "Young",
                "Translucent edge",
                "Textured surface"
            ],
            [
                "Older",
                "Dentine dominates",
                "Smooth surface"
            ]
        ]
    },
    {
        "id": "comp_ch40_separate_vs_removable",
        "title": "Separate vs Removable Die",
        "table": [
            [
                "Separate",
                "Poured twice",
                "Gingiva intact"
            ],
            [
                "Removable",
                "One cast, sectioned",
                "Pattern stays on the die"
            ]
        ]
    },
    {
        "id": "comp_ch40_prepour_vs_postpour",
        "title": "Prepour vs Postpour",
        "table": [
            [
                "Prepour",
                "Bobby pin",
                "Pins may move"
            ],
            [
                "Postpour",
                "Drilled, cemented",
                "Pour at once"
            ]
        ]
    },
    {
        "id": "comp_ch40_type1_vs_type2_wax",
        "title": "Type I vs Type II Wax",
        "table": [
            [
                "Type I",
                "Direct | Mouth",
                "1% at 37 degrees C"
            ],
            [
                "Type II",
                "Indirect | Die",
                "1% at 30 degrees C"
            ]
        ]
    },
    {
        "id": "comp_ch40_ridge_vs_fossa",
        "title": "Cusp-Marginal Ridge vs Cusp-Fossa",
        "table": [
            [
                "Cusp-marginal ridge",
                "One to two teeth",
                "Payne"
            ],
            [
                "Cusp-fossa",
                "One to one tooth",
                "Thomas"
            ]
        ]
    },
    {
        "id": "comp_ch40_short_vs_long_sprue",
        "title": "Short vs Long Sprue",
        "table": [
            [
                "Short",
                "Gas trapped",
                "Back pressure porosity"
            ],
            [
                "Long",
                "Metal not fed",
                "Shrinkage porosity"
            ]
        ]
    },
    {
        "id": "comp_ch40_gypsum_vs_phosphate",
        "title": "Gypsum vs Phosphate Investment",
        "table": [
            [
                "Gypsum-bonded",
                "Noble alloys | 480-650 degrees C",
                "Breaks up in water"
            ],
            [
                "Phosphate-bonded",
                "Base metal | 815 degrees C",
                "Broken away"
            ]
        ]
    },
    {
        "id": "comp_ch40_gold_vs_base_finish",
        "title": "Gold vs Base Metal Finishing",
        "table": [
            [
                "Gold",
                "Pickled | 0.3 mm",
                "Oxidized"
            ],
            [
                "Base metal",
                "Sandblasted | 0.2 mm",
                "No oxidizing step"
            ]
        ]
    },
    {
        "id": "comp_ch40_ceramic_vs_resin",
        "title": "Ceramic vs Resin Veneer",
        "table": [
            [
                "Ceramic",
                "Chemical bond",
                "Durable, costly"
            ],
            [
                "Resin",
                "Mechanical hold",
                "Cheap, wears"
            ]
        ]
    },
    {
        "id": "comp_ch40_flux_vs_antiflux",
        "title": "Flux vs Antiflux",
        "table": [
            [
                "Flux",
                "Borax, boric acid, silica",
                "Solder flows"
            ],
            [
                "Antiflux",
                "Graphite, rouge",
                "Solder stops"
            ]
        ]
    },
    {
        "id": "comp_ch40_pre_vs_postceramic",
        "title": "Preceramic vs Postceramic",
        "table": [
            [
                "Preceramic",
                "1075-1120 degrees C",
                "Unglazed try-in"
            ],
            [
                "Postceramic",
                "920 degrees C",
                "Good proximal form"
            ]
        ]
    },
    {
        "id": "comp_ch41_tight_vs_open",
        "title": "Tight vs Open Contact",
        "table": [
            [
                "Tight",
                "Floss tears | Crown will not seat",
                "Trim after marking"
            ],
            [
                "Open",
                "Floss is loose | Food impaction",
                "Solder or refire"
            ]
        ]
    },
    {
        "id": "comp_ch41_over_vs_under",
        "title": "Over vs Underextended Margin",
        "table": [
            [
                "Over",
                "Overhang, positive ledge",
                "Trim"
            ],
            [
                "Under",
                "Open margin, negative ledge",
                "Remake"
            ]
        ]
    },
    {
        "id": "comp_ch41_phosphate_vs_carboxylate",
        "title": "Zinc Phosphate vs Polycarboxylate",
        "table": [
            [
                "Phosphate",
                "Slow small portions | No bond",
                "Irritant near the pulp"
            ],
            [
                "Polycarboxylate",
                "Fast bulk mix | Chemical bond",
                "Kind to the pulp"
            ]
        ]
    },
    {
        "id": "comp_ch41_gic_vs_rmgic",
        "title": "GIC vs RMGIC",
        "table": [
            [
                "GIC",
                "Low tensile | Moisture sensitive",
                "Set 7 min"
            ],
            [
                "RMGIC",
                "Stronger | Less sensitive",
                "Swells: not under all-ceramic"
            ]
        ]
    },
    {
        "id": "comp_ch41_gic_vs_resin",
        "title": "GIC vs Resin Cement",
        "table": [
            [
                "GIC",
                "Fluoride | Low tensile",
                "High caries activity"
            ],
            [
                "Resin",
                "No fluoride | High tensile",
                "All-ceramic, veneers"
            ]
        ]
    },
    {
        "id": "comp_ch41_dynamic_vs_static",
        "title": "Dynamic vs Static Seating",
        "table": [
            [
                "Dynamic",
                "Rocking",
                "Full seating"
            ],
            [
                "Static",
                "Straight steady push",
                "Incomplete seating"
            ]
        ]
    },
    {
        "id": "comp_ch42_biologic_vs_mechanical",
        "title": "Biologic vs Mechanical Failure",
        "table": [
            [
                "Biologic",
                "Tooth, pulp, gum, bone | Caries first",
                "Nine kinds"
            ],
            [
                "Mechanical",
                "Retention, metal, porcelain",
                "Five kinds"
            ]
        ]
    },
    {
        "id": "comp_ch42_pulp_vs_endo",
        "title": "Pulpal vs Endodontic Failure",
        "table": [
            [
                "Pulpal",
                "Vital abutment | Thermal pain",
                "Treat through retainer"
            ],
            [
                "Endodontic",
                "Root filled | Pain on biting",
                "Retreat, apicoectomy"
            ]
        ]
    },
    {
        "id": "comp_ch42_crown_vs_root",
        "title": "Crown vs Root Fracture",
        "table": [
            [
                "Crown",
                "Overprepared, no post",
                "Post and core"
            ],
            [
                "Root",
                "Poor post, trauma",
                "Extract"
            ]
        ]
    },
    {
        "id": "comp_ch42_resin_vs_facing",
        "title": "Resin vs Facing Repair",
        "table": [
            [
                "Resin",
                "Direct composite",
                "Interim"
            ],
            [
                "Facing",
                "Pinholes, laboratory",
                "More definitive"
            ]
        ]
    },
    {
        "id": "comp_ch42_immediate_vs_delayed",
        "title": "Immediate vs Delayed Aesthetic Failure",
        "table": [
            [
                "Immediate",
                "At cementation",
                "Shade, contour, metal"
            ],
            [
                "Delayed",
                "Over time",
                "Recession, shrinkage, glaze"
            ]
        ]
    },
    {
        "id": "comp_ch42_remover_vs_cutting",
        "title": "Crown Remover vs Cutting",
        "table": [
            [
                "Remover",
                "Prosthesis may survive",
                "Abutment at risk"
            ],
            [
                "Cutting",
                "Prosthesis destroyed",
                "Abutment safe"
            ]
        ]
    },
    {
        "id": "comp_ch43_mc_vs_ac",
        "title": "Metal-Ceramic vs All-Ceramic",
        "table": [
            [
                "Metal-ceramic",
                "Strong, opaque | Long record",
                "Connector 2.5 mm"
            ],
            [
                "All-ceramic",
                "Translucent | No allergy",
                "Zirconia connector 3 mm"
            ]
        ]
    },
    {
        "id": "comp_ch43_leucite_vs_disilicate",
        "title": "Leucite vs Lithium Disilicate",
        "table": [
            [
                "Leucite",
                "150 MPa",
                "Anterior crown, veneer"
            ],
            [
                "Lithium disilicate",
                "400 MPa",
                "Posterior crown, anterior FPD"
            ]
        ]
    },
    {
        "id": "comp_ch43_alumina_vs_zirconia",
        "title": "Alumina vs Zirconia",
        "table": [
            [
                "Alumina",
                "Up to 600 MPa",
                "Anterior FPD"
            ],
            [
                "Zirconia",
                "900-1200 MPa | Toughens",
                "Posterior FPD"
            ]
        ]
    },
    {
        "id": "comp_ch43_direct_vs_indirect",
        "title": "Direct vs Indirect CAD-CAM",
        "table": [
            [
                "Direct",
                "Scan in the mouth",
                "No impression"
            ],
            [
                "Indirect",
                "Scan of a model",
                "Conventional impression"
            ]
        ]
    },
    {
        "id": "comp_ch43_etch_vs_blast",
        "title": "Etchable vs Nonetchable",
        "table": [
            [
                "Leucite, disilicate",
                "HF and silane",
                "Must bond"
            ],
            [
                "Alumina, zirconia",
                "Sandblast",
                "Bond optional"
            ]
        ]
    },
    {
        "id": "comp_ch44_rochette_vs_maryland",
        "title": "Rochette vs Maryland",
        "table": [
            [
                "Rochette",
                "Perforated | 1973",
                "Resin exposed"
            ],
            [
                "Maryland",
                "Etched | 1981",
                "Base metal only"
            ]
        ]
    },
    {
        "id": "comp_ch44_virginia_vs_mesh",
        "title": "Virginia vs Cast Mesh",
        "table": [
            [
                "Virginia",
                "Salt voids | Resin pattern",
                "Thick retainer"
            ],
            [
                "Cast mesh",
                "Nylon mesh | Wax pattern",
                "Poor adaptation"
            ]
        ]
    },
    {
        "id": "comp_ch44_panavia_vs_superbond",
        "title": "Panavia vs Superbond",
        "table": [
            [
                "Panavia",
                "10-MDP",
                "Noble and base metal"
            ],
            [
                "Superbond",
                "4-META",
                "Noble needs a special primer"
            ]
        ]
    },
    {
        "id": "comp_ch44_anterior_vs_posterior",
        "title": "Anterior vs Posterior Preparation",
        "table": [
            [
                "Anterior",
                "Countersink | Chamfer",
                "0.5 mm clearance"
            ],
            [
                "Posterior",
                "Occlusal rest | Knife-edge",
                "Clearance often not needed"
            ]
        ]
    },
    {
        "id": "comp_ch44_rbfpd_vs_conventional",
        "title": "Resin-Bonded vs Conventional FPD",
        "table": [
            [
                "Resin-bonded",
                "Enamel only | One tooth",
                "Rebonding possible"
            ],
            [
                "Conventional",
                "Full preparation",
                "Corrects alignment"
            ]
        ]
    },
    {
        "id": "comp_ch45_parallel_vs_tapered",
        "title": "Parallel vs Tapered Post",
        "table": [
            [
                "Parallel",
                "Force to the apex",
                "More retentive"
            ],
            [
                "Tapered",
                "Wedges sideways",
                "Saves tooth"
            ]
        ]
    },
    {
        "id": "comp_ch45_cast_vs_prefabricated",
        "title": "Cast vs Prefabricated Post",
        "table": [
            [
                "Cast",
                "Two visits | One piece",
                "Tapered, rigid"
            ],
            [
                "Prefabricated",
                "One visit | Two parts",
                "Fits the drill"
            ]
        ]
    },
    {
        "id": "comp_ch45_rigid_vs_nonrigid",
        "title": "Rigid vs Nonrigid Post",
        "table": [
            [
                "Rigid",
                "Metal, zirconia",
                "Under 25% of tooth left"
            ],
            [
                "Nonrigid",
                "Fibre in resin",
                "Over 25% left, flared canals"
            ]
        ]
    },
    {
        "id": "comp_ch45_pins_vs_keyway",
        "title": "Pins vs Key-way",
        "table": [
            [
                "Pins",
                "Prefabricated post",
                "0.6 mm wide, 2 mm deep"
            ],
            [
                "Key-way",
                "Cast post",
                "0.6 mm deep, 4 mm long"
            ]
        ]
    },
    {
        "id": "comp_ch45_direct_vs_indirect",
        "title": "Direct vs Indirect Pattern",
        "table": [
            [
                "Direct",
                "In the mouth",
                "Repeat in the mouth"
            ],
            [
                "Indirect",
                "On a cast",
                "Easily repeated"
            ]
        ]
    },
    {
        "id": "comp_ch45_amalgam_vs_composite_core",
        "title": "Amalgam vs Composite Core",
        "table": [
            [
                "Amalgam",
                "Strong, corrodes",
                "Use declining"
            ],
            [
                "Composite",
                "Bonds to tooth",
                "Good with metal posts"
            ]
        ]
    },
    {
        "id": "comp_ch46_type1_vs_type2",
        "title": "Type I vs Type II Veneer",
        "table": [
            [
                "Type I",
                "Contact lens",
                "Edge not covered"
            ],
            [
                "Type II",
                "Classic",
                "Covers edge, ends lingually"
            ]
        ]
    },
    {
        "id": "comp_ch46_veneer_vs_tooth",
        "title": "Veneer Side vs Tooth Side",
        "table": [
            [
                "Veneer",
                "HF 10-15%, silane",
                "Bond uncured"
            ],
            [
                "Tooth",
                "Phosphoric acid 35%, 15 s",
                "Bond uncured"
            ]
        ]
    },
    {
        "id": "comp_ch46_colour_shares",
        "title": "Minor vs Major Colour Change",
        "table": [
            [
                "Minor",
                "Ceramic 80%",
                "Cement 10% | Tooth 10%"
            ],
            [
                "Major",
                "Ceramic 70%",
                "Cement 10% | Tooth 20%"
            ]
        ]
    },
    {
        "id": "comp_ch46_supra_vs_sub",
        "title": "Supragingival vs Subgingival Margin",
        "table": [
            [
                "Supragingival",
                "Routine",
                "More enamel, easy to finish"
            ],
            [
                "Subgingival",
                "Dark teeth",
                "Needs a cord"
            ]
        ]
    },
    {
        "id": "comp_ch46_veneer_vs_crown",
        "title": "Veneer vs Full Crown",
        "table": [
            [
                "Veneer",
                "Up to one-third lost",
                "Adhesion only"
            ],
            [
                "Crown",
                "Large loss, root-treated",
                "Full coverage"
            ]
        ]
    },
    {
        "id": "comp_ch51_proportion_vs_percentage",
        "title": "Golden Proportion vs Golden Percentage",
        "table": [
            [
                "Golden proportion",
                "Levin | 62%",
                "Neighbour to neighbour"
            ],
            [
                "Golden percentage",
                "Snow | 25-15-10",
                "Share of six anteriors"
            ]
        ]
    },
    {
        "id": "comp_ch51_absolute_vs_conversational",
        "title": "Absolute vs Conversational Aesthetics",
        "table": [
            [
                "Absolute",
                "No metal on close look",
                "Lip retracted, strong light"
            ],
            [
                "Conversational",
                "No metal in talking",
                "Less strict"
            ]
        ]
    },
    {
        "id": "comp_ch51_zenith",
        "title": "Zenith: Central vs Lateral",
        "table": [
            [
                "Central, canine",
                "Distal to the axis",
                "On the gingival line"
            ],
            [
                "Lateral",
                "On the axis",
                "Slightly short of the line"
            ]
        ]
    },
    {
        "id": "comp_ch51_women_vs_men",
        "title": "Incisor Display: Women vs Men",
        "table": [
            [
                "Women",
                "3.4 mm at rest",
                "Higher smile line"
            ],
            [
                "Men",
                "1.9 mm at rest",
                "Low smile line 2.4 times more"
            ]
        ]
    },
    {
        "id": "comp_ch47_precision_vs_semi",
        "title": "Precision vs Semiprecision Attachment",
        "table": [
            [
                "Precision",
                "Machined | under 0.01 mm",
                "Interchangeable"
            ],
            [
                "Semiprecision",
                "Cast pattern | more tolerance",
                "Economical, many alloys"
            ]
        ]
    },
    {
        "id": "comp_ch47_rigid_vs_resilient",
        "title": "Rigid vs Resilient Attachment",
        "table": [
            [
                "Rigid",
                "Class Ia, Ib",
                "No movement"
            ],
            [
                "Resilient",
                "Class II to VI",
                "Distal extension bases"
            ]
        ]
    },
    {
        "id": "comp_ch47_intra_vs_extra",
        "title": "Intracoronal vs Extracoronal Attachment",
        "table": [
            [
                "Intracoronal",
                "Box in the crown | pulp risk",
                "Load near the long axis"
            ],
            [
                "Extracoronal",
                "Outside the crown | less cutting",
                "Hygiene harder"
            ]
        ]
    },
    {
        "id": "comp_ch47_clasp_vs_attachment",
        "title": "Clasp vs Attachment",
        "table": [
            [
                "Clasp",
                "Uses tooth contour",
                "Cheaper, less aesthetic"
            ],
            [
                "Attachment",
                "Independent of contour",
                "Two crowns, costly"
            ]
        ]
    },
    {
        "id": "comp_ch48_overdenture_vs_conventional",
        "title": "Overdenture vs Conventional Denture",
        "table": [
            [
                "Overdenture",
                "Roots + mucosa | ridge kept",
                "More space and cost"
            ],
            [
                "Conventional",
                "Mucosa only",
                "Ridge resorbs"
            ]
        ]
    },
    {
        "id": "comp_ch48_dome_vs_thimble",
        "title": "Dome vs Thimble Coping",
        "table": [
            [
                "Dome",
                "2-3 mm | root treated",
                "Negligible retention"
            ],
            [
                "Thimble",
                "5-8 mm | may stay vital",
                "Retention by low taper"
            ]
        ]
    },
    {
        "id": "comp_ch48_extra_vs_intra",
        "title": "Extraradicular vs Intraradicular Stud",
        "table": [
            [
                "Extraradicular",
                "Male on root | Ceka",
                "Needs height"
            ],
            [
                "Intraradicular",
                "Female in root | Zest",
                "Reduced space"
            ]
        ]
    },
    {
        "id": "comp_ch48_hader_vs_dolder",
        "title": "Hader vs Dolder Bar",
        "table": [
            [
                "Hader",
                "Keyhole | 1.8 mm",
                "Mechanical, plastic sleeve"
            ],
            [
                "Dolder",
                "Pear | 1.6, 2.2 mm",
                "Friction, spacer"
            ]
        ]
    },
    {
        "id": "comp_ch48_unit_vs_joint",
        "title": "Bar Unit vs Bar Joint",
        "table": [
            [
                "Bar unit",
                "No movement",
                "Rigid"
            ],
            [
                "Bar joint",
                "Rotation",
                "Resilient"
            ]
        ]
    },
    {
        "id": "comp_ch50_traumatic_vs_neoplastic",
        "title": "Traumatic vs Neoplastic Defect",
        "table": [
            [
                "Traumatic",
                "Site unpredictable",
                "Better response, higher aesthetic demand"
            ],
            [
                "Neoplastic",
                "Site predictable",
                "Systemic problems often present"
            ]
        ]
    },
    {
        "id": "comp_ch50_cleft_lip_vs_palate",
        "title": "Cleft Lip vs Cleft Palate Repair",
        "table": [
            [
                "Cleft lip",
                "Maxillary + medial nasal process",
                "3-4 months"
            ],
            [
                "Cleft palate",
                "Palatal processes",
                "9-12 months"
            ]
        ]
    },
    {
        "id": "comp_ch50_aramany1_vs_2",
        "title": "Aramany Class I vs II",
        "table": [
            [
                "Class I",
                "To the midline",
                "Most frequent"
            ],
            [
                "Class II",
                "Behind the canine",
                "Anterior teeth kept"
            ]
        ]
    },
    {
        "id": "comp_ch50_lift_vs_bulb",
        "title": "Palatal Lift vs Speech Bulb",
        "table": [
            [
                "Palatal lift",
                "Incompetence",
                "Lifts the palate"
            ],
            [
                "Speech bulb",
                "Insufficiency",
                "Fills the gap"
            ]
        ]
    },
    {
        "id": "comp_ch50_surgical_vs_interim",
        "title": "Surgical vs Interim Obturator",
        "table": [
            [
                "Surgical",
                "2 mm, no teeth",
                "Holds the pack"
            ],
            [
                "Interim",
                "3-4 weeks",
                "Front teeth, relined bulb"
            ]
        ]
    },
    {
        "id": "comp_ch50_continuity_vs_discontinuity",
        "title": "Continuity vs Discontinuity Defect",
        "table": [
            [
                "Continuity",
                "Lower border intact",
                "No deviation"
            ],
            [
                "Discontinuity",
                "Segment lost",
                "Deviates to the defect"
            ]
        ]
    },
    {
        "id": "comp_ch50_ocular_vs_orbital",
        "title": "Ocular vs Orbital Prosthesis",
        "table": [
            [
                "Ocular",
                "Eyeball only",
                "Enucleation, evisceration"
            ],
            [
                "Orbital",
                "Eyeball + eyelids",
                "Exenteration"
            ]
        ]
    },
    {
        "id": "comp_ch50_htv_vs_rtv",
        "title": "HTV vs RTV Silicone",
        "table": [
            [
                "HTV",
                "Heat | metal mould",
                "Strong, opaque"
            ],
            [
                "RTV",
                "Room temperature | stone",
                "Easy, weak edge"
            ]
        ]
    },
    {
        "id": "comp_ch49_endosteal_vs_transosteal",
        "title": "Endosteal vs Transosteal Implant",
        "table": [
            [
                "Endosteal",
                "One cortical plate",
                "Root form, blade"
            ],
            [
                "Transosteal",
                "Both cortical plates",
                "Mandibular staple"
            ]
        ]
    },
    {
        "id": "comp_ch49_submerged_vs_nonsubmerged",
        "title": "Submerged vs Nonsubmerged Implant",
        "table": [
            [
                "Submerged",
                "Two-stage",
                "Collar 0.5-1 mm"
            ],
            [
                "Nonsubmerged",
                "One-stage",
                "Collar 3-5 mm"
            ]
        ]
    },
    {
        "id": "comp_ch49_osseo_vs_fibro",
        "title": "Osseointegration vs Fibro-osseous Integration",
        "table": [
            [
                "Osseointegration",
                "Branemark",
                "Direct bone contact"
            ],
            [
                "Fibro-osseous",
                "Weiss",
                "Collagen between them"
            ]
        ]
    },
    {
        "id": "comp_ch49_osseo_vs_bio",
        "title": "Osseointegration vs Biointegration",
        "table": [
            [
                "Osseointegration",
                "Mechanical",
                "Titanium"
            ],
            [
                "Biointegration",
                "Bioactive bond",
                "Hydroxyapatite coating"
            ]
        ]
    },
    {
        "id": "comp_ch49_external_vs_internal",
        "title": "External vs Internal Connection",
        "table": [
            [
                "External",
                "Above the crest, hexagon",
                "Screw loosening"
            ],
            [
                "Internal",
                "Below the crest",
                "Axial loading"
            ]
        ]
    },
    {
        "id": "comp_ch49_rp4_vs_rp5",
        "title": "RP-4 vs RP-5",
        "table": [
            [
                "RP-4",
                "Implants only",
                "Rigid"
            ],
            [
                "RP-5",
                "Implants and soft tissue",
                "Moves"
            ]
        ]
    },
    {
        "id": "comp_ch49_division_vs_density",
        "title": "Bone Division vs Bone Density",
        "table": [
            [
                "Division A-D",
                "Quantity",
                "Millimetres"
            ],
            [
                "Density D1-D4",
                "Quality",
                "Hounsfield units"
            ]
        ]
    },
    {
        "id": "comp_ch49_radiographic_vs_surgical",
        "title": "Radiographic Stent vs Surgical Guide",
        "table": [
            [
                "Radiographic stent",
                "Steel ball",
                "Measures bone"
            ],
            [
                "Surgical guide",
                "Drill hole",
                "Directs the drill"
            ]
        ]
    },
    {
        "id": "comp_ch49_direct_vs_indirect_sinus",
        "title": "Direct vs Indirect Sinus Lift",
        "table": [
            [
                "Direct",
                "Lateral window",
                "Usually delayed implant"
            ],
            [
                "Indirect",
                "Through the osteotomy",
                "Implant at once"
            ]
        ]
    },
    {
        "id": "comp_ch49_cement_vs_screw",
        "title": "Cement- vs Screw-Retained",
        "table": [
            [
                "Cement",
                "Passive, aesthetic",
                "Most common"
            ],
            [
                "Screw",
                "Retrievable",
                "Limited space"
            ]
        ]
    },
    {
        "id": "comp_ch49_overdenture_vs_fixed",
        "title": "Implant Overdenture vs Fixed Prosthesis",
        "table": [
            [
                "Overdenture",
                "Fewer implants",
                "Needs attachments"
            ],
            [
                "Fixed",
                "More implants",
                "A or B bone throughout"
            ]
        ]
    },
    {
        "id": "comp_ch49_open_vs_closed_tray",
        "title": "Open vs Closed Tray",
        "table": [
            [
                "Open tray",
                "Coping in the impression",
                "Multiple implants"
            ],
            [
                "Closed tray",
                "Coping on the implant",
                "Single implant"
            ]
        ]
    },
    {
        "id": "comp_ch49_early_vs_late_failure",
        "title": "Early Loading vs Late Failure",
        "table": [
            [
                "Early loading",
                "First year",
                "Overload, infection"
            ],
            [
                "Late",
                "5-10 years",
                "During function"
            ]
        ]
    },
    {
        "id": "comp_ch49_ti_vs_cocr",
        "title": "Titanium vs Co-Cr-Mo",
        "table": [
            [
                "Titanium",
                "Root form",
                "More ductile"
            ],
            [
                "Co-Cr-Mo",
                "Subperiosteal frame",
                "Least ductile"
            ]
        ]
    }
]

SPOTTER_HOTSPOTS = [
    {
        "id": "spot_ch01_genial_tubercle",
        "title": "Bony Points Above the Lower Ridge",
        "clue": "Two small bony projections stand above a flat lower ridge at the midline, on the lingual side.",
        "diagnosis": "Genial tubercles exposed by residual ridge resorption.",
        "viva_pearl": "The mental foramen may also lie near the upper border (TPR p48)."
    },
    {
        "id": "spot_ch01_pseudo_class3",
        "title": "Upper Arch Inside the Lower",
        "clue": "Edentulous casts where the narrow upper ridge sits within the wider lower ridge.",
        "diagnosis": "Pseudo-class 3 ridge relation.",
        "viva_pearl": "The maxilla resorbs centripetally and the mandible centrifugally (TPR p48; TP2 p254)."
    },
    {
        "id": "spot_ch01_labial_notch",
        "title": "V-Shaped Notch in a Flange",
        "clue": "A narrow V-shaped notch in the midline of the front flange of an upper denture.",
        "diagnosis": "Relief for the labial frenum.",
        "viva_pearl": "The buccal frenum needs wider relief (TPR p61; TP2 p26)."
    },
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
        "id": "spot_ch03_type3_stomatitis",
        "title": "Granular Red Palate",
        "clue": "Denture removed; the centre of the hard palate is red with a granular surface.",
        "diagnosis": "Newton type 3 denture stomatitis (inflammatory papillary hyperplasia).",
        "viva_pearl": "Associated with denture plaque; cryosurgery to remove crypts (TPR p109-114)."
    },
    {
        "id": "spot_ch03_epulis",
        "title": "Folds in the Vestibule",
        "clue": "Folds of tissue in the front vestibule with a groove where the denture border rests.",
        "diagnosis": "Epulis fissuratum (denture irritation hyperplasia).",
        "viva_pearl": "From an unstable denture or a thin overextended flange (TPR p114-116)."
    },
    {
        "id": "spot_ch03_combination_opg",
        "title": "OPG With Lower Front Teeth Only",
        "clue": "Overhanging maxillary tuberosity, resorbed posterior mandible and extruded lower anterior teeth.",
        "diagnosis": "Combination syndrome (Kelly, 1972).",
        "viva_pearl": "Usual cause: inadequate posterior occlusion (TPR p117-119)."
    },
    {
        "id": "spot_ch03_angular_cheilitis",
        "title": "Cracks at the Corner of the Mouth",
        "clue": "Crusted fissure at the commissure that does not extend on to the inner mucosa.",
        "diagnosis": "Angular cheilitis.",
        "viva_pearl": "Restore the vertical dimension and treat the infection (TPR p127-128)."
    },
    {
        "id": "spot_ch03_mandibular_tori",
        "title": "Lumps Inside the Lower Arch",
        "clue": "Rounded bony swellings on the lingual side of the mandible in the premolar area.",
        "diagnosis": "Torus mandibularis.",
        "viva_pearl": "All mandibular tori are removed before a complete denture (TPR p141)."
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
    },
    {
        "id": "spot_ch04_window_tray",
        "title": "Custom Tray with an Anterior Opening",
        "clue": "Acrylic custom tray with its labial anterior segment cut away over a soft, mobile anterior ridge.",
        "diagnosis": "Custom tray with window for a flabby, displaceable anterior ridge.",
        "viva_pearl": "ZOE under the tray, then impression plaster injected through the window: minimal pressure on the flabby tissue (TPR p309)."
    },
    {
        "id": "spot_ch04_split_remount_plate",
        "title": "Paired Plates on a Cast Base",
        "clue": "Metal disc embedded in the base of a master cast, mating with a second plate held by a locking pin in the mounting plaster.",
        "diagnosis": "Split remounting plates (female in cast, male in mounting) for cast indexing.",
        "viva_pearl": "Precise, rapid remounting but expensive; TP2 calls it the most preferable indexing method."
    },
    {
        "id": "spot_ch05_shellac_glossy",
        "title": "Shiny Patches Inside a Brown Base Plate",
        "clue": "Brown thermoplastic base plate whose tissue surface shows glossy areas after adaptation on the cast.",
        "diagnosis": "Improperly adapted shellac record base.",
        "viva_pearl": "Glossy tissue surface means poor adaptation: reheat locally and readapt; reinforce with wire and stabilize (TPR p351)."
    },
    {
        "id": "spot_ch05_fox_plane",
        "title": "Flat Plate Held on the Upper Rim",
        "clue": "Metal plate with an extraoral arm resting on the maxillary wax rim, compared with a tongue blade along the ala-tragus line.",
        "diagnosis": "Fox plane checking the occlusal plane.",
        "viva_pearl": "Plane parallel to Camper's (ala-tragal) line in profile and to the interpupillary line from the front (TPR p375-377)."
    },
    {
        "id": "spot_ch06_rounded_apex",
        "title": "Arrow Tracing With a Blunt Tip",
        "clue": "Chalk-coated plate showing protrusive and lateral lines that meet in a rounded curve instead of a point.",
        "diagnosis": "Gothic arch tracing with a round apex.",
        "viva_pearl": "Weak retrusive movement: retrain the patient and repeat; only a sharp apex gives centric relation (TPR p495)."
    },
    {
        "id": "spot_ch06_nick_notch",
        "title": "V-Cuts on an Upper Wax Rim",
        "clue": "Maxillary wax rim with V-shaped cuts across the molar region and a shorter V-cut in the premolar region, opposing a lower rim with a posterior trough.",
        "diagnosis": "Nick and notch indexing for a static centric relation record.",
        "viva_pearl": "Notch stops anteroposterior movement, nick stops lateral movement; recommended over heat or pin sealing (TPR p480-481)."
    },
    {
        "id": "spot_ch07_mean_value",
        "title": "Articulator With a Thread Around It",
        "clue": "Articulator with spring-loaded condylar slots, a thin horizontal pin through the incisal pin and a thread running from it to the posterior horizontal arms.",
        "diagnosis": "Mean value articulator (Class IIA) prepared for articulation.",
        "viva_pearl": "The thread is the occlusal plane; shafts 110 mm apart, slots 30 deg, incisal table 5 deg (TPR p542-545)."
    },
    {
        "id": "spot_ch07_protrusive_gap",
        "title": "Protrusive Record That Will Not Seat",
        "clue": "Rims on a semi-adjustable articulator with a protrusive record between them; notches do not match and the incisal pin is off the table.",
        "diagnosis": "Horizontal condylar inclination not yet set.",
        "viva_pearl": "Loosen the locknuts and move the upper member until the rims seat and the pin touches; the reading is the HCI (TPR p560-562)."
    },
    {
        "id": "spot_ch08_posterior_gap",
        "title": "Trial Dentures Moved Forward",
        "clue": "Trial dentures on an articulator in protrusion: incisors meet edge to edge while the molars are clearly apart.",
        "diagnosis": "Loss of protrusive balance (Christensen's phenomenon).",
        "viva_pearl": "Flatten the incisal guidance, or raise the compensating curve, cusp angle or posterior plane (TP2 p212-213)."
    },
    {
        "id": "spot_ch08_lingualized",
        "title": "Upper Cusped, Lower Flat Teeth",
        "clue": "Coronal view of dentures with a cusped upper molar whose palatal cusp rests in a wide, shallow lower fossa; the buccal cusps are clear of each other.",
        "diagnosis": "Lingualized occlusion.",
        "viva_pearl": "Payne 1941, term by Pound (TPR); Gysi 1927 (TP2). Myerson MC and CC moulds are made for it."
    },
    {
        "id": "spot_ch08_ramp",
        "title": "Acrylic Slope Behind Flat Lower Teeth",
        "clue": "Lower denture with nonanatomic teeth and a raised acrylic slope behind the last molar that touches the upper denture in protrusion.",
        "diagnosis": "Balancing ramp used with monoplane teeth.",
        "viva_pearl": "Gives posterior contact in protrusion for nonanatomic teeth (Sears; TP2 p207; TPR p588)."
    },
    {
        "id": "spot_ch09_papilla_line",
        "title": "Line Across a Maxillary Cast",
        "clue": "Maxillary cast with a line through the distal border of the incisive papilla, at right angles to the midline, carried to the edge of the cast.",
        "diagnosis": "Locating the canine tips to find the width of the anterior teeth.",
        "viva_pearl": "Canine tips lie near where the line meets the labial surface of the occlusal rim (TPR p599)."
    },
    {
        "id": "spot_ch09_shade_nose",
        "title": "Shade Tab Beside the Nose",
        "clue": "Operator holds a shade tab along the side of the patient's nose, eyes half closed.",
        "diagnosis": "Shade selection for an edentulous patient with the squint test.",
        "viva_pearl": "Side of the nose gives hue, chroma and value; the tab that fades first is the right one (TPR p613-614)."
    },
    {
        "id": "spot_ch09_diatoric",
        "title": "Holes in the Base of a Tooth",
        "clue": "Porcelain posterior tooth seen from below with a channel opening on its undersurface; the matching anterior tooth has metal pins.",
        "diagnosis": "Diatoric (and pin) retention of porcelain denture teeth.",
        "viva_pearl": "Porcelain does not bond chemically to the base; resin teeth do (TPR p627)."
    },
    {
        "id": "spot_ch10_pound_line",
        "title": "Line on a Lower Trial Base",
        "clue": "Lower record base with a line drawn from the lingual side of the retromolar pad to the mesial of the canine.",
        "diagnosis": "Pound line, the lingual limit for the lower posterior teeth.",
        "viva_pearl": "Lingual cusps beyond this line restrict tongue space (TPR p650)."
    },
    {
        "id": "spot_ch10_glass_plate",
        "title": "Upper Set-up on a Glass Plate",
        "clue": "Maxillary trial denture resting on a glass plate; the lateral incisors and second molars are clear of the glass.",
        "diagnosis": "Checking the maxillary arrangement against the occlusal plane.",
        "viva_pearl": "Central, canine, first premolar buccal, second premolar both and first molar mesiopalatal cusps touch (TPR p668-683)."
    },
    {
        "id": "spot_ch10_neutral_projection",
        "title": "Pillars on a Lower Record Base",
        "clue": "Lower acrylic base with two vertical resin pillars in the premolar region and compound moulded around them.",
        "diagnosis": "Neutral zone record.",
        "viva_pearl": "The pillars hold the vertical dimension and support the low-fusing compound (TPR p711)."
    },
    {
        "id": "spot_ch11_mylar",
        "title": "Strip Between the Posterior Teeth",
        "clue": "Thin transparent strip held between the trial dentures in the molar region while the patient bites.",
        "diagnosis": "Mylar strip test for evenness of occlusal contact.",
        "viva_pearl": "The force to remove it should be similar on both sides (TPR p728)."
    },
    {
        "id": "spot_ch11_mirror_ah",
        "title": "Mouth Mirror Behind the Upper Denture",
        "clue": "Mirror held at the distal end of the maxillary trial denture while the patient says ah.",
        "diagnosis": "Checking the posterior palatal seal.",
        "viva_pearl": "There should be no gap between the tissue and the denture (TP2 p228)."
    },
    {
        "id": "spot_ch11_midline_shift",
        "title": "Midlines That Do Not Match",
        "clue": "Trial dentures in occlusion with the lower midline to one side of the upper midline.",
        "diagnosis": "Error in the centric relation record.",
        "viva_pearl": "The mandible shifted laterally while centric was recorded (TPR p727)."
    },
    {
        "id": "spot_ch12_flask",
        "title": "Brass Container in Three Parts",
        "clue": "A rounded box with a base, a body and a lid with holes, held in a clamp.",
        "diagnosis": "Dental flask.",
        "viva_pearl": "The three-pour technique makes deflasking easier (TPR p756)."
    },
    {
        "id": "spot_ch12_flash",
        "title": "Pink Resin Squeezed From a Flask",
        "clue": "Flask in a bench press with a rim of excess resin along the junction of its halves.",
        "diagnosis": "Flash during trial closure.",
        "viva_pearl": "Trim it and repeat until none appears; final closure is without cellophane (TPR p775-776)."
    },
    {
        "id": "spot_ch12_raised_pin",
        "title": "Incisal Pin Off the Table",
        "clue": "Processed dentures remounted on their casts; the incisal pin does not reach the incisal table.",
        "diagnosis": "Increased vertical dimension due to processing error.",
        "viva_pearl": "Correct by selective grinding until the pin touches the centre of the table (TPR p793-796)."
    },
    {
        "id": "spot_ch12_three_cuts",
        "title": "Three Saw Cuts in a Stone Mould",
        "clue": "Investing stone with one cut in the front and one at each back corner.",
        "diagnosis": "Deflasking of the second pour.",
        "viva_pearl": "A plaster knife in the cuts prises the stone away (TPR p786)."
    },
    {
        "id": "spot_ch13_pip",
        "title": "White Paste on the Tissue Surface",
        "clue": "Lower denture coated with white paste, with pink base showing at two spots.",
        "diagnosis": "Pressure indicating paste showing pressure spots.",
        "viva_pearl": "The bare areas are trimmed; streaks would mean no contact (TPR p817-818)."
    },
    {
        "id": "spot_ch13_remount_cast",
        "title": "Plaster in a Finished Denture",
        "clue": "Quick setting plaster filling the tissue surface up to the peripheral roll.",
        "diagnosis": "Remount cast for clinical remounting.",
        "viva_pearl": "Undercuts are blocked out first and the external surface is left free (TPR p826-828)."
    },
    {
        "id": "spot_ch13_occlusal_wax",
        "title": "Wax Strip Over the Lower Teeth",
        "clue": "Wax strips on the posterior teeth with perforated points after closing in centric.",
        "diagnosis": "Occlusal wax showing premature contacts.",
        "viva_pearl": "Mark the penetrations with a pencil and relieve them (TPR p822-824)."
    },
    {
        "id": "spot_ch13_adhesive_beads",
        "title": "Beads on the Fitting Surface",
        "clue": "Several short beads of cream spread over the tissue surface of an upper denture.",
        "diagnosis": "Denture adhesive cream.",
        "viva_pearl": "The surface is dried first; use the least effective amount (TPR p842-844)."
    },
    {
        "id": "spot_ch14_tracing_compound_border",
        "title": "Green Compound on a Finished Denture",
        "clue": "A finished lower denture with green compound added at the borders.",
        "diagnosis": "Correction of underextended borders.",
        "viva_pearl": "The compound is replaced with new resin (TPR p854-857)."
    },
    {
        "id": "spot_ch14_coronoid_flange",
        "title": "White Paste on an Upper Flange",
        "clue": "Paste wiped off on the distobuccal flange after the patient moves the jaw from side to side.",
        "diagnosis": "Thick distobuccal flange struck by the coronoid process.",
        "viva_pearl": "Trim the marked area (TPR p871-872)."
    },
    {
        "id": "spot_ch14_overextended_border_pip",
        "title": "Bare Edge in White Paste",
        "clue": "Lower denture coated with paste, with pink base showing along the border.",
        "diagnosis": "Overextended border shown by PIP.",
        "viva_pearl": "Trim the marked border; overextension displaces the denture (TPR p867-868)."
    },
    {
        "id": "spot_ch15_conditioner",
        "title": "Soft Lining Being Trimmed",
        "clue": "Scissors cutting excess white, rubbery material at the border of an upper denture.",
        "diagnosis": "Tissue conditioner on the impression surface.",
        "viva_pearl": "Changed every 3-4 days until the tissues heal (TPR p890)."
    },
    {
        "id": "spot_ch15_palatal_holes",
        "title": "Bur Making Holes in the Palate",
        "clue": "A bur drills a row of holes through the palatal part of a denture.",
        "diagnosis": "Relief of hydrostatic pressure before a closed-mouth reline impression.",
        "viva_pearl": "Holes are 5-6 mm apart on the grooved outline (TPR p900-901)."
    },
    {
        "id": "spot_ch15_plaster_index",
        "title": "Tooth Marks in Plaster",
        "clue": "A plaster platform on the lower member of an articulator with shallow tooth indentations.",
        "diagnosis": "Index or key of the denture teeth.",
        "viva_pearl": "The teeth penetrate 2 mm; it holds their relation to the cast (TPR p909-911)."
    },
    {
        "id": "spot_ch15_rebase_trim",
        "title": "Row of Teeth Without a Base",
        "clue": "Denture teeth joined by a narrow strip of pink resin.",
        "diagnosis": "Denture trimmed for rebasing.",
        "viva_pearl": "Only the teeth and about 2 mm of base remain (TPR p903-905)."
    },
    {
        "id": "spot_ch15_fracture_sticks",
        "title": "Sticks Across a Denture",
        "clue": "Two wooden sticks waxed across the teeth of a lower denture.",
        "diagnosis": "Fractured denture reassembled for repair.",
        "viva_pearl": "Sticky wax with wooden sticks holds the pieces while the stone cast is poured (TPR p921-923)."
    },
    {
        "id": "spot_ch16_u_template",
        "title": "U-shaped Metal Plate",
        "clue": "A thin U-shaped metal plate, slightly convex below, lies on the lower natural teeth.",
        "diagnosis": "Yurkstas occlusal template.",
        "viva_pearl": "It identifies the cusps to be adjusted before a single complete denture (TPR p942)."
    },
    {
        "id": "spot_ch16_supraerupted_premolar",
        "title": "A Premolar Above the Line",
        "clue": "Lower cast with one premolar standing above the occlusal plane, opposing an edentulous maxilla.",
        "diagnosis": "Supraerupted tooth deranging the occlusal plane.",
        "viva_pearl": "Correct by selective grinding before the final impression (TPR p941-947)."
    },
    {
        "id": "spot_ch16_amalgam_stops",
        "title": "Silver Areas in Acrylic Teeth",
        "clue": "Acrylic denture teeth with metallic restorations following the articulating paper marks.",
        "diagnosis": "Acrylic resin teeth with amalgam stops.",
        "viva_pearl": "Recommended by Winkler; wears better than acrylic alone (TPR p949)."
    },
    {
        "id": "spot_ch16_combination",
        "title": "Upper Denture, Lower Incisors Only",
        "clue": "Occlusal plane is high in front and low behind; the anterior ridge is flabby and the tuberosities are large.",
        "diagnosis": "Combination syndrome.",
        "viva_pearl": "Kelly, 1972; fulcrum in the cuspid-bicuspid region (TPR p955-958)."
    },
    {
        "id": "spot_ch17_wax_spacer_teeth",
        "title": "Thick Wax Over Teeth",
        "clue": "Partially edentulous cast with red wax over the ridges and front teeth, and three small windows cut in it.",
        "diagnosis": "Spacer and stops for the single impression tray of an immediate denture.",
        "viva_pearl": "2 mm over ridges, 4 mm over teeth; one anterior and two molar stops (TPR p969-971)."
    },
    {
        "id": "spot_ch17_dual_impression",
        "title": "Two Materials in One Impression",
        "clue": "Purple impression of the edentulous areas sitting inside a yellow impression of the front teeth.",
        "diagnosis": "Dual impression technique.",
        "viva_pearl": "The handle is cut off and alginate in a stock tray picks up the first impression (TPR p973-976)."
    },
    {
        "id": "spot_ch17_wax_teeth_cast",
        "title": "Red Teeth on a Stone Cast",
        "clue": "A stone cast in which the lower teeth are made of red wax.",
        "diagnosis": "Processing cast for an interim immediate denture.",
        "viva_pearl": "Wax is poured into the tooth impressions up to the gingival margin (TPR p985-987)."
    },
    {
        "id": "spot_ch17_blanched_guide",
        "title": "White Patch Under a Clear Plate",
        "clue": "Clear acrylic plate over fresh sockets with a white area of mucosa beneath it.",
        "diagnosis": "Surgical guide showing a pressure area.",
        "viva_pearl": "Relieve the denture or modify the bone and soft tissue (TPR p982-983)."
    },
    {
        "id": "spot_ch18_flipper",
        "title": "Pink Plate With Two Teeth",
        "clue": "All-acrylic partial denture with bent wire clasps and no metal framework.",
        "diagnosis": "Acrylic partial denture (flipper).",
        "viva_pearl": "Entirely tissue supported; temporary use only, as it strips the gingiva (TPR p999-1000)."
    },
    {
        "id": "spot_ch18_surveyor_cast",
        "title": "Cast on a Tilting Table",
        "clue": "A partially edentulous cast fixed on a table under a vertical arm.",
        "diagnosis": "Diagnostic cast on a dental surveyor.",
        "viva_pearl": "Path of insertion: guide planes, undercuts, interferences, aesthetics (TPR p1013)."
    },
    {
        "id": "spot_ch18_refractory",
        "title": "Wax Lattice on a Coloured Cast",
        "clue": "A wax pattern of a denture framework on a cast that is not dental stone.",
        "diagnosis": "Waxed framework on a refractory cast.",
        "viva_pearl": "The cast is an investment material that withstands casting heat (TPR p1014)."
    },
    {
        "id": "spot_ch18_agar",
        "title": "Cast in Jelly",
        "clue": "A master cast being copied in a thick gel inside a flask.",
        "diagnosis": "Duplication of the master cast with agar.",
        "viva_pearl": "Reversible hydrocolloid is the material of choice (TPR p1014)."
    },
    {
        "id": "spot_ch19_overerupted",
        "title": "Molar Hanging Into the Gap",
        "clue": "An upper molar lies well below its neighbours, opposite a lower edentulous space.",
        "diagnosis": "Supraerupted tooth.",
        "viva_pearl": "Class I none, II enameloplasty, III cast restoration, IV extract, endodontics or repositioning (TPR p1039-1040)."
    },
    {
        "id": "spot_ch19_tipped_molar",
        "title": "Leaning Molar",
        "clue": "A lower second molar leans forward over an edentulous first molar site.",
        "diagnosis": "Mesially tipped molar.",
        "viva_pearl": "High mesial survey line; blocks the lingual bar and traps food (TPR p1037)."
    },
    {
        "id": "spot_ch19_lip_support",
        "title": "Flat Upper Lip",
        "clue": "Profile photograph before and after an upper anterior partial denture.",
        "diagnosis": "Loss of lip support from anterior tooth loss.",
        "viva_pearl": "Anterior teeth give the acute nasolabial angle (TPR p1034-1036)."
    },
    {
        "id": "spot_ch20_class1",
        "title": "Both Ends Empty",
        "clue": "Lower cast with only the front teeth and premolars, and wax on both posterior ridges.",
        "diagnosis": "Kennedy Class I.",
        "viva_pearl": "Bilateral, posterior to the remaining teeth; most common (TPR p1050-1053)."
    },
    {
        "id": "spot_ch20_class3mod",
        "title": "Front Gap and a Molar Gap",
        "clue": "Upper cast with missing incisors and one missing first molar; the second molar is present.",
        "diagnosis": "Kennedy Class III modification 1.",
        "viva_pearl": "The posterior space decides; Class IV takes no modification (TPR p1054, p1064)."
    },
    {
        "id": "spot_ch20_class4",
        "title": "Wax Across the Midline",
        "clue": "Upper cast with a single anterior space that crosses the midline.",
        "diagnosis": "Kennedy Class IV.",
        "viva_pearl": "Single, bilateral, anterior to the remaining teeth (TPR p1050-1053)."
    },
    {
        "id": "spot_ch20_class5",
        "title": "Long Gap Behind a Lateral Incisor",
        "clue": "A long bounded space whose front abutment is a lateral incisor.",
        "diagnosis": "Applegate Class V.",
        "viva_pearl": "The anterior abutment is not suitable for support (TPR p1065-1066)."
    },
    {
        "id": "spot_ch21_horseshoe",
        "title": "Open-Backed Upper Framework",
        "clue": "Upper framework covering the cingula and lateral palate, with the middle and back of the palate open.",
        "diagnosis": "Horseshoe (U-shaped) major connector.",
        "viva_pearl": "Flexes at the open end, so it is not used in a distal extension (TPR p1145)."
    },
    {
        "id": "spot_ch21_kennedy_bar",
        "title": "Two Lower Bars",
        "clue": "Lower framework with one bar on the cingula and one in the lingual sulcus, joined near the first premolars.",
        "diagnosis": "Double lingual bar (Kennedy's bar).",
        "viva_pearl": "Upper bar 2 to 3 mm high and 1 mm thick (TPR p1159)."
    },
    {
        "id": "spot_ch21_tissue_stop",
        "title": "Small Square of Missing Wax",
        "clue": "Master cast with relief wax on a free-end ridge and a small square removed at the back.",
        "diagnosis": "Tissue stop.",
        "viva_pearl": "Prevents distortion of the framework during acrylic packing (TPR p1173)."
    },
    {
        "id": "spot_ch21_beading",
        "title": "Groove Across the Palate",
        "clue": "Shallow groove on the master cast along the posterior border of the planned connector.",
        "diagnosis": "Beading.",
        "viva_pearl": "0.5 to 1 mm, fading 6 mm from the gingival margin (TPR p1137)."
    },
    {
        "id": "spot_ch21_cingulum_seat",
        "title": "Inverted V on a Canine",
        "clue": "Maxillary canine with a half-moon seat above the cingulum.",
        "diagnosis": "Lingual (cingulum) rest seat.",
        "viva_pearl": "Nearer the centre of rotation than an incisal rest (TPR p1193)."
    },
    {
        "id": "spot_ch21p2_clasp_cone",
        "title": "Two Cones Base to Base",
        "clue": "Drawing of two cones sharing a base, with a clasp tip on the lower one.",
        "diagnosis": "Prothero's cone theory of clasp retention.",
        "viva_pearl": "Given in 1916; the common base is the height of contour (TPR p1210)."
    },
    {
        "id": "spot_ch21p2_embrasure",
        "title": "Clasp With No Space",
        "clue": "Two adjacent molars with clasp arms crossing both marginal ridges.",
        "diagnosis": "Embrasure (modified crib) clasp.",
        "viva_pearl": "Breaks if the teeth are not prepared enough (TPR p1236)."
    },
    {
        "id": "spot_ch21p2_ring",
        "title": "Clasp Round a Tipped Molar",
        "clue": "A single long arm encircles a tipped lower molar and ends mesiolingually.",
        "diagnosis": "Ring clasp.",
        "viva_pearl": "Needs an auxiliary bracing arm (TPR p1237)."
    },
    {
        "id": "spot_ch21p2_combination",
        "title": "Two Different Arms",
        "clue": "One clasp arm is a round wire and the other is a flat casting.",
        "diagnosis": "Combination clasp.",
        "viva_pearl": "For a mesiobuccal undercut beside a distal extension (TPR p1245)."
    },
    {
        "id": "spot_ch21p2_modified_t",
        "title": "Bar Clasp With One Finger",
        "clue": "Bar clasp on a premolar; the T has lost its mesial finger.",
        "diagnosis": "Modified T clasp.",
        "viva_pearl": "Aesthetic, but no 180-degree encirclement (TPR p1251)."
    },
    {
        "id": "spot_ch21p2_indirect",
        "title": "Rest Far From the Saddle",
        "clue": "Rests on both first premolars in front of bilateral free-end saddles, away from the clasps.",
        "diagnosis": "Indirect retainers in Class I.",
        "viva_pearl": "They prevent rotation, not displacement (TPR p1262-1265)."
    },
    {
        "id": "spot_ch21p2_tube_tooth",
        "title": "Tooth With a Channel",
        "clue": "Denture premolar with a vertical hole in its ridge surface, and a metal post on the framework.",
        "diagnosis": "Tube tooth.",
        "viva_pearl": "For a single premolar; cannot be relined (TPR p1277-1278)."
    },
    {
        "id": "spot_ch22_macroglossia_diabetes",
        "title": "Loose Teeth, Dry Mouth",
        "clue": "Partially edentulous patient with a dry mouth, large tongue and rapid bone loss.",
        "diagnosis": "Uncontrolled diabetes.",
        "viva_pearl": "Bruises easily and heals slowly, so the denture is less comfortable (TPR p1287)."
    },
    {
        "id": "spot_ch22_cast_base",
        "title": "Seven-Sided Base",
        "clue": "Dentulous cast whose base has two front surfaces meeting at the midline.",
        "diagnosis": "Trimmed maxillary diagnostic cast.",
        "viva_pearl": "The mandibular base has six sides (TP2 p317)."
    },
    {
        "id": "spot_ch22_extended_tray",
        "title": "Tray With Wax at the Back",
        "clue": "Perforated stock tray with red wax added along its posterior border.",
        "diagnosis": "Stock tray extended with baseplate wax.",
        "viva_pearl": "Green stick compound is the alternative (TPR p1307)."
    },
    {
        "id": "spot_ch22_mock_surgery",
        "title": "Scraped Tuberosity on a Cast",
        "clue": "Knife in a surveyor removes stone from the buccal side of the tuberosity.",
        "diagnosis": "Mock surgery.",
        "viva_pearl": "Shows how much surgical reduction is needed (TP2 p318)."
    },
    {
        "id": "spot_ch23_surveyor",
        "title": "Instrument With a Vertical Rod",
        "clue": "Metal platform, tilting table and a jointed horizontal arm that carries a vertical rod.",
        "diagnosis": "Dental surveyor (jointed arm: Williams).",
        "viva_pearl": "The rod represents the path of insertion; first used by Fortunati (TPR p1324)."
    },
    {
        "id": "spot_ch23_undercut_gauge",
        "title": "Rod With a Small Disc",
        "clue": "Thin metal rod with a circular plate at its tip, in three sizes.",
        "diagnosis": "Undercut gauge.",
        "viva_pearl": "0.010, 0.020 and 0.030 inch (TPR p1328)."
    },
    {
        "id": "spot_ch23_tripod",
        "title": "Crosses in Circles on a Cast",
        "clue": "Three widely spaced crosses, each in a circle, on the tissue surface of a cast.",
        "diagnosis": "Tripod marks (tissue surface indexing).",
        "viva_pearl": "They lie in one horizontal plane, outside the design (TPR p1367)."
    },
    {
        "id": "spot_ch23_anterior_gap",
        "title": "Dark Space Beside a Front Tooth",
        "clue": "Partial denture replaces incisors but a triangular gap shows beside the natural tooth.",
        "diagnosis": "Proximal undercut left by a vertical path of insertion.",
        "viva_pearl": "A posterior tilt closes it (TPR p1360)."
    },
    {
        "id": "spot_ch23_diagonal_line",
        "title": "Slanting Line on a Premolar",
        "clue": "Survey line starts high beside the space and ends low at the far side.",
        "diagnosis": "Diagonal survey line.",
        "viva_pearl": "Reverse circlet, hairpin, T or modified T clasp (TPR p1375)."
    },
    {
        "id": "spot_ch23_arbitrary_blockout",
        "title": "Red Wax Round the Cast",
        "clue": "Master cast with untrimmed wax in the gingival crevices and labial undercuts.",
        "diagnosis": "Arbitrary block out.",
        "viva_pearl": "Reduces distortion during duplication (TPR p1381)."
    },
    {
        "id": "spot_ch23_internal_rest",
        "title": "Box-Shaped Rest Seat",
        "clue": "Crown with a rest seat that has vertical walls and a flat floor.",
        "diagnosis": "Internal rest seat.",
        "viva_pearl": "Contraindicated with a distal extension base (TPR p1336-1337)."
    },
    {
        "id": "spot_ch24_split_connector",
        "title": "Major Connector With a Horizontal Slit",
        "clue": "Lingual connector cut along its length into an upper and a lower part.",
        "diagnosis": "Split major connector (type II stress breaker).",
        "viva_pearl": "Upper unit carries rests and retainers; lower unit carries the base (TP2 p414)."
    },
    {
        "id": "spot_ch24_hinge",
        "title": "Hinge Beside the Last Abutment",
        "clue": "Metal joint between the clasp unit and the distal extension base.",
        "diagnosis": "Type I stress breaker.",
        "viva_pearl": "Dalbo, Crismani or ASC 52 (TPR p1423)."
    },
    {
        "id": "spot_ch24_coloured_cast",
        "title": "Cast With Coloured Lines",
        "clue": "Diagnostic cast marked in red, black, blue and brown.",
        "diagnosis": "Designed diagnostic cast.",
        "viva_pearl": "Blue is acrylic, brown is metal, red needs preparation (TPR p1433-1434)."
    },
    {
        "id": "spot_ch24_lone_canine",
        "title": "Canine Standing Alone",
        "clue": "Lateral incisor and all posterior teeth are missing beside a canine.",
        "diagnosis": "Lone-standing terminal abutment.",
        "viva_pearl": "Fixed partial denture to the central incisor (TPR p1413)."
    },
    {
        "id": "spot_ch24_high_denture",
        "title": "Base Above the Occlusal Plane",
        "clue": "Distal extension base sits high at rest and drops when the patient bites.",
        "diagnosis": "Denture made by physiologic basing.",
        "viva_pearl": "Premature contact is the usual complaint (TPR p1428)."
    },
    {
        "id": "spot_ch24_wedging",
        "title": "Reverse Circlet With Two Rests",
        "clue": "Reverse circlet clasp on a premolar, with an extra rest on the next tooth.",
        "diagnosis": "Extra rest to prevent wedging.",
        "viva_pearl": "Used with a distobuccal undercut (TPR p1409)."
    },
    {
        "id": "spot_ch25_conditioner",
        "title": "Red, Sore Ridge Under an Old Denture",
        "clue": "Inflamed mucosa with distorted rugae in a wearer of an ill-fitting partial denture.",
        "diagnosis": "Abused tissue that needs conditioning.",
        "viva_pearl": "Rest the tissue or use a tissue conditioner before any impression (TPR p1454)."
    },
    {
        "id": "spot_ch25_supraerupted",
        "title": "Long Upper Molar",
        "clue": "Upper molar hangs into the lower edentulous space.",
        "diagnosis": "Supraerupted tooth with an uneven occlusal plane.",
        "viva_pearl": "Start with the simplest method: enameloplasty (TPR p1456)."
    },
    {
        "id": "spot_ch25_coping",
        "title": "Low Metal Dome on a Root",
        "clue": "Short metal cap 2 to 3 mm above the gingiva, distal to an edentulous space.",
        "diagnosis": "Overdenture abutment with a coping.",
        "viva_pearl": "It avoids a distal extension (TPR p1460; TP2 p324)."
    },
    {
        "id": "spot_ch25_dimple",
        "title": "Shallow Hollow Near the Gingiva",
        "clue": "Smooth oval hollow at the line angle of a premolar with vertical sides.",
        "diagnosis": "Dimple.",
        "viva_pearl": "0.010 inch deep, 4 by 2 mm (TPR p1469)."
    },
    {
        "id": "spot_ch25_embrasure_seat",
        "title": "Groove Across Two Molars",
        "clue": "Channel over the embrasure of two adjacent molars, with the contact intact.",
        "diagnosis": "Rest seat for an embrasure clasp.",
        "viva_pearl": "1.5 to 2 mm wide, 1 to 1.5 mm deep (TPR p1476)."
    },
    {
        "id": "spot_ch25_incisal_notch",
        "title": "Notch on a Canine Edge",
        "clue": "Rounded notch on the incisal edge, 2 to 3 mm from the corner.",
        "diagnosis": "Incisal rest seat.",
        "viva_pearl": "Prepared only on enamel (TPR p1480)."
    },
    {
        "id": "spot_ch26_hindels_tray",
        "title": "Stock Tray With Two Holes",
        "clue": "Perforated lower stock tray with one large opening on each side at the back.",
        "diagnosis": "Hindels' stock tray.",
        "viva_pearl": "Fingers press directly on the first impression (TPR p1505)."
    },
    {
        "id": "spot_ch26_bite_rim",
        "title": "Small Tray With a Wax Rim",
        "clue": "Lower tray covers only the distal extension ridge, with a rim touching the upper teeth.",
        "diagnosis": "McLean's functional impression.",
        "viva_pearl": "The patient supplies the biting force (TPR p1501)."
    },
    {
        "id": "spot_ch26_framework_tray",
        "title": "Framework With Acrylic Trays",
        "clue": "Metal framework carrying pink acrylic trays on both distal extensions.",
        "diagnosis": "Special tray for the altered cast technique.",
        "viva_pearl": "Used for fluid wax or selective pressure impressions (TPR p1509)."
    },
    {
        "id": "spot_ch26_cut_cast",
        "title": "Cast With the Ridges Cut Off",
        "clue": "Lower master cast without distal ridges and with grooves on its cut sides.",
        "diagnosis": "Master cast prepared for the altered cast technique.",
        "viva_pearl": "Grooves hold the new stone (TPR p1515)."
    },
    {
        "id": "spot_ch26_two_colour_cast",
        "title": "Two-Coloured Lower Cast",
        "clue": "Tooth part in one stone and both distal ridges in another colour.",
        "diagnosis": "Altered cast.",
        "viva_pearl": "Ridge is in functional form and teeth are in anatomic form (TPR p1519)."
    },
    {
        "id": "spot_ch27_duplicator",
        "title": "Machine With a Tap Above a Flask",
        "clue": "Heated tank with a nozzle over a round flask, with a fan below the table.",
        "diagnosis": "Agar duplicator.",
        "viva_pearl": "Agar is liquefied at 100 degrees C and poured at 50 to 60 (TPR p1530)."
    },
    {
        "id": "spot_ch27_sprue_roll",
        "title": "Pink Wax Rod Through a Cast",
        "clue": "Refractory cast with a wax roll passing through its base and yellow wax branches on top.",
        "diagnosis": "Multiple spruing of a framework.",
        "viva_pearl": "The hole is 9 mm and the roll projects 10 mm (TPR p1548-1549)."
    },
    {
        "id": "spot_ch27_induction",
        "title": "Casting Arm With a Copper Coil",
        "clue": "Casting machine with a crucible above a coil and counterweights on one end.",
        "diagnosis": "Induction casting machine.",
        "viva_pearl": "Metal is watched through a blue lens (TPR p1556)."
    },
    {
        "id": "spot_ch27_paste",
        "title": "White Paste Rubbed Off the Metal",
        "clue": "Fitting surface of a framework coated white, with shiny metal at one spot.",
        "diagnosis": "Interference shown by pressure indicating paste.",
        "viva_pearl": "Trim there and repeat until the rests seat (TPR p1561)."
    },
    {
        "id": "spot_ch27_wax_paths",
        "title": "Grooved Wax Rim",
        "clue": "Wide hard wax rim on a framework with smooth grooves cut by opposing cusps.",
        "diagnosis": "Functionally generated path.",
        "viva_pearl": "It is boxed and poured in stone (TPR p1571)."
    },
    {
        "id": "spot_ch27_shade",
        "title": "Row of Shade Tabs",
        "clue": "Tooth-coloured tabs on a holder beside a natural incisor.",
        "diagnosis": "Shade guide.",
        "viva_pearl": "Moisten the tab, use daylight and decide quickly (TPR p1576)."
    },
    {
        "id": "spot_ch28_paste",
        "title": "White Paste With Bare Pink Patches",
        "clue": "Tissue surface of a denture base coated white, with pink resin showing in one area.",
        "diagnosis": "Interference shown by pressure indicating paste.",
        "viva_pearl": "Relieve a little and repeat (TPR p1594)."
    },
    {
        "id": "spot_ch28_mylar",
        "title": "Clear Strip Between the Teeth",
        "clue": "Thin transparent strip held between premolars beside a partial denture.",
        "diagnosis": "Mylar strip test of natural tooth contact.",
        "viva_pearl": "If it slips out, the artificial teeth are high (TPR p1596)."
    },
    {
        "id": "spot_ch28_plier200",
        "title": "Plier With Three Beaks",
        "clue": "Orthodontic-type plier with two beaks on one side and one on the other.",
        "diagnosis": "Plier No. 200.",
        "viva_pearl": "For the retentive finger of a T-clasp, rarely needed (TPR p1603)."
    },
    {
        "id": "spot_ch28_pencil",
        "title": "Coloured Mark on the Vestibule",
        "clue": "Pencil mark around a red area beside a denture border.",
        "diagnosis": "Indelible pencil marking of a sore spot.",
        "viva_pearl": "It transfers to the denture base (TPR p1608)."
    },
    {
        "id": "spot_ch29_alginate",
        "title": "Set Alginate Under a Saddle",
        "clue": "Partial denture turned over, with a layer of alginate 3 mm thick on the tissue side.",
        "diagnosis": "Test showing the need for a reline.",
        "viva_pearl": "Two to three millimetres is the indication (TPR p1617)."
    },
    {
        "id": "spot_ch29_dovetail",
        "title": "Notched Fracture Line",
        "clue": "Two pieces of pink base on a stone cast with interlocking cuts along the break.",
        "diagnosis": "Dovetailed fracture ready for repair resin.",
        "viva_pearl": "The cuts hold the new resin (TPR p1625)."
    },
    {
        "id": "spot_ch29_tape",
        "title": "Tape on the Outside of a Denture",
        "clue": "Partial denture with adhesive tape on its polished surface and fresh resin inside.",
        "diagnosis": "Chairside reline.",
        "viva_pearl": "Tape keeps resin off the outer surface (TPR p1620)."
    },
    {
        "id": "spot_ch29_facing",
        "title": "Chipped Porcelain on a Metal Backing",
        "clue": "Denture incisor with metal showing where the porcelain has broken away.",
        "diagnosis": "Fractured porcelain facing.",
        "viva_pearl": "Replace the whole facing with the same shade and mould (TPR p1627)."
    },
    {
        "id": "spot_ch30_matrix",
        "title": "Stone Block Against the Labial Side of a Cast",
        "clue": "Cast with a V-notch and a stone piece holding an acrylic incisor with two holes.",
        "diagnosis": "Stone matrix technique for an interim denture.",
        "viva_pearl": "The matrix is 8 to 10 mm thick; the holes are diatorics (TPR p1647)."
    },
    {
        "id": "spot_ch30_swinglock",
        "title": "Framework With a Bar in Front of the Teeth",
        "clue": "Mandibular framework with a lingual plate and a labial bar hinged at one end.",
        "diagnosis": "Swing-lock removable partial denture.",
        "viva_pearl": "Described by Simmons in 1963 (TPR p1668)."
    },
    {
        "id": "spot_ch30_rpi",
        "title": "Small Bar Rising to the Middle of the Tooth",
        "clue": "Premolar beside a saddle with a mesial rest, a short distal plate and an I-shaped bar.",
        "diagnosis": "RPI assembly.",
        "viva_pearl": "Krol, 1973: the plate contacts only 1 mm (TPR p1678)."
    },
    {
        "id": "spot_ch30_clip",
        "title": "Metal Clip Inside a Denture",
        "clue": "Tissue surface of a denture with a metal sleeve that fits over a bar.",
        "diagnosis": "Clip of a bar-retained implant overdenture.",
        "viva_pearl": "Hader clips are used in the tissue surface (TP2 p471)."
    },
    {
        "id": "spot_ch30_clasp_bridge",
        "title": "Tiny Denture With Four Clasp Arms",
        "clue": "Cast with one short saddle on one side and clasps on both neighbouring teeth.",
        "diagnosis": "Unilateral denture (clasp bridge).",
        "viva_pearl": "Danger of aspiration (TPR p1670)."
    },
    {
        "id": "spot_ch30_spoon",
        "title": "Pink Plate Clear of All Teeth",
        "clue": "Acrylic palate with two incisors, its border away from the gingival margins.",
        "diagnosis": "Spoon denture.",
        "viva_pearl": "Border is 3 to 4 mm from the gingiva (TPR p1692)."
    },
    {
        "id": "spot_ch30_disjunct",
        "title": "Two Saddles Pinned to a Bar",
        "clue": "Anterior metal part with bars running back to separate posterior saddles.",
        "diagnosis": "Disjunct denture.",
        "viva_pearl": "The connecting bar acts as a stress breaker (TPR p1696)."
    },
    {
        "id": "spot_ch31_spring",
        "title": "Palatal Bar to a Single Incisor",
        "clue": "Metal bar running over the palate from a premolar crown to an upper central incisor.",
        "diagnosis": "Spring cantilever fixed partial denture.",
        "viva_pearl": "Used to keep a diastema; not for the mandible (TPR p1715-1716)."
    },
    {
        "id": "spot_ch31_andrews",
        "title": "Bar Between Two Crowns",
        "clue": "Two cemented crowns joined by a bar, with a separate set of teeth on a pink flange.",
        "diagnosis": "Andrews bridge.",
        "viva_pearl": "For extensive ridge loss; the sleeve clips onto the bar (TPR p1717)."
    },
    {
        "id": "spot_ch31_resin_facing",
        "title": "Tooth-Coloured Facing, Metal Edge",
        "clue": "Crown with a tooth-coloured labial surface and metal showing at the incisal edge.",
        "diagnosis": "Metal crown with resin facing.",
        "viva_pearl": "Contact must be on metal; resin wears (TPR p1721-1722)."
    },
    {
        "id": "spot_ch31_telescope",
        "title": "Gold Cap Under a Crown",
        "clue": "Thin gold coping cemented on a tipped tooth, with a second crown that slides over it.",
        "diagnosis": "Telescopic crown.",
        "viva_pearl": "Introduced by Peeso in 1916 (TP2 p630)."
    },
    {
        "id": "spot_ch32_ovate",
        "title": "Pontic Rising From the Gum",
        "clue": "Upper incisor pontic whose rounded base sits in a dip in the ridge.",
        "diagnosis": "Ovate pontic.",
        "viva_pearl": "For fresh sockets and broad flat ridges; needs meticulous hygiene (TPR p1749-1750)."
    },
    {
        "id": "spot_ch32_sanitary",
        "title": "Bridge With a Gap Beneath",
        "clue": "Lower molar pontic with a rounded undersurface clear of the ridge.",
        "diagnosis": "Sanitary (fish belly) pontic.",
        "viva_pearl": "Thickness more than 3 mm (TPR p1752)."
    },
    {
        "id": "spot_ch32_tenon",
        "title": "Dovetail Slot in a Crown",
        "clue": "Crown with a vertical keyway on its distal surface and a pontic with a matching key.",
        "diagnosis": "Tenon-mortise nonrigid connector.",
        "viva_pearl": "The segment with the mortise is cemented first (TPR p1777)."
    },
    {
        "id": "spot_ch32_siebert",
        "title": "Hollow on the Facial Side of the Ridge",
        "clue": "Edentulous ridge of normal height but thin faciolingually.",
        "diagnosis": "Siebert Class I ridge defect.",
        "viva_pearl": "Class II is loss of height; Class III is both (TPR p1764)."
    },
    {
        "id": "spot_ch32_trupontic",
        "title": "Porcelain Tooth With a Horizontal Slot",
        "clue": "Porcelain facing with a tubular horizontal slot in the lingual surface.",
        "diagnosis": "Trupontic.",
        "viva_pearl": "Slot and proximal bevels give retention (TP2 p533)."
    },
    {
        "id": "spot_ch33_jig",
        "title": "Resin Cap on Two Upper Incisors",
        "clue": "Small acrylic cap on the central incisors with a thin gap between the back teeth.",
        "diagnosis": "Anterior deprogramming jig.",
        "viva_pearl": "Leaves 1 mm between the posterior teeth (TPR p1808)."
    },
    {
        "id": "spot_ch33_spring_bow",
        "title": "Bow With Two Earpieces",
        "clue": "U-shaped spring steel frame with ear plugs, a bite fork and a pointer.",
        "diagnosis": "Hanau spring-bow, an arbitrary facebow.",
        "viva_pearl": "The pointer goes to the infraorbital notch (TPR p1793)."
    },
    {
        "id": "spot_ch33_peg_lateral",
        "title": "Small Cone-Shaped Upper Tooth",
        "clue": "Maxillary lateral incisor that tapers to a point.",
        "diagnosis": "Peg lateral: poor abutment form.",
        "viva_pearl": "The taper compromises retention (TPR p1836-1838)."
    },
    {
        "id": "spot_ch33_pier",
        "title": "One Tooth Between Two Gaps",
        "clue": "Second premolar standing alone with a space on each side.",
        "diagnosis": "Pier (intermediate) abutment.",
        "viva_pearl": "Needs a nonrigid connector on its distal side (TPR p1864)."
    },
    {
        "id": "spot_ch33_tilted",
        "title": "Lower Molar Leaning Forward",
        "clue": "Second molar tipped into the first molar space with bone loss on its mesial side.",
        "diagnosis": "Tilted molar abutment.",
        "viva_pearl": "Orthodontic uprighting is the treatment of choice (TPR p1852)."
    },
    {
        "id": "spot_ch33_telescopic",
        "title": "Metal Thimble on a Tilted Molar",
        "clue": "Cemented coping on a prepared molar, shaped to be parallel to the premolar.",
        "diagnosis": "Coping of a telescopic crown.",
        "viva_pearl": "The FPD is cemented over it (TPR p1854)."
    },
    {
        "id": "spot_ch34_canine",
        "title": "Only the Canines Touch",
        "clue": "Side photograph in lateral movement with all posterior teeth apart.",
        "diagnosis": "Canine-guided occlusion.",
        "viva_pearl": "A form of mutually protected occlusion (TPR p1905)."
    },
    {
        "id": "spot_ch34_group",
        "title": "All Side Teeth Touch",
        "clue": "Lateral movement with a worn canine and premolars and molars in contact.",
        "diagnosis": "Group function occlusion.",
        "viva_pearl": "Usually seen in older people (TPR p1891)."
    },
    {
        "id": "spot_ch34_wear",
        "title": "Flat Front Teeth",
        "clue": "Anterior teeth worn short, with tender jaw muscles and mobile molars.",
        "diagnosis": "Bruxism.",
        "viva_pearl": "Anterior teeth wear first (TPR p1897)."
    },
    {
        "id": "spot_ch34_clutch",
        "title": "Metal Tray With a Stem",
        "clue": "Two-piece metal tray cemented over the teeth with a rod in front.",
        "diagnosis": "Clutch of a kinematic facebow.",
        "viva_pearl": "It replaces the bite fork (TP2 p555)."
    },
    {
        "id": "spot_ch34_pantogram",
        "title": "Fine Lines on a Coated Plate",
        "clue": "Thin curved lines drawn by a stylus on a small grid near the condyle.",
        "diagnosis": "Pantogram.",
        "viva_pearl": "Programmes a fully adjustable articulator (TP2 p558)."
    },
    {
        "id": "spot_ch35_lip",
        "title": "Thin White Wall",
        "clue": "A thin sliver of enamel stands between the cut tooth and its neighbour.",
        "diagnosis": "Lip of enamel left for protection.",
        "viva_pearl": "It is removed with a probe (TPR p1984)."
    },
    {
        "id": "spot_ch35_lipping",
        "title": "Sharp Edge at the Margin",
        "clue": "A fragile ridge of enamel stands at the outer edge of a chamfer.",
        "diagnosis": "Lipping.",
        "viva_pearl": "More than half the diamond was sunk (TP2 p591)."
    },
    {
        "id": "spot_ch35_jorgensen",
        "title": "Falling Curve",
        "clue": "A graph falls steeply at first and then flattens as the taper increases.",
        "diagnosis": "Jorgensen's taper and retention curve.",
        "viva_pearl": "Hyperbolic; 1955 (TPR p1941)."
    },
    {
        "id": "spot_ch35_seating",
        "title": "Slot on the Buccal Wall",
        "clue": "A single 1 mm vertical groove in the middle of a prepared lower molar.",
        "diagnosis": "Seating groove.",
        "viva_pearl": "Stops rotation during cementation (TPR p1988)."
    },
    {
        "id": "spot_ch35_wing",
        "title": "Step Near the Contact",
        "clue": "A small vertical step where a deep labial cut meets a shallow lingual cut.",
        "diagnosis": "Wing of a metal-ceramic preparation.",
        "viva_pearl": "Conserves tooth structure (TP2 p599)."
    },
    {
        "id": "spot_ch35_halfmoon",
        "title": "Curved Crack Near the Gum",
        "clue": "A crescent-shaped break on the labial side of a jacket crown.",
        "diagnosis": "Half-moon fracture.",
        "viva_pearl": "Often in edge-to-edge occlusion (TP2 p603)."
    },
    {
        "id": "spot_ch35_offset",
        "title": "Inverted V on the Cusp",
        "clue": "A narrow ledge joins two proximal grooves on an upper premolar.",
        "diagnosis": "Occlusal offset.",
        "viva_pearl": "Forms a reinforcing staple of metal (TP2 p608)."
    },
    {
        "id": "spot_ch35_countersink",
        "title": "Small Seat in the Distal Fossa",
        "clue": "A tilted lower molar with an uncut distal surface and a small occlusal recess.",
        "diagnosis": "Proximal half crown with countersink.",
        "viva_pearl": "Resists mesial displacement (TPR p2060)."
    },
    {
        "id": "spot_ch35_pinledge",
        "title": "Three Tiny Holes",
        "clue": "Lingual surface of an upper incisor with two ledges and three small holes.",
        "diagnosis": "Conventional pinledge.",
        "viva_pearl": "A nylon bristle keeps them parallel (TPR p2089)."
    },
    {
        "id": "spot_ch36_svedopter",
        "title": "Metal Tube With a Round Plate",
        "clue": "Bent metal suction tube carrying a flat blade, clamped under the chin.",
        "diagnosis": "Svedopter.",
        "viva_pearl": "Avoid it with mandibular tori (TPR p2112)."
    },
    {
        "id": "spot_ch36_comprecap",
        "title": "Hollow White Cap",
        "clue": "Hollow cotton cylinder pressed over a prepared tooth with coloured foam.",
        "diagnosis": "Comprecap with Magic Foamcord.",
        "viva_pearl": "Left for 3-4 min (TPR p2117)."
    },
    {
        "id": "spot_ch36_packer",
        "title": "Double-Ended Thin Blade",
        "clue": "Hand instrument with short, angled, finely serrated tips.",
        "diagnosis": "Fischer's cord packer.",
        "viva_pearl": "Angle it towards the tooth (TPR p2124)."
    },
    {
        "id": "spot_ch36_expasyl",
        "title": "Greenish Paste Around a Tooth",
        "clue": "Thick paste ring in the sulcus of a prepared tooth.",
        "diagnosis": "Expasyl.",
        "viva_pearl": "Aluminium chloride; wash off after 3-4 min (TPR p2135)."
    },
    {
        "id": "spot_ch36_ground_plate",
        "title": "Plate Under the Thigh",
        "clue": "Box with a handpiece, a set of probes and a flat plate.",
        "diagnosis": "Electrosurgical unit with grounding plate.",
        "viva_pearl": "The plate completes the circuit (TPR p2142)."
    },
    {
        "id": "spot_ch37_agar_bath",
        "title": "Box With Three Lids",
        "clue": "Bench unit with three small tanks and separate temperature displays.",
        "diagnosis": "Agar conditioning unit.",
        "viva_pearl": "Liquefying, storage and tempering baths (TPR p2156)."
    },
    {
        "id": "spot_ch37_water_tray",
        "title": "Metal Tray With Two Pipes",
        "clue": "Shiny metal impression tray with twin tubes at the handle.",
        "diagnosis": "Water cooled tray.",
        "viva_pearl": "Speeds gelation of agar (TPR p2155)."
    },
    {
        "id": "spot_ch37_automix",
        "title": "Gun With a Spiral Tip",
        "clue": "Trigger gun holding a double cartridge and a clear twisted nozzle.",
        "diagnosis": "Automix gun.",
        "viva_pearl": "Not for polysulphide (TPR p2165)."
    },
    {
        "id": "spot_ch37_triple",
        "title": "Plastic Frame With Mesh",
        "clue": "Small handled frame with a thin gauze between two rims.",
        "diagnosis": "Triple tray.",
        "viva_pearl": "Crossbar goes distal to the last tooth (TP2 p655)."
    },
    {
        "id": "spot_ch37_scraped",
        "title": "Grooved Putty Impression",
        "clue": "Set putty with channels cut across the palate and between teeth.",
        "diagnosis": "Putty relieved by scraping.",
        "viva_pearl": "Channels let excess light body escape (TPR p2185)."
    },
    {
        "id": "spot_ch37_matrix",
        "title": "Impression Inside an Impression",
        "clue": "Bite registration shell over preparations, picked up in a full arch tray.",
        "diagnosis": "Matrix impression system.",
        "viva_pearl": "Livaditis, 1998 (TPR p2200)."
    },
    {
        "id": "spot_ch38_polycarbonate",
        "title": "White Crowns on Numbered Tabs",
        "clue": "Hollow tooth-coloured crowns with small numbered handles.",
        "diagnosis": "Polycarbonate crowns.",
        "viva_pearl": "Trim cervically, never incisally (TPR p2236)."
    },
    {
        "id": "spot_ch38_nicr",
        "title": "Shiny Metal Crowns",
        "clue": "Preformed silver molar crowns with anatomic occlusal surfaces.",
        "diagnosis": "Nickel-chromium crowns.",
        "viva_pearl": "For damaged primary teeth (TPR p2229)."
    },
    {
        "id": "spot_ch38_vacuum",
        "title": "Sheet Sagging Over a Cast",
        "clue": "Plastic sheet in a frame hanging above a cast on a machine.",
        "diagnosis": "Vacuum forming of a template.",
        "viva_pearl": "Artificial teeth are held with putty (TPR p2247)."
    },
    {
        "id": "spot_ch38_index",
        "title": "Resin in a Blue Putty Mould",
        "clue": "Tooth-coloured resin filling a few teeth of a putty impression.",
        "diagnosis": "Putty index with provisional resin.",
        "viva_pearl": "Remove from the mouth before the heat (TPR p2242)."
    },
    {
        "id": "spot_ch38_band",
        "title": "Rubber Band Round a Cast",
        "clue": "Cast held in an impression by an elastic band.",
        "diagnosis": "Indirect provisional setting in an overimpression.",
        "viva_pearl": "Overseating thins the occlusal surface (TP2 p669)."
    },
    {
        "id": "spot_ch39_munsell",
        "title": "Ring Round a Grey Pillar",
        "clue": "Coloured ring round a vertical scale from black to white, with a wedge going outward.",
        "diagnosis": "Munsell colour order system.",
        "viva_pearl": "Pillar is value, ring is hue, wedge is chroma (TPR p2273)."
    },
    {
        "id": "spot_ch39_lumin",
        "title": "Sixteen Tabs in a Row",
        "clue": "Tooth-coloured tabs marked A to D with numbers 1 to 4.",
        "diagnosis": "Vita Lumin Vacuum shade guide.",
        "viva_pearl": "Letter is hue, number is chroma (TPR p2283)."
    },
    {
        "id": "spot_ch39_3dmaster",
        "title": "Tabs at Different Heights",
        "clue": "Five groups of tabs in tiers marked L, M and R.",
        "diagnosis": "Vita 3D-Master shade guide.",
        "viva_pearl": "Choose value first (TPR p2285)."
    },
    {
        "id": "spot_ch39_easyshade",
        "title": "Box With a Hand Probe",
        "clue": "Tabletop unit with a screen and a cable to a probe held on the tooth.",
        "diagnosis": "Spectrophotometer, Easyshade.",
        "viva_pearl": "Measures reflection against wavelength (TPR p2287)."
    },
    {
        "id": "spot_ch39_chart",
        "title": "Tooth Drawn as a Grid",
        "clue": "Outline of an incisor with B2, B3 and B4 in different areas.",
        "diagnosis": "Shade distribution chart.",
        "viva_pearl": "Each region is matched independently (TPR p2288)."
    },
    {
        "id": "spot_ch40_dowel",
        "title": "Brass Pin Under a Stone Tooth",
        "clue": "Single stone die with metal pins projecting from its base.",
        "diagnosis": "Removable die with dowel pins.",
        "viva_pearl": "Flat sides or two pins stop rotation (TPR p2310)."
    },
    {
        "id": "spot_ch40_pindex",
        "title": "Table With a Red Dot",
        "clue": "Small platform with a tower above that throws a red point on a cast.",
        "diagnosis": "Pindex machine.",
        "viva_pearl": "The drill comes up directly below the light (TPR p2328)."
    },
    {
        "id": "spot_ch40_dilok",
        "title": "U-Shaped Plastic Tray With Arms",
        "clue": "Clear sectional tray with grooves inside and two side locks.",
        "diagnosis": "Di-Lok tray.",
        "viva_pearl": "Holds a sectioned cast without pins (TPR p2330)."
    },
    {
        "id": "spot_ch40_cones",
        "title": "Cones on a Wax Coping",
        "clue": "Small wax peaks placed on the occlusal surface of a pattern.",
        "diagnosis": "Cusp cones of the wax-adding technique.",
        "viva_pearl": "PKT No. 1; ridges come next (TPR p2361)."
    },
    {
        "id": "spot_ch40_runner",
        "title": "Three Patterns on One Bar",
        "clue": "Wax units joined to a transverse bar with two legs to a cone.",
        "diagnosis": "Multiple unit spruing with a runner bar.",
        "viva_pearl": "12, 10 and 8 gauge from pattern to base (TPR p2387)."
    },
    {
        "id": "spot_ch40_liner",
        "title": "White Lining in a Metal Ring",
        "clue": "Paper-like strip on the inner wall, ending short of the rim.",
        "diagnosis": "Casting ring with liner.",
        "viva_pearl": "Ends 2 mm short; allows expansion (TPR p2390)."
    },
    {
        "id": "spot_ch40_centrifugal",
        "title": "Spring Arm on a Post",
        "clue": "Arm with a counterweight at one end and a crucible and cradle at the other.",
        "diagnosis": "Broken arm centrifugal casting machine.",
        "viva_pearl": "Three turns; four for base metal (TPR p2405)."
    },
    {
        "id": "spot_ch40_caliper",
        "title": "Curved Gauge on a Coping",
        "clue": "Metal instrument with two tips and a curved scale.",
        "diagnosis": "Metal caliper.",
        "viva_pearl": "0.2 mm base metal, 0.3 mm gold (TPR p2422)."
    },
    {
        "id": "spot_ch40_solder",
        "title": "Pencil on a Joint",
        "clue": "Castings in an investment block with a line drawn round the joint.",
        "diagnosis": "Graphite antiflux before soldering.",
        "viva_pearl": "Limits the flow of solder (TPR p2441)."
    },
    {
        "id": "spot_ch41_perforation",
        "title": "Light Through a Coping",
        "clue": "Pinpoint of light seen inside a metal-ceramic crown.",
        "diagnosis": "Perforation of the metal coping.",
        "viva_pearl": "Remake; the ceramic over it is unsupported (TPR p2450)."
    },
    {
        "id": "spot_ch41_fitchecker",
        "title": "White Film in a Retainer",
        "clue": "Thin white silicone lining with one bare metal patch.",
        "diagnosis": "Elastomeric indicating paste showing binding.",
        "viva_pearl": "Trim where the paste is missing (TPR p2456)."
    },
    {
        "id": "spot_ch41_overhang",
        "title": "Crown Edge Past the Finish Line",
        "clue": "Crown margin lies below and outside the prepared edge.",
        "diagnosis": "Overextended margin.",
        "viva_pearl": "Can be trimmed; an open margin cannot (TPR p2459)."
    },
    {
        "id": "spot_ch41_twocolours",
        "title": "Blue and Red Dots",
        "clue": "Occlusal surface with marks of two colours.",
        "diagnosis": "MIP contacts and eccentric interferences.",
        "viva_pearl": "Remove the eccentric marks, keep the MIP marks (TPR p2463-2465)."
    },
    {
        "id": "spot_ch41_stringing",
        "title": "Thread From a Spatula",
        "clue": "Creamy cement strings out as the spatula is lifted.",
        "diagnosis": "Glass ionomer ready to use.",
        "viva_pearl": "Use it before the gloss is lost (TPR p2476-2478)."
    },
    {
        "id": "spot_ch41_capsule",
        "title": "Capsule in a Shaker",
        "clue": "Small capsule held in the arm of a mechanical mixer.",
        "diagnosis": "Encapsulated glass ionomer.",
        "viva_pearl": "Mixed 10 s; constant powder to liquid ratio (TPR p2478)."
    },
    {
        "id": "spot_ch42_bubbles",
        "title": "Froth at a Crown Margin",
        "clue": "Small bubbles appear when a retainer is pressed down.",
        "diagnosis": "Loose retainer.",
        "viva_pearl": "Air and fluid leave together; caries may lie below (TPR p2514)."
    },
    {
        "id": "spot_ch42_gp_sinus",
        "title": "Point in a Sinus",
        "clue": "Radiograph with an opaque point running from the gum to the root of an abutment.",
        "diagnosis": "Gutta-percha tracing of a perforation.",
        "viva_pearl": "Find the level first; it decides the treatment (TPR p2506)."
    },
    {
        "id": "spot_ch42_hyperplasia",
        "title": "Red Cushion Under a Pontic",
        "clue": "Swollen red tissue seen when the bridge is removed.",
        "diagnosis": "Subpontic inflammation.",
        "viva_pearl": "Large contact, wrong design or poor cleaning (TPR p2509-2511)."
    },
    {
        "id": "spot_ch42_retrofit",
        "title": "Resin Core in an Old Crown",
        "clue": "Tooth-coloured core pattern on a post that matches an existing crown.",
        "diagnosis": "Retrofit post and core.",
        "viva_pearl": "Possible only with an intact finish line (TPR p2519)."
    },
    {
        "id": "spot_ch42_backaction",
        "title": "Rod With a Sliding Weight",
        "clue": "Long metal rod with a hook tip and a heavy sliding cylinder.",
        "diagnosis": "Back action crown remover.",
        "viva_pearl": "The weight pulls backward, the tip lifts occlusally (TPR p2541-2542)."
    },
    {
        "id": "spot_ch42_slot",
        "title": "Groove Down a Crown",
        "clue": "Metal-ceramic crown with a slot through both layers.",
        "diagnosis": "Removal by cutting the retainer.",
        "viva_pearl": "Safest for the abutment (TPR p2542-2543)."
    },
    {
        "id": "spot_ch43_transformation",
        "title": "Two Crystal Cells",
        "clue": "Upright cell becomes a tilted cell under stress; 3% volume increase.",
        "diagnosis": "Transformation toughening of zirconia.",
        "viva_pearl": "Tetragonal to monoclinic; closes the crack (TPR p2553-2554)."
    },
    {
        "id": "spot_ch43_slip",
        "title": "White Paste Brushed on Dies",
        "clue": "Technician paints a white slurry on brown dies.",
        "diagnosis": "Slip-casting of an In-Ceram core.",
        "viva_pearl": "Next steps: sinter, then glass infiltration (TPR p2568-2572)."
    },
    {
        "id": "spot_ch43_ingot",
        "title": "Cylinder With a Plunger",
        "clue": "White investment cylinder with an ingot and a plunger on top.",
        "diagnosis": "Heat-pressed ceramic.",
        "viva_pearl": "For leucite and lithium disilicate (TPR p2572-2577)."
    },
    {
        "id": "spot_ch43_blocks",
        "title": "Blocks on Metal Stubs",
        "clue": "Row of ceramic blocks, each on a holder.",
        "diagnosis": "Blanks for CAD-CAM milling.",
        "viva_pearl": "Pressed powder and binder, then sintered (TPR p2580-2581)."
    },
    {
        "id": "spot_ch43_hf",
        "title": "Yellow Tip in a Crown",
        "clue": "Coloured gel brushed inside an all-ceramic crown.",
        "diagnosis": "Hydrofluoric acid etching.",
        "viva_pearl": "15-30%; not for alumina or zirconia (TPR p2586)."
    },
    {
        "id": "spot_ch44_rochette",
        "title": "Wings With Holes",
        "clue": "Pontic with two metal wings, each with several round holes.",
        "diagnosis": "Rochette bridge.",
        "viva_pearl": "First resin-bonded prosthesis, 1973; exposed resin wears (TPR p2599-2600)."
    },
    {
        "id": "spot_ch44_maryland",
        "title": "Wings With a Frosted Surface",
        "clue": "Solid wings with a finely etched fitting surface.",
        "diagnosis": "Maryland bridge.",
        "viva_pearl": "Livaditis and Thompson, 1981; electrolytic etching (TPR p2600)."
    },
    {
        "id": "spot_ch44_virginia",
        "title": "Wings With Many Small Pits",
        "clue": "Solid wings covered inside with tiny cube-like voids.",
        "diagnosis": "Virginia bridge.",
        "viva_pearl": "Lost salt technique, 150-250 microns, any metal (TPR p2602)."
    },
    {
        "id": "spot_ch44_mesh",
        "title": "Wings With Cross-Hatching",
        "clue": "Net pattern on the fitting surface.",
        "diagnosis": "Cast mesh fixed partial denture.",
        "viva_pearl": "Nylon mesh; wax may lock the undercuts (TPR p2603)."
    },
    {
        "id": "spot_ch44_countersink",
        "title": "Flat Notches on a Lingual Surface",
        "clue": "Incisor with three small ledges and a proximal groove.",
        "diagnosis": "Anterior preparation with countersinks.",
        "viva_pearl": "Vertical stops, flat-end tapering diamond (TPR p2609)."
    },
    {
        "id": "spot_ch45_peeso",
        "title": "Drill With a Long Fluted Head",
        "clue": "Slow-speed reamer with parallel flutes and a blunt tip.",
        "diagnosis": "Peeso reamer.",
        "viva_pearl": "Safe-ended; sizes 1-6 are 0.7 to 1.7 mm (TPR p2638-2640)."
    },
    {
        "id": "spot_ch45_gates",
        "title": "Drill With a Small Flame Head",
        "clue": "Long thin shank with a short bud-shaped cutting head.",
        "diagnosis": "Gates Glidden drill.",
        "viva_pearl": "Sizes 1-6 are 0.6 to 1.5 mm (TPR p2640)."
    },
    {
        "id": "spot_ch45_dentatus",
        "title": "Screw With a Split Head",
        "clue": "Tapered threaded metal post in a kit with drivers.",
        "diagnosis": "Dentatus threaded post.",
        "viva_pearl": "Active; screwed in without cement (TPR p2667-2668)."
    },
    {
        "id": "spot_ch45_parapost",
        "title": "Straight Post With Fine Grooves",
        "clue": "Parallel metal post beside a drill of the same width.",
        "diagnosis": "ParaPost, parallel serrated.",
        "viva_pearl": "Passive; cut at the apical end (TPR p2673)."
    },
    {
        "id": "spot_ch45_richmond",
        "title": "Crown With a Post Attached",
        "clue": "A crown and post in one piece.",
        "diagnosis": "Post crown or Richmond crown.",
        "viva_pearl": "Deep incisal overbite (TPR p2712)."
    },
    {
        "id": "spot_ch45_keyway",
        "title": "Notch at the Canal Orifice",
        "clue": "Groove cut in the thickest wall of a prepared root canal.",
        "diagnosis": "Key-way.",
        "viva_pearl": "Stops rotation of a cast post; 4 mm long (TPR p2642)."
    },
    {
        "id": "spot_ch46_depth_cutter",
        "title": "Bur With Three Wheels",
        "clue": "Diamond with three wheels on a smooth thin shaft.",
        "diagnosis": "Veneer depth cutter.",
        "viva_pearl": "2 mm wheels cut 0.5 mm; 1.6 mm wheels cut 0.3 mm (TPR p2708)."
    },
    {
        "id": "spot_ch46_type3",
        "title": "Preparation Wrapping the Palatal Surface",
        "clue": "Labial surface, incisal edge and much of the palatal surface prepared.",
        "diagnosis": "Type III, wrap-around veneer preparation.",
        "viva_pearl": "For extensive colour and contour change (TPR p2707)."
    },
    {
        "id": "spot_ch46_spot_etch",
        "title": "Three Frosty Dots",
        "clue": "Prepared incisor etched only in small spots.",
        "diagnosis": "Spot etching for a provisional.",
        "viva_pearl": "Lets the provisional come off easily (TPR p2723)."
    },
    {
        "id": "spot_ch46_hf",
        "title": "Gel Inside a Thin Shell",
        "clue": "Coloured gel filling the fitting surface of a veneer.",
        "diagnosis": "Hydrofluoric acid etching.",
        "viva_pearl": "10-15%, 30 s to 1 min; then silane (TPR p2736)."
    },
    {
        "id": "spot_ch46_mylar",
        "title": "Clear Strips Between Teeth",
        "clue": "Strips or soft metal bands around a prepared tooth.",
        "diagnosis": "Isolation before etching.",
        "viva_pearl": "Protects the neighbouring teeth (TPR p2738; reason extra)."
    },
    {
        "id": "spot_ch51_corridor",
        "title": "Dark Space at the Corners of a Smile",
        "clue": "Small dark gaps between the cheeks and the upper premolars.",
        "diagnosis": "Buccal corridor.",
        "viva_pearl": "Do not eliminate it; it gives depth (TPR p3126)."
    },
    {
        "id": "spot_ch51_zenith",
        "title": "Highest Point of the Gum Margin",
        "clue": "Dot at the most apical point of the gingiva, slightly distal on a central incisor.",
        "diagnosis": "Gingival zenith.",
        "viva_pearl": "On the long axis in laterals (TPR p3116)."
    },
    {
        "id": "spot_ch51_golden",
        "title": "Rectangle Divided Again and Again",
        "clue": "Rectangle split into a square and a smaller similar rectangle.",
        "diagnosis": "Golden proportion.",
        "viva_pearl": "1:1.618, Fibonacci series (TPR p3129)."
    },
    {
        "id": "spot_ch51_smileline",
        "title": "Curve Along the Upper Incisal Edges",
        "clue": "Line through the upper edges that follows the lower lip.",
        "diagnosis": "Smile line or incisal curve.",
        "viva_pearl": "Parallel to the interpupillary axis (TPR p3118)."
    },
    {
        "id": "spot_ch51_philtrum",
        "title": "Groove Below the Nose Used as a Guide",
        "clue": "Midline marked through the centre of the upper lip.",
        "diagnosis": "Philtrum as the midline reference.",
        "viva_pearl": "Used when facial and dental midlines differ (TPR p3120)."
    },
    {
        "id": "spot_ch47_slot",
        "title": "Slot Built into the Side of a Crown",
        "clue": "Machined vertical groove within the crown contour, facing the edentulous space.",
        "diagnosis": "Matrix of an intracoronal attachment.",
        "viva_pearl": "Needs at least 5 mm in each direction (TPR p2773)."
    },
    {
        "id": "spot_ch47_dalbo",
        "title": "Attachment with a Vertical Groove",
        "clue": "The female part engages the groove, so the denture moves vertically and also hinges.",
        "diagnosis": "Dalbo attachment, class IV.",
        "viva_pearl": "Also an extracoronal projection unit with play (TPR p2764, p2780)."
    },
    {
        "id": "spot_ch47_screw",
        "title": "Two Crown Sections Joined by a Screw",
        "clue": "Male part cemented first, then the female, then a screw.",
        "diagnosis": "Class Ib rigid lockable attachment.",
        "viva_pearl": "Example: Score-PD (TPR p2760)."
    },
    {
        "id": "spot_ch47_slit",
        "title": "Male Part with a Slit on One Side",
        "clue": "Slit runs part of the way through the attachment.",
        "diagnosis": "McCollum attachment with adjustment slit.",
        "viva_pearl": "Wedge it outward to increase retention (TPR p2776)."
    },
    {
        "id": "spot_ch47_sleeve",
        "title": "Sleeve Over a Flattened Rod",
        "clue": "Small screw passes through both parts of a removable prosthesis.",
        "diagnosis": "Connecting unit.",
        "viva_pearl": "Axial rotation joint moves vertically; rotation joint does not (TPR p2782)."
    },
    {
        "id": "spot_ch48_bare_root",
        "title": "Short Domed Root with a Filled Opening",
        "clue": "Root 2-3 mm above the gum with a silver filling in the centre.",
        "diagnosis": "Bare root overdenture abutment.",
        "viva_pearl": "Risk of longitudinal fracture against natural teeth (TPR p2804)."
    },
    {
        "id": "spot_ch48_telescopic",
        "title": "Tall Metal Thimble on a Canine",
        "clue": "Coping 5-8 mm high with little taper.",
        "diagnosis": "Thimble-shaped coping.",
        "viva_pearl": "Can carry a telescopic crown (TPR p2808)."
    },
    {
        "id": "spot_ch48_oring",
        "title": "Ball on a Root and a Rubber Ring in the Denture",
        "clue": "Male stud on the abutment, O-ring in a housing.",
        "diagnosis": "Extraradicular stud attachment (ORS-OD).",
        "viva_pearl": "Resin pattern is cast with the post (TPR p2811)."
    },
    {
        "id": "spot_ch48_hader",
        "title": "Bar with a Keyhole Section",
        "clue": "Rectangular bar with a round top and a plastic clip.",
        "diagnosis": "Hader bar.",
        "viva_pearl": "Diameter 1.8 mm; mechanical retention (TPR p2834)."
    },
    {
        "id": "spot_ch48_keeper",
        "title": "Flat Steel Disc on a Root",
        "clue": "Flat metal surface with a post, facing a smooth-ended cylinder in the denture.",
        "diagnosis": "Keeper of a magnetic attachment.",
        "viva_pearl": "Magnet reseats the denture within 3 mm (TPR p2840)."
    },
    {
        "id": "spot_ch50_feeding_plate",
        "title": "Infant with a Small Acrylic Plate",
        "clue": "Clear or pink plate that covers a palatal cleft in a newborn.",
        "diagnosis": "Feeding plate.",
        "viva_pearl": "Prosthesis of the neonatal phase (TPR p3034)."
    },
    {
        "id": "spot_ch50_surgical_obturator",
        "title": "Clear Plate without Teeth",
        "clue": "2 mm acrylic plate with retentive tags on one side.",
        "diagnosis": "Surgical obturator.",
        "viva_pearl": "Holds the pack; no nasogastric tube is needed (TPR p3046-3049)."
    },
    {
        "id": "spot_ch50_hollow_bulb",
        "title": "Denture with a Light Closed Bulb",
        "clue": "Hollow projection on the tissue side that fits a maxillary defect.",
        "diagnosis": "Closed hollow bulb obturator.",
        "viva_pearl": "Light, hygienic, improves resonance (TPR p3067-3068)."
    },
    {
        "id": "spot_ch50_palatal_lift",
        "title": "Upper Plate with a Posterior Extension",
        "clue": "Extension reaches beneath an intact but immobile soft palate.",
        "diagnosis": "Palatal lift prosthesis.",
        "viva_pearl": "For incompetence, such as myasthenia gravis (TPR p3043; TP2 p727)."
    },
    {
        "id": "spot_ch50_guidance_flange",
        "title": "Lower Partial Denture with a Buccal Wing",
        "clue": "Metal flange that rises beside the upper teeth on the sound side.",
        "diagnosis": "Mandibular guidance flange.",
        "viva_pearl": "7-10 mm; stops deviation to the resected side (TP2 p730)."
    },
    {
        "id": "spot_ch50_aramany_iii",
        "title": "Hole in the Centre of the Palate, All Teeth Present",
        "clue": "Central palatal defect with a complete dental arch.",
        "diagnosis": "Aramany class III defect.",
        "viva_pearl": "Quadrilateral design, no indirect retainer (TPR p3056-3057)."
    },
    {
        "id": "spot_ch50_nasal_stent",
        "title": "Infant with a Moulded Nostril Support",
        "clue": "Small device that lifts the nostril in a unilateral cleft.",
        "diagnosis": "Nasal stent.",
        "viva_pearl": "Improves nasal symmetry (TPR p3095)."
    },
    {
        "id": "spot_ch49_subperiosteal",
        "title": "Cast Frame with Projecting Posts",
        "clue": "Metal lattice shaped to a bony ridge, with abutments standing up.",
        "diagnosis": "Subperiosteal implant.",
        "viva_pearl": "Rests on bone, first attributed to Dahl (TPR p2870)."
    },
    {
        "id": "spot_ch49_blade",
        "title": "Flat Wedge with Vents",
        "clue": "Thin metal plate with holes and one or two posts.",
        "diagnosis": "Blade implant.",
        "viva_pearl": "For narrow ridges; introduced by Linkow (TPR p2852, p2858)."
    },
    {
        "id": "spot_ch49_cover_screw",
        "title": "Small Flat Screw",
        "clue": "Low-profile screw that closes the top of a two-piece fixture.",
        "diagnosis": "Cover screw.",
        "viva_pearl": "Also called healing screw (TPR p2909)."
    },
    {
        "id": "spot_ch49_gingival_former",
        "title": "Dome-Shaped Cap above the Gum",
        "clue": "Smooth cylinder placed at second surgery.",
        "diagnosis": "Gingival former.",
        "viva_pearl": "Forms the gingival cuff in 2-5 weeks (TPR p2910)."
    },
    {
        "id": "spot_ch49_impression_coping",
        "title": "Post with Deep Undercuts and a Long Screw",
        "clue": "Projects through a hole in the impression tray.",
        "diagnosis": "Open tray impression coping.",
        "viva_pearl": "Stays in the impression (TPR p2998-2999)."
    },
    {
        "id": "spot_ch49_analogue",
        "title": "Metal Replica in a Stone Cast",
        "clue": "Looks like a fixture but sits in the laboratory cast.",
        "diagnosis": "Implant analogue.",
        "viva_pearl": "Not intended for human implantation (TPR p2913)."
    },
    {
        "id": "spot_ch49_bb_stent",
        "title": "Clear Plate with Steel Balls",
        "clue": "Acrylic plate with metal balls, worn during an OPG.",
        "diagnosis": "Radiographic stent.",
        "viva_pearl": "Gives true bone height (TPR p2938)."
    },
    {
        "id": "spot_ch49_paralleling_pins",
        "title": "Pins with Depth Marks",
        "clue": "Placed in one osteotomy while the next is drilled.",
        "diagnosis": "Paralleling pins.",
        "viva_pearl": "Check implant angle (TPR p2980)."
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
