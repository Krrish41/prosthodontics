# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 2: Removable Partial Dentures
Chapter 29: Refitting and Repair
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 29, PDF pages 1614-1631
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 23, PDF pages 499-506 (p507-509 are only the Section 3 title pages)

Batch R7 Scope, Chapter 29 (3 Essay Topics):

1. Refitting I: Need for Refitting & Relining (TPR p1616-1621; TP2 p499-501)
2. Refitting II: Rebasing & Reconstruction (TPR p1621-1624; TP2 p501-502)
3. Repair of Removable Partial Dentures (TPR p1625-1631; TP2 p502-506)
"""

CHAPTERS = [
    {
        "id": "rpd_ch29_need_relining",
        "title": "Refitting I: Need for Refitting & Relining",
        "badge": "10-Mark Essay Model",
        "category": "Removable Partial Dentures: Refitting and Repair",
        "reading_time": "11 min read",
        "key_points": [
            "Refit or repair only if the framework still fits. If it does not, make a new denture (TPR p1616).",
            "Resorption hurts distal extension dentures most, because the base rotates around the abutments (TPR p1617).",
            "Mandibular class I and II are relined routinely. Tell the patient this at insertion (TPR p1617).",
            "Alginate test: 2 to 3 mm under the base means reline (TPR p1617); TP2 says 2 mm or more (TP2 p499).",
            "Pressure test: indirect retainer lifts 2 mm or more (TPR p1617; TP2 p499).",
            "Hold the framework against the teeth, not the base against the ridge, while the impression sets (TPR p1619-1620; TP2 p500).",
            "Chairside reline is quick but porous and not colour stable: temporary use only (TPR p1621; TP2 p501)."
        ],
        "clinical_pearl": "In a reline impression, press on the rests, not on the denture teeth. If the base is pushed down, the framework lifts off and the error is built in.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3159; not a past university paper): Chapter 29 has two short notes, "Rebasing of removal partial denture" and "Repair of RPD" (printed so). They are answered in topics II and III of this chapter.

**Predicted** (no past university papers in workspace):

* **Long Essay (10 Marks):** Discuss relining of a removable partial denture.
* **Short Notes (5 Marks each):** Assessing the need to reline; Chairside reline; Laboratory reline; Choice of impression material for a reline.
* **Brief Answers (2 Marks each):** (1) Define relining; (2) Why is resin removed before the impression? (3) Indirect retainer lift test; (4) Two disadvantages of chairside reline; (5) Why is the lower denture relined more often?

> **Relining:** "The procedures used to resurface the tissue side of a removable dental prosthesis with new base material, thus producing an accurate adaptation to the denture foundation area." *(TPR Reference, p1618)*

> **Relining:** "To resurface the tissue side of a denture base with new base material to make the denture fit more accurately" (GPT). *(TP2 Reference, p499)*

TP2 also describes it as the addition of new base material to the existing resin, to make up for loss of tissue contact caused by **ridge resorption** *(p499)*."""
            },
            {
                "title": "2. The Refitting Family",
                "content": """**Purpose** *(TPR p1616)*: to restore an existing partial denture to its original function after **wear, breakage or resorption**.

| Procedure | What is replaced | Framework |
| :--- | :--- | :--- |
| **Relining** | Only the **tissue surface** of the base | Must fit |
| **Rebasing** | **Most of the denture base**; teeth kept | Must fit |
| **Reconstruction** | **Base and teeth** | Must fit |
| **Repair** | The **broken part** | Must fit, or be made to fit |

The choice depends on the **severity of resorption** and the **amount of correction** needed *(TPR p1617)*.

**First question every time:** is the framework fit good? If not, a **new framework and denture** are needed *(TPR p1616)*."""
            },
            {
                "title": "3. Why a Partial Denture Loses Its Fit",
                "content": """*(TPR p1617)*

1. The denture base stresses the ridge, and the **ridge resorbs**.
2. A **space** forms between base and ridge.
3. In a **distal extension** denture, the base then **rotates around the abutments**. It damages both abutment and tissue.

| Situation | Effect |
| :--- | :--- |
| **Distal extension** | Marked: support comes from the ridge |
| **Tooth supported** | Less resorption, because teeth carry the load |
| **Mandibular** | Relined **more often** |
| **Maxillary** | Less often: stress is spread over a **larger area** |

So mandibular class I and II are refitted **routinely**. Inform the patient at the insertion visit."""
            },
            {
                "title": "4. Assessing the Need",
                "content": """| Test | Method | Reline if |
| :--- | :--- | :--- |
| **Alginate** | Place a **thin mix** under the base. Seat the denture and hold until set | **2 to 3 mm** of alginate *(TPR p1617)*; **2 mm or more** *(TP2 p499)* |
| **Pressure** | Press on the distal end of the base and watch the **anterior indirect retainer** | It lifts **2 mm or more** *(TPR p1617; TP2 p499)* |

* **Thin mix** *(TP2 p499)*: **one scoop of powder with two measures of hot water**. It sets quickly and does not displace tissue.
* **Where to press:** the **extreme distal end** of the base *(TPR)*; the **retromolar pad area** *(TP2)*."""
            },
            {
                "title": "5. Indications for Relining",
                "content": """**TPR** *(p1618)*

1. **Moderate loss of fit.**
2. Loss of occlusion that is **correctable**.
3. **Framework fit is good.**
4. Denture base is in **good condition**, with adequate extension.
5. Teeth are **not worn** or badly deteriorated.

**TP2** *(p499)*: loss of occlusion between the denture and the natural teeth; altered fit; loss of retention.

**Methods:** TPR names **conventional (laboratory)** and **chairside** *(p1618-1620)*. TP2 names **laboratory (extraoral)** and **intraoral** *(p499)*."""
            },
            {
                "title": "6. Laboratory Reline: Step by Step",
                "content": """**A. Prepare the base** *(TPR p1618-1619; TP2 p500)*

1. Remove a **uniform layer** of resin from the tissue surface and all **undercuts**.
2. This is done for **two reasons**:
    * **Space**, so that the impression material does not displace soft tissue.
    * A **clean surface**, so that new resin bonds to old.

**B. Choose the material**

| Ridge tissue | Material |
| :--- | :--- |
| **Mobile** tissue on the crest | **Zinc oxide eugenol** (free flowing) |
| **Dense, firm** ridge | **Polysulphide, silicone or mouth temperature wax** |
| Either | **Tissue conditioner**, but it distorts easily *(TPR)*; it distorts the tissues *(TP2)* |

**C. Make the impression**

1. Load the base and seat the denture.
2. **Hold the framework against the abutments** until the material sets. This is the most important step.
3. Remove excess beyond the borders. Correct small defects with **mouth temperature wax**.
4. **TP2** *(p500)*: reseat, and rock the framework about its **fulcrum** to confirm that support is restored.

**D. Laboratory**

1. **Flask** the denture with its impression, or use a **reline jig** *(TPR p1620)*. With a duplicating device, the denture is mounted in the **top half** and **autopolymerizing** resin is used *(TP2 p500)*.
2. Clear the impression material. **Heat** removes zinc oxide eugenol and wax; **rubber and silicone** separate without heat *(TP2 p500)*.
3. Apply **separating medium**, pack **heat cure resin**, and close the flask tightly.
4. **Deflask carefully with a sandblaster**, to protect the clasp arms *(TP2 p500)*.
5. Finish and polish."""
            },
            {
                "title": "7. Chairside Reline: Step by Step",
                "content": """**Autopolymerizing or mouth curing resin** is cured directly in the mouth *(TPR p1620-1621; TP2 p501)*. TP2 notes that all four intraoral methods of complete denture relining can be used (Chapter 15).

1. Prepare the base as above.
2. **Sift the polymer into the monomer**, to avoid trapped air and porosity.
3. Cover the outer surface with **adhesive tape**, to keep resin off the outer surface and teeth.
4. **Wet the inner surface with monomer** and apply the resin with a spatula.
5. Seat the denture and hold the **correct relationship**.
6. Remove after the **initial set**. Trim excess at the internal finish line in the **dough stage**, with sharp curved scissors *(TP2)*.
7. **Reseat** while still plastic, and hold until set.
8. Complete the cure in a **pressure pot**.
9. Full polymerization takes **12 to 15 minutes** from mixing. Finish and polish.

**Advantage:** one step, so it is **quick**.

**Disadvantages**

1. Resin is **porous** and **not colour stable**, so it is only for temporary use.
2. **Exothermic heat** causes discomfort if not handled properly *(TPR p1621)*.
3. **Inferior** to a laboratory reline *(TP2 p501)*."""
            },
            {
                "title": "8. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Pressing on the base, not the framework | Rests stand off the teeth; bite is raised *(extra explanation)* | Hold the framework on the abutments |
| Resin not removed first | Tissue displaced; poor bond | Uniform reduction |
| Undercuts left | Denture locks or tissue is hurt *(extra explanation)* | Relieve them |
| Air in the mix | Porous base | Sift powder into liquid |
| Relining a denture with a poor framework | Failure | New denture |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **2 mm:** alginate, or lift of the indirect retainer.
* **Mobile crest:** zinc oxide eugenol.
* **Firm ridge:** polysulphide, silicone, wax.
* **Hold:** the framework.
* **Tape:** outer surface.
* **Cure:** 12 to 15 minutes.
* **Chairside:** temporary."""
            },
            {
                "title": "10. Must-Draw Diagram: Two Tests",
                "content": """Draw a mandibular distal extension denture in side view twice: once with alginate filling the gap under the base, once with finger pressure lifting the indirect retainer. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Laboratory vs Chairside Reline (TPR p1618-1621; TP2 p500-501)",
                "headers": ["Point", "Laboratory", "Chairside"],
                "rows": [
                    ["Resin", "Heat cure (autopolymerizing in a jig, TP2)", "Autopolymerizing"],
                    ["Impression", "Needed", "Not needed; resin moulds in the mouth"],
                    ["Speed", "Slower; denture goes to the laboratory", "One visit"],
                    ["Quality", "Better", "Porous; colour not stable"],
                    ["Use", "Definitive (extra explanation)", "Temporary or transitional"]
                ]
            },
            {
                "title": "Distal Extension vs Tooth-Supported Denture After Resorption (TPR p1617)",
                "headers": ["Point", "Distal extension", "Tooth supported"],
                "rows": [
                    ["Main support", "Ridge", "Teeth"],
                    ["Resorption", "More", "Less"],
                    ["Rotation", "Around the abutments", "Little"],
                    ["Relining", "Routine in the mandible", "Less often"]
                ]
            }
        ],
        "must_draw": "Two chairside tests for relining: the alginate gap test and the indirect retainer lift test.",
        "viva_questions": [
            "Define relining. (Answer: The procedures used to resurface the tissue side of a removable dental prosthesis with new base material, thus producing an accurate adaptation to the denture foundation area [TPR p1618].)",
            "What must be checked before any refit or repair? (Answer: The fit of the framework [TPR p1616].)",
            "Why does a distal extension denture need relining more? (Answer: Its base rotates around the abutments as the ridge resorbs [TPR p1617].)",
            "Why is the mandibular denture relined more often? (Answer: Stress in the maxilla is distributed over a greater area [TPR p1617].)",
            "Describe the alginate test. (Answer: A thin mix is set under the base; about 2 mm or more shows need for a reline [TPR p1617; TP2 p499].)",
            "How is the thin mix made? (Answer: One scoop of powder with two measures of hot water [TP2 p499].)",
            "Describe the pressure test. (Answer: Press the distal end of the base; the indirect retainer lifts 2 mm or more [TPR p1617].)",
            "Give the indications for relining. (Answer: Moderate loss of fit, correctable occlusion, good framework, sound base and sound teeth [TPR p1618].)",
            "Why is resin removed before the impression? (Answer: To make space and to give a clean surface for bonding [TPR p1618-1619].)",
            "Which material suits mobile crestal tissue? (Answer: Zinc oxide eugenol [TPR p1619].)",
            "Which materials suit a firm ridge? (Answer: Polysulphide, silicone or mouth temperature wax [TPR p1619].)",
            "What is the most important relationship during the impression? (Answer: Tooth to framework [TPR p1619; TP2 p500].)",
            "Why is adhesive tape used? (Answer: To keep resin off the outer surface and teeth [TPR p1620].)",
            "How long does mouth curing resin take? (Answer: 12 to 15 minutes from the start of mixing [TPR p1621].)",
            "Why is chairside relining only temporary? (Answer: The resin is porous and not colour stable [TPR p1621; TP2 p501].)",
            "Why is a sandblaster used for deflasking? (Answer: To avoid distorting the clasp arms [TP2 p500].)"
        ]
    },
    {
        "id": "rpd_ch29_rebasing_reconstruction",
        "title": "Refitting II: Rebasing & Reconstruction",
        "badge": "Short Notes Model",
        "category": "Removable Partial Dentures: Refitting and Repair",
        "reading_time": "8 min read",
        "key_points": [
            "Rebasing replaces the bulk of the base and keeps the teeth. It is always a laboratory procedure (TPR p1622).",
            "Rebase, not reline, when the base itself is at fault: short flange, fracture or stain (TPR p1622; TP2 p501).",
            "Trim borders 2 mm short, then border mould (TPR p1622).",
            "Old resin is cut to just short of the teeth (TPR p1623); TP2 leaves 2 to 3 mm next to them (TP2 p501).",
            "Butt joint of 90 degrees hides the junction line anteriorly; round it where strength matters more (TPR p1623; TP2 p501-502).",
            "Reconstruction replaces base and teeth on the old framework (TPR p1623).",
            "Heat the resin off, sandblast, pick up the framework in alginate, pour and rebuild (TPR p1623-1624)."
        ],
        "clinical_pearl": "Think of a sofa. Relining changes the cushion cover, rebasing changes the cushion, reconstruction keeps only the frame.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3159; not a past university paper):

* **Short Note:** Rebasing of removal partial denture (printed so).

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Reconstruction of a partial denture; Differentiate relining, rebasing and reconstruction.
* **Brief Answers (2 Marks each):** (1) Define rebasing; (2) Three indications for rebasing; (3) Why a butt joint? (4) Indications for reconstruction; (5) How is resin removed from the framework?

> **Rebasing:** "The laboratory process of replacing the entire denture base material on an existing prosthesis" (GPT7). *(TPR Reference, p1622)*

> **Rebasing:** "A process of refitting a denture by the replacement of the denture-base material" (GPT). *(TP2 Reference, p501)*

Neither book quotes a glossary definition of reconstruction. In it, the **entire denture base along with the teeth** is replaced *(TPR p1623)*."""
            },
            {
                "title": "2. Indications for Rebasing",
                "content": """**TPR** *(p1622)*

1. Moderate loss of fit.
2. Loss of occlusion that is correctable.
3. Good framework fit.
4. Teeth not worn or badly deteriorated.
5. The **base has deteriorated**, or the flanges need alteration, because of:
    * **underextension** of the flange
    * **fracture** of the base
    * **staining or discolouration** of the base

**TP2** *(p501)* lists the three points under number 5.

**Points 1 to 4 are the same as for relining.** Point 5 decides for a rebase."""
            },
            {
                "title": "3. Rebasing: Step by Step",
                "content": """**Clinical** *(TPR p1622-1623; TP2 p501)*

1. Relieve the base and trim it **2 mm short of the borders**.
2. Add **modelling plastic (green stick)** in small increments and **border mould**.
3. Make the **final impression** with one of these: zinc oxide eugenol paste, regular body or monophase elastomer, or fluid wax.
4. Hold the **framework on the teeth**, as for relining.
5. Correct defects and **pour the cast**.

**Laboratory** *(TPR p1623; TP2 p501-502)*

1. TP2 *(p501-502)*: scrape off the impression and compound, then trim the old base. The trimmed base no longer touches the ridge.
2. TP2: **restore the contour with base plate wax**. This reduces finishing time.
3. **Flask** in the conventional manner.
4. **Brief boil-out** to soften the modelling plastic and wax.
5. Grind away the remaining resin **just short of the teeth**.
6. Pack, cure, deflask, finish and polish. TP2 deflasks with a **laboratory knife or pneumatic blade and a shell blaster**."""
            },
            {
                "title": "4. The Junction of Old & New Resin",
                "content": """A **faint line always exists** where new resin meets old *(TP2 p501)*.

| Area | Joint | Reason |
| :--- | :--- | :--- |
| **Anterior teeth involved** | **Butt joint, 90 degrees** to the outer surface; placed where the smile does not show it | Line is less visible *(TPR p1623; TP2 p501-502)* |
| **Appearance not important** | **Rounded** | Less stress concentration, more strength *(TP2 p502)* |"""
            },
            {
                "title": "5. Reconstruction",
                "content": """**Condition:** the framework must have a **clinically acceptable fit** *(TPR p1623; TP2 p502)*.

**Indications**

| TPR *(p1623)* | TP2 *(p502)* |
| :--- | :--- |
| Base **extensively damaged** | Base damaged **beyond repair** |
| Teeth have lost function and appearance by **wear or breakage** | Loss of aesthetics and function |
| **Occlusal plane completely lost** | Fit of the denture not satisfactory |

**Steps** *(TPR p1623-1624; TP2 p502)*

1. Hold the framework in **cotton or artery forceps** and **heat the resin from the tissue side**. Remove base and teeth.
2. **Sandblast** off all resin, and polish.
3. Seat the framework in the mouth. Make an **alginate impression over it**.
4. The framework **must come out in the impression**. If it stays in the mouth, reduce the retention of the clasp arms and repeat *(TP2)*.
5. **Press alginate into the retentive mesh** with the finger, to record the tissue under it *(TP2)*.
6. Pour in **dental stone**.
7. Lift the framework off gently, along the **inferior border of the major connector**. TPR also uses the clasp arms as purchase points. **TP2 warns** that force can distort the retentive arms.
8. Decide whether an **altered cast impression** is needed (Chapter 26).
9. Articulate and complete the denture as usual."""
            },
            {
                "title": "6. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Bevelled anterior joint | Visible line on smiling *(extra explanation)* | Butt joint |
| Too little old resin removed | New resin is only a thin layer *(extra explanation)* | Cut to just short of the teeth |
| Resin left on the framework | Poor retention of new resin *(extra explanation)* | Sandblast |
| Framework left in the mouth | Its position is not recorded | Loosen clasps, repeat |
| Prying by the clasp arms | Distorted clasp *(TP2)* | Lift the major connector |"""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Reline:** surface. **Rebase:** base. **Reconstruct:** base and teeth.
* **Rebase:** short, fractured, stained.
* **2 mm** short of the borders.
* **Butt joint** at 90 degrees for appearance; **round** for strength.
* **Reconstruction:** heat, sandblast, alginate pick-up."""
            },
            {
                "title": "8. Must-Draw Diagram: Three Levels of Refitting",
                "content": """Draw the same denture section three times. Shade what is new: a thin tissue layer (reline), the whole base (rebase), base with teeth (reconstruction). View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Relining vs Rebasing vs Reconstruction (TPR p1618-1624)",
                "headers": ["Point", "Relining", "Rebasing", "Reconstruction"],
                "rows": [
                    ["New material", "Tissue surface", "Almost the entire base", "Base and teeth"],
                    ["Teeth", "Kept", "Kept", "Replaced"],
                    ["Condition of the base", "Good", "Short, fractured or stained", "Extensively damaged"],
                    ["Where", "Laboratory or chairside", "Laboratory only", "Laboratory"],
                    ["Framework", "Must fit", "Must fit", "Must fit"]
                ]
            },
            {
                "title": "Butt Joint vs Rounded Joint (TPR p1623; TP2 p501-502)",
                "headers": ["Point", "Butt joint", "Rounded joint"],
                "rows": [
                    ["Angle", "90 degrees to the outer surface", "Rounded"],
                    ["Benefit", "Line is hidden better", "Less stress, more strength"],
                    ["Use", "Anterior region", "Where appearance is not important"]
                ]
            }
        ],
        "must_draw": "Section of a partial denture saddle showing the extent of new material in relining, rebasing and reconstruction.",
        "viva_questions": [
            "Define rebasing (GPT7). (Answer: The laboratory process of replacing the entire denture base material on an existing prosthesis [TPR p1622].)",
            "Can rebasing be done at the chairside? (Answer: No; it is always a laboratory technique [TPR p1622].)",
            "Which indications favour a rebase over a reline? (Answer: Underextended flange, fractured base, stained base [TPR p1622; TP2 p501].)",
            "By how much is the border trimmed? (Answer: 2 mm short [TPR p1622].)",
            "What is added to the border? (Answer: Modelling plastic, moulded in small increments [TPR p1622].)",
            "Which materials can be used for the final impression? (Answer: Zinc oxide eugenol paste, regular body or monophase elastomer, or fluid wax [TPR p1622].)",
            "Why is a boil-out done? (Answer: To soften the modelling plastic and ease separation of the flask [TPR p1623].)",
            "How much old resin is left beside the teeth? (Answer: Ground just short of the teeth [TPR p1623]; about 2 to 3 mm [TP2 p501].)",
            "Why is a butt joint used in front? (Answer: It reduces the visible junction [TPR p1623].)",
            "When is the junction rounded? (Answer: When appearance is not important, for strength [TP2 p502].)",
            "What is replaced in reconstruction? (Answer: The entire base with the teeth [TPR p1623].)",
            "Give two indications for reconstruction. (Answer: Extensively damaged base; worn or broken teeth [TPR p1623].)",
            "How is the old resin removed? (Answer: By heating from the tissue side while holding the framework in forceps, then sandblasting [TPR p1623].)",
            "What if the framework stays in the mouth? (Answer: Reduce clasp retention and remake the impression [TP2 p502].)",
            "How is tissue under the mesh recorded? (Answer: Alginate is forced into the mesh with finger pressure [TP2 p502].)"
        ]
    },
    {
        "id": "rpd_ch29_repair",
        "title": "Repair of Removable Partial Dentures",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Refitting and Repair",
        "reading_time": "15 min read",
        "key_points": [
            "Simple repair needs no impression; complex repair needs an impression and a cast (TPR p1625).",
            "Base fracture: sticky wax, stone, dovetail, sprinkle-on resin, pressure pot (TPR p1625; TP2 p502-503).",
            "Lost fragments: treat as a rebase (TPR p1625; TP2 p503).",
            "Replacing a tooth: work from the lingual side, relieve the ridge lap by at least 2 mm (TPR p1626; TP2 p503).",
            "Most common metal repair: a retentive clasp arm (TPR p1628; TP2 p505).",
            "Distorted connector: section with a carborundum disc, index, solder (TPR p1629; TP2 p505).",
            "Rests fracture because the rest seat gave too little space (TPR p1629)."
        ],
        "clinical_pearl": "A broken rest is a message about the tooth, not the metal. Deepen the rest seat before you make the new rest, or it will break again.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3159; not a past university paper):

* **Short Note:** Repair of RPD.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Classify repairs of a removable partial denture. Describe the repair of the denture base, teeth and metal parts.
* **Short Notes (5 Marks each):** Repair of a fractured base; Repair of a clasp; Adding teeth to a partial denture; Crown under an existing partial denture.
* **Brief Answers (2 Marks each):** (1) Simple versus complex repair; (2) Why dovetail the fracture? (3) Relief of the ridge lap; (4) Cause of rest fracture; (5) Gauge of wire loops.

Neither book quotes a formal definition of repair. TPR groups it with procedures that restore a denture to its original function *(p1616)*."""
            },
            {
                "title": "2. Classification",
                "content": """| Type *(TPR p1625)* | Impression | Examples |
| :--- | :--- | :--- |
| **Simple** | **Not needed** | Base fracture, tooth replacement, porcelain facing, tube tooth |
| **Complex** | **Impression and cast needed** | Clasp, major and minor connector, occlusal rest, adding teeth, crown under a clasp |

**Think of remaking first** *(TPR p1631)*: compare the **time, effort and cost** of repair with those of a new denture. Try the simple procedures first."""
            },
            {
                "title": "3. Fractured Denture Base",
                "content": """**If the fragments can be placed accurately** *(TPR p1625; TP2 p502-503)*

1. Clean and dry them. Join with **sticky wax** in the original relationship.
2. Pour **dental stone** against the tissue surface.
3. When it sets, remove the denture and clean off the wax.
4. **Dovetail** the fractured edges, for **mechanical retention** of new resin.
5. Paint **separating medium** on the cast and reassemble the pieces.
6. Add **autopolymerizing resin** by the **sprinkle-on** method.
7. Cure in a **pressure pot**, then finish *(finishing step: extra explanation)*.

**If a fragment is lost or does not fit**

* Discard it and follow the **rebase** procedure.
* TP2 *(p503)*: rebuild the defect with **modelling plastic**, then make the impression **without displacing tissue**."""
            },
            {
                "title": "4. Replacing Denture Teeth",
                "content": """**One tooth** *(TPR p1626-1627; TP2 p503-504)*

1. Obtain an accurate **opposing cast**, and a jaw relation record if required.
2. Choose an acrylic tooth of the **same mould and shade**.
3. Cut access from the **lingual** side. **Leave the labial or buccal surface intact.**
4. Relieve the ridge lap for **at least 2 mm** of repair resin.
5. Fix the tooth to its neighbours or the framework with **sticky wax**.
6. Add autopolymerizing resin with a **fine brush** in small increments.
7. Cure in a pressure pot, finish and polish.
8. **Articulate** and adjust the occlusion.

TP2 *(p504)* also makes an **alginate over-impression** over the partial denture and pours a cast, to articulate it with the opposing cast.

**Several teeth**

* **TPR** *(p1627)*: follow the rebase procedure.
* **TP2** *(p504)*: pour a **mounting cast** against the tissue surface, articulate, set the teeth, relieve the base, wax the gingival contours, then flask and process.

### Special teeth *(TPR p1627-1628)*

| Tooth | Repair |
| :--- | :--- |
| **Porcelain facing** | Replace the **whole facing** with one of the same shade and mould, cemented **intraorally**. To save chairside time, make a cast with the framework and cement in the laboratory |
| **Tube tooth** | Wax a new tooth onto the framework, flask, cure in the right shade and cement. Or **hollow out an acrylic tooth** to fit the post and cement it with a thin mix of autopolymerizing resin |"""
            },
            {
                "title": "5. Clasp Repair",
                "content": """**The most common metal repair is the retentive clasp arm** *(TPR p1628; TP2 p505)*.

**Repair cast:** pick up the framework in an **alginate impression** and pour. This gives the exact framework-to-tooth relation *(TPR)*. Draw the new clasp on the abutment *(TP2)*.

| Method | How | Note |
| :--- | :--- | :--- |
| **Wrought wire in acrylic** | Contour the wire and attach it to the denture base | **Simplest** *(TPR)* |
| **Wrought wire soldered** | **Electric solder** to the minor connector | More complex |
| **New cast clasp assembly** | Make as for any framework, then solder | **More definitive** |

**TP2** *(p505)*: embedding in resin usually suits the approach arm of a **bar (Roach) clasp**. A **cast circumferential** clasp is usually **soldered to the minor connector**."""
            },
            {
                "title": "6. Connectors & Rests",
                "content": """### Broken connector *(TPR p1628-1629)*

* **Major connectors rarely break.** The exception is the **lingual bar**, at its junction with the **retentive latticework**.
* **Cast a new segment and solder it.** The same is done for a minor connector.

### Distorted framework that does not seat

| Step | TPR *(p1629)* | TP2 *(p505)* |
| :--- | :--- | :--- |
| **1. Section** | Carborundum disc | Carborundum disc |
| **2. Relate the parts** | Seat them **in the mouth**; join with a **plaster or resin index** | Full mouth impression and cast; seat the parts **on the cast** |
| **3. Join** | Laboratory solders and finishes | Adapt **0.001-inch platinum foil** under the cut; **fluoride flux**; precious metal solder or industrial brazing alloy, by **electro-soldering** |

If the sections do not fit well, **remake the framework** *(TPR)*.

### Adding a denture base minor connector *(TPR p1629; TP2 p505-506)*

1. Needed after **loss of several teeth**.
2. Make an accurate repair cast with the denture in place, and an opposing cast.
3. Solder **loops of 18-gauge wire**, or pieces of standard mesh or lattice *(TPR)*.
4. **Internal and external finish lines are mandatory** *(TPR)*. TP2 names the internal one.

### Fractured occlusal rest *(TPR p1629)*

* **Main cause:** too little space in the **rest seat preparation**.
* **Repair:** deepen the rest seat, pour a repair cast with the framework in place, then wax the new rest and solder it."""
            },
            {
                "title": "7. Adding Teeth After Loss of Natural Teeth",
                "content": """**Repair cast** *(TPR p1630)*: rebuild the base with **modelling plastic** over the missing area, then make an alginate impression over the denture. Make an opposing cast with a centric record if required.

| Lost tooth *(TPR p1630)* | How the new tooth is held |
| :--- | :--- |
| Next to the **denture base** | Attached to the **resin**; no metal needed |
| Next to a **major connector** | **Wire loop or mesh** soldered to the connector |
| Connector does **not reach** the area | Duplicate the cast, wax and cast an **extension**, solder it. Remaking may be ideal |
| An **abutment** | New design and framework usually needed. **Temporary:** prepare a rest on the next tooth, remove the old clasp, solder a new one and add the tooth |

**TP2** *(p504-505)*

* **Lingual plate:** solder a retention loop **directly** to it.
* **No plate on the lingual side** (bar connector): cast a **loop with a plate** and solder it.
* Make an **internal finish line** for the resin.
* **Several teeth:** also add a **wrought wire retentive arm** near the added teeth, in resin or electro-soldered. It is **not indicated for a single tooth**."""
            },
            {
                "title": "8. Restoration Under an Existing Clasp",
                "content": """*(TPR p1630-1631; TP2 p506)*

1. **Minor damage:** a direct restoration can be shaped under the clasp *(TPR)*.
2. **Usually** an **inlay or crown** is needed.
3. Prepare as for any crown, with **extra reduction in the rest area**.
4. Make an **elastomeric impression with the denture in the mouth**. Pour a repair cast.
5. Shape the wax pattern to **conform to the clasp assembly**, with the least interference *(TP2)*.
6. Cast it. **Porcelain veneering** is possible if needed."""
            },
            {
                "title": "9. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Fragments joined in the wrong place | Denture does not seat *(extra explanation)* | Sticky wax, then stone |
| Straight fracture edges | Weak joint *(extra explanation)* | Dovetail |
| Buccal flange cut for access | Appearance spoiled *(extra explanation)* | Lingual access |
| New rest in a shallow seat | Breaks again | Deepen the seat |
| No finish line on added metal | Poor resin-to-metal junction | Internal and external finish lines |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Simple:** no impression.
* **Dovetail:** retention.
* **2 mm:** ridge lap relief.
* **Common metal repair:** clasp arm.
* **Lingual bar** breaks at the lattice.
* **18 gauge:** wire loops.
* **0.001 inch:** platinum foil *(TP2)*.
* **Rest breaks:** shallow seat."""
            },
            {
                "title": "11. Must-Draw Diagram: Base Fracture & Added Tooth",
                "content": """Draw a fractured base with dovetailed edges on a stone cast, and a lingual plate with a soldered retention loop for a new tooth. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Simple vs Complex Repair (TPR p1625)",
                "headers": ["Point", "Simple", "Complex"],
                "rows": [
                    ["Impression", "Not needed", "Needed, with a cast"],
                    ["Parts", "Base, teeth, facings", "Clasp, connector, rest, added teeth"],
                    ["Joined by", "Autopolymerizing resin or cement", "Mostly solder"]
                ]
            },
            {
                "title": "Adding One Tooth vs Several Teeth (TPR p1629-1630; TP2 p504-505)",
                "headers": ["Point", "One tooth", "Several teeth"],
                "rows": [
                    ["Metal retention", "None beside the base; loop beside a connector", "New minor connector, 18-gauge loops or mesh"],
                    ["Extra clasp arm", "Not indicated (TP2)", "Wrought wire arm (TP2)"],
                    ["Base", "Little change", "Redefined with modelling plastic"]
                ]
            }
        ],
        "must_draw": "Fractured denture base dovetailed on a stone cast, and a retention loop soldered to a lingual plate for an added tooth.",
        "viva_questions": [
            "Classify repairs. (Answer: Simple, without an impression; complex, with an impression and cast [TPR p1625].)",
            "How are broken base fragments held first? (Answer: With sticky wax in the original relationship [TPR p1625].)",
            "Why is stone poured against the tissue surface? (Answer: To preserve the relationship [TPR p1625].)",
            "Why are the edges dovetailed? (Answer: To retain the new resin [TPR p1625; TP2 p503].)",
            "How is repair resin added? (Answer: Sprinkle-on, then cured in a pressure pot [TPR p1625].)",
            "What if a fragment is lost? (Answer: Follow the rebase procedure [TPR p1625].)",
            "From which side is space made for a new tooth? (Answer: Lingual; the labial surface is not touched [TPR p1626].)",
            "How much ridge lap relief is needed? (Answer: At least 2 mm [TPR p1626; TP2 p503].)",
            "How is a broken porcelain facing repaired? (Answer: Replace it completely with one of the same shade and mould [TPR p1627].)",
            "What is the most common metal repair? (Answer: Addition of a retentive clasp arm [TPR p1628; TP2 p505].)",
            "What is the simplest clasp repair? (Answer: A wrought wire attached to the acrylic base [TPR p1628].)",
            "Where does a lingual bar break? (Answer: At its junction with the retentive latticework [TPR p1628].)",
            "With what is a distorted framework cut? (Answer: A carborundum disc [TPR p1629; TP2 p505].)",
            "What is the platinum foil for? (Answer: It is adapted under the sectioned area before soldering, as a separating medium; 0.001 inch [TP2 p505].)",
            "Why do occlusal rests fracture? (Answer: Insufficient space in the rest seat preparation [TPR p1629].)",
            "Which wire is used for loops? (Answer: 18 gauge [TPR p1629].)",
            "An abutment is extracted. What now? (Answer: Usually a new design and framework; a temporary clasp may be soldered for the next tooth [TPR p1630].)",
            "What is special in a crown preparation under a clasp? (Answer: Extra reduction in the rest area [TPR p1630; TP2 p506].)"
        ]
    }
]
