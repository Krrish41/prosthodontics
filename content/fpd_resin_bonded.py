# -*- coding: utf-8 -*-
"""
Prosthodontics: Section 3: Fixed Partial Dentures
Chapter 44: Resin-Bonded Fixed Partial Dentures
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 44, PDF pages 2594-2617
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 30 resin-bonded FPDs, PDF pages 632-640

Batch F6 Scope, Chapter 44 (4 Essay Topics):

1. Definition, Development, Case Selection, Advantages & Disadvantages (TPR p2596-2598; TP2 p632-633)
2. Classification: Rochette, Maryland, Virginia, Cast Mesh & Adhesive Bridges (TPR p2599-2605; TP2 p633-639)
3. Tooth Preparation & Design, Anterior and Posterior (TPR p2606-2615; TP2 p635-638)
4. Impression, Provisional, Bonding, Recall & Failures (TPR p2615-2617; TP2 p636, p638-640)
"""

CHAPTERS = [
    {
        "id": "fpd_ch44_intro_case_selection",
        "title": "Resin-Bonded FPD I: Definition, Development, Indications, Advantages & Disadvantages",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Resin-Bonded Fixed Partial Dentures",
        "reading_time": "5 min read",
        "key_points": [
            "GPT8: luted to tooth structures, primarily enamel, which has been etched to provide mechanical retention for the resin cement (TPR p2596).",
            "Also called adhesive bridge; first described by Rochette in 1973 on mandibular anterior teeth (TPR p2596).",
            "Built on Buonocore's acid etching and Bowen's resins (TPR p2596).",
            "Thin metal retainers are bonded to the lingual or palatal surface (TPR p2596).",
            "Best case: one missing anterior tooth in a young patient with sound enamel (TPR p2597).",
            "Avoid in deep vertical overlap, short or thin crowns, little enamel, long spans, parafunction and base metal allergy (TPR p2597).",
            "Main gain: preparation confined to enamel. Main doubt: longevity (TPR p2598).",
            "Greying of thin teeth comes from the metal behind them (TPR p2598)."
        ],
        "clinical_pearl": "Judge the enamel first. This bridge hangs on etched enamel, so caries, old fillings, hypoplasia or a short crown rule it out before anything else is considered.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3172; not a past university paper):

* **Short notes:** Resin bonded fixed partial dentures; Advantages and disadvantages; Indications and contraindications; Adhesive bridge; Acid-etch bridge.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Define resin-bonded fixed partial denture. Discuss its indications, contraindications, advantages and disadvantages.
* **Short Notes (5 Marks each):** Development of the resin-bonded bridge; Case selection.
* **Brief Answers (2 Marks each):** (1) Define RBFPD; (2) Contribution of Rochette; (3) Why does greying occur? (4) Two reasons enamel may be insufficient; (5) Why is no anaesthesia needed?"""
            },
            {
                "title": "2. Definition",
                "content": """> **Resin-bonded fixed partial denture:** "A fixed dental prosthesis that is luted to tooth structures, primarily enamel, which has been etched to provide mechanical retention for the resin cement" (GPT8). *(TPR p2596)*

**Other names:** adhesive bridge *(TPR p2596)*; resin-retained FPD *(TP2 p632)*; acid-etch bridge *(question bank, TPR p3172)*.

**In simple words** *(TPR p2596; TP2 p632)*: one or more **pontics** joined to **thin metal retainers**, which are bonded with **resin cement** only to the **lingual, palatal or proximal** surface of the abutments."""
            },
            {
                "title": "3. How It Holds",
                "content": """The resin **locks mechanically** into two sets of undercuts *(TP2 p632)*:

1. **Microscopic undercuts in etched enamel**
2. **Undercuts in the casting**

The enamel side is always the same. The history of this bridge is the search for a better **metal side** *(TPR p2596, p2599)*."""
            },
            {
                "title": "4. Development",
                "content": """| Who | What |
| :--- | :--- |
| **Buonocore** | **Acid etching** of enamel *(TPR p2596; TP2 p632)* |
| **Bowen, 1962** | **Bis-GMA** composite resins *(TP2 p632)* |
| **Rochette, 1973** | First resin-bonded prosthesis: splinting **mandibular anterior** teeth *(TPR p2596; TP2 p632)* |
| **Livaditis and Thompson, 1981** | **Maryland** bridge *(TPR p2600)* |
| **Moon and Hudgins, 1983** | **Virginia** bridge *(TPR p2602)* |
| **1983 and mid-1980s** | **Superbond**; **modified bis-GMA** cements *(TPR p2604)* |"""
            },
            {
                "title": "5. Indications",
                "content": """1. Missing **anteriors in children and adolescents**
2. Abutments with **enough enamel** to etch
3. **Short-span** bridges
4. **Splinting** periodontally weak teeth
5. **Medically compromised** patients
6. **Long-term temporary** restoration in **craniofacial anomalies**
7. **Postorthodontic retention**

*(TPR p2597)*

**TP2 adds** *(TP2 p633)*: **indigent** patients and those who cannot cooperate with long sessions."""
            },
            {
                "title": "6. Contraindications",
                "content": """| Contraindication *(TPR p2597)* | Why (extra) |
| :--- | :--- |
| **Insufficient occlusal clearance** | No room for the retainer |
| **Thin** anterior teeth faciolingually | Metal shows through |
| **Short clinical crowns** | Little bonding area |
| Facial **aesthetics** need change | The facial surface is not covered |
| **Deep vertical overlap** | Heavy load on the retainer |
| **Insufficient enamel:** caries, restorations, hypoplasia | Nothing to etch |
| **Parafunctional habits** | Debonding |
| **Long-span** bridges | Greater load on the bond |
| **Sensitivity to base metal alloys** | Nickel, named by TP2 *(TP2 p633)* |

TP2 puts the clearance need as **2 to 3 mm of vertical frictional retention in the axial walls**; abraded teeth fail this *(TP2 p633)*."""
            },
            {
                "title": "7. Advantages",
                "content": """1. **Conserves tooth**: preparation confined to **enamel**
2. **Kind to tissues**: no pulpal trauma, **supragingival** margins
3. **No anaesthesia**
4. **Easy impression**
5. **No provisional** restoration needed (TP2 differs; see the fourth topic)
6. **Less chairside time**
7. **No cast alterations or removable dies**
8. **Low cost**
9. **Rebonding** possible

*(TPR p2598)*

**TP2 adds** *(TP2 p633)*: strong patient appeal and comfort."""
            },
            {
                "title": "8. Disadvantages",
                "content": """1. **Longevity** in question
2. **Technique sensitive**
3. **Space, contour and alignment** of the abutment cannot be corrected
4. **Overcontouring**, so more **plaque**
5. Replaces **only one tooth** (TP2: "not ideal for replacing more than one tooth")
6. **Greying** of thin teeth
7. **Moderate aesthetics**

*(TPR p2598; TP2 p633)*

**TP2 adds** *(TP2 p633)*: patient selection **criteria are not discrete**; minor **laboratory errors** cannot be corrected easily; **bulk** may not be tolerated; patients expect more aesthetics than the routine result gives."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Definition words:** luted, primarily enamel, etched, mechanical retention, resin cement.
* **Rochette 1973, Maryland 1981, Virginia 1983.**
* **Young, single, sound:** young patient, single tooth, sound enamel.
* **Thin, short, deep, long:** the teeth and spans to avoid.
* **Rebonding** is possible, unlike after most FPD failures (extra)."""
            },
            {
                "title": "10. Must-Draw Diagram: Parts of a Resin-Bonded Bridge",
                "content": """Draw the palatal view of a missing lateral incisor: pontic in the middle, metal wings on both neighbours. Beside it, draw a section: enamel with tags, resin, and metal with undercuts. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Resin-Bonded vs Conventional FPD (TPR p2597-2598; conventional column extra)",
                "headers": ["Point", "Resin-bonded", "Conventional"],
                "rows": [
                    ["Preparation", "Enamel only", "Into dentine"],
                    ["Anaesthesia", "Not required", "Usually required"],
                    ["Margin", "Supragingival", "Often subgingival in front"],
                    ["Alignment correction", "Not possible", "Possible"],
                    ["Teeth replaced", "One", "One or more"],
                    ["After debonding", "Rebond", "Recement or remake"]
                ]
            },
            {
                "title": "Good Case vs Poor Case (TPR p2597)",
                "headers": ["Point", "Good", "Poor"],
                "rows": [
                    ["Enamel", "Sound", "Caries, restorations, hypoplasia"],
                    ["Crown", "Long, thick", "Short, thin"],
                    ["Span", "Short", "Long"],
                    ["Overlap", "Normal", "Deep vertical"],
                    ["Habits", "None", "Parafunction"]
                ]
            }
        ],
        "must_draw": "Palatal view of a resin-bonded bridge with wings and pontic; section of enamel, resin and metal.",
        "viva_questions": [
            "Define resin-bonded fixed partial denture. (Answer: A fixed dental prosthesis that is luted to tooth structures, primarily enamel, which has been etched to provide mechanical retention for the resin cement; GPT8 [TPR p2596].)",
            "What is another name for it? (Answer: Adhesive bridge [TPR p2596].)",
            "Who described it first, and where was it used? (Answer: Rochette in 1973, on mandibular anterior teeth [TPR p2596].)",
            "Which two discoveries made it possible? (Answer: Buonocore's acid-etch technique and Bowen's resins [TPR p2596].)",
            "Where are the retainers bonded? (Answer: On the palatal or lingual surface of the abutments [TPR p2596].)",
            "Where does the resin lock? (Answer: Into microscopic undercuts in etched enamel and undercuts in the casting [TP2 p632].)",
            "Name four indications. (Answer: Missing anteriors in children and adolescents, short spans, splinting of weak teeth and postorthodontic retention [TPR p2597].)",
            "Name four contraindications. (Answer: Insufficient clearance, short clinical crowns, deep vertical overlap and parafunctional habits [TPR p2597].)",
            "When is enamel insufficient? (Answer: With caries, restorations or hypoplasia [TPR p2597].)",
            "Which allergy is a contraindication? (Answer: Sensitivity to base metal alloys, such as nickel [TP2 p633].)",
            "What is the chief advantage? (Answer: Conservation of tooth structure, as preparation is confined to enamel [TPR p2598].)",
            "Why is there more plaque? (Answer: Overcontouring is likely [TPR p2598].)",
            "In which teeth does greying occur? (Answer: Thin teeth [TPR p2598].)",
            "How many teeth can it replace? (Answer: Only one [TPR p2598].)",
            "What cannot be corrected with this bridge? (Answer: Space, contour and alignment of the abutment [TPR p2598].)",
            "Can it be used again after debonding? (Answer: Yes, rebonding is possible [TPR p2598].)"
        ]
    },
    {
        "id": "fpd_ch44_types_retention",
        "title": "Resin-Bonded FPD II: Classification - Rochette, Maryland, Virginia, Cast Mesh & Adhesive Bridges",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Resin-Bonded Fixed Partial Dentures",
        "reading_time": "6 min read",
        "key_points": [
            "Classified by retention: mechanical, micromechanical, macromechanical, chemical (TPR p2599).",
            "Rochette 1973: wing-like retainer with flared perforations (TPR p2599).",
            "Maryland 1981, Livaditis and Thompson: electrolytically etched, nonperforated base metal (TPR p2600).",
            "Etching: 3.5% nitric acid, 250 mA/cm2, 5 min, then 18% hydrochloric acid, ultrasonic, 10 min (TPR p2600).",
            "Virginia 1983, Moon and Hudgins: lost salt technique, 150-250 micron salt, any metal (TPR p2602).",
            "Cast mesh: nylon mesh on the die, poor adaptation (TPR p2603).",
            "Adhesive bridges: modified bis-GMA with MDP, Superbond with 4-META, Rocatec silica coating (TPR p2604).",
            "Chemical bonding has made alloy etching and macroscopic retention obsolete (TPR p2604)."
        ],
        "clinical_pearl": "Remember the four stages by looking at the fitting surface: holes (Rochette), frost (Maryland), pits or mesh (Virginia, cast mesh), and a plain sandblasted surface with a primer (adhesive).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3172; not a past university paper):

* **Essay:** Classify resin-bonded bridges. Discuss in detail the tooth preparation for an anterior bridge. (Classification here; preparation in the next topic.)
* **Short notes:** Maryland bridge; Rochette bridge; Virginia bridge; Adhesive bridge; Acid-etch bridge.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Etching of the metal retainer; Lost salt technique; Chemical bonding of resin to metal.
* **Brief Answers (2 Marks each):** (1) Two limits of the Rochette bridge; (2) Etching solution for non-beryllium alloys; (3) What is 4-META? (4) Size of salt crystals; (5) What is Rocatec?"""
            },
            {
                "title": "2. Classification",
                "content": """| Type *(TPR p2599-2604)* | Bridge | Retention on the metal |
| :--- | :--- | :--- |
| **1. Mechanical** | **Rochette** | Flared **perforations** |
| **2. Micromechanical** | **Maryland** | Electrolytic **etching** |
| **3. Macromechanical** | **Virginia**; **cast mesh** | Salt **voids**; nylon **mesh** |
| **4. Chemical** | **Adhesive bridges** | **Primers, silica coating** |

**TP2** lists four by the finish of the tissue surface: Rochette, Maryland, cast mesh, Virginia *(TP2 p633)*. It then groups **bonding** as mechanical (**macroscopic, microscopic**) and **chemical** *(TP2 p638-639)*, so Rochette is "macroscopic" in TP2.

**For all the mechanical types:** **silanation and/or air abrasion with aluminium oxide** improves retention *(TPR p2603)*."""
            },
            {
                "title": "3. Rochette Bridge (Mechanical)",
                "content": """* **1973**, the **first** resin-bonded prosthesis *(TPR p2599)*.
* **Wing-like retainer** with multiple **flared perforations** *(TPR p2599)*: **funnel shaped, base towards the tooth** *(TP2 p633)*. **Six** perforations in the original design *(TP2 p638)*.
* Used then for **anterior and posterior** FPDs *(TPR p2599)*.
* **Silane** was used for extra retention: up to **47%** more with pyrolized silane on etched retainers *(TP2 p633-634)*.

**Limitations** *(TPR p2600)*

1. Perforations **weaken** the retainer.
2. **Exposed resin** wears and leaks.
3. **Limited** retention.

**Boyer et al. (1993):** anterior FPDs with perforated retainers failed in **50% by 110 months** and **63% by 130 months** *(TPR p2599)*."""
            },
            {
                "title": "4. Maryland Bridge (Micromechanical)",
                "content": """* **Livaditis and Thompson**, University of Maryland, **1981** *(TPR p2600)*, building on **Dunn and Reisbick's** electrochemical pit corrosion *(TP2 p634)*.
* **Nonperforated base metal** retainer with an **electrolytically etched** fitting surface.

**Advantages:** better retention than perforations; the **highly polished** outer surface resists plaque *(TPR p2601)*.

**Limitations:** very **technique sensitive**; **variable** results with the same alloy; retention **falls with time** *(TPR p2601)*.

**Laboratory steps** *(TP2 p638)*

1. Wax and cast in a well-tested **nickel-chromium** metal-ceramic alloy.
2. Add the porcelain pontic; glaze and stain after try-in.
3. **Sandblast** the tissue surface with aluminium oxide.
4. Cover all areas not to be etched with **paraffin wax**.
5. Attach to the electrolytic unit and **etch**.
6. Clean ultrasonically in **18% hydrochloric acid**, wash, air-dry.
7. **Do not touch** the etched surface *(TP2 p639)*."""
            },
            {
                "title": "5. Etching the Metal",
                "content": """**Electrochemical**

| Alloy or method | First step | Second step |
| :--- | :--- | :--- |
| **Without beryllium** *(TPR p2600; TP2 p634)* | **3.5% nitric acid**, **250 mA/cm2**, **5 min** | **18% hydrochloric acid**, ultrasonic, **10 min** |
| **With beryllium** *(TPR p2600; TP2 p634)* | **10% sulphuric acid**, **300 mA/cm2** | Same |
| **One-step, McLaughlin** *(TPR p2600-2601; TP2 p634)* | **Sulphuric and hydrochloric** acids together, ultrasonic, with current, **99 s** | None |

TP2 also gives a "typical cycle": **10% sulphuric acid, 300 mA/cm2, 3 min**, then 18% hydrochloric acid *(TP2 p638)*.

**Disadvantages** *(TP2 p634)*: expensive, technique sensitive, tedious, hard to control the etched area.

**Non-electrochemical**

* **Livaditis:** etching solution in a **water bath, 70 degrees C, 1 hour**, for nickel-chromium-beryllium *(TP2 p634)*.
* **Doukoudakis:** stable **aqua regia gel**. TP2 prints "to etch enamel", but the heading is about etching the retainer *(TP2 p634)*.
* **Gel** of **nitric and hydrochloric acids** for about **25 min**; TP2 calls it more reliable because it is a single procedure, and groups it under chemical bonding *(TP2 p639)*.
* **Advantages:** no special equipment; comparable etch; can be made and bonded in **two stages** *(TP2 p634)*.

TPR: **all these techniques gave similar retention** *(TPR p2601)*."""
            },
            {
                "title": "6. Virginia Bridge & Cast Mesh (Macromechanical)",
                "content": """**Virginia bridge: Moon and Hudgins, University of Virginia, 1983** *(TPR p2602)*

**"Lost salt crystal technique":**

1. **Lubricate** the die. Sprinkle sieved **cubic salt (NaCl), 150-250 microns**, but **not on the margins**.
2. Make a **resin pattern** over it.
3. **Dissolve** the salt in an **ultrasonic cleaner**. Voids remain.
4. Invest and cast. The **voids** in the metal hold the resin.

* **Advantages:** **any metal**; bonding superior to the electrolytic method *(TPR p2602-2603)*.
* **Disadvantage:** **thicker** retainer *(TPR p2603)*.

**Cast mesh FPD**

* A **nylon mesh** is placed on the lingual surface of the **die**; the pattern is made over it *(TPR p2603)*. **No acid etching** needed *(TP2 p635)*.
* **Disadvantages:** mesh **adapts poorly**; **wax flows** in and locks the undercuts *(TPR p2603)*."""
            },
            {
                "title": "7. Adhesive Bridges (Chemical)",
                "content": """**Now the most used.** High bond strength, fracture toughness and long-term success *(TPR p2603-2604)*.

| System *(TPR p2604)* | What it is | Bonds to |
| :--- | :--- | :--- |
| **Modified bis-GMA** (mid-1980s), such as **Panavia** | **Metal primer**, with **10-MDP**, on the retainer after **50 micron** alumina sandblasting | **Noble and base** metal |
| **Superbond** (Japan, 1983) | Powder: **poly(methyl methacrylate)**. Liquid: methyl methacrylate with **4-META**. Catalyst: **tri-n-butylborane**, added to the liquid first | **Base** metal; noble needs a **special primer** |
| **Rocatec** (laboratory) | **120 micron** alumina, then **silicate-particle** alumina leaving a **silica** coat, then **silane** | **Noble and base** metal. Risk: **contamination** |

* **10-MDP:** 10-methacryloyloxydecyl dihydrogen phosphate.
* **4-META:** 4-methacryloxyethyl trimellitic anhydride.

**Oxide and tin** *(TP2 p635, p639)*

* **Tanaka:** **sulphuric acid** immersion for an oxide layer; heat-accumulated **copper oxide** on noble alloys; **air abrasion** with aluminium oxide.
* **Tin plating** of precious alloys: tin forms **organic complexes** with adhesive resins.

**Still needed:** **mechanical retention from the tooth preparation**, to limit stress on the bond and prevent cement dissolution *(TPR p2604-2605)*."""
            },
            {
                "title": "8. Four Types Compared",
                "content": """| Point | Rochette | Maryland | Virginia | Adhesive |
| :--- | :--- | :--- | :--- | :--- |
| **Year** | 1973 | 1981 | 1983 | 1983 onward |
| **Metal surface** | Perforated | Etched | Salt voids | Sandblasted, primed or coated |
| **Alloy** | Not stated | **Base metal** | **Any** | **Any**, with the right primer |
| **Resin exposed** | **Yes** | No | No | No |
| **Weak point** | Wear, leakage | Technique | Thick retainer | Contamination (Rocatec) |

*(compiled from TPR p2599-2604)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Holes, etch, salt, glue:** 1973, 1981, 1983, now.
* **3.5, 250, 5:** nitric acid %, current, minutes.
* **18% HCl for 10 minutes** cleans.
* **10, 300:** sulphuric acid for beryllium alloys.
* **99 seconds:** one-step.
* **MDP in Panavia, META in Superbond.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Four Fitting Surfaces",
                "content": """Draw four sections side by side, tooth below and metal above: funnel holes with the wide end towards the tooth; a fine etched line; round salt voids; a flat metal with a primer layer. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Rochette vs Maryland Bridge (TPR p2599-2601)",
                "headers": ["Point", "Rochette", "Maryland"],
                "rows": [
                    ["Year", "1973", "1981"],
                    ["Retention", "Mechanical, perforations", "Micromechanical, etched"],
                    ["Metal strength", "Weakened", "Not perforated"],
                    ["Resin", "Exposed: wear, leakage", "Covered"],
                    ["Retention value", "Limited", "Better, but falls with time"],
                    ["Laboratory", "Simple (extra)", "Technique sensitive"]
                ]
            },
            {
                "title": "Virginia vs Cast Mesh (TPR p2602-2603)",
                "headers": ["Point", "Virginia", "Cast mesh"],
                "rows": [
                    ["Makes the voids", "Salt crystals", "Nylon mesh"],
                    ["Pattern", "Resin", "Wax"],
                    ["Problem", "Thick retainer", "Poor adaptation, wax fills the mesh"]
                ]
            },
            {
                "title": "Panavia vs Superbond (TPR p2604)",
                "headers": ["Point", "Panavia", "Superbond"],
                "rows": [
                    ["Type", "Modified bis-GMA", "Methyl methacrylate"],
                    ["Adhesive molecule", "10-MDP", "4-META"],
                    ["Noble metal", "Effective with primer", "Needs a special primer"]
                ]
            }
        ],
        "must_draw": "Sections of Rochette, Maryland, Virginia and adhesive retainers; table of etching cycles.",
        "viva_questions": [
            "Classify resin-bonded bridges. (Answer: Mechanical, micromechanical, macromechanical and chemical [TPR p2599].)",
            "Describe the Rochette retainer. (Answer: Wing-like with multiple flared perforations [TPR p2599].)",
            "Which way do the perforations flare? (Answer: The base of the funnel is towards the tooth surface [TP2 p633].)",
            "Give the limitations of the Rochette bridge. (Answer: Weakened retainers, exposed resin with wear and microleakage, and limited retention [TPR p2600].)",
            "What did Boyer report? (Answer: 50% failure of perforated anterior FPDs in 110 months and 63% in 130 months [TPR p2599].)",
            "Who developed the Maryland bridge? (Answer: Livaditis and Thompson at the University of Maryland in 1981 [TPR p2600].)",
            "How is a base metal retainer without beryllium etched? (Answer: 3.5% nitric acid at 250 mA per square cm for 5 minutes, then 18% hydrochloric acid in an ultrasonic cleaner for 10 minutes [TPR p2600].)",
            "How are beryllium containing alloys etched? (Answer: 10% sulphuric acid at 300 mA per square cm [TPR p2600].)",
            "What is the one-step technique? (Answer: Sulphuric and hydrochloric acids together in an ultrasonic cleaner for 99 seconds while current is passed [TPR p2600-2601].)",
            "Why is paraffin wax used before etching? (Answer: To cover every area that is not to be etched [TP2 p634].)",
            "Give the limitations of the Maryland bridge. (Answer: Technique sensitive, variable results with the same alloy and retention that decreases with time [TPR p2601].)",
            "Who developed the Virginia bridge? (Answer: Moon and Hudgins in 1983 [TPR p2602].)",
            "What is the lost salt technique? (Answer: Salt crystals of 150 to 250 microns are built into a resin pattern and dissolved, leaving voids that are reproduced in the casting [TPR p2602].)",
            "Give an advantage of the Virginia bridge. (Answer: It can be used with any metal [TPR p2602].)",
            "Why did the cast mesh fail to become popular? (Answer: The mesh adapts poorly, and wax flows into it and locks the undercuts [TPR p2603].)",
            "What is the adhesion promoter in Panavia? (Answer: 10-MDP [TPR p2604].)",
            "Describe Superbond. (Answer: Polymer of methyl methacrylate powder, monomer liquid with 4-META, and tri-n-butylborane as catalyst [TPR p2604].)",
            "What is the Rocatec system? (Answer: Sandblasting with 120 micron alumina, abrasion with silicate-particle alumina to deposit silica, then silane [TPR p2604].)",
            "What is the use of tin plating? (Answer: Tin forms organic complexes with adhesive resins, so precious alloys bond better [TP2 p639].)",
            "Is tooth preparation needed with chemical bonding? (Answer: Yes, mechanical retention limits stress on the bond and prevents cement dissolution [TPR p2604-2605].)"
        ]
    },
    {
        "id": "fpd_ch44_tooth_preparation",
        "title": "Resin-Bonded FPD III: Tooth Preparation & Design for Anterior and Posterior Abutments",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Resin-Bonded Fixed Partial Dentures",
        "reading_time": "5 min read",
        "key_points": [
            "Encompass at least 180 degrees of the tooth (TPR p2606).",
            "Supragingival chamfer finish line in front, knife-edge behind (TPR p2606, p2613-2614).",
            "Clearance 0.5 mm where required (TPR p2606); TP2 gives 0.6-0.8 mm, 1.0 mm optimal (TP2 p636).",
            "Anterior sequence: lingual cingulum, countersink or cingulum rest, proximal in two planes, lingual axial (TPR p2608-2612).",
            "Stop 1.5-2 mm from the incisal edge (TPR p2608).",
            "If the labial plane would show metal, cut a proximal groove instead (TPR p2610).",
            "Occlusal rest: 1.5-2 mm wide and long, 1-1.5 mm deep, with distinct vertical walls (TPR p2614).",
            "Posterior: lower the height of contour to within 2 mm of the gingival margin (TPR p2613)."
        ],
        "clinical_pearl": "Each part of the preparation stops one movement: the rest stops it sinking, the 180 degree wrap stops it swinging, and the parallel walls stop it lifting.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3172; not a past university paper):

* **Essay:** Classify resin-bonded bridges. Discuss in detail the tooth preparation for an anterior bridge.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Describe the principles and steps of tooth preparation for resin-bonded FPDs.
* **Short Notes (5 Marks each):** Posterior preparation for a Maryland bridge; Rests in RBFPD; 180 degree wrap.
* **Brief Answers (2 Marks each):** (1) What is a countersink? (2) Dimensions of the occlusal rest; (3) Finish lines used; (4) When is a proximal groove cut? (5) Occlusal clearance."""
            },
            {
                "title": "2. Principles",
                "content": """**TPR** *(p2606)*

1. **Lingual-axial** reduction along the **anatomic planes**
2. **Proximal** preparation just **beyond the contact** labially, as aesthetics allow
3. At least **180 degrees** of the tooth
4. **Supragingival chamfer** finish line
5. Occlusal clearance **0.5 mm** where required
6. **Resistance:** proximal **grooves and boxes**
7. **Vertical stops:** **countersinks or cingulum rest** in front, **occlusal rest** behind

**TP2 adds** *(p635-636)*

* **Single path of insertion**; remove **proximal undercuts**; distinct margins
* Margins at least **1 mm from the incisal or occlusal edge** and **1 mm from the gingival margin**
* **Lingual ledges** for resistance and positive seating
* Sometimes **more than 180 degrees**, for more retention
* **Marginal fit** matters as much as in a conventional FPD"""
            },
            {
                "title": "3. Anterior: Step by Step",
                "content": """| Step | What is done | Instrument |
| :--- | :--- | :--- |
| **1. Lingual cingulum** *(TPR p2608)* | Depth grooves, then reduce for **0.5 mm** clearance. Stop **1.5-2 mm** from the incisal edge | **No. 1 round bur (1 mm)**, then **wheel diamond** |
| **2. Vertical stop** *(TPR p2609)* | **Countersinks** (flat notches) or a **cingulum rest** | **Flat-end tapering diamond** |
| **3. Proximal**, next to the space *(TPR p2610)* | **Two planes**, labial and lingual | **Round-end tapering diamond** |
| **3a. Proximal groove** *(TPR p2610)* | If the labial plane would **show metal**. Parallel to the **incisal two-thirds of the labial surface** | **Flat-end tapering fissure bur** |
| **4. Lingual axial** *(TPR p2612)* | From the proximal, round the **cingulum**, stopping **just short of the other contact**; parallel to the path of placement | **Round-end tapering diamond** |"""
            },
            {
                "title": "4. Anterior: TP2's Design Rules",
                "content": """* Cover the **largest enamel area** that aesthetics allows.
* **One** missing tooth: wings on at least **one tooth each side**. **Two** missing: **two teeth each side** (double abutments).
* Lingual clearance **0.6-0.8 mm**, **1.0 mm** optimal; **0.2 mm more** for **protrusion**.
* **Cingulum rest seat** as a vertical stop.
* Path of insertion usually **incisogingival**.
* **Supragingival** finish line about **1 mm** above the crest of tissue.
* **Two-plane** proximal extensions **without metal display**.

*(TP2 p636)*

**Difference to note:** TPR says the bridge replaces only one tooth *(TPR p2598)*; TP2 gives a design for two."""
            },
            {
                "title": "5. Posterior: Three Components",
                "content": """| Component *(TP2 p637-638)* | Resists | How |
| :--- | :--- | :--- |
| **Occlusal rest** | **Gingival** displacement | Spoon-shaped, on the marginal ridge next to the space |
| **Retentive surface** | **Occlusal** displacement | Proximal and lingual walls reduced; height of contour lowered |
| **Proximal wrap** | **Torquing** | At least **180 degrees**, seen from the occlusal |"""
            },
            {
                "title": "6. Posterior: Steps",
                "content": """1. **Proximal and lingual axial:** only **lower the height of contour** and make walls **parallel**. Lower it to within **2 mm of the gingival margin** *(TPR p2613)*. TP2: about **1 mm above** the crest of the free gingiva *(TP2 p637-638)*.
2. **Proximal next to the space:** extend **beyond the facial line angle**, and as far as possible into the **opposite embrasure**, to reach **180 degrees** *(TPR p2613)*.
3. **Instrument:** **short thin tapering** or **needle diamond**, giving a **knife-edge** finish line *(TPR p2613-2614)*.
4. **Occlusal rest** next to the space *(TPR p2614)*: **1.5-2 mm** faciolingually and mesiodistally, **1-1.5 mm** deep; **deeper from marginal ridge to fossa**; **vertical walls distinct**, unlike an RPD rest, to stop **lateral movement**.
5. **Clearance:** often **not needed**, as centric stops lie away from the framework. If needed, **0.5 mm** *(TPR p2614)*."""
            },
            {
                "title": "7. Maxillary vs Mandibular Molars",
                "content": """* **Mandibular lingual** wall: **one plane**.
* **Maxillary palatal** wall: **two planes**, because the taper of the **centric cusp** in the occlusal two-thirds matters for occlusion.

*(TP2 p638)*

Posterior designs must resist **more occlusal force**; aesthetics is a smaller concern *(TP2 p637)*."""
            },
            {
                "title": "8. Errors & Results",
                "content": """| Error | Result |
| :--- | :--- |
| Less than **180 degrees** | Bonding under torque; failure |
| **Too little** proximal and lingual reduction | Failure; overcontour |
| **No protrusive clearance** | Knocked loose in protrusion |
| Preparation into **dentine** | Weaker bond (extra) |
| Labial plane too far forward | Metal shows |
| Saucer-shaped rest without walls | Lateral movement |

*(compiled from TPR p2598, p2606-2617)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Cingulum, countersink, contact, circle round.**
* **Chamfer in front, knife-edge behind.**
* **180** degrees always.
* **0.5 mm** (TPR); **0.6-0.8 mm** (TP2).
* **Rest: 1.5-2 by 1.5-2, 1-1.5 deep, steep walls.**
* **Lower two, upper plus one:** mandibular one plane, maxillary two planes."""
            },
            {
                "title": "10. Must-Draw Diagram: Anterior & Posterior Preparations",
                "content": """Draw the lingual surface of a maxillary central: reduced area stopping 1.5-2 mm from the edge, three countersinks, a proximal groove and a supragingival finish line. Then draw an occlusal view of a premolar and molar with rests and the 180 degree wrap. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Anterior vs Posterior Preparation (TPR p2606-2614)",
                "headers": ["Point", "Anterior", "Posterior"],
                "rows": [
                    ["Vertical stop", "Countersinks or cingulum rest", "Occlusal rest"],
                    ["Finish line", "Supragingival chamfer", "Knife-edge"],
                    ["Clearance", "0.5 mm", "Often not needed"],
                    ["Axial aim", "Two-plane proximal, lingual wrap", "Lower the height of contour"],
                    ["Wrap", "At least 180 degrees", "At least 180 degrees"]
                ]
            },
            {
                "title": "RBFPD Occlusal Rest vs RPD Rest (TPR p2614)",
                "headers": ["Point", "RBFPD", "RPD"],
                "rows": [
                    ["Vertical walls", "Very distinct", "Not distinct"],
                    ["Purpose of walls", "Prevent lateral movement", "Not needed (extra)"],
                    ["Place", "Next to the edentulous space", "Similar"]
                ]
            }
        ],
        "must_draw": "Lingual view of an anterior preparation with countersinks and groove; occlusal view of posterior rests and 180 degree wrap.",
        "viva_questions": [
            "How much of the tooth should the preparation encompass? (Answer: At least 180 degrees [TPR p2606].)",
            "Which finish line is used in front? (Answer: Supragingival chamfer [TPR p2606].)",
            "Which finish line results on posterior teeth? (Answer: Knife-edge [TPR p2614].)",
            "What clearance is given? (Answer: 0.5 mm where required [TPR p2606].)",
            "What clearance does TP2 give for anterior teeth? (Answer: 0.6 to 0.8 mm, with 1.0 mm optimal [TP2 p636].)",
            "Name the steps of anterior preparation. (Answer: Lingual cingulum, countersink or cingulum rest, proximal and lingual axial [TPR p2608-2612].)",
            "Which bur makes the depth grooves? (Answer: No. 1 round bur, 1 mm in diameter [TPR p2608].)",
            "How far from the incisal edge does the preparation stop? (Answer: 1.5 to 2 mm [TPR p2608].)",
            "What are countersinks? (Answer: Flat notches on the lingual surface made with a flat-end tapering diamond [TPR p2609].)",
            "What is the function of a countersink? (Answer: It provides a vertical stop or support [TPR p2606].)",
            "When is a proximal groove placed? (Answer: When a labial plane would display metal [TPR p2610].)",
            "To what is the proximal groove parallel? (Answer: The incisal two-thirds of the labial surface [TPR p2610].)",
            "Give the dimensions of the occlusal rest. (Answer: 1.5 to 2 mm faciolingually and mesiodistally, and 1 to 1.5 mm deep [TPR p2614].)",
            "How does it differ from an RPD rest? (Answer: Its vertical walls are very distinct, to prevent lateral movement [TPR p2614].)",
            "What is the aim of axial reduction in posterior teeth? (Answer: To lower the height of contour and create parallel surfaces [TPR p2613].)",
            "Name the three components of posterior preparation. (Answer: Occlusal rest, retentive surface and proximal wrap [TP2 p637].)",
            "What does the proximal wrap resist? (Answer: Torquing forces [TP2 p637].)",
            "Why is a maxillary molar prepared in two planes palatally? (Answer: The taper of the centric cusp in the occlusal two-thirds is important for occlusion [TP2 p638].)"
        ]
    },
    {
        "id": "fpd_ch44_bonding_failures",
        "title": "Resin-Bonded FPD IV: Impression, Provisional, Bonding, Recall & Causes of Failure",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Resin-Bonded Fixed Partial Dentures",
        "reading_time": "5 min read",
        "key_points": [
            "Impression: elastomer, single impression, double mix with putty and light body (TPR p2615).",
            "Provisional: not required (TPR p2598); TP2 makes one to stop tilting and supraeruption (TP2 p636).",
            "Clean with pumice and water; etch enamel with 37% phosphoric acid for 15 s (TPR p2615-2616); TP2 30-60 s (TP2 p639).",
            "Primer or silane on the casting, bonding agent on the enamel (TPR p2616).",
            "Finger pressure for 60 s till the initial set (TPR p2616).",
            "Anaerobic resins do not set at exposed margins: cover them with Oxyguard (TP2 p640).",
            "Recall: early debonding found in time saves the abutment (TPR p2616).",
            "Failure has three groups: patient selection, tooth preparation, bonding (TPR p2617)."
        ],
        "clinical_pearl": "If one wing debonds and the other holds, the patient feels nothing while caries starts under the loose wing (extra). Test each wing at every recall.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3172; not a past university paper):

* **Short notes:** Resin bonded fixed partial dentures; Adhesive bridge; Acid-etch bridge. (Clinical part.)

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Describe the clinical procedure for bonding a resin-bonded FPD. Add a note on causes of failure.
* **Short Notes (5 Marks each):** Causes of failure of RBFPDs; Anaerobic resin cements; Recall of RBFPDs.
* **Brief Answers (2 Marks each):** (1) Etching time; (2) What is Oxyguard? (3) Impression technique; (4) Why is recall important? (5) How is greying reduced?"""
            },
            {
                "title": "2. Impression",
                "content": """* As for any FPD, with an **elastomer** *(TPR p2615)*.
* **Single impression, double mix** (**putty and light body**) is preferred, because little tooth is prepared *(TPR p2615)*.
* It must record the **small preparation** accurately *(TP2 p636)*."""
            },
            {
                "title": "3. Provisional Restoration: The Books Differ",
                "content": """| Book | View |
| :--- | :--- |
| **TPR** *(p2598)* | **Not required**; listed as an advantage |
| **TP2** *(p636)* | Make one in **autopolymerizing acrylic resin**, or sometimes a **removable appliance** |

**TP2's reasons:** abutments can **tilt or supraerupt** quickly, mostly in **younger** patients, so the provisional must stabilize them. **Difficulty:** retention is poor on so small a preparation *(TP2 p636)*."""
            },
            {
                "title": "4. Bonding: Step by Step",
                "content": """1. **Isolate** with rubber dam *(TP2 p639)*. **Clean** with **pumice and water** *(TPR p2615)*.
2. **Etch** enamel with **37% phosphoric acid**: **15 s** *(TPR p2616)*; **30-60 s** *(TP2 p639)*. Rinse and dry.
3. **Casting:** **metal primer or silane**, as the cement maker advises *(TPR p2616)*.
4. **Enamel:** **bonding agent or primer** *(TPR p2616)*.
5. **Mix** the resin cement and place it on the **retainer** *(TPR p2616)*.
6. **Seat** slowly. **Finger pressure for 60 s**, till the initial set *(TPR p2616)*.
7. Remove **excess**; let it set fully *(TPR p2616)*.
8. **Protect margins from oxygen**, depending on whether the cement is **autopolymerizing or dual cured** *(TPR p2616)*.
9. Adjust **occlusion**; **finish and polish** margins *(TPR p2616)*.

*(TP2 prints etching before cleaning with pumice; TPR's order, cleaning first, is the one to follow.)*"""
            },
            {
                "title": "5. The Cement",
                "content": """* **Specially formulated composite resins**, such as **Panavia** *(TP2 p639)*.
* **MDP and 4-META** resins **do not need acid etching of the metal**; they bond chemically to the retainer *(TP2 p639)*.
* **Opaque** composite in the cement reduces **greying** *(TP2 p639)*.
* Most are **anaerobic**: they stay unset while mixed and loaded, and **set when air is shut out** by seating *(TP2 p640)*.
* **Exposed margins stay unset.** Cover them with a varnish-like separator, usually **Oxyguard** *(TP2 p640)*."""
            },
            {
                "title": "6. Maintenance & Recall",
                "content": """* **Periodic** *(TPR p2616)* and **frequent** *(TP2 p640)* recall.
* Look for **debonding**. Found early, it prevents **damage to the abutments**.
* Check **periodontal health**: the retainer collects **plaque** and overcontours the lingual surface.

*(TPR p2616)*"""
            },
            {
                "title": "7. Causes of Failure",
                "content": """| Patient selection | Tooth preparation | Bonding |
| :--- | :--- | :--- |
| **Malaligned** teeth, poor path of insertion | Too little **proximal and lingual** reduction | **Contamination** |
| **Short** abutments | Retainer **under 180 degrees** | **Prolonged mixing** |
| **Thin** abutments | No **clearance in protrusion** | **Wrong luting agent** |
| **Inadequate enamel** | | |
| **Metal sensitivity** | | |
| **Heavy occlusal forces** (TPR only) | | |

*(TPR p2617; TP2 p640)*"""
            },
            {
                "title": "8. Conclusion",
                "content": """* Good prostheses in **select situations**. They deserve the **same care** as a conventional FPD.
* **Patient selection** is vital, and **tooth preparation or enamel activation** is mandatory.
* **Metal-free ceramic** resin-bonded bridges show promise, but **long-term results** are awaited.

*(TPR p2617)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Pumice, etch, prime, seat, 60 s, clean, cover, polish.**
* **15 s (TPR); 30-60 s (TP2).**
* **No air, sets. Air, does not set:** Oxyguard.
* **Three groups of failure:** patient, preparation, bond.
* **Opaque resin** hides grey."""
            },
            {
                "title": "10. Must-Draw Diagram: Bonding Sequence",
                "content": """Draw eight boxes from pumice to polishing. Beside them, draw a retainer margin with the resin set under the metal, unset at the exposed edge, and a layer of Oxyguard over it. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Where the Books Differ (TPR vs TP2)",
                "headers": ["Point", "TPR", "TP2"],
                "rows": [
                    ["Etching time", "15 s (p2616)", "30-60 s (p639)"],
                    ["Provisional", "Not required (p2598)", "Acrylic or removable (p636)"],
                    ["Clearance", "0.5 mm (p2606)", "0.6-0.8 mm, 1.0 optimal (p636)"],
                    ["Height of contour", "Within 2 mm of the gingival margin (p2613)", "About 1 mm above the free gingiva (p637-638)"],
                    ["Pressure on seating", "Finger pressure, 60 s (p2616)", "Firm pressure (p639)"]
                ]
            },
            {
                "title": "Enamel Side vs Metal Side of the Bond (TPR p2616)",
                "headers": ["Point", "Enamel", "Metal"],
                "rows": [
                    ["Clean", "Pumice and water", "Sandblasting with 50 micron alumina (p2604)"],
                    ["Condition", "37% phosphoric acid", "Metal primer or silane"],
                    ["Then", "Bonding agent", "Resin cement"]
                ]
            }
        ],
        "must_draw": "Bonding sequence; retainer margin showing the unset resin and Oxyguard.",
        "viva_questions": [
            "Which impression technique is preferred? (Answer: Single impression, double mix with putty and light body [TPR p2615].)",
            "Is a provisional restoration needed? (Answer: TPR says it is not required [TPR p2598].)",
            "Why does TP2 advise a provisional? (Answer: To stabilize abutments, which can tilt or supraerupt quickly in young patients [TP2 p636].)",
            "How is the tooth cleaned before bonding? (Answer: With pumice and water [TPR p2615].)",
            "How is enamel etched? (Answer: 37% phosphoric acid for 15 seconds [TPR p2616].)",
            "What etching time does TP2 give? (Answer: 30 to 60 seconds [TP2 p639].)",
            "What is applied to the casting? (Answer: A metal primer or silane [TPR p2616].)",
            "How long is finger pressure kept? (Answer: 60 seconds, till the initial set [TPR p2616].)",
            "What is an anaerobic resin? (Answer: One that sets only when contact with air is abolished, as when the prosthesis is seated [TP2 p640].)",
            "What is Oxyguard? (Answer: A varnish-like separating material that covers the margins so the resin there can set [TP2 p640].)",
            "How can greying be reduced? (Answer: By adding an opaque composite resin to the cement [TP2 p639].)",
            "Why is recall important? (Answer: Debonding detected early prevents unnecessary damage to the abutments [TPR p2616].)",
            "Why is periodontal health checked? (Answer: The retainer accumulates plaque and overcontours the lingual surface [TPR p2616].)",
            "Name the three groups of causes of failure. (Answer: Inappropriate patient selection, incomplete tooth preparation and bonding failure [TPR p2617].)",
            "Name the causes of bonding failure. (Answer: Contamination, prolonged mixing and an inappropriate luting agent [TPR p2617].)",
            "Name the preparation errors that cause failure. (Answer: Inadequate proximal and lingual reduction, less than 180 degree extension and no clearance in protrusion [TPR p2617].)"
        ]
    }
]
