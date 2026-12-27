# -*- coding: utf-8 -*-
"""
Prosthodontics: Section 3: Fixed Partial Dentures
Chapter 35: Tooth Preparation
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 35, PDF pages 1916-2102
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 29, PDF pages 587-621

Batch F3 Scope, Chapter 35 (12 Essay Topics):

1. Principles & Biologic Considerations (TPR p1918-1929; TP2 p587, p594)
2. Finish Lines & Marginal Integrity (TPR p1926-1939; TP2 p590-594)
3. Retention, Resistance & Path of Insertion (TPR p1939-1956; TP2 p587-589)
4. Structural Durability, Aesthetics & Instruments (TPR p1957-1967, p2100-2101; TP2 p589-590, p594-595)
5. Complete Crowns & All-Metal Preparation (TPR p1968-1989; TP2 p595-597, p618)
6. Anterior Metal-Ceramic Crown (TPR p1989-2012; TP2 p597-600)
7. Posterior Metal-Ceramic Crown (TPR p2012-2023; TP2 p601-603)
8. All-Ceramic Crown (TPR p2023-2035; TP2 p603-605, p621)
9. Partial Veneer Crown: Maxillary Premolar (TPR p2036-2054; TP2 p605-608, p619)
10. Modified Posterior Partial Veneer Crowns (TPR p2054-2061; TP2 p608-610)
11. Anterior Partial Veneer Crown: Maxillary Canine (TPR p2061-2076; TP2 p610-613, p620)
12. Pin-Modified & Pinledge Preparations (TPR p2076-2100; TP2 p613-617, p621)
"""

CHAPTERS = [
    {
        "id": "fpd_ch35_biologic_principles",
        "title": "Tooth Preparation I: Principles, Biologic Considerations & Conservation of Tooth Structure",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "11 min read",
        "key_points": [
            "Three groups of principles: biologic, mechanical and aesthetic (TPR p1919, Table 35.1).",
            "Biologic: prevention of damage, conservation of tooth structure, margin integrity (TPR p1919).",
            "Mechanical: retention form, resistance form, structural durability (TPR p1940).",
            "Best protection of the neighbour: leave a lip of the enamel of the tooth being prepared (TPR p1920).",
            "Teeth are 1.5-2 mm wider at the contact than at the cementoenamel junction (TPR p1920).",
            "Pulp dangers: too much depth and too much heat (TPR p1922).",
            "TP2 lists five principles, and names preservation of the periodontium separately (TP2 p587).",
            "Finish line to alveolar crest: at least 2 mm in TPR (p1929), about 3 mm in TP2 (p594)."
        ],
        "clinical_pearl": "Saw through the contact inside the tooth you are cutting, not beside it. The thin wall of enamel that is left shields the neighbour, and it breaks off by itself.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3165-3166; not a past university paper):

* **Essay:** Enumerate the principles of tooth preparation. Explain in detail the evaluation of abutment teeth for fixed partial denture.
* **Short Notes:** Principles of tooth preparation; Conservation of tooth structure; Biological considerations on tooth preparation for crown and bridge.

The second half of that essay, evaluation of the abutment, is in the Chapter 33 topic on abutment selection.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define tooth preparation; (2) Two ways to protect the adjacent tooth; (3) Two causes of pulpal damage; (4) What did De Van state? (5) How far should the finish line be from the alveolar crest?"""
            },
            {
                "title": "2. Definition & Need",
                "content": """> **Tooth preparation:** "The process of removal of diseased and/or healthy enamel, dentine and cementum to shape a tooth to receive a restoration (GPT8)." *(TPR Reference, p1918)*

**Why teeth are prepared** *(TPR p1918)*

* Enamel and dentine **do not regenerate**. Loss from **caries, wear or trauma** must be made good with a restoration.
* Teeth are also prepared to **support a fixed partial denture**.
* The **life of the restoration depends mainly on the preparation**. It must hold the restoration without harming the tooth or the tissues around it."""
            },
            {
                "title": "3. Classification of the Principles",
                "content": """| Biologic | Mechanical | Aesthetic |
| :--- | :--- | :--- |
| **1. Prevention of damage:** adjacent teeth, soft tissue, pulp | **1. Retention form:** dislodging forces, geometry of preparation, path of insertion, roughness of the fitting surface, materials cemented, luting agent | **1.** Partial veneer restorations |
| **2. Conservation** of tooth structure | **2. Resistance form:** dislodging forces, geometry of preparation, luting agent | **2.** Metal-ceramic restorations |
| **3. Margin integrity:** placement, geometry, adaptation | **3. Structural durability:** occlusal reduction, functional cusp bevel, axial reduction | **3.** All-ceramic restorations |

*(TPR Table 35.1, p1919)*

**TP2 gives five principles** *(p587)*:

1. Preservation of **tooth structure**
2. **Retention and resistance**
3. **Structural durability**
4. **Marginal integrity**
5. Preservation of the **periodontium**

**Biologic principles** affect the health of the oral tissues *(TPR p1919)*. Margin integrity, the mechanical principles and the aesthetic principles have their own topics in this chapter."""
            },
            {
                "title": "4. Adjacent Teeth & Soft Tissues",
                "content": """### Adjacent teeth *(TPR p1919-1920)*

* Damage to the neighbour is a **common error**.
* A damaged contact area gets caries more easily, even after reshaping and polishing. The **surface enamel holds more fluoride**; once it is lost, the area keeps more plaque.

| Method | Points |
| :--- | :--- |
| **1. Metal matrix band** around the adjacent tooth | The thin band can be **perforated** and the enamel still damaged |
| **2. Proximal enamel of the tooth being prepared** | **Preferred method.** Teeth are **1.5-2 mm wider at the contact** than at the cementoenamel junction, so a **thin tapered diamond** can pass through and leave a **slight lip of enamel** without overcutting |

### Soft tissues *(TPR p1921)*

Hold the **tongue and cheeks** away with an **aspirator tip, mouth mirror or flanged saliva ejector**."""
            },
            {
                "title": "5. Pulp",
                "content": """* The preparation must not enter or irritate the pulp chamber *(TPR p1922)*.
* The pulp is **large in young people** and shrinks with age. Up to **50 years** it shrinks more in the **occlusocervical** than in the faciolingual direction *(TPR p1922)*.

| Cause of damage *(TPR p1922)* | Prevention |
| :--- | :--- |
| **Too much depth** | **Depth orientation grooves**, a diamond of the correct **diameter**, and the finish line that is indicated |
| **Extreme temperature:** heavy pressure, high speed, poor cutting instrument, wrong coolant | High speed used **intermittently** with a **feather touch**, **sharp** diamonds, and water spray aimed at the **contact between bur and tooth** |"""
            },
            {
                "title": "6. Conservation of Tooth Structure",
                "content": """**De Van:** "the perpetual preservation of what remains is more important than the meticulous replacement of what is lost". *(TP2 Reference, p587; TP2 prints the name as "Muller De Van")*

**Tooth structure is saved by** *(TPR p1924-1925)*:

1. **Partial** rather than complete coverage, where possible.
2. The **least practical taper**.
3. Occlusal reduction along the **anatomic planes**.
4. A **conservative finish line** that suits the restoration.
5. **No subgingival margin** unless indicated.
6. **Even axial reduction**, with depth grooves and the correct width of diamond.

**TP2 adds** *(p587)*: reduce only as much as is needed. Keep **grossly decayed teeth** with dowel cores, cast posts and onlays."""
            },
            {
                "title": "7. Preservation of the Periodontium",
                "content": """*(TP2 p594, except where marked)*

**The finish line should:**

* lie where the **dentist can finish** it and the **patient can clean** it;
* be easy to copy in the impression, and let the impression come out **without tearing**;
* be in **enamel** whenever possible, and preferably **supragingival**;
* be **smooth and continuous**.

**Distance from the alveolar crest**

| Source | Value |
| :--- | :--- |
| **TPR** *(p1929)* | Subgingival margin at least **2 mm** above the crest, so that the **biologic width** is not entered |
| **TPR** *(p2002)* | A margin within **1.5 mm** of the crest leads to **bone resorption** |
| **TP2** *(p594)* | Less than **2.0 mm** gives gingival inflammation, crest loss and pockets. Do **crown lengthening** to place the crest about **3.0 mm** from the finish line |

If a deep proximal finish line would need **extensive bone removal** between the teeth, it is better to **extract the abutment** than to harm the healthy neighbour."""
            },
            {
                "title": "8. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Cutting the neighbour | Plaque retention, caries *(TPR p1919)* | Lip of enamel; matrix band |
| Unguided depth | Pulp exposure or irritation | Depth orientation grooves *(TPR p1922)* |
| Spray not at the bur tip | Heat injury | Aim at the bur-tooth contact *(TPR p1922)* |
| Flat occlusal cut | Tooth loss, pulp damage *(TPR p1957)* | Follow the anatomic planes |
| Too much taper | Tooth and retention lost | Least practical taper *(TPR p1924)* |
| Margin close to bone | Inflammation, bone loss | Keep the distance, or lengthen the crown *(TP2 p594)* |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Three groups (TPR):** biologic, mechanical, aesthetic. **Five principles (TP2).**
* **1.5-2 mm** wider at the contact than at the cementoenamel junction.
* **Matrix band** can perforate; **lip of enamel** is preferred.
* **Pulp enemies:** depth and heat.
* **Up to 50 years:** pulp shrinks mainly occlusocervically.
* **Crest distance:** 2 mm TPR, 3 mm TP2."""
            },
            {
                "title": "10. Must-Draw Diagram: Protection of the Neighbour",
                "content": """Draw two teeth in contact, with a thin tapering diamond passing inside the enamel of the tooth being prepared and leaving a lip of enamel. Beside it, draw the gingival crest, the finish line and the alveolar crest with the distance marked. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Principles of Tooth Preparation: Two Sources (TPR p1919; TP2 p587)",
                "headers": ["Point", "TPR", "TP2"],
                "rows": [
                    ["Grouping", "Biologic, mechanical, aesthetic", "Five principles in one list"],
                    ["Margin", "Under biologic principles", "Separate principle"],
                    ["Periodontium", "Within margin placement", "Separate principle"],
                    ["Aesthetics", "Separate group", "Not listed as a principle"],
                    ["Distance from the crest", "At least 2 mm", "About 3 mm"]
                ]
            },
            {
                "title": "Matrix Band vs Lip of Enamel (TPR p1920)",
                "headers": ["Point", "Matrix band", "Lip of enamel"],
                "rows": [
                    ["What shields the neighbour", "Metal around the neighbour", "Enamel of the tooth being prepared"],
                    ["Weakness", "May perforate", "Needs a thin tapered diamond"],
                    ["Preferred", "No", "Yes"]
                ]
            }
        ],
        "must_draw": "Thin tapering diamond leaving a lip of proximal enamel beside the neighbouring tooth, and the distance from finish line to alveolar crest.",
        "viva_questions": [
            "Define tooth preparation. (Answer: The process of removal of diseased and/or healthy enamel, dentine and cementum to shape a tooth to receive a restoration, GPT8 [TPR p1918].)",
            "Name the three groups of principles. (Answer: Biologic, mechanical and aesthetic [TPR p1919].)",
            "Name the five principles in TP2. (Answer: Preservation of tooth structure, retention and resistance, structural durability, marginal integrity and preservation of the periodontium [TP2 p587].)",
            "Name the biologic principles. (Answer: Prevention of damage, conservation of tooth structure and margin integrity [TPR p1919].)",
            "Why does a damaged contact area decay more easily? (Answer: The fluoride-rich surface enamel is lost and more plaque is retained [TPR p1919].)",
            "What is the drawback of a matrix band? (Answer: It can be perforated and the enamel damaged [TPR p1920].)",
            "Which is the preferred way to protect the neighbour? (Answer: Leaving a lip of proximal enamel of the tooth being prepared [TPR p1920].)",
            "How much wider is a tooth at the contact than at the cementoenamel junction? (Answer: 1.5-2 mm [TPR p1920].)",
            "Name two causes of pulpal damage. (Answer: Increased depth and extreme temperature [TPR p1922].)",
            "How is overheating prevented? (Answer: Intermittent feather touch, sharp diamonds and water spray at the bur-tooth contact [TPR p1922].)",
            "In which direction does the pulp shrink most up to 50 years? (Answer: Occlusocervical [TPR p1922].)",
            "How do you control depth of preparation? (Answer: Depth orientation grooves and the correct diameter of diamond [TPR p1922].)",
            "State De Van's rule. (Answer: The perpetual preservation of what remains is more important than the meticulous replacement of what is lost [TP2 p587].)",
            "Give three ways to conserve tooth structure. (Answer: Partial coverage, minimum taper and reduction along anatomic planes [TPR p1924].)",
            "How far should a subgingival margin be from the alveolar crest? (Answer: At least 2 mm [TPR p1929]; about 3 mm in TP2 [p594].)",
            "What is done if the finish line is too close to the crest? (Answer: Crown lengthening [TP2 p594].)"
        ]
    },
    {
        "id": "fpd_ch35_finish_lines_margins",
        "title": "Tooth Preparation II: Finish Lines, Margin Placement & Marginal Integrity",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "14 min read",
        "key_points": [
            "The margin belongs to the restoration; the finish line belongs to the tooth (TPR p1926).",
            "Margin integrity depends on placement, geometry and adaptation (TPR p1927-1938).",
            "Supragingival margins are preferred whenever possible (TPR p1928; TP2 p591).",
            "Chamfer: obtuse angle, least stress, most conservative; for cast metal (TPR p1930).",
            "Shoulder: right angle, wide ledge; for ceramic (TPR p1932).",
            "Radial shoulder: rounded internal angle; for all-ceramic crowns (TPR p1935).",
            "Sink half the diamond for a chamfer, the entire diamond for a shoulder (TPR p1930, p1932).",
            "Acceptable marginal gap: 10 microns for cast metal, up to 50 microns for ceramic (TPR p1939)."
        ],
        "clinical_pearl": "Let the material at the margin choose the finish line. Metal at the edge: chamfer. Ceramic at the edge: shoulder or heavy chamfer.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164-3165; not a past university paper):

* **Essay:** Discuss various marginal preparations on abutments in crown and bridge restoration. Give the indication, significance, merits and demerits of each.
* **Short Notes:** Finishing lines of prepared teeth; Marginal integrity; Gingival finish lines; Cervical finish lines in tooth preparation.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Margin versus finish line; (2) Four indications of a subgingival margin; (3) What is lipping? (4) Acceptable marginal gap; (5) Advantages of a bevel."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Margin:** "The outer edge of a crown, inlay, onlay or other restoration (GPT8)." *(TPR Reference, p1926)*

> **Finish line:** "Terminal portion or peripheral extension of the prepared tooth (GPT8)." *(TPR Reference, p1926)*

**Why the junction matters** *(TPR p1927)*: the margin lies on the finish line, but a **gap** always remains. Here the **cement is exposed** to the mouth, so this is the **most vulnerable part** of the restoration. Preparation and fabrication must keep the gap small.

**Margin integrity depends on:** (1) margin **placement**, (2) margin **geometry**, (3) margin **adaptation** *(TPR p1927-1938)*."""
            },
            {
                "title": "3. Margin Placement",
                "content": """**Types** *(TPR p1927)*

* **Supragingival:** at or above the gingival crest. When exactly at the crest it is **equigingival**.
* **Subgingival:** below the gingival crest.

**Advantages of supragingival margins**

* On **enamel**; prepared without injury to soft tissue *(TPR p1928)*
* Easily **finished** *(both)*
* **Impression** is easy and less traumatic *(both)*
* **Fit** is easily checked *(TPR p1928)*, also at **later visits** *(TP2 p591)*
* Easily **cleaned** by the patient *(both)*

**Subgingival margins** are a **major cause of periodontitis**. The **deeper** the margin, the greater the inflammation *(TPR p1928)*. Keep it at least **2 mm** above the alveolar crest *(TPR p1929)*.

| Indication for a subgingival margin | Source |
| :--- | :--- |
| **Caries, erosion or restoration** extending below the gingiva | Both; TP2: where crown lengthening is not possible |
| **Aesthetics:** metal-ceramic margin, gummy smile | Both |
| **Short crown**, or a need for more **retention** | Both |
| **Root sensitivity** that cannot be managed | Both |
| **Axial contour** must be changed; overtapered preparation | Both; TP2 Fig. 29.12 |
| **Contact area** at or below the gingival crest | Both |

*(TPR p1929; TP2 p591)*"""
            },
            {
                "title": "4. Requirements & How the Bur Shapes the Line",
                "content": """**A finish line should have** *(TPR p1929)*: ease of preparation, ease of identification, a distinct boundary, sufficient strength, and conservation of tooth structure.

**TP2 adds** *(p591)*

* Avoid **shallow bevels** nearly parallel to the cavosurface. The restoration is too thin there and **chips**.
* The bevel should not make a **very acute margin**, or the **wax pattern breaks** on removal.
* Do not sink **more than half the width** of the diamond when forming this line. If you do, a lip of **unsupported enamel** is left: **lipping**.

The **shape of the diamond** decides both the finish line and the taper *(TPR p1929)*.

| Finish line | Rotary | How deep it is sunk |
| :--- | :--- | :--- |
| **Chamfer** | Round-end tapering diamond *(TPR p1930)*; torpedo diamond *(TP2 p591)* | **Half** the diamond |
| **Shoulder** | Flat-end tapering diamond; finished with an **end-cutting** diamond (cutting tip, smooth sides) *(TPR p1932)* | The **entire** diamond |
| **Radial shoulder** | Flat-end diamond, then end-cutting diamond and **binangle chisel** *(both)* | The entire diamond |"""
            },
            {
                "title": "5. Finish Lines I: Chamfer, Shoulder & Their Rounded Forms",
                "content": """### Chamfer *(TPR p1929-1930)*

* **Obtuse-angled** *(TPR)*; a **curved slope** from the axial wall to the margin *(TP2 p591)*.
* **Distinct**, **least stress**, **most conservative**.
* **Use:** where **metal** forms the margin: complete metal crown *(TPR)*; cast metal and the **lingual margin of metal-ceramic** crowns *(TP2 p591-592)*.
* **Not for porcelain:** the obtuse angle gives **shearing forces** that porcelain cannot bear *(TPR)*. Not where the line will be **obvious** *(TP2)*.

### Heavy (deep) chamfer *(TPR p1931; TP2 p592)*

* Made with a diamond of **greater diameter**. TP2: gives a **90 degree cavosurface** angle with a large rounded internal angle.
* **Use:** **all-ceramic** crowns. With a **bevel** it can also serve **cast metal** *(TP2)*.
* **Fault:** may leave an **unsupported lip of enamel**.

### Shoulder *(TPR p1932; TP2 p592)*

* **Right-angled.** Its **wide ledge resists occlusal force**.
* **Use:** all-ceramic crowns, and the **facial margin of metal-ceramic** crowns where ceramic forms the margin.
* **Faults:** more tooth is lost; the **sharp internal angle** concentrates stress, which can fracture an all-ceramic crown *(TPR)* or the tooth *(TP2)*.

### Radial shoulder *(TPR p1935; TP2 p592)*

* A shoulder with a **rounded internal line angle**. **Use:** all-ceramic crowns.

### Sloped shoulder *(TPR p1936; TP2 p592)*

* Like a shoulder but **obtuse**; TP2 gives **120 degrees** to the axial wall. **Use:** facial margin of metal-ceramic crowns *(TPR)*."""
            },
            {
                "title": "6. Finish Lines II: Bevelled Shoulder & Knife-Edge Group",
                "content": """### Shoulder with bevel *(TPR p1934-1935; TP2 p592-593)*

* A shoulder with a bevel on its **external edge**.
* **Uses** *(TPR)*: facial margin of metal-ceramic crowns, to hide the metal; **gingival** finish line of **inlays and onlays**; **occlusal** finish line of onlays and partial veneer crowns.
* **TP2:** the facial line of metal-ceramic crowns only where **aesthetics is not a concern**. Also where a **ledge** already exists from an old restoration, erosion or caries. A **contrabevel** on an occlusal shoulder prevents overcontouring.

**Advantages of the bevel**

* Smaller **marginal discrepancy** *(both)*. The more acute the margin angle, the smaller the gap *(TP2 p593)*.
* The metal can be **burnished** *(both)*, but only **gold alloys** *(TPR)*.
* Prevents **chipping** of the edge *(both)*.
* Helps in contouring *(TP2)*.

### Knife-edge *(TPR p1937; TP2 p593-594)*

* An extremely **thin** line. **Highly conservative**, but **rarely used**.
* Hard to **wax and cast**, liable to **distort**, not smooth, and may give an **overcontoured** restoration.
* **Uses:** **lingual surface of mandibular posteriors**, **very convex** axial surfaces, **tilted** teeth *(both)*; metal restorations in **adolescents** *(TPR)*.

### Feather edge & chisel edge *(TP2 p593)*

* **Feather edge (shoulderless):** like a knife-edge but **thinner**, with the same faults.
* **Chisel edge:** like a feather edge but slightly **thicker**. Both are rarely used *(TPR p1937)*."""
            },
            {
                "title": "7. Summary Table of Finish Lines",
                "content": """| Finish line | Merits | Demerits | Indications |
| :--- | :--- | :--- | :--- |
| **Chamfer** | Distinct, adequate bulk, easy to control | Not for ceramic | Cast metal; lingual margin of metal-ceramic |
| **Heavy chamfer** | Distinct, adequate bulk, easy to control | Unsupported lip of enamel | All-ceramic |
| **Shoulder** | Bulk of material | Not conservative | Facial margin of metal-ceramic; all-ceramic |
| **Shoulder with bevel** | Bulk of material | Not conservative | Facial margin of metal-ceramic; gingival margin of inlay and onlay; occlusal margin of partial veneer |
| **Radial shoulder** | Bulk of material | Not conservative | All-ceramic |
| **Sloped shoulder** | Bulk of material | Not conservative | Facial margin of metal-ceramic |
| **Knife-edge** | Highly conservative | Not distinct | Metal in adolescents; lingual of lower posteriors; very convex surfaces; tilted teeth |

*(TPR Table 35.2, p1938)*"""
            },
            {
                "title": "8. Margin Adaptation",
                "content": """* The junction is always a possible site of **recurrent caries or periodontal disease**, because the **cement dissolves** and is rough *(TPR p1939)*.
* TP2 *(p590-591)*: poor adaptation lets oral fluids in (**marginal leakage**) and causes **secondary caries**. **Casting shrinkage** may cause the gap; the **luting agent** usually fills it.
* A **smooth and even** finish line is the first step. Tissue displacement, impression, die, waxing, casting and finishing follow *(TPR p1939)*.

| Material | Acceptable gap |
| :--- | :--- |
| **Cast metal** | **10 microns** *(TPR p1939)*; about 10 microns *(TP2 p591)* |
| **Ceramic** | Up to **50 microns** *(TPR p1939)* |

The error has a **horizontal** and a **vertical** part. They show whether the margin is **overextended or underextended** *(TPR p1939)*."""
            },
            {
                "title": "9. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| More than half the diamond sunk for a chamfer | Lipping *(TP2 p591)* | Choose a diamond twice the depth needed *(TPR p1965)* |
| Chamfer under porcelain | Shearing, fracture *(TPR p1930)* | Shoulder, radial shoulder or heavy chamfer |
| Sharp internal angle | Stress *(both)* | Radial shoulder |
| Shallow bevel | Chipping *(TP2 p591)* | Greater bevel angle |
| Deep subgingival margin | Periodontitis *(TPR p1928)* | Supragingival margin |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Tooth:** finish line. **Restoration:** margin.
* **Metal:** chamfer. **Ceramic:** shoulder, radial shoulder or heavy chamfer.
* **Half** sunk: chamfer. **Entire** sunk: shoulder.
* **120 degrees:** sloping shoulder *(TP2)*.
* **Burnishing:** gold alloys only.
* **10 and 50 microns:** cast metal and ceramic."""
            },
            {
                "title": "11. Must-Draw Diagram: Finish Lines",
                "content": """Draw a row of tooth margins in section: chamfer, heavy chamfer, shoulder, radial shoulder, sloped shoulder, shoulder with bevel and knife-edge. Write the use under each. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Chamfer vs Shoulder (TPR p1930-1932; TP2 p591-592)",
                "headers": ["Point", "Chamfer", "Shoulder"],
                "rows": [
                    ["Angle", "Obtuse, curved", "Right angle"],
                    ["Tooth removed", "Less", "More"],
                    ["Stress", "Least", "High at a sharp internal angle"],
                    ["Diamond", "Round-end, half sunk", "Flat-end, fully sunk"],
                    ["Use", "Metal margin", "Ceramic margin"]
                ]
            },
            {
                "title": "Supragingival vs Subgingival Margin (TPR p1927-1929; TP2 p591)",
                "headers": ["Point", "Supragingival", "Subgingival"],
                "rows": [
                    ["Gingival health", "Good", "Inflammation; major factor in periodontitis"],
                    ["Finishing and impression", "Easy", "Difficult"],
                    ["Aesthetics", "Margin may show", "Margin hidden"],
                    ["Choice", "Whenever possible", "Only when indicated"]
                ]
            }
        ],
        "must_draw": "Seven finish line configurations in section with the use of each.",
        "viva_questions": [
            "Define margin. (Answer: The outer edge of a crown, inlay, onlay or other restoration, GPT8 [TPR p1926].)",
            "Define finish line. (Answer: Terminal portion or peripheral extension of the prepared tooth, GPT8 [TPR p1926].)",
            "Why is the margin the weakest part of a restoration? (Answer: Only here is the cement exposed to the mouth [TPR p1927].)",
            "What three things decide margin integrity? (Answer: Placement, geometry and adaptation [TPR p1927-1938].)",
            "What is an equigingival margin? (Answer: One placed at the level of the gingival crest [TPR p1927].)",
            "Give four indications of a subgingival margin. (Answer: Subgingival caries or restoration, aesthetics, short crown needing retention and root sensitivity [TPR p1929].)",
            "What is a chamfer? (Answer: An obtuse-angled finish line made with half the width of a round-end tapering diamond [TPR p1930].)",
            "Why is a chamfer not used under porcelain? (Answer: The obtuse angle produces shearing forces that porcelain cannot tolerate [TPR p1930].)",
            "Which finish line gives the least stress? (Answer: Chamfer [TPR p1930].)",
            "What is the use of a heavy chamfer? (Answer: All-ceramic crowns [TPR p1931].)",
            "What is the fault of a shoulder? (Answer: It is not conservative, and its sharp internal angle concentrates stress [TPR p1932].)",
            "What is special about an end-cutting diamond? (Answer: It cuts only at the tip; the sides are smooth [TPR p1932].)",
            "What is a radial shoulder? (Answer: A shoulder with a rounded internal line angle [TPR p1935].)",
            "What is the angle of a sloping shoulder? (Answer: 120 degrees to the axial wall [TP2 p592].)",
            "Give two advantages of a bevel. (Answer: It reduces marginal discrepancy and prevents chipping of the edge [TPR p1934].)",
            "Which alloys can be burnished? (Answer: Gold alloys only [TPR p1934].)",
            "Where is a knife-edge used? (Answer: Lingual of lower posteriors, very convex surfaces, tilted teeth and adolescents [TPR p1937].)",
            "What is lipping? (Answer: A lip of unsupported enamel left when more than half the diamond is sunk [TP2 p591].)",
            "What marginal gap is acceptable? (Answer: 10 microns for cast metal and up to 50 microns for ceramic [TPR p1939].)"
        ]
    },
    {
        "id": "fpd_ch35_retention_resistance",
        "title": "Tooth Preparation III: Biomechanical Principles - Retention, Resistance, Taper & Path of Insertion",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "15 min read",
        "key_points": [
            "Retention resists removal along the path of placement; resistance resists dislodgement along any other axis (TPR p1940, p1953).",
            "No cement truly adheres to metal or ceramic, so geometry gives the retention (TPR p1940).",
            "Jorgensen, 1955: retention falls hyperbolically as taper increases (TPR p1941).",
            "Optimum taper 2.5-6.5 degrees; up to 15 degrees is clinically acceptable; stress rises sharply at 20 degrees (TPR p1942).",
            "TP2: 4-10 degrees of convergence is sufficient (p587).",
            "Best retention comes with one single path of removal (TPR p1945; TP2 p588).",
            "Resistance is better with a long wall and a narrow tooth (TPR p1953).",
            "Groove and box walls must be perpendicular to the rotating force (TPR p1955)."
        ],
        "clinical_pearl": "Short, wide molar? Do not chase parallel walls. Add grooves: they shorten the arc of rotation and leave only one way out.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164-3166; not a past university paper):

* **Essay:** Describe the biomechanical consideration of tooth preparation for fixed partial denture.
* **Essay:** Mention the principles of tooth preparation and discuss how you obtain retention and resistance form.
* **Essay:** Discuss biomechanical principles of tooth preparation for fixed partial denture.
* **Short Notes:** Taper; Path of insertion in FPDs; Resistance and retention form in tooth preparation; Resistance form; Biomechanical principles of tooth reduction.

For the essays, begin with the table of principles in the first topic, and add structural durability from the next topic.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define retention form; (2) Define resistance form; (3) Primary and secondary retention; (4) Optimum taper; (5) How is an undercut seen in the mouth?"""
            },
            {
                "title": "2. Definitions",
                "content": """> **Retention form:** "The feature of a tooth preparation that resists dislodgment of a crown in a vertical direction or along the path of placement (GPT8)." *(TPR Reference, p1940)*

> **Retention:** "The ability of the preparation to prevent displacement of the restoration in a direction opposite to the path of insertion." *(TP2 Reference, p587)*

> **Resistance form:** "The feature of a tooth preparation that enhances the stability of a restoration and resists dislodgment along an axis other than the path of placement (GPT8)." *(TPR Reference, p1953)*

> **Resistance:** "The ability of the prosthesis to resist displacement by forces directed in an apical or oblique direction." *(TP2 Reference, p587)*

> **Taper:** "The convergence of two opposing external walls of a tooth preparation as viewed in a given plane. The extension of those average lines within that plane form an angle described as the angle of convergence (GPT8)." *(TPR Reference, p1941)*

> **Path of insertion:** "The specific direction in which prosthesis is placed on the abutment teeth (GPT8)." *(TPR Reference, p1947)*

> **Path of insertion:** "It is an imaginary line along which the restoration will be placed onto or removed from the preparation." *(TP2 Reference, p589)*"""
            },
            {
                "title": "3. Types & Factors",
                "content": """**Types of retention** *(TP2 p587)*

| Type | Source of retention |
| :--- | :--- |
| **Primary: sleeve** | **Opposing vertical surfaces** of the preparation |
| **Primary: wedge** | **Intracoronal** restorations |
| **Secondary** | **Pins, boxes and grooves** |

A major source in an FPD is **tensofriction**. Retention and resistance work together, so keep a balance between them.

**Clinical weight** *(TPR p1940)*: only **caries and porcelain failure** are more common causes of FPD failure than lack of retention.

| Retention depends on *(TPR p1940-1953)* | Resistance depends on *(TPR p1953-1956)* |
| :--- | :--- |
| 1. Dislodging forces | 1. Size and direction of dislodging forces |
| 2. Geometry of preparation | 2. Geometry of preparation |
| 3. Path of insertion | 3. Type of luting agent |
| 4. Roughness of the surfaces | |
| 5. Materials cemented | |
| 6. Type of luting agent | |

**Dislodging forces** along the path are **small and rare**: **sticky food**, or **floss pulled** under a connector. They depend on stickiness, area of contact and texture *(TPR p1940)*."""
            },
            {
                "title": "4. Geometry I: Taper",
                "content": """**Why geometry matters** *(TPR p1940-1941)*: cement grains only stop surfaces from **sliding**. They cannot stop one surface being **lifted** off another. So the preparation must place the **cement in compression** and allow a **single path** of withdrawal. The preparation and crown act as a **sliding pair** of cylinders.

**Taper and retention**

* The more **parallel** the walls, the greater the retention. **Jorgensen (1955)** cemented **brass caps on Galalith cones** and pulled them off. The curve was **hyperbolic**: retention falls fast as taper rises *(TPR p1941)*.
* Retention is **inversely proportional** to taper. Zero taper is the most retentive but almost impossible *(TP2 p587)*.

**Why some taper is needed** *(TPR p1941-1942)*: to **see** the walls, **prevent undercuts**, allow for **fabrication errors**, and let the crown **seat** during cementation.

| Value | Meaning |
| :--- | :--- |
| **2.5-6.5 degrees** | Optimum; least stress in the cement *(TPR p1942)* |
| **10 to 15 degrees** | Only a slight rise in stress; **up to 15** is clinically acceptable *(TPR p1942)* |
| **20 degrees** | Stress rises **sharply** *(TPR p1942)* |
| **4-10 degrees** convergence | Sufficient *(TP2 p587)* |
| **3 degree** diamond | Held along the long axis, it gives **6 degrees** of convergence *(TP2 p587)* |

**Producing it:** hold a tapered diamond **parallel to the long axis** and carry it around the tooth. The **instrument gives the taper** *(both)*. **Mandibular premolars** lean lingually by **9 degrees**, so incline the whole preparation lingually *(TP2 p587)*."""
            },
            {
                "title": "5. Geometry II: Area, Freedom, Stress & Type",
                "content": """| Factor | Rule |
| :--- | :--- |
| **Surface area** | More area, more retention. **Molars** hold better than premolars of the same taper *(TPR p1944)*. **Height** adds area for cement *(TP2 p588)* |
| **Freedom of displacement** | **One path** of removal gives maximum retention. **Grooves and boxes** limit the paths in **overtapered** teeth or where an **opposing wall is missing** *(TPR p1945)* |
| **Stress concentration** | Failure starts at the **axio-occlusal junction**. **Round the line angles** *(TPR p1946)* |
| **Type of restoration** | A **complete crown** holds better than partial coverage *(TPR p1946)* |

**Force needed to remove the crown** *(Potts, 1980; TPR Fig. 35.20, p1947)*

| Preparation | Removal force |
| :--- | :--- |
| 3/4 crown, no grooves | 409 |
| 7/8 crown, no grooves | 418 |
| 3/4 crown with grooves | 471 |
| 7/8 crown with grooves | 507 |
| **Complete crown**, no grooves | **1080** |

The figure does not print a unit.

**Substitution of internal features** *(TP2 p589)*: **grooves, boxes and pinholes** are added for **overtapered** preparations, **partial veneer** crowns, and **loss of two opposing walls**. They are accurate and easy to prepare."""
            },
            {
                "title": "6. Path of Insertion",
                "content": """**Decide it before cutting.** For an FPD, all abutments must be **parallel to each other** and to the path *(TPR p1947)*.

| Direction *(TPR p1948)* | Rule |
| :--- | :--- |
| **Faciolingual**, metal-ceramic crown | Parallel to the **long axis** |
| **Faciolingual**, partial veneer crown | Parallel to the **incisal half of the labial surface** |
| **Mesiodistal** | Parallel to the **contact areas** of the adjacent teeth |

**If the path of a metal-ceramic crown is wrong** *(TPR p1949)*

* **Too facial:** prominent facioincisal angle, so **overcontour or opaque show-through**. TP2 *(p589)*: a prominent, unaesthetic cervical margin.
* **Too lingual:** the facial surface cuts into the lingual surface, giving a **shorter** preparation, and may reach the **pulp**.

### Checking for undercuts

* **Direct view:** **one eye**, over the centre of the occlusal surface, from **30 cm (12 inches)**. With **both eyes open undercuts are missed** *(TPR p1948)*.
* **In the mouth:** a mirror held at an angle **0.5 inch** above the preparation, viewed with **one eye** *(TPR p1948)*. TP2 *(p589)* gives **30 cm** for viewing on the mirror.
* **Several abutments:** take a firm **finger rest** and move the mirror across **without changing its angle** *(TPR p1948)*.
* A **surveyor** is more accurate, as the eye can miss small undercuts *(TP2 p589)*."""
            },
            {
                "title": "7. Surfaces, Materials & Luting Agents",
                "content": """* **Roughness** *(TPR p1952)*: air-abrade the **casting** with **50 micron alumina**; retention rises by **64%**. Acid etching helps with some cements. **Never roughen the tooth**: impressions and fabrication become difficult.
* **Materials** *(TPR p1952)*: more **reactive** alloys hold better, so **base metal** is better than **gold**. The effect of core materials is not consistent.

| Rank, best first | For retention *(TPR p1953)* | For resistance *(TPR p1956)* |
| :--- | :--- | :--- |
| 1 | Adhesive resin | Adhesive resin |
| 2 | Glass ionomer | Glass ionomer |
| 3 | **Polycarboxylate** | **Zinc phosphate** |
| 4 | **Zinc phosphate** | **Polycarboxylate** |
| 5 | Zinc oxide eugenol | Zinc oxide eugenol |

Resistance depends on the cement's **compressive strength and modulus of elasticity** *(TPR p1956)*."""
            },
            {
                "title": "8. Resistance Form",
                "content": """**Forces:** a **pipe smoker or bruxer** makes large **oblique** forces. Plan extra resistance *(TPR p1953)*.

### Occlusogingival length

* The wall must be **long enough to block the arc** of the crown as it tips around the opposite margin *(TPR p1953; TP2 p588)*.
* **Narrow tooth, short wall:** small rotation radius, so the wall still resists.
* **Wide tooth, short wall:** the arc is gradual, so the wall **does not resist** *(TPR p1953)*. This is typical of **molars** *(TP2 p588)*.

### Grooves, boxes & pinholes *(TPR p1954-1956)*

* They **reduce the rotation radius**; the part of the groove near the occlusal surface resists.
* They also stop **twisting** in the horizontal plane.
* Their walls must be **perpendicular to the rotating force**. Oblique walls let the crown slide.
* The walls of a **box** must meet the **pulpal wall at about 90 degrees** *(both)*."""
            },
            {
                "title": "9. Errors & Correction",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Overtapered walls | Many paths, poor retention *(TP2 p588)* | Grooves, boxes; subgingival line *(TP2 Fig. 29.12)* |
| Undercut | Crown will not seat *(extra explanation)* | One-eye check, slight taper |
| Short, wide molar | Tips off *(both)* | Grooves |
| Oblique groove walls | Rotation *(TPR p1955)* | Perpendicular walls |
| Sharp axio-occlusal angle | Cement failure starts *(TPR p1946)* | Round the angle |
| Rough preparation | Poor impression *(TPR p1952)* | Roughen the casting instead |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Along the path:** retention. **Any other axis:** resistance.
* **Jorgensen, 1955:** hyperbolic curve.
* **2.5-6.5** optimum; **15** accepted; **20** sharp stress.
* **One eye, 30 cm.** Mirror at **0.5 inch**.
* **50 microns alumina:** 64% more retention.
* **Swap to remember:** polycarboxylate is third for retention, zinc phosphate is third for resistance."""
            },
            {
                "title": "11. Must-Draw Diagram: Taper & Arc of Rotation",
                "content": """Draw the falling curve of retention against taper. Beside it, draw a long and a short preparation with the arc of rotation, and a groove with perpendicular and oblique walls. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Retention vs Resistance (TPR p1940-1956; TP2 p587)",
                "headers": ["Point", "Retention", "Resistance"],
                "rows": [
                    ["Resists force", "Along the path of placement", "Along any other axis: apical, oblique"],
                    ["Typical force", "Sticky food, floss", "Chewing, bruxism, pipe smoking"],
                    ["Key factor", "Taper", "Wall length against tooth width"],
                    ["Third-ranked cement", "Polycarboxylate", "Zinc phosphate"],
                    ["Improved by", "Grooves, boxes, pins", "Grooves, boxes, pins"]
                ]
            },
            {
                "title": "Primary vs Secondary Retention (TP2 p587)",
                "headers": ["Point", "Primary", "Secondary"],
                "rows": [
                    ["Source", "Opposing walls or intracoronal wedge", "Pins, boxes, grooves"],
                    ["Types", "Sleeve and wedge", "Internal features"],
                    ["Need", "Every preparation (extra explanation)", "Overtapered or partial preparations"]
                ]
            }
        ],
        "must_draw": "Retention against taper curve, arc of rotation on long and short preparations, and groove walls perpendicular to the rotating force.",
        "viva_questions": [
            "Define retention form. (Answer: The feature of a tooth preparation that resists dislodgment of a crown in a vertical direction or along the path of placement, GPT8 [TPR p1940].)",
            "Define resistance form. (Answer: The feature of a tooth preparation that enhances the stability of a restoration and resists dislodgment along an axis other than the path of placement, GPT8 [TPR p1953].)",
            "What are sleeve and wedge retention? (Answer: Sleeve is from opposing vertical walls; wedge is in intracoronal restorations [TP2 p587].)",
            "What is secondary retention? (Answer: Retention from pins, boxes and grooves [TP2 p587].)",
            "Why does an FPD depend on geometry and not on cement? (Answer: No cement has specific adhesion to metal and ceramic [TPR p1940].)",
            "What did Jorgensen show? (Answer: Retention falls hyperbolically as taper increases [TPR p1941].)",
            "What is the optimum taper? (Answer: 2.5-6.5 degrees; up to 15 degrees is acceptable [TPR p1942]. TP2 gives 4-10 degrees of convergence [p587].)",
            "Why is taper needed at all? (Answer: To see the walls, avoid undercuts, allow for fabrication errors and let the crown seat [TPR p1941-1942].)",
            "By how much do mandibular premolars tilt lingually? (Answer: 9 degrees [TP2 p587].)",
            "Why are molar crowns more retentive than premolar crowns? (Answer: Greater surface area [TPR p1944].)",
            "Where does retentive failure begin? (Answer: At the junction of axial and occlusal surfaces [TPR p1946].)",
            "Which is more retentive, a complete or a 7/8 crown with grooves? (Answer: Complete crown, 1080 against 507 [TPR p1947].)",
            "What is the path of insertion of a metal-ceramic crown? (Answer: Parallel to the long axis of the tooth [TPR p1948].)",
            "Why check a preparation with one eye? (Answer: Undercuts are missed with both eyes open [TPR p1948].)",
            "From what distance? (Answer: 30 cm or 12 inches [TPR p1948].)",
            "How much does air abrasion improve retention? (Answer: 64%, with 50 micron alumina on the casting [TPR p1952].)",
            "Which alloy is better retained, base metal or gold? (Answer: Base metal, because it is more reactive [TPR p1952].)",
            "Rank cements for retention. (Answer: Adhesive resin, glass ionomer, polycarboxylate, zinc phosphate, zinc oxide eugenol [TPR p1953].)",
            "Why does a short molar preparation have poor resistance? (Answer: Its large rotation radius gives a gradual arc that the wall cannot block [TPR p1953].)",
            "How do grooves improve resistance? (Answer: They reduce the rotation radius and limit twisting [TPR p1954-1955].)"
        ]
    },
    {
        "id": "fpd_ch35_structural_durability_instruments",
        "title": "Tooth Preparation IV: Structural Durability, Functional Cusp Bevel, Aesthetics & Instruments",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "12 min read",
        "key_points": [
            "Structural durability is the ability to last under occlusal force; it needs space for enough material (TPR p1957; TP2 p589).",
            "Three factors: occlusal reduction, functional cusp bevel, axial reduction (TPR p1957-1962).",
            "Metal: 1.5 mm functional cusp, 1 mm nonfunctional cusp (TPR p1957; TP2 p590).",
            "Metal-ceramic: 1.5-2 mm and 1-1.5 mm. All-ceramic: 2 mm (TPR p1957; TP2 p590).",
            "Functional cusps: palatal of upper, buccal of lower posterior teeth (TPR p1960).",
            "No functional cusp bevel: perforation, overcontour or overinclined wall (TPR p1960).",
            "Shoulder: diamond diameter equals the depth. Chamfer: diameter is double the depth (TPR p1964-1965).",
            "Five instruments make a standard kit (TPR p1967)."
        ],
        "clinical_pearl": "Buy space from the tooth before the crown buys it from the gingiva. If you cut too little, the technician must overcontour.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3165-3166; not a past university paper):

* **Short Notes:** Structural durability; Depth orienting groove; Functional cusp bevel.

Structural durability is also the third part of the essays on biomechanical principles *(TPR p3164)*.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Rotary instruments used in tooth preparation; Occlusal reduction.
* **Brief Answers (2 Marks each):** (1) Occlusal clearance for metal-ceramic; (2) Which are the functional cusps? (3) Name the five instruments of a standard kit; (4) Uses of an end-cutting diamond; (5) Results of inadequate axial reduction."""
            },
            {
                "title": "2. Meaning",
                "content": """* TPR *(p1957)*: the ability of the restoration to **last long without damage under occlusal forces**. The preparation must give enough **space for the material**, which adds strength and prevents wear.

> **Structural durability:** "The ability of the restoration to withstand destruction due to external forces is known as structural durability." *(TP2 Reference, p589)*

**Factors** *(TPR p1957-1962)*: (1) occlusal reduction, (2) functional cusp bevel, (3) axial reduction.

**Other features that help** *(both)*: **offset, groove, occlusal shoulder, isthmus and proximal box**."""
            },
            {
                "title": "3. Occlusal Reduction",
                "content": """| Material | Functional cusp | Nonfunctional cusp |
| :--- | :--- | :--- |
| **Metal (gold) alloy** | **1.5 mm** | **1 mm** |
| **Metal-ceramic** | **1.5-2 mm** (2 mm if veneered with porcelain, *TP2*) | **1-1.5 mm** |
| **All-ceramic** | **2 mm** | **2 mm** |

*(TPR p1957; TP2 p590)*

* **Follow the inclined planes** of the cusps. This avoids pulp damage. A **flat** cut is accepted only in **older patients with worn teeth** *(TPR p1957)*.
* **Too little clearance** makes a weak crown that **fractures or perforates** *(TP2 p590)*.
* **Malposed teeth:** TPR *(p1957)* says only **minimal** preparation may be needed. TP2 *(p590)* says about **1 mm additional** reduction, but elsewhere *(p596)* that fractured or malposed teeth may need **less**. Judge by the clearance.
* **Supraerupted or tilted teeth:** much more reduction, sometimes with **intentional endodontic treatment**. Losing tooth is better than a **traumatic occlusion**. A **diagnostic wax-up** shows how much to cut *(TPR p1958)*."""
            },
            {
                "title": "4. Functional Cusp Bevel",
                "content": """**What it is:** a **wide bevel** on the **functional cusps**, that is the **palatal cusps of upper** and **buccal cusps of lower** posterior teeth *(both)*.

**Why:** it makes room for **bulk** where occlusal contact is heavy *(TPR p1960)* and thickens the **occluso-axial junction** *(TP2 p590)*.

**Dimensions:** **45 degrees**, about **1.5 mm** wide *(TPR p1975)*. TP2 *(p596)*: parallel to the **inner inclines of the opposing cusps**. **Instrument:** round-end tapering diamond.

**If it is left out** *(TPR p1960-1962)*

1. **Thin area or perforation** in the casting.
2. **Overcontour** with a deflective contact.
3. **Overinclination** of the axial wall, which costs retention."""
            },
            {
                "title": "5. Axial Reduction",
                "content": """**Too little axial reduction** *(TPR p1962)*

* **Normal contour:** the walls are **thin** and distort.
* **Normal thickness:** the crown is **overcontoured**, plaque collects, and the **gingiva is inflamed**.

Cut enough in the **interproximal and furcation** areas. Periodontal disease often starts there *(TPR p1962-1963)*.

**Too much** reduction costs **retention** *(TP2 p590)*. Axial reduction should align the abutments **parallel to one another**. In **mandibular premolars** incline it by **9 degrees** *(TP2 p590)*."""
            },
            {
                "title": "6. Depth Orientation Grooves",
                "content": """* Cuts of **known depth** made first, as a guide to **adequate and uniform** reduction *(TPR p1978)*. The tooth left between them is then removed.
* They protect the **pulp** by controlling depth *(TPR p1922)*.
* Without them, time is lost in repeated checks with the index *(TP2 p599)*.

| Site | How they are placed |
| :--- | :--- |
| **Occlusal** | On the **grooves** and **triangular ridges**, along the anatomic contour *(TPR p1972)* |
| **Axial** | Two to three, equally spaced; half the diamond for a chamfer *(TPR p1978)* |
| **Labial, anterior** | In **two planes**: gingival and incisal *(TPR p1996)* |
| **Incisal edge** | Mid-incisal and near each proximal surface *(TPR p1993)* |
| **Lingual fossa** | "Pot holes" with a **round bur** *(TPR p2004)* |"""
            },
            {
                "title": "7. Aesthetic Considerations",
                "content": """Aim for a natural look, but **not at the cost of long-term health or function** *(TPR p1963)*.

**Aesthetic restorations** *(TPR p1963)*

1. **Partial veneer crown** with the labial surface intact.
2. **Metal-ceramic** with ceramic on the facial side.
3. **All-ceramic.**"""
            },
            {
                "title": "8. Armamentarium",
                "content": """**General rules** *(TPR p1964-1965)*

* **High speed airotor** with a **well-directed water spray**.
* Three groups: **stones (diamond)**, **burs (carbide)**, **drills (twist)**. "Bur" correctly means **carbide** only *(both)*.
* **Coarse diamonds** for depth grooves and gross reduction; **carbide burs or fine diamonds** to finish.
* **Entire** instrument sunk (shoulder): 1 mm depth needs a **1 mm** diameter.
* **Half** sunk (chamfer): 1 mm depth needs a **2 mm** diameter.

**Standard kit** *(TPR p1967)*: (1) round-end tapering, (2) flat-end tapering, (3) long thin tapering (needle), (4) short thin tapering (needle), (5) wheel diamond.

| Instrument *(TPR Table 35.4, p2101)* | Use |
| :--- | :--- |
| **Round-end tapering diamond** | Axial reduction with **chamfer**; occlusal reduction |
| **Flat-end tapering diamond** | Axial reduction with **shoulder** |
| **Torpedo diamond (fine) or bur** | Finishes axial walls with a **chamfer** |
| **Flat-end tapering fissure bur** | Finishes axial walls with a **shoulder** and occlusal surfaces; makes **grooves, boxes, ledges, offsets** |
| **Short needle** | Proximal reduction, **posterior** teeth |
| **Long needle** | Proximal reduction, **anterior** teeth |
| **Flame diamond, then bur** | **Bevels and flares** |
| **End-cutting diamond or bur** | Finishes the **shoulder** |
| **Round bur** | Depth cuts in the **lingual fossa**; pinhole start; countersink |
| **Wheel and football diamonds** | **Lingual fossa** of anteriors |
| **Twist drill** | **Pinholes** |

**TP2 adds** *(p594-595)*

* **Hand chisels:** accentuate walls of proximal boxes.
* **H158** carbide bur: finishes radial shoulders.
* **Abrasive paper discs:** smooth vertical flares, with a **rubber dam**.
* **Nos. 169L, 170C, 171L** non-dentate burs: smooth grooves, boxes, offsets and isthmus.
* **Cross-cut burs:** remove old restorations. They leave **ridges**, so they do not plane tooth surfaces."""
            },
            {
                "title": "9. Feature & Function Table",
                "content": """| Feature | Function *(TPR Table 35.3, p2100-2101)* |
| :--- | :--- |
| **Axial reduction** | Retention, resistance, structural durability |
| **Occlusal, incisal, lingual fossa reduction** | Structural durability |
| **Finish lines** | Marginal integrity |
| **Proximal groove** | Retention, resistance, structural durability |
| **Buccal seating groove** | Retention, resistance |
| **Flare; any bevel** | Marginal integrity |
| **Any offset** | Structural durability |
| **Ledge and pinhole** | Retention, resistance |
| **Wing** | Retention, resistance, conservation of tooth |
| **Isthmus; countersink** | Retention, resistance, structural durability |

**Differences in TP2:** the chamfer and shoulder also serve **periodontal preservation**, and the **seating groove** is listed under **marginal integrity** *(TP2 p597)*. The functional cusp bevel serves **structural durability** *(TP2 p597)*, although TPR's table puts any bevel under marginal integrity."""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **1.5 and 1:** metal. **2 and 1.5:** metal-ceramic at most. **2 everywhere:** all-ceramic.
* **Bevel:** 45 degrees, 1.5 mm.
* **Bur** = carbide. **Diamond** = stone or point.
* **Bevel and flare:** flame. **Offset, groove, ledge:** flat-end fissure bur.
* **Durability helpers:** offset, groove, shoulder, isthmus, box."""
            },
            {
                "title": "11. Must-Draw Diagram: Occlusal Reduction & Functional Cusp Bevel",
                "content": """Draw a lower molar in buccolingual section with 1.5 mm removed from the buccal cusp, 1 mm from the lingual cusp, and the bevel on the outer buccal incline. Beside it, draw the five diamonds of the standard kit. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Reduction Needed by Material (TPR p1957; TP2 p590)",
                "headers": ["Point", "All metal", "Metal-ceramic", "All-ceramic"],
                "rows": [
                    ["Functional cusp", "1.5 mm", "1.5-2 mm", "2 mm"],
                    ["Nonfunctional cusp", "1 mm", "1-1.5 mm", "2 mm"],
                    ["Usual finish line", "Chamfer", "Facial shoulder, lingual chamfer", "Shoulder or heavy chamfer"]
                ]
            },
            {
                "title": "Diamond Point vs Carbide Bur vs Twist Drill (TPR p1964; TP2 p594-595)",
                "headers": ["Point", "Diamond", "Carbide bur", "Twist drill"],
                "rows": [
                    ["Group", "Stone", "Bur", "Drill"],
                    ["Main use", "Depth cuts and gross reduction", "Finishing, grooves", "Small holes for pins"],
                    ["Example", "Round-end tapering", "Flat-end tapering fissure", "0.6 mm drill"]
                ]
            }
        ],
        "must_draw": "Lower molar section with functional and nonfunctional cusp reduction and bevel; the five diamonds of a standard kit.",
        "viva_questions": [
            "What is structural durability? (Answer: The ability of the restoration to withstand destruction due to external forces [TP2 p589].)",
            "Name its three factors. (Answer: Occlusal reduction, functional cusp bevel and axial reduction [TPR p1957-1962].)",
            "What occlusal clearance does a metal crown need? (Answer: 1.5 mm on functional and 1 mm on nonfunctional cusps [TPR p1957].)",
            "And a metal-ceramic crown? (Answer: 1.5-2 mm on functional and 1-1.5 mm on nonfunctional cusps [TPR p1957].)",
            "And an all-ceramic crown? (Answer: 2 mm throughout [TPR p1957; TP2 p590].)",
            "Which are the functional cusps? (Answer: Palatal cusps of maxillary and buccal cusps of mandibular posterior teeth [TPR p1960].)",
            "What happens without a functional cusp bevel? (Answer: Perforation, overcontour with deflective contact, or overinclined axial wall [TPR p1960-1962].)",
            "Give the dimensions of the bevel. (Answer: 45 degrees and about 1.5 mm wide [TPR p1975].)",
            "When may the occlusal surface be cut flat? (Answer: In older patients with worn occlusion [TPR p1957].)",
            "What does inadequate axial reduction cause? (Answer: Thin walls, or an overcontoured crown with gingival inflammation [TPR p1962].)",
            "What is a depth orientation groove? (Answer: A cut of known depth that guides adequate and uniform reduction [TPR p1978].)",
            "What does the word bur mean strictly? (Answer: A carbide rotary instrument [TPR p1964; TP2 p595].)",
            "Name the five instruments of a standard kit. (Answer: Round-end tapering, flat-end tapering, long thin tapering, short thin tapering and wheel diamonds [TPR p1967].)",
            "What diameter is needed for a 1 mm chamfer? (Answer: 2 mm, because only half is sunk [TPR p1965].)",
            "Which instrument makes bevels and flares? (Answer: Flame-shaped diamond, finished with a flame bur [TPR p2101].)",
            "Which instrument makes grooves and offsets? (Answer: Flat-end tapering fissure bur [TPR p2101].)",
            "Why are cross-cut burs not used to plane tooth surfaces? (Answer: They leave horizontal ridges [TP2 p595].)"
        ]
    },
    {
        "id": "fpd_ch35_complete_metal_crown",
        "title": "Tooth Preparation V: Complete Crowns & All-Metal Preparation of a Mandibular Molar",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "13 min read",
        "key_points": [
            "A complete crown covers all coronal surfaces: mesial, distal, facial, lingual and occlusal (TPR p1968).",
            "Most effective retention and resistance, but the most tooth loss (TPR p1968).",
            "Contraindicated with poor oral hygiene and in the young with large pulps (TPR p1969).",
            "Order: occlusal, axial, proximal, finishing, seating groove (TPR p1971).",
            "Occlusal: 1.5 mm functional, 1 mm nonfunctional, round-end tapering diamond (TPR p1972).",
            "Axial: 0.8-1 mm, falling to 0.3-0.5 mm at the cervical chamfer (TPR p1977).",
            "Clearance is checked with 2 mm wax (TPR p1977; TP2 p596).",
            "The seating groove stops rotation during cementation and guides the crown (TPR p1988; TP2 p597)."
        ],
        "clinical_pearl": "Make the putty index before you touch the tooth. Once cutting starts, the original shape is gone and nothing else can tell you how much you removed.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """The question bank has no separate question on the all-metal crown. It supports the short notes on **depth orienting groove**, **functional cusp bevel** and **comparison between full veneer and partial veneer crown** *(TPR p3166)*. The metal-ceramic molar question uses the same occlusal and lingual steps.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Give the indications and contraindications of complete crowns. Describe the preparation of a mandibular molar for an all-metal crown.
* **Short Notes (5 Marks each):** Seating groove; Putty index; Proximal reduction.
* **Brief Answers (2 Marks each):** (1) Define complete crown; (2) Two contraindications; (3) How is occlusal clearance checked? (4) Depth of axial reduction; (5) Function of the seating groove."""
            },
            {
                "title": "2. Definition & Types",
                "content": """> **Complete crown:** "A restoration that covers all the coronal tooth surfaces (mesial, distal, facial, lingual and occlusal) (GPT8)." *(TPR Reference, p1968)*

* Also called **full veneer crown**, though only the all-metal crown is truly a veneer, or thin covering *(TPR p1968)*.
* It **replaces lost tooth** and gives some support to the rest.
* **Types:** all-metal, all-ceramic, metal-ceramic.
* **Used as** a single crown or as a **retainer** for an FPD."""
            },
            {
                "title": "3. Merits, Demerits, Indications & Contraindications",
                "content": """| Advantages | Disadvantages |
| :--- | :--- |
| **Best retention and resistance** *(TPR p1968)*; strong *(TP2 p618)* | **Extensive** tooth loss *(both)* |
| Tooth **form and occlusion can be changed** *(both)* | Margins close to the gingiva; need careful care *(TPR p1968)*; harm to tissue *(TP2 p618)* |
| Resistance form is easy to obtain *(TP2 p618)* | **Vitality testing** is difficult; metal **shows** *(TP2 p618)* |

**Indications as a crown** *(TPR p1969)*

* Extensive **caries**; large **defective restorations**; **endodontically treated** or **fractured** teeth
* Need to change **contour for a removable partial denture**
* TP2 *(p618)*: maximum retention and strength needed; correction of **axial contours** or the **occlusal plane**

**Indications as an FPD retainer**

* **Short** abutment, **long span**, abutment **alignment** to be corrected, **heavy occlusal force** *(TPR p1969)*
* Small abutment; or where a partial veneer lacks retention, resistance, coverage or aesthetics *(TP2 p595)*

**Contraindications**

* **Poor oral hygiene**; **young adults** with large pulps *(TPR p1969)*
* **Uncontrolled caries** *(TP2 p595)*
* Cases needing **less than maximum retention**, or good **aesthetics** (complete cast crown) *(TP2 p618)*"""
            },
            {
                "title": "4. Armamentarium & Putty Index",
                "content": """| TPR *(p1970)* | TP2 *(p595)* |
| :--- | :--- |
| Airotor handpiece | Handpiece |
| Round-end tapered diamond | Round-end tapered diamond |
| Short needle diamond | Short needle diamond |
| Chamfer or torpedo diamond and bur | Torpedo bur; No. 171L bur |
| Baseplate wax, **2 mm** | Red utility wax |

### Putty index *(TPR p1970)*

**Purpose:** a positive check on the **amount and shape** of the reduction; a good guide for beginners.

1. Knead **half a scoop** of putty base with its catalyst.
2. Adapt it over the tooth and **at least one neighbour**.
3. After setting, cut it with a blade into **labial and lingual** halves, and each into **occlusal and gingival** halves.
4. Seat the pieces on the prepared tooth to **see the space**."""
            },
            {
                "title": "5. Step 1: Occlusal Reduction",
                "content": """**Depth:** 1.5 mm functional, 1 mm nonfunctional cusp. **Rotary:** round-end tapering diamond *(TPR p1972)*.

1. Place depth cuts on the **occlusal grooves**, along the anatomic contour.
2. Place cuts on the **triangular ridges**, from cusp tip to base.
3. Remove the tooth **between the cuts**, still following the cusp inclines.
4. **Functional cusp bevel:** on the **buccal cusps** of the lower molar, **45 degrees, 1.5 mm** wide, with the same diamond *(TPR p1975)*. TP2 *(p596)*: parallel to the inner inclines of the opposing cusps.
5. **Check:** the patient bites on **2 mm wax**. A **thin spot** means more reduction. Measure it with a **wax caliper** *(TPR p1977)*. TP2 uses **2.0 mm red utility wax** *(p596)*.
6. Smooth the surface and round sharp angles with a **No. 171L** bur *(TP2 p596)*."""
            },
            {
                "title": "6. Step 2: Buccal & Lingual Axial Reduction",
                "content": """**Depth:** 0.8-1 mm, and **0.3-0.5 mm cervically**. **Rotary:** round-end tapering diamond, **2 mm** in diameter, **half sunk** *(TPR p1977)*. Check the diameter with a **metal caliper**.

1. Place **two to three** depth cuts, equally spaced, along the contour of the surface.
2. The **cervical part** gives the retention form: keep it **parallel to the path of insertion**.
3. End the cut **supragingivally, on enamel**. This sets the finish line.
4. Join the cuts, and extend to the **junction with the proximal surface**.
5. **Verify** with the putty index, then repeat on the **lingual** side *(TPR p1978)*.

* The diamond gives a **taper of 3-5 degrees** and a **chamfer** *(TPR p1978)*.
* TP2 *(p597)* uses a **torpedo diamond**, so that axial wall and chamfer are cut together **without changing the diamond**. The chamfer gives enough **bulk of metal** with good adaptation."""
            },
            {
                "title": "7. Step 3: Proximal Reduction",
                "content": """**Depth:** 0.8-1 mm, and 0.3-0.5 mm cervically *(TPR p1983)*.

1. **Protect the neighbour** with a lip of enamel, or a matrix band.
2. Pass a **short needle diamond** through the contact in a **vertical sawing motion**, facial to lingual, parallel to the long axis. TP2 *(p597)*: the sawing may be **occlusogingival or buccolingual**.
3. Break away the enamel lip with a **probe** *(TPR p1984)*.
4. Now there is space for the **round-end tapering diamond**. Finish with a **0.3-0.5 mm chamfer** *(TPR p1986)*."""
            },
            {
                "title": "8. Steps 4 & 5: Finishing & Seating Groove",
                "content": """**Finishing** *(TPR p1986-1987)*

* **Axial:** fine grit torpedo diamond or torpedo bur.
* **Occlusal:** flat-end tapering fissure bur.
* The finish line must be **smooth and continuous** *(TP2 p597)*.

**Seating groove**

| Point | Detail |
| :--- | :--- |
| **Functions** | Prevents **rotation** during cementation; **guides** the crown *(both)* |
| **Site** | Centre of the **facial** surface *(TPR p1988)*. TP2 *(p597)*: axial surface with **most bulk**: **buccal of lower, palatal of upper** teeth |
| **Depth** | **1 mm** *(TPR p1988)* |
| **Rotary** | Flat-end tapering fissure bur *(TPR)*; No. 171L *(TP2)* |
| **Direction** | **Parallel** to the path of insertion |
| **Extra grooves** | **Overtapered walls, tipped teeth, long spans** *(TPR p1988)*; buccal and lingual for long spans *(TP2)* |"""
            },
            {
                "title": "9. Summary Chart of Criteria (TP2)",
                "content": """| Step *(TP2 p618)* | Criterion |
| :--- | :--- |
| **Occlusal grooves** | Clearance **1 mm** on noncentric and **1.5 mm** on centric cusps |
| **Functional cusp bevel** | **Flatter** than the cuspal plane, for extra reduction |
| **Occlusal reduction**, half at a time | Follows the normal anatomy |
| **Axial grooves** | Chamfer allows **0.5 mm** of wax at the margin |
| **Axial reduction**, half at a time | Parallel to the long axis |
| **Chamfer finishing** | Smooth; the tip of a probe or explorer finds **resistance to vertical movement** |
| **Extra features** | Grooves, boxes, pinholes if needed |
| **Finishing** | Round all sharp angles, which helps the impression, die, wax and casting |

"Half at a time" keeps the uncut half as a guide *(extra explanation)*."""
            },
            {
                "title": "10. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Flat occlusal cut | Pulp damage *(TPR p1957)* | Follow the inclines |
| No functional cusp bevel | Thin casting, poor form *(TP2 p596)* | 45 degree bevel |
| Round-end diamond too narrow | More than half is sunk: lipping | 2 mm diamond |
| Neighbour cut | Caries | Enamel lip |
| No seating groove | Crown rotates when cemented | Groove on the bulkiest wall |"""
            },
            {
                "title": "11. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Order:** O-A-P-F-S: occlusal, axial, proximal, finishing, seating groove.
* **Axial 1 mm above, 0.5 mm below.** Taper **3-5 degrees**.
* **Wax 2 mm.** Groove **1 mm**.
* **Lower tooth:** buccal groove. **Upper tooth:** palatal groove *(TP2)*.
* **Finish line:** chamfer all round."""
            },
            {
                "title": "12. Must-Draw Diagram: Features of the All-Metal Preparation",
                "content": """Draw a prepared lower molar in buccal view with planar occlusal reduction, functional cusp bevel, axial wall, chamfer and buccal seating groove, each labelled with its function. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Features of the All-Metal Preparation and Their Functions (TP2 p597; TPR p2100)",
                "headers": ["Feature", "Function in TP2", "Function in TPR"],
                "rows": [
                    ["Planar occlusal reduction", "Occlusal stability", "Structural durability"],
                    ["Functional cusp bevel", "Structural durability", "Bulk in heavy contact (p1960)"],
                    ["Axial reduction", "Retention, resistance, durability", "Same"],
                    ["Chamfer", "Marginal integrity, periodontal preservation", "Marginal integrity"],
                    ["Seating groove", "Marginal integrity", "Retention, resistance"]
                ]
            }
        ],
        "must_draw": "Prepared mandibular molar for an all-metal crown with occlusal planes, functional cusp bevel, chamfer and seating groove.",
        "viva_questions": [
            "Define complete crown. (Answer: A restoration that covers all the coronal tooth surfaces: mesial, distal, facial, lingual and occlusal, GPT8 [TPR p1968].)",
            "Give two advantages of a complete crown. (Answer: Most effective retention and resistance, and tooth form and occlusion can be altered [TPR p1968].)",
            "Give two contraindications. (Answer: Poor oral hygiene and young adults with large pulps [TPR p1969]; TP2 adds uncontrolled caries [p595].)",
            "When is a complete crown chosen as an FPD retainer? (Answer: Short abutment, long span, poor alignment and heavy occlusal force [TPR p1969].)",
            "What is the purpose of a putty index? (Answer: To check the amount and configuration of tooth preparation [TPR p1970].)",
            "How many neighbours must the index cover? (Answer: At least one [TPR p1970].)",
            "Name the steps in order. (Answer: Occlusal, axial and proximal reduction, finishing and seating groove [TPR p1971].)",
            "Where are the first occlusal depth cuts placed? (Answer: On the occlusal grooves, then on the triangular ridges [TPR p1972].)",
            "On which cusps of a lower molar is the functional cusp bevel placed? (Answer: Buccal [TPR p1975].)",
            "How is occlusal clearance checked? (Answer: The patient bites on 2 mm wax; thin spots show too little clearance [TPR p1977].)",
            "How much axial reduction is done? (Answer: 0.8-1 mm, and 0.3-0.5 mm cervically [TPR p1977].)",
            "Why is a 2 mm diamond used for 1 mm of reduction? (Answer: Only half of it is sunk to form the chamfer [TPR p1977].)",
            "How is the contact broken? (Answer: With a thin needle diamond in a vertical sawing motion [TPR p1984].)",
            "How is the lip of enamel removed? (Answer: With a probe [TPR p1984].)",
            "What does the seating groove do? (Answer: It prevents rotation during cementation and guides placement [TPR p1988].)",
            "Where is it placed in upper teeth? (Answer: On the palatal surface [TP2 p597].)",
            "When are extra grooves needed? (Answer: Excessive taper, tipped teeth and long-span FPDs [TPR p1988].)"
        ]
    },
    {
        "id": "fpd_ch35_metal_ceramic_anterior",
        "title": "Tooth Preparation VI: Anterior Metal-Ceramic Crown (Maxillary Central Incisor)",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "12 min read",
        "key_points": [
            "Joins the strength of metal with the aesthetics of ceramic (TPR p1989-1990; TP2 p597).",
            "Two types: complete ceramic coverage, prepared like an all-ceramic crown, and ceramic facing (TPR p1990).",
            "Incisal 2 mm; labial 1.2-1.5 mm; lingual axial 0.3-0.5 mm; lingual fossa 0.8-1 mm (TPR p1993-2004).",
            "Labial surface is cut in two planes (TPR p1996; TP2 p599).",
            "Labial shoulder for ceramic, lingual chamfer for metal (TPR p1996, p2002).",
            "They meet proximally at the wing, which saves tooth structure (TPR p2009; TP2 p599).",
            "Labial cut extends 1 mm beyond the contact (TPR p1996; TP2 p599).",
            "Clearance is checked with 1 mm wax (TPR p2005)."
        ],
        "clinical_pearl": "Two planes, not one. Only the gingival plane: the incisal edge bulges and looks dull. Only the incisal plane: you are in the pulp.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164-3166; not a past university paper):

* **Essay:** Discuss tooth preparation for metal ceramic restoration in maxillary central incisors.
* **Essay:** Describe in detail the procedure of preparing vital teeth to receive a metal ceramic retainer.
* **Short Notes:** Facial veneers in full crown; Advantages of porcelain fused to metal crown.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Wing preparation; Two-plane labial reduction; Putty index.
* **Brief Answers (2 Marks each):** (1) Depth of incisal reduction; (2) Diamond used on the labial surface; (3) Finish lines used; (4) Why is a wing formed? (5) Which wax checks the lingual clearance?"""
            },
            {
                "title": "2. Types, Merits & Facial Veneer",
                "content": """**Types** *(TPR p1990)*

1. Metal with **complete ceramic coverage**: prepared like an all-ceramic crown.
2. Metal with **ceramic facing**: described here.

**Facial veneer in a full crown:** a thin **metal coping** carries ceramic on the **facial** side. A **cutback** on the facial metal makes space for it. The lingual side is prepared as for a metal crown *(TP2 p597)*.

**Advantages of the porcelain fused to metal crown**

* **Strength and accurate fit** of metal with the **aesthetics** of ceramic *(TP2 p597)*
* **Stronger than all-ceramic**; can be an **FPD retainer** *(TP2 p597)*
* The facing type is **more conservative and less expensive** than complete ceramic coverage and all-ceramic crowns, and its **metal occlusal surface is less abrasive** *(TPR p2012)*

Disadvantages, and more on the material, are in the next topic and in the Chapter 31 topic on types by material."""
            },
            {
                "title": "3. Armamentarium, Index & Pulp Care",
                "content": """**Instruments** *(TPR p1990)*: airotor; **flat-end** and **round-end** tapering diamonds; **No. 2 round** bur; small wheel; **long needle**; **end-cutting** diamond; torpedo; flat-end tapering (radial) fissure bur; **1 mm** baseplate wax.

**TP2 adds** *(p598)*: silicone putty and accelerator, laboratory knife with **No. 25** blade, **H158-012** radial fissure bur, **RS-1 binangle chisel**.

**Index** *(TP2 p598)*: made in the mouth if the tooth has good contours. If it is damaged, or its shape will be changed, make it from the **diagnostic wax-up**. Let it set for **2 minutes**. Cut along the incisal edge into labial and lingual halves, then cut the **labial half across** into incisal and gingival halves.

**For a vital tooth, protect the pulp** *(TPR p1922)*: depth grooves, correct diamond diameter, intermittent feather touch, sharp diamonds, and water at the bur tip. On the labial surface, **two planes** keep away from the pulp."""
            },
            {
                "title": "4. Step 1: Incisal Reduction",
                "content": """**Depth:** **2 mm**. **Rotary:** flat-end tapering diamond *(TPR p1993)*.

1. Place depth cuts at **mid-incisal** and near each **proximal** surface, **perpendicular to the direction of loading** by the lower teeth.
2. Remove the tooth between them at the **same angle**.

**Too little** gives poor **incisal translucency** *(TPR p1993)*.

**TP2** *(p599-600)*: does it **after** the labial reduction. The diamond is **perpendicular to the incisal half** of the labial plane. Benefits: better **access** to the axial surfaces and the gingival line, and better **translucency**."""
            },
            {
                "title": "5. Step 2: Labial Reduction",
                "content": """**Depth:** **1.2-1.5 mm** *(TPR p1995)*; grooves at least **1.2 mm** *(TP2 p599)*. **Rotary:** flat-end tapering diamond of **1.2 mm**, **fully sunk**; finishing brings it to 1.5 mm.

1. **Depth grooves in two planes:** gingival set parallel to the **gingival half**; incisal set along the **incisal half**.
2. Remove the islands of enamel with the same diamond.
3. Extend proximally to **1 mm beyond the contact** *(both)*.
4. A **shoulder** forms, because ceramic will cover this side.
5. Follow the **gingival contour**, to spare the **papilla** *(TPR p1997)*.
6. Verify with the **index**.

| Mistake | Result |
| :--- | :--- |
| **Gingival plane only** | Too little incisal space: poor translucency or a **protruded** labial-incisal edge *(both)* |
| **Incisal plane only** | Near the **pulp** *(both)*; overtapered *(TP2)* |
| **Too shallow** | **Poor shade**, **overcontour**, gingival problems *(both)* |"""
            },
            {
                "title": "6. Labial Margin Placement",
                "content": """* **Supragingival** is preferred. **Subgingival** may be needed for aesthetics *(TPR p2002)*.
* For a subgingival margin, place the first cervical depth cuts **0.5 mm** apical to the crest of the free gingiva. After finishing, the line is **1 mm** deep.
* Follow the free gingiva: **more apical** in the middle, **more incisal** interproximally.
* Do not come within **1.5 mm** of the alveolar crest: **bone resorption** follows."""
            },
            {
                "title": "7. Step 3: Lingual Reduction",
                "content": """| Part | Depth | Rotary | Key points *(TPR p2002-2005)* |
| :--- | :--- | :--- | :--- |
| **Lingual axial** (cervical wall) | **0.3-0.5 mm** | Round-end tapering diamond | Parallel to the path; **3-5 degrees** of taper with the cervical part of the labial surface; **chamfer**, as only metal covers it |
| **Lingual fossa** | **0.8-1 mm** | **No. 2 round** bur (1 mm wide), then **wheel or football** diamond | "Pot hole" cuts **0.5 mm** deep; finishing gives the rest. Check with **1 mm wax** |

**TP2** *(p600)*

* Minimum clearance **0.7 mm**; **1.0 mm** if ceramic will cover the lingual side.
* Do not over-reduce where the cingulum meets the lingual wall. A **short lingual wall** loses retention.
* The lingual wall is parallel to the **gingival half** of the labial surface."""
            },
            {
                "title": "8. Step 4: Proximal Reduction & the Wing",
                "content": """1. Open the contact with a **long needle diamond**, vertical sawing motion *(TPR p2008-2009)*.
2. Carry the lingual **chamfer** onto the proximal surface with the round-end diamond. Taper **3-5 degrees**.
3. The **shoulder (1-1.5 mm)** and the **chamfer (0.3-0.5 mm)** meet at different depths. This step is the **wing**.

**TP2** *(p599)*: the labial side is **1.2-2.0 mm** deep and the lingual **0.7-1.0 mm**. The wing lies about **1 mm lingual to the contact**. It **conserves tooth**; its labial face must have the same inclination as the **gingival part of the labial surface**. It also adds **retention and resistance** *(both)*."""
            },
            {
                "title": "9. Step 5: Finishing",
                "content": """| Surface | TPR *(p2009)* | TP2 *(p600)* |
| :--- | :--- | :--- |
| **Labial axial** | Flat-end tapering fissure bur | H158-012 radial fissure bur; rounds all angles |
| **Shoulder** | End-cutting diamond | Radial fissure bur forms a **radial shoulder**; **RS-1 binangle chisel** removes unsupported enamel |
| **Lingual axial and chamfer** | Fine torpedo diamond or bur | Torpedo bur |"""
            },
            {
                "title": "10. Features & Functions",
                "content": """| Feature *(TP2 p600)* | Function |
| :--- | :--- |
| **Radial shoulder** | Structural durability; periodontal preservation |
| **Chamfer** | Marginal integrity; periodontal preservation |
| **Axial reduction** | Retention, resistance, structural durability |
| **Incisal reduction** | Structural durability |
| **Wing** | Retention, resistance, preservation of tooth |"""
            },
            {
                "title": "11. High-Yield Viva Pearls & Rapid Review",
                "content": """* **2 - 1.5 - 1 - 0.5:** incisal, labial, lingual fossa, lingual axial.
* **Labial shoulder, lingual chamfer, wing between.**
* **1.2 mm** diamond gives 1.5 mm after finishing.
* **No. 2 round bur:** 1 mm wide, sunk half.
* **Subgingival start:** 0.5 mm; ends 1 mm."""
            },
            {
                "title": "12. Must-Draw Diagram: Section With Reductions",
                "content": """Draw a maxillary central incisor in labiolingual section inside its original outline. Mark incisal 2 mm, labial 1.2-1.5 mm in two planes, lingual fossa 0.8-1 mm, the labial shoulder and the lingual chamfer. Add an incisal view with the wings. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Anterior Metal-Ceramic Preparation: Two Sources (TPR p1990-2012; TP2 p598-600)",
                "headers": ["Point", "TPR", "TP2"],
                "rows": [
                    ["First step", "Incisal reduction", "Labial reduction"],
                    ["Labial depth", "1.2-1.5 mm", "At least 1.2 mm; 1.2-2.0 mm at the wing"],
                    ["Lingual clearance", "0.8-1 mm", "0.7 mm; 1.0 mm if ceramic"],
                    ["Labial finish line", "Shoulder", "Radial shoulder"],
                    ["Shoulder finished with", "End-cutting diamond", "Radial fissure bur and RS-1 chisel"]
                ]
            }
        ],
        "must_draw": "Maxillary central incisor in section with reductions, two labial planes, labial shoulder and lingual chamfer; incisal view with wings.",
        "viva_questions": [
            "What are the two types of metal-ceramic crown? (Answer: Complete ceramic coverage and ceramic facing [TPR p1990].)",
            "How is a tooth prepared for complete ceramic coverage? (Answer: Like an all-ceramic crown [TPR p1990].)",
            "What is a cutback? (Answer: Space made in the facial metal of the coping for ceramic [TP2 p597].)",
            "Give two advantages of a porcelain fused to metal crown. (Answer: Strength and accurate fit of metal with ceramic aesthetics, and it can be used as an FPD retainer [TP2 p597].)",
            "How much incisal reduction is needed? (Answer: 2 mm [TPR p1993; TP2 p599].)",
            "In which direction are incisal depth cuts placed? (Answer: Perpendicular to the direction of loading by the lower teeth [TPR p1993].)",
            "How much labial reduction is needed? (Answer: 1.2-1.5 mm [TPR p1995].)",
            "Why is the labial surface reduced in two planes? (Answer: To give incisal space without reaching the pulp [TPR p1996; TP2 p599].)",
            "How far is the labial preparation extended proximally? (Answer: 1 mm beyond the contact [TPR p1996; TP2 p599].)",
            "Why is a labial shoulder used? (Answer: The labial surface carries ceramic [TPR p1996].)",
            "Why is a lingual chamfer used? (Answer: The lingual surface is covered only by metal [TPR p2002].)",
            "What is the diameter of a No. 2 round bur? (Answer: 1 mm [TPR p2004].)",
            "What is the wing? (Answer: The proximal junction of the deeper labial shoulder and the shallower lingual chamfer [TPR p2009].)",
            "What is the advantage of the wing? (Answer: It conserves tooth structure and adds retention and resistance [TP2 p599-600].)",
            "How deep is a subgingival margin started and finished? (Answer: Started at 0.5 mm, finished at 1 mm [TPR p2002].)",
            "What happens if the lingual wall is made short? (Answer: Retention is reduced [TP2 p600].)",
            "What does an RS-1 binangle chisel do? (Answer: It finishes the radial shoulder and removes unsupported enamel [TP2 p600].)"
        ]
    },
    {
        "id": "fpd_ch35_metal_ceramic_posterior",
        "title": "Tooth Preparation VII: Posterior Metal-Ceramic Crown (Premolar & Molar)",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "11 min read",
        "key_points": [
            "Used on maxillary premolars, maxillary first molars and mandibular premolars (TPR p2012; TP2 p601).",
            "Occlusal reduction 1.5 mm on functional and ceramic-covered cusps; 1 mm on a nonfunctional metal cusp (TPR p2013-2014).",
            "TP2: 1.5-2.0 mm where ceramic covers the occlusal surface (p601).",
            "Facial reduction 1.2-1.5 mm in two planes (TPR p2016).",
            "TP2: 1.2 mm for base metal and 1.4 mm for noble metal ceramic crowns (p602).",
            "Lingual reduction 0.8-1 mm with a chamfer (TPR p2019).",
            "The wing is avoided if ceramic covers the whole proximal surface (TP2 p603).",
            "Optional gingival bevel: 0.3 mm wide at 45 degrees, flame-shaped diamond (TPR p2020; TP2 p603)."
        ],
        "clinical_pearl": "Decide first where metal ends and ceramic begins. The occlusal depth, the finish line and the wing all follow from that one line.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164-3166; not a past university paper):

* **Essay:** Mention indication and contraindication for metal ceramic crown. Describe the step-by-step procedure in preparation of molar tooth for metal ceramic crown.
* **Short Note:** Advantages of porcelain fused to metal crown.

The books describe the steps on a **maxillary premolar**. The end of this topic shows how to apply them to a molar.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Shoulder with bevel; Two-plane facial reduction.
* **Brief Answers (2 Marks each):** (1) Teeth on which it is used; (2) Facial depth for base and noble metal; (3) Width of the gingival bevel; (4) When is no wing made? (5) Two disadvantages."""
            },
            {
                "title": "2. Indications & Contraindications",
                "content": """**Indications**

* Posterior teeth in the **aesthetic zone**: **maxillary premolars, maxillary first molars, mandibular premolars** *(TPR p2012)*; TP2 *(p601)* says mandibular **first** premolars.
* **FPD retainer** where aesthetics and strength are both needed *(TP2 p597)*.
* Where **superior strength** makes metal-ceramic better than all-ceramic *(TP2 p621)*, for example in **bruxism**, which is a contraindication for all-ceramic crowns *(TP2 p621)*.
* All the **general indications of complete crowns**: extensive caries, defective restorations, endodontically treated or fractured teeth, short abutments, long spans *(TPR p1969)*.

**Contraindications** (neither chapter gives a separate list; these follow from complete crowns)

* **Poor oral hygiene**; **young adults** with large pulps *(TPR p1969)*
* **Uncontrolled caries** *(TP2 p595)*
* A sound tooth where a **partial veneer** would do *(from TPR p1924)*"""
            },
            {
                "title": "3. Advantages & Disadvantages",
                "content": """| Advantages *(TPR p2012)* | Disadvantages |
| :--- | :--- |
| Ceramic **aesthetics** with a **less abrasive metal** occlusal surface | **More tooth reduction** than an all-metal crown *(both)* |
| **More conservative and less expensive** than complete ceramic coverage and all-ceramic crowns | **More expensive** than an all-metal crown *(both)* |
| | **Ceramic may fracture** *(both)* |"""
            },
            {
                "title": "4. Armamentarium",
                "content": """**TPR** *(p2013)*: airotor; flat-end and round-end tapering diamonds; No. 2 round bur; small wheel; long needle; end-cutting diamond; torpedo; flat-end tapering (radial) fissure bur; 1 mm baseplate wax.

**TP2** *(p601)*: laboratory knife with No. 25 blade; silicone putty and accelerator; handpiece; flat-end and round-end diamonds; **short needle**; torpedo diamond and bur; No. **171L**; **H158-012** radial fissure bur; **RS-1 binangle chisel**.

**Make the putty index first**, as for the metal crown."""
            },
            {
                "title": "5. Steps 1 & 2: Occlusal & Facial Reduction",
                "content": """### Occlusal: 1.5 mm, round-end tapering diamond *(TPR p2013)*

1. Depth cuts along the anatomic contour.
2. **Palatal cusp:** 1.5 mm, metal but functional. A nonfunctional metal cusp needs only **1 mm**.
3. **Buccal cusp:** 1.5 mm, as metal and ceramic cover it. TP2 *(p601)*: at least **1.5-2.0 mm** for ceramic coverage.
4. **Functional cusp bevel:** 45 degrees, 1.5 mm *(TPR p2015)*. TP2 *(p601)*: **1.5 mm** deep for metal, **2.0 mm** for metal with ceramic.
5. **Check** with wax of **1-1.5 mm** *(TPR p2016)*.
6. Round the edges with a **No. 171L** bur. **Roughness** stops the crown seating. **Sharp corners** spoil pouring, investing, casting and seating *(TP2 p602)*.

### Facial: 1.2-1.5 mm, flat-end tapering diamond *(TPR p2016)*

1. **Two to three** depth grooves in **two planes**. The **cervical** plane gives retention and is parallel to the path of insertion.
2. TP2 *(p602)*: three grooves on the **occlusal third**, fading gingivally; then a set parallel to the **gingival third**, with the tip **supragingival**; also along the **line angles**.
3. End on enamel, **equigingivally** *(TPR)*.
4. Join the grooves. Extend **1 mm beyond the contact**.
5. Verify with the index.

**Minimum** *(TP2 p602)*: **1.2 mm** for **base metal** and **1.4 mm** for **noble metal** ceramic crowns."""
            },
            {
                "title": "6. Steps 3 & 4: Lingual & Proximal Reduction",
                "content": """### Lingual: 0.8-1 mm, 0.3-0.5 mm cervically *(TPR p2019)*

* Round-end tapering diamond; **torpedo** in TP2 *(p603)*.
* Parallel to the path; **3-5 degrees** of taper with the cervical facial wall; follow the lingual contour in **two planes**.
* **Chamfer**, since only metal covers it.

### Proximal *(TPR p2019-2020)*

1. Open the contact with a **needle diamond** in a sawing motion. TP2 *(p602)*: **up and down** on the facial part, or **faciolingually** on the occlusal part of the contact area.
2. Carry the chamfer onto the proximal surface.
3. A **wing** forms where the chamfer (0.3-0.5 mm) meets the shoulder (1-1.5 mm).

**Wing in TP2** *(p603)*

* Place it **lingual to the contact**, because proximal ceramic there **lacks translucency**.
* If ceramic covers the **whole proximal surface**, **no wing** is made."""
            },
            {
                "title": "7. Step 5: Finishing",
                "content": """| Surface | Instrument |
| :--- | :--- |
| **Occlusal** | Flat-end tapering fissure bur *(TPR p2020)*; No. 171L *(TP2)* |
| **Facial** | Flat-end tapering fissure bur *(TPR)*; H158-012 *(TP2 p603)* |
| **Shoulder** | End-cutting diamond *(TPR)*; RS-1 chisel, which keeps the **rounded internal angle** *(TP2)* |
| **Lingual** | Fine torpedo diamond or bur *(both)* |

**Optional shoulder with bevel:** made with the **tip of a flame-shaped diamond**, **0.3 mm** wide at **45 degrees** to the shoulder *(TPR p2020)*. Keep it as **narrow** as possible; finish with an **H48L-010** flame bur *(TP2 p603)*.

Remove any **lip or reverse bevel** of enamel *(TP2 p603)*."""
            },
            {
                "title": "8. Applying the Steps to a Molar",
                "content": """| Point | Maxillary first molar | Mandibular molar |
| :--- | :--- | :--- |
| **Functional cusps** | Palatal | Buccal |
| **Functional cusp bevel** | Palatal incline of the palatal cusps | Buccal incline of the buccal cusps |
| **Bevel depth** *(TP2 p601)* | 1.5 mm if metal | **2.0 mm** if ceramic covers it |
| **Facial finish line** | Shoulder | Shoulder |
| **Lingual finish line** | Chamfer | Chamfer |

The rules for cusps, bevel and finish lines are from the books *(TPR p1960; TP2 p601)*. Putting them together for a molar is an **extra explanation**. In a **maxillary molar** the ceramic lies on a **nonfunctional** cusp, so the shape is the same as the premolar described above. In a **mandibular molar** the facial cusps are **functional**, so more depth is needed under ceramic."""
            },
            {
                "title": "9. Features & Functions",
                "content": """| Feature *(TP2 p603)* | Function |
| :--- | :--- |
| **Planar occlusal reduction** | Structural durability |
| **Functional cusp bevel** | Structural durability |
| **Wing** | Retention, resistance, preservation of tooth |
| **Axial reduction** | Structural durability, resistance, retention |
| **Radial shoulder** | Periodontal preservation, structural durability |
| **Gingival bevel** (optional) | Marginal integrity |
| **Chamfer** | Periodontal preservation, marginal integrity |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Teeth:** upper premolars, upper first molar, lower premolars.
* **1.2 base, 1.4 noble** *(TP2)*.
* **Bevel** 0.3 mm at 45 degrees; flame.
* **Full proximal ceramic:** no wing.
* **Wax** 1-1.5 mm.
* **Metal occlusal surface:** kinder to the opposing teeth."""
            },
            {
                "title": "11. Must-Draw Diagram: Premolar Section & Wing",
                "content": """Draw a maxillary premolar in buccolingual section with occlusal reduction, palatal functional cusp bevel, two-plane buccal wall with shoulder, and palatal chamfer. Beside it, draw an occlusal view with the wings lingual to the contacts. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "All-Metal vs Posterior Metal-Ceramic Preparation (TPR p1970-2023; TP2 p595-603)",
                "headers": ["Point", "All-metal", "Metal-ceramic"],
                "rows": [
                    ["Facial reduction", "0.8-1 mm", "1.2-1.5 mm"],
                    ["Facial finish line", "Chamfer", "Shoulder, with or without bevel"],
                    ["Wing", "None", "Present unless the proximal surface is ceramic"],
                    ["Facial diamond", "Round-end, half sunk", "Flat-end, fully sunk"],
                    ["Clearance wax", "2 mm", "1-1.5 mm"],
                    ["Cost", "Less", "More"]
                ]
            }
        ],
        "must_draw": "Maxillary premolar in buccolingual section with bevel, buccal shoulder and palatal chamfer; occlusal view with wings.",
        "viva_questions": [
            "On which posterior teeth is a metal-ceramic facing crown used? (Answer: Maxillary premolars, maxillary first molars and mandibular premolars [TPR p2012].)",
            "Give two advantages over an all-ceramic crown. (Answer: More conservative and less expensive, with a less abrasive metal occlusal surface [TPR p2012].)",
            "Give two disadvantages. (Answer: More tooth reduction than all-metal and risk of ceramic fracture [TPR p2012-2013].)",
            "Why does the palatal cusp need 1.5 mm under metal? (Answer: It is a functional cusp [TPR p2013].)",
            "How much reduction is needed for ceramic occlusal coverage? (Answer: 1.5-2.0 mm [TP2 p601].)",
            "How deep is the functional cusp bevel under ceramic? (Answer: 2.0 mm; 1.5 mm under metal [TP2 p601].)",
            "What is the facial reduction? (Answer: 1.2-1.5 mm [TPR p2016]; TP2: 1.2 mm for base and 1.4 mm for noble metal [p602].)",
            "Name the two facial planes. (Answer: One parallel to the cuspal inclines and one to the long axis of the tooth [TP2 p602].)",
            "Why must the reduction be smooth? (Answer: Roughness interferes with seating of the restoration [TP2 p602].)",
            "What harm do sharp corners cause? (Answer: They interfere with pouring, investing, casting and seating [TP2 p602].)",
            "Which finish line is given on the palatal side? (Answer: Chamfer, as it is covered only by metal [TPR p2019].)",
            "When is no wing given? (Answer: When the entire proximal surface is veneered with ceramic [TP2 p603].)",
            "Why is the wing placed lingual to the contact? (Answer: The proximal part of the ceramic lacks translucency [TP2 p603].)",
            "How is a gingival bevel made? (Answer: With the tip of a flame-shaped diamond, 0.3 mm wide at 45 degrees [TPR p2020].)",
            "What thickness of wax checks the clearance? (Answer: 1-1.5 mm [TPR p2016].)",
            "On which cusps is the bevel placed in a lower molar? (Answer: Buccal cusps [TPR p1960; TP2 p601].)"
        ]
    },
    {
        "id": "fpd_ch35_all_ceramic",
        "title": "Tooth Preparation VIII: All-Ceramic (Jacket) Crown on a Maxillary Central Incisor",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "10 min read",
        "key_points": [
            "Best aesthetics, but brittle; mostly for anterior teeth, especially incisors (TP2 p603).",
            "Incisal 2 mm; labial, lingual and proximal 1.5 mm (TPR p2024-2032).",
            "TP2: labial 1.2-1.4 mm and a shoulder at least 1.0 mm wide (p604).",
            "The shoulder runs all round and is rounded to a radial shoulder (TPR p2029; TP2 p604).",
            "Alternative: heavy chamfer with a 3 mm round-end diamond (TPR p2032).",
            "Lingual fossa: No. 6 round bur, 1.8 mm, sunk about 1 mm (TPR p2030).",
            "Clearance is checked with 2 mm wax (TPR p2030).",
            "Half-moon fracture is the commonest failure (TP2 p603)."
        ],
        "clinical_pearl": "Ceramic hates tension, sharp corners and short stumps. Leave a long preparation with rounded angles and an even shoulder.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164-3166; not a past university paper):

* **Essay:** Classify retainers used in fixed partial denture. Enumerate the steps in preparation of full ceramic crown for 21. Add a note on advantages and disadvantages of the same.
* **Short Notes:** Porcelain jacket crown (all ceramic crown); Preparation of jacket crown on central incisor.

The classification of retainers is in the Chapter 32 topic on retainers.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Half-moon fracture; Radial shoulder.
* **Brief Answers (2 Marks each):** (1) Labial depth; (2) Finish lines for all-ceramic crowns; (3) Two contraindications; (4) Use of a No. 6 round bur; (5) Wax thickness for the clearance check."""
            },
            {
                "title": "2. Indications & Contraindications",
                "content": """| Indications *(TP2 p621)* | Contraindications *(TP2 p621)* |
| :--- | :--- |
| **High aesthetic** need | Where **superior strength** is needed; use metal-ceramic |
| Considerable **proximal caries** | **High caries index** |
| **Incisal edge** reasonably intact | Too little **coronal tooth** for support |
| **Endodontically treated** teeth with post and core | **Thin teeth** faciolingually |
| **Favourable** occlusal load | **Unfavourable** occlusal load; **bruxism** |

**Use** *(TP2 p603)*: mostly **anterior teeth, especially incisors**. Newer **reinforced ceramics** can also be used behind."""
            },
            {
                "title": "3. Advantages & Disadvantages",
                "content": """| Advantages *(TP2 p621)* | Disadvantages *(TP2 p621)* |
| :--- | :--- |
| **Unsurpassed aesthetics** | **Less strength** than metal-ceramic |
| Good **tissue response**, even with subgingival margins | Preparation must be **exact** |
| Slightly **more conservative on the facial** wall than metal-ceramic | Overall among the **least conservative** preparations |
| | **Brittle** |
| | **Single** restoration only |

**"Single restoration only"** is TP2's chart. TPR and TP2 also describe all-ceramic FPDs (Chapter 31 topic on types by material). Materials are in Chapter 43."""
            },
            {
                "title": "4. Half-Moon Fracture",
                "content": """The **commonest failure** of an all-ceramic crown *(TP2 p603-604)*. It lies in the **labiogingival** area, because stress concentrates there.

**Seen with**

1. **Edge-to-edge** occlusion
2. Opposing teeth touching the **cervical fifth** of the lingual surface
3. **Short crowns**
4. **Overshortened** preparations"""
            },
            {
                "title": "5. Armamentarium",
                "content": """**TPR** *(p2023-2024)*: handpiece; **flat-end tapered diamond**; **No. 6 round bur**; small wheel diamond; flat-end tapering fissure bur; **end-cutting diamond**; **binangle chisel**; **2 mm** baseplate wax.

**TP2** *(p604)*: handpiece; flat-end tapered diamond; small wheel; H158-012 radial fissure bur; RS-1 binangle chisel."""
            },
            {
                "title": "6. Steps 1 & 2: Incisal & Labial Reduction",
                "content": """### Incisal: 2 mm, flat-end tapering diamond

1. Depth cuts at **mid-incisal** and near each **proximal** surface, perpendicular to the **loading** direction *(TPR p2024)*.
2. Remove the islands at the same angle. TP2 *(p604)*: perpendicular to the **incisal half of the labial** plane.

### Labial: 1.5 mm, flat-end tapering diamond *(TPR p2026)*

1. Depth cuts **1.2 mm** deep, with the **entire** diamond sunk. Finishing brings it to **1.5 mm**.
2. **Two planes:** gingival half along the long axis, incisal half along the labial contour.
3. TP2 *(p604)*: **three** grooves parallel to the **gingival third**, **two** parallel to the **incisal two-thirds**, to a depth of **1.2-1.4 mm**.
4. Remove the islands and extend to the **facioproximal line angle**. TP2 carries the cut round the line angle, fading on the lingual part of the proximal surface.
5. The end of the diamond forms the **shoulder** and its sides cut the wall.
6. Follow the gingival contour and spare the **papilla**. Margin **supragingival or equigingival**."""
            },
            {
                "title": "7. Steps 3 & 4: Lingual & Proximal Reduction",
                "content": """| Part | Depth *(TPR p2029-2032)* | Rotary | Points |
| :--- | :--- | :--- | :--- |
| **Lingual axial** | **1.5 mm** | Flat-end tapering diamond | Parallel to the path; **3-5 degrees** with the cervical labial wall; **shoulder**, because ceramic covers it |
| **Lingual fossa** | **1.5 mm** | **No. 6 round** bur (1.8 mm), then wheel or football diamond | Pot holes about **1 mm** deep; check with **2 mm wax** |
| **Proximal** | **1.5 mm** | **Long needle**, then flat-end tapering diamond | Vertical sawing; shoulder joins the labial and lingual parts |

**TP2** *(p604)*

* Do not over-reduce where the cingulum meets the lingual wall; a **short wall loses retention**.
* The lingual wall is parallel to the **gingival part of the labial** wall.
* The proximal shoulder is at least **1.0 mm** wide and **uniform**. There is **no wing**."""
            },
            {
                "title": "8. Step 5: Finishing & Alternative Line",
                "content": """* **Axial:** flat-end tapering fissure bur. **Shoulder:** end-cutting diamond *(TPR p2032)*.
* The shoulder is turned into a **radial shoulder** during finishing *(TPR p2029)*, with an RS-1 binangle chisel *(TP2 p605)*.
* Leave **no undercut** where the wall meets the shoulder *(TP2 p605)*.

**Heavy chamfer instead** *(TPR p2032)*: use a **3 mm** round-end tapering diamond for axial reduction. Finish with a fine chamfer or torpedo bur."""
            },
            {
                "title": "9. Summary Chart Values (TP2)",
                "content": """These values are for the first depth cuts and the final space *(TP2 p621)*. They are smaller than the values in the TPR text.

| Step | Criterion |
| :--- | :--- |
| **Incisal grooves** | About **1.3 mm**; perpendicular to the long axis of the opposing tooth |
| **Incisal clearance** | **1.5 mm**; check in excursions |
| **Facial grooves; reduction** | **0.8 mm**; **1.2 mm** in two planes |
| **Lingual grooves** | **0.8 mm**; make a **concave** shape, no convexity |
| **Cingulum** | **1 mm**, parallel to the cervical part of the facial wall |
| **Shoulder** | Rounded, **1 mm** wide, **90 degree** cavosurface; no "peaks and valleys" |
| **Finishing** | Smooth; no unsupported enamel |"""
            },
            {
                "title": "10. Features & Functions",
                "content": """| Feature *(TP2 p605)* | Function |
| :--- | :--- |
| **Axial reduction** | Structural durability, resistance, retention |
| **Rounded angles** | Structural durability |
| **Concave cingulum reduction** | Structural durability |
| **Radial shoulder** | Periodontal preservation, resistance, structural durability, marginal integrity |
| **Vertical lingual wall** | Retention, resistance |"""
            },
            {
                "title": "11. High-Yield Viva Pearls & Rapid Review",
                "content": """* **2 incisal, 1.5 everywhere else** *(TPR)*.
* **No. 6 round bur:** 1.8 mm. **No. 2:** 1 mm.
* **Shoulder all round**, rounded inside. No wing.
* **3 mm** round-end diamond for a heavy chamfer.
* **Half-moon fracture:** labiogingival.
* **Bruxer:** do not give it."""
            },
            {
                "title": "12. Must-Draw Diagram: All-Ceramic Preparation",
                "content": """Draw a maxillary central incisor in labiolingual section with 2 mm incisal and 1.5 mm labial and lingual reduction, and a rounded shoulder on both sides. Add a labial view with a half-moon fracture line. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Metal-Ceramic vs All-Ceramic Preparation of a Central Incisor (TPR p1990-2035)",
                "headers": ["Point", "Metal-ceramic (facing)", "All-ceramic"],
                "rows": [
                    ["Incisal", "2 mm", "2 mm"],
                    ["Labial", "1.2-1.5 mm", "1.5 mm"],
                    ["Lingual axial", "0.3-0.5 mm", "1.5 mm"],
                    ["Lingual fossa", "0.8-1 mm, No. 2 round bur", "1.5 mm, No. 6 round bur"],
                    ["Finish line", "Labial shoulder, lingual chamfer", "Shoulder all round, made radial"],
                    ["Wing", "Present", "Absent"],
                    ["Wax", "1 mm", "2 mm"]
                ]
            }
        ],
        "must_draw": "Maxillary central incisor in section for an all-ceramic crown with shoulder all round, and the site of half-moon fracture.",
        "viva_questions": [
            "What is the main advantage of an all-ceramic crown? (Answer: Unsurpassed aesthetics [TP2 p621].)",
            "Give three contraindications. (Answer: Bruxism, thin teeth and high caries index [TP2 p621].)",
            "What is the commonest failure? (Answer: Half-moon fracture [TP2 p603].)",
            "Where does it occur, and why? (Answer: In the labiogingival area, because of stress concentration [TP2 p604].)",
            "Name two causes of half-moon fracture. (Answer: Edge-to-edge occlusion and an overshortened preparation [TP2 p603].)",
            "How much incisal reduction is done? (Answer: 2 mm [TPR p2024; TP2 p604].)",
            "How much labial reduction is done? (Answer: 1.5 mm [TPR p2026]; 1.2-1.4 mm in TP2 [p604].)",
            "How many labial depth grooves does TP2 give? (Answer: Three gingival and two incisal [TP2 p604].)",
            "What is the lingual finish line, and why? (Answer: Shoulder, because ceramic covers the lingual surface [TPR p2029].)",
            "What is the diameter of a No. 6 round bur? (Answer: 1.8 mm [TPR p2030].)",
            "Which wax checks the lingual clearance? (Answer: 2 mm baseplate wax [TPR p2030].)",
            "How wide should the shoulder be? (Answer: At least 1.0 mm and uniform [TP2 p604].)",
            "Which other finish line can be used? (Answer: Heavy chamfer, made with a 3 mm round-end tapering diamond [TPR p2032].)",
            "Why must the lingual wall not be short? (Answer: It gives retention and resistance [TP2 p604-605].)",
            "Is there a wing in this preparation? (Answer: No, the shoulder continues all round [TP2 p604].)",
            "Why are the angles rounded? (Answer: For structural durability of the ceramic [TP2 p605].)"
        ]
    },
    {
        "id": "fpd_ch35_partial_veneer_posterior",
        "title": "Tooth Preparation IX: Partial Veneer Crown & Three-Quarter Preparation of a Maxillary Premolar",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "13 min read",
        "key_points": [
            "Restores all but one coronal surface, usually not the facial surface (TPR p2036).",
            "Main gain: conserves tooth and gingiva. Main loss: less retention (TPR p2036-2037; TP2 p605).",
            "Order: occlusal, lingual, proximal, groove, flare, offset, buccal bevel (TPR p2038-2039).",
            "Only 0.5 mm is removed at the occlusobuccal line angle, to hide metal (TPR p2039; TP2 p605).",
            "Proximal grooves: 1 mm wide, in the facial half, parallel to the path of insertion (TPR p2046).",
            "Cut the harder groove first: distal of molars, mesial of premolars (TPR p2046; TP2 p607).",
            "Flare: flat plane made with a flame diamond; ends at 90 degrees to the uncut tooth (TPR p2049).",
            "Offset: 1 mm ledge, inverted V, joins the grooves and gives a staple of metal (TPR p2051; TP2 p608)."
        ],
        "clinical_pearl": "Grooves replace the missing buccal wall. Their lingual walls are what hold the crown, so make those walls definite and keep both grooves parallel.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164-3166; not a past university paper):

* **Essay:** Explain the indication, contraindication steps to be followed in tooth preparation of partial veneer crown.
* **Essay:** Discuss in detail about partial veneer crown. Mention their advantages, disadvantages over other types of retainers.
* **Short Notes:** Partial veneer restorations; Partial veneer crown; Axioproximal groove; Proximal grooves in partial veneer crown; Occlusal offset.

The comparison with full veneer crowns is in the next topic.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define partial veneer crown; (2) Three-quarter versus four-fifth crown; (3) Purpose of a flare; (4) Which groove is cut first? (5) Width of the buccal bevel."""
            },
            {
                "title": "2. Definition & Names",
                "content": """> **Partial veneer crown:** "A restoration that restores all but one coronal surface of a tooth or dental implant abutment, usually not covering the facial surface (GPT8)." *(TPR Reference, p2036)*

* **Three-quarter crown:** the traditional name, from **anterior** teeth. Three of four surfaces are prepared; the incisal edge was not counted.
* **Four-fifth crown:** the correct name for **posterior** teeth, as the occlusal surface is also prepared.
* Usually **cast metal**. **Gold alloy** is preferred because it can be **burnished**.
* A single restoration or an FPD **retainer** *(TPR p2036)*."""
            },
            {
                "title": "3. Advantages & Disadvantages",
                "content": """| Advantages | Disadvantages |
| :--- | :--- |
| **Conserves** tooth *(both)* | **Less retention** than a full veneer *(both)* |
| Margins easy to **finish and clean** *(both)* | Some **metal shows**; hiding it needs skill *(TPR p2037)* |
| **Better gingival health**, as there is little contact *(both)* | May not be **rigid** enough as a retainer *(TPR)* |
| Cement **escapes** easily, so it **seats fully** *(both)*. A full crown acts like a **hydraulic cylinder** *(TP2 p605)* | Preparation is **more complicated** *(TPR)* |
| Seating and fit are easy to **verify** *(both)* | **Limited** change of the path of withdrawal *(TP2 p619)* |
| **Electric pulp test** on the uncovered enamel *(both)* | |

*(TPR p2036-2037; TP2 p605, p619)*"""
            },
            {
                "title": "4. Indications & Contraindications",
                "content": """| Indications | Contraindications |
| :--- | :--- |
| **Intact or little restored** crown *(TPR p2037)*; healthy abutment *(TP2 p605)* | **Short** clinical crown *(both)* |
| **Normal** crown form | **Bulbous or thin** teeth *(TP2 p619)* |
| **Average or greater** crown length *(both)* | **Extensively damaged** tooth *(both)* |
| **Facial surface** sound and worth keeping *(both)* | **Endodontically treated** tooth *(TPR p2038)* |
| **Short-span** FPD *(both)*; **resin-bonded** FPD *(TPR)* | **Long-span** FPD *(TPR)* |
| **Average or lower** occlusal force *(TPR)* | **Poorly aligned** abutments *(both)* |
| Tooth axis agrees with the **FPD path** *(TP2 p619)* | Active **caries or periodontal** disease *(TPR)*; high caries index *(TP2)* |

*(TPR p2037-2038; TP2 p619)*"""
            },
            {
                "title": "5. Steps 1 to 3: Occlusal, Lingual & Proximal Reduction",
                "content": """**Instruments** *(TPR p2038)*: round-end tapering diamond, short needle, fine chamfer or torpedo diamond, flat-end tapering fissure bur, flame diamond and bur, **enamel hatchet**. TP2 *(p605)* adds torpedo diamond and Nos. **169L** and **171L** burs.

### 1. Occlusal: 1 mm buccal, 1.5 mm palatal *(TPR p2039)*

* Depth cuts along the anatomic contour, falling to **0.5 mm at the occlusobuccal line angle** *(both)*.
* **Functional cusp bevel** on the **palatal** cusp: 45 degrees, 1.5 mm. TP2 *(p606)*: **three to five** grooves, 1.5 mm deep at the cusp tip and fading at the base, from **central groove mesially to central groove distally**.
* Check clearance with **1.5 mm wax** *(TPR p2042)*.

### 2. Lingual: 0.8-1 mm, 0.3-0.5 mm cervically *(TPR p2042)*

* Grooves in the **centre** and at the **linguoproximal line angles**, parallel to the long axis. Carry the cut into the embrasure with a **chamfer**.
* Do not **overincline** the lingual wall *(TP2 p606)*.

### 3. Proximal: 0.8-1 mm, 0.3-0.5 mm cervically *(TPR p2044)*

* Break the contact with a **needle diamond**, then use the round-end diamond. TP2 *(p606)*: a **flame** diamond if there is little space; **needle diamond or enamel hatchet** for the facial part.
* The **gingivofacial angle** must not be **underextended**, or the restoration fails *(both)*."""
            },
            {
                "title": "6. Step 4: Proximal (Axioproximal) Grooves",
                "content": """**Function:** a **definite lingual wall** that resists **lingual displacement** *(TPR p2046)*; more retention *(TP2 p606)*.

| Point | TPR *(p2046)* | TP2 *(p606-607)* |
| :--- | :--- | :--- |
| **Site** | Facial half of the crown, mesial and distal | As far **facial** as possible without undermining the enamel |
| **Direction** | Parallel to the path of insertion | Same; parallel to the long axis |
| **Width; depth** | **1 mm** wide; **0.3-0.5 mm** deep cervically | Template **1 mm** deep |
| **Ends** | At the start of the chamfer | **0.5 mm** occlusal to the finish line |
| **Rotary** | 1 mm flat-end tapering fissure bur | No. 171L or 169L |

TPR also names a flat-end tapering **diamond** with a **0.8 mm** tip for this cut *(p2046)*.

**Steps** *(both)*

1. **Draw** the outline with a sharp pencil.
2. Cut a **1 mm template**.
3. Extend to **half** the length; check alignment.
4. Extend to **full** length.
5. For the second groove, hold a **bur in the first groove with wax** as a guide.

**Order:** the **difficult or important** groove first: **distal of molars, mesial of premolars**. An error can then be matched by the accessible groove."""
            },
            {
                "title": "7. Step 5: Facial Flare",
                "content": """* The **facial wall of the groove** is cut in a **flat plane** to meet the labial surface *(TPR p2049)*.
* Use a **flame diamond**, short **crisp strokes**, moving **outward from the groove**; finish with a flame bur *(both)*. Outward strokes prevent **overextension** *(TP2 p607)*.
* Where the extension is critical for aesthetics, use an **enamel chisel** *(both)*.

**Purpose** *(TPR p2049)*

1. **Smooths** the facial wall of the groove.
2. Removes the **enamel lip** touching the neighbour.
3. Makes the margin meet the uncut tooth at **90 degrees**."""
            },
            {
                "title": "8. Steps 6 & 7: Occlusal Offset, Buccal Bevel & Finishing",
                "content": """### Occlusal offset *(TPR p2050-2051; TP2 p607-608)*

* A **1 mm ledge** on the **lingual incline of the facial cusp**. Shape: **inverted V**.
* **Joins the two grooves**, at an even distance from the facial finish line. At **90 degrees** to the lingual surface.
* Depth **0.3-0.5 mm** lingually, fading facially.
* **Rotary:** 1 mm flat-end tapering fissure bur; No. 171L.
* **Function:** bulk of metal that prevents distortion: **structural durability**. The metal forms a truss, a **reinforcing staple** *(TP2)*.
* **Round** the angle between its upright wall and the cusp slope *(TP2)*.

### Buccal bevel *(TPR p2053; TP2 p608)*

* **0.5 mm** wide on the bucco-occlusal finish line, **perpendicular to the path of insertion**.
* Passes over the mesial and distal corners and **blends into the flares**.
* **Rotary:** flame diamond *(TPR)*; No. 170 bur, or flame diamond and No. 171L *(TP2)*.

### Finishing *(TPR p2053)*

Axial: fine chamfer diamond or torpedo bur. Occlusal: flat-end tapering fissure bur. Offset: end-cutting diamond."""
            },
            {
                "title": "9. Features, Functions & Criteria (TP2)",
                "content": """| Feature *(TP2 p608)* | Function |
| :--- | :--- |
| Planar occlusal reduction, offset, functional cusp bevel | Structural durability |
| Axial reduction, proximal groove | Structural durability, retention, resistance |
| Chamfer | Periodontal preservation, marginal integrity |
| Proximal flare, buccal bevel | Marginal integrity |

**Criteria** *(TP2 p619)*

* Occlusal depth grooves: **0.8 mm** on noncentric and **1.3 mm** on centric cusps. Final clearance: **1 and 1.5 mm**.
* Chamfer **0.5 mm**, never more than half the diamond.
* Groove: a **probe** meets distinct resistance to **lingual** movement; **90 degrees** between the axial wall and the buccal or lingual wall of the groove.
* **Bevel, upper teeth:** just past the cusp tip, but inside its curve. **Lower teeth:** at least **1 mm** clearance for gold at centric stops.
* Round all sharp internal angles and grooves."""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Order:** occlusal, lingual, proximal, groove, flare, offset, bevel.
* **1 mm** groove, **1 mm** offset, **0.5 mm** bevel.
* **First groove:** the one you cannot see well or must not show.
* **Pencil, template, half, full.**
* **Flare = flame. Offset = fissure bur.**
* **Full crown** = hydraulic cylinder; partial crown lets cement out."""
            },
            {
                "title": "11. Must-Draw Diagram: Features of the Preparation",
                "content": """Draw a prepared maxillary premolar in proximal view and occlusal view. Label the functional cusp bevel, lingual chamfer, proximal groove, flare, inverted V offset and buccal bevel. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Groove vs Offset vs Flare vs Bevel (TPR p2046-2053, p2100)",
                "headers": ["Feature", "Form", "Instrument", "Function"],
                "rows": [
                    ["Proximal groove", "1 mm wide channel", "Flat-end tapering fissure bur", "Retention, resistance, durability"],
                    ["Flare", "Flat plane", "Flame diamond and bur", "Marginal integrity"],
                    ["Offset", "1 mm ledge, inverted V", "Flat-end tapering fissure bur", "Structural durability"],
                    ["Buccal bevel", "0.5 mm bevel", "Flame diamond", "Marginal integrity"]
                ]
            }
        ],
        "must_draw": "Maxillary premolar three-quarter preparation in proximal and occlusal views with groove, flare, offset and bevels labelled.",
        "viva_questions": [
            "Define partial veneer crown. (Answer: A restoration that restores all but one coronal surface of a tooth or dental implant abutment, usually not covering the facial surface, GPT8 [TPR p2036].)",
            "Why is a posterior one called a four-fifth crown? (Answer: A definite occlusal surface is also prepared [TPR p2036].)",
            "Which alloy is preferred, and why? (Answer: Gold, as it can be burnished [TPR p2036].)",
            "Give three advantages. (Answer: Conserves tooth, better periodontal response and pulp testing is possible [TPR p2036-2037].)",
            "Why does a partial veneer crown seat completely? (Answer: Excess cement can escape at the open margin [TPR p2036]; a full crown acts like a hydraulic cylinder [TP2 p605].)",
            "Give three contraindications. (Answer: Short crown, extensive damage and long-span FPD [TPR p2037-2038].)",
            "What is the depth at the occlusobuccal line angle, and why? (Answer: 0.5 mm, to reduce display of metal [TPR p2039].)",
            "On which cusp is the functional cusp bevel in an upper premolar? (Answer: Palatal [TPR p2042].)",
            "What happens if the gingivofacial angle is underextended? (Answer: The restoration may fail [TPR p2044; TP2 p606].)",
            "What is the function of a proximal groove? (Answer: Its definite lingual wall resists lingual displacement [TPR p2046].)",
            "Which groove is cut first in a premolar? (Answer: Mesial, because it is critical for aesthetics [TPR p2046; TP2 p607].)",
            "Which is cut first in a molar? (Answer: Distal, because it is hard to reach [TPR p2046; TP2 p607].)",
            "How is the second groove kept parallel? (Answer: A bur is held in the first groove with wax as a guide [TPR p2046; TP2 p607].)",
            "Give the purposes of a flare. (Answer: Smooths the groove wall, removes the enamel lip and gives a 90 degree margin [TPR p2049].)",
            "Where is the occlusal offset placed? (Answer: On the lingual incline of the facial cusp, joining the grooves [TPR p2051].)",
            "What is the function of the offset? (Answer: Bulk of metal that prevents distortion [TPR p2051].)",
            "Give the width and direction of the buccal bevel. (Answer: 0.5 mm, perpendicular to the path of insertion [TPR p2053].)",
            "How is a groove tested? (Answer: A probe meets distinct resistance to lingual displacement [TP2 p619].)"
        ]
    },
    {
        "id": "fpd_ch35_partial_veneer_modifications",
        "title": "Tooth Preparation X: Modified Partial Veneer Crowns & Comparison With Full Veneer",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "9 min read",
        "key_points": [
            "Proximal boxes: used when the proximal surface is damaged or more retention is needed (TPR p2055).",
            "Lower three-quarter crown covers the buccal cusps, because they are functional (TPR p2055-2056).",
            "Reverse three-quarter: leaves the lingual surface; for a severe lingual tilt (TPR p2056; TP2 p609).",
            "Seven-eighths: leaves only the mesiobuccal part; best retention of the group (TPR p2057-2058).",
            "Proximal half crown: leaves the distal surface; for a mesially tilted lower molar (TPR p2060; TP2 p609).",
            "Proximal half crown needs excellent hygiene and a caries-free distal surface (TPR p2060; TP2 p609).",
            "Removal force: complete crown 1080; seven-eighths with grooves 507 (TPR p1947)."
        ],
        "clinical_pearl": "Ask which surface is worth keeping. Buccal: standard. Lingual: reverse. Mesiobuccal: seven-eighths. Distal: proximal half.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164-3166; not a past university paper):

* **Short Notes:** Comparison between full veneer and partial veneer crown; Types of partial crowns.
* This topic also completes the essay on partial veneer crowns and their advantages and disadvantages **over other types of retainers**.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Seven-eighths crown; Reverse three-quarter crown; Proximal half crown.
* **Brief Answers (2 Marks each):** (1) When are boxes preferred to grooves? (2) Which surface does a reverse three-quarter crown leave? (3) Function of a countersink; (4) Where are the grooves of a seven-eighths crown? (5) Contraindication of a proximal half crown."""
            },
            {
                "title": "2. Types of Partial Veneer Crowns",
                "content": """| Type | Surface left uncovered | Main use |
| :--- | :--- | :--- |
| **Posterior three-quarter (four-fifth)** | Buccal | Upper posterior teeth |
| **With proximal boxes** | Buccal | Damaged proximal surfaces |
| **Mandibular three-quarter** | Buccal surface **below the occlusal contact** | Lower posterior teeth |
| **Reverse three-quarter** | Lingual | Severe lingual inclination |
| **Seven-eighths** | Mesial half of the buccal surface | Damaged distobuccal area |
| **Proximal half** | Distal | Mesially tilted lower molar |
| **Anterior three-quarter** | Labial | Anterior retainer |
| **Pin-modified; pinledge** | Labial, and one or both proximal surfaces in the pinledge | Aesthetic anterior retainer |

*(TPR p2036-2081; TP2 p605-617)*. The last two rows have their own topics."""
            },
            {
                "title": "3. Proximal Boxes",
                "content": """**Indications** *(TPR p2055)*: **extensively damaged** proximal surfaces, or need for **more retention**. **Not preferred** otherwise, as they are less conservative.

| Point *(TPR p2055)* | Value |
| :--- | :--- |
| **Depth** | 0.5 mm after proximal reduction; total 0.8-1 mm |
| **Width** | 1.3-1.7 mm |
| **Form** | Tapered occlusally, 3-5 degrees |
| **Site** | Facial half of the crown |
| **Direction** | Parallel to the path of insertion |
| **Rotary** | 1 mm flat-end tapering fissure bur |"""
            },
            {
                "title": "4. Mandibular Three-Quarter Crown",
                "content": """**Differences from the upper preparation** *(TPR p2055-2056; TP2 p609)*

1. The **buccal cusps are covered**, because they are **functional**. The occlusal finish line lies on the buccal surface, **gingival to the occlusal contacts**.
2. An **occlusal shoulder** on the **buccal incline of the buccal cusps** joins the grooves. It strengthens the bucco-occlusal margin.
3. **No offset** is needed on the lingual inclines of the buccal cusps."""
            },
            {
                "title": "5. Reverse Three-Quarter Crown",
                "content": """* Leaves the **lingual** surface uncovered; covers the buccal *(both)*.
* **Indication:** retainer on an abutment with **severe lingual inclination**, usually a **mandibular molar** with a sound lingual surface. A full crown here would destroy much more tooth *(TPR p2056; TP2 p609)*.
* **Grooves:** at the **linguoproximal line angles**.
* **Offset:** on the **buccal incline of the lingual cusp**, joining the grooves.
* The lingual cusp is **nonfunctional**, so its axial surface can be left *(TP2 p609)*."""
            },
            {
                "title": "6. Seven-Eighths Crown",
                "content": """* Covers all surfaces **except half of the buccal**, usually the **mesiobuccal cusp** *(TPR p2057)*.
* **Teeth:** mainly **maxillary molars**; also mandibular premolars and molars *(both)*.
* **Indications:** the **distobuccal** area must be covered for **restoration, caries, decalcification or fracture** *(TPR p2057)*. As a retainer in place of a three-quarter crown when the crown is **short** or the span has **more than one pontic** *(TPR p2058)*.
* **Advantages:** much better **retention** than a three-quarter crown *(TPR)*; more **resistance** *(TP2 p609)*. **Good looks**, as the mesiobuccal cusp hides the distobuccal cusp *(both)*. The distobuccal margin is easy to **finish and clean** *(TP2)*.
* **Grooves:** one in the **centre of the facial surface**, one at the **mesial buccoproximal line angle**, joined by an **offset** *(TPR p2058)*.
* **Vertical margin:** slightly **mesial to the middle** of the buccal surface *(TP2 p609)*."""
            },
            {
                "title": "7. Proximal Half Crown",
                "content": """A three-quarter crown **rotated through 90 degrees**; the **distal** surface is left intact *(TP2 p609)*.

* **Indication:** **mesially tilted mandibular molar**.
* **Only if:** **excellent hygiene**, **low caries**, and a **caries-free distal** surface *(both)*.

| Feature | Detail |
| :--- | :--- |
| **Mesial wall** | Parallel to the **mesial abutment** *(both)* |
| **Occlusal reduction** | **1.5 mm** clearance *(TPR p2060)*; ends at the **distal marginal ridge**. **Mesial cusps** need little or none *(both)* |
| **Grooves** | At the **distal end** of the buccal and lingual walls, parallel to the path *(both)* |
| **Offset** | Joins the grooves; strengthens the **disto-occlusal margin** *(TP2 p610)* |
| **Isthmus** | Like an inlay; retention and rigidity *(TPR)* |
| **Countersink** | On the **distal fossa**; resists **mesial displacement** *(TPR)*. TP2 gives this action to the offset |

Its place among other solutions for a tilted molar is in the Chapter 33 topic on tilted abutments."""
            },
            {
                "title": "8. Partial Veneer Against Other Retainers",
                "content": """* **Against a full veneer:** saves tooth, gingiva and aesthetics, but holds less. See the table under **Comparisons**.
* **Against an all-ceramic crown:** far more conservative; all-ceramic is among the **least conservative** preparations *(TP2 p621)*, but shows no metal.
* **Against a pinledge:** covers more tooth and holds better. The pinledge is more conservative and more aesthetic, but resists distortion less *(TPR p2080)*.
* **Within the group** *(TPR p1947)*: grooves raise the removal force from **409 to 471** in the three-quarter crown and from **418 to 507** in the seven-eighths crown."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Lower buccal cusp:** covered, since it is functional.
* **Shoulder** instead of offset: mandibular three-quarter.
* **Lingual tilt:** reverse. **Mesial tilt:** proximal half.
* **More than one pontic:** seven-eighths before three-quarter.
* **Box:** 1.3-1.7 mm wide. **Groove:** 1 mm.
* **Countersink:** stops mesial slipping."""
            },
            {
                "title": "10. Must-Draw Diagram: Surfaces Covered",
                "content": """Draw five occlusal outlines and shade the covered surfaces: three-quarter, reverse three-quarter, seven-eighths, proximal half and full veneer. Mark the grooves as dots. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Full Veneer vs Partial Veneer Crown (TPR p1968-1969, p2036-2038; TP2 p605, p618-619)",
                "headers": ["Point", "Full veneer", "Partial veneer"],
                "rows": [
                    ["Coverage", "All coronal surfaces", "All but one, usually the facial"],
                    ["Tooth removed", "More", "Less"],
                    ["Retention and resistance", "Maximum (1080)", "Less (409-507)"],
                    ["Preparation", "Simpler", "More complicated: grooves, flare, offset"],
                    ["Gingival contact", "All round", "Limited"],
                    ["Seating", "Hydraulic effect of cement", "Cement escapes; easy to verify"],
                    ["Pulp testing", "Difficult", "Possible"],
                    ["Damaged or root-treated tooth", "Indicated", "Contraindicated"],
                    ["Long span, short crown", "Indicated", "Contraindicated"],
                    ["Aesthetics", "Metal shows unless veneered", "Natural facial surface; some metal may show"]
                ]
            },
            {
                "title": "Three-Quarter vs Seven-Eighths vs Reverse vs Proximal Half (TPR p2054-2060; TP2 p609)",
                "headers": ["Point", "Three-quarter", "Seven-eighths", "Reverse", "Proximal half"],
                "rows": [
                    ["Left uncovered", "Buccal", "Mesiobuccal half", "Lingual", "Distal"],
                    ["Grooves", "Mesial and distal", "Mid-buccal and mesial", "Linguoproximal angles", "Distal end of buccal and lingual"],
                    ["Tooth", "Upper premolar, molar", "Upper molar", "Lower molar, lingual tilt", "Lower molar, mesial tilt"]
                ]
            }
        ],
        "must_draw": "Occlusal outlines of three-quarter, reverse three-quarter, seven-eighths, proximal half and full veneer crowns with covered surfaces shaded.",
        "viva_questions": [
            "When are proximal boxes used in place of grooves? (Answer: When proximal surfaces are extensively damaged or more retention is needed [TPR p2055].)",
            "Why are boxes not routine? (Answer: They are less conservative [TPR p2055].)",
            "Give the width of a proximal box. (Answer: 1.3-1.7 mm [TPR p2055].)",
            "Why are the buccal cusps covered in a lower three-quarter crown? (Answer: They are the functional cusps [TPR p2055-2056].)",
            "What replaces the offset in the lower preparation? (Answer: An occlusal shoulder on the buccal incline of the buccal cusps [TPR p2056; TP2 p609].)",
            "Which surface does a reverse three-quarter crown leave? (Answer: Lingual [TPR p2056].)",
            "When is it indicated? (Answer: Abutment with severe lingual inclination [TPR p2056; TP2 p609].)",
            "What is a seven-eighths crown? (Answer: One covering all surfaces except half of the buccal, usually the mesiobuccal cusp [TPR p2057].)",
            "Where are its grooves? (Answer: Centre of the facial surface and mesial buccoproximal line angle [TPR p2058].)",
            "Why is a seven-eighths crown aesthetic? (Answer: The mesiobuccal cusp hides the distobuccal cusp [TPR p2057-2058; TP2 p609].)",
            "When is it chosen over a three-quarter crown? (Answer: Short crown or a span of more than one pontic [TPR p2058].)",
            "What is a proximal half crown? (Answer: A three-quarter crown rotated 90 degrees that leaves the distal surface intact [TP2 p609].)",
            "Give its indication. (Answer: Mesially tilted mandibular molar [TPR p2060].)",
            "What conditions must be met? (Answer: Excellent hygiene, low caries and a sound distal surface [TPR p2060; TP2 p609].)",
            "What does the countersink do? (Answer: It resists mesial displacement [TPR p2060].)",
            "Why do its mesial cusps need little reduction? (Answer: They already lie below the occlusal plane [TPR p2060].)"
        ]
    },
    {
        "id": "fpd_ch35_partial_veneer_anterior",
        "title": "Tooth Preparation XI: Anterior Three-Quarter Crown (Maxillary Canine)",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "11 min read",
        "key_points": [
            "The facial surface is not prepared (TPR p2061).",
            "Path of insertion follows the incisal part of the labial surface, not the long axis (TPR p2061; TP2 p610).",
            "Suits a well-aligned, thick, square tooth without caries and a short span (TP2 p610).",
            "Order: incisal, lingual, proximal, grooves and flare, incisal offset, incisal bevel (TPR p2062-2063).",
            "Incisal reduction 0.7 mm at the linguoincisal junction (TPR p2063; TP2 p612).",
            "Lingual fossa: two planes with a ridge in a canine, one concave plane in an incisor (TPR p2065; TP2 p611).",
            "Break the contact with an enamel hatchet, not the diamond (TPR p2069).",
            "Offset is V-shaped in a canine and straight in an incisor (TPR p2072; TP2 p613)."
        ],
        "clinical_pearl": "Lean the grooves slightly lingually, in line with the incisal two-thirds of the labial surface. They become longer and the metal stays hidden.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3164; not a past university paper):

* **Essay:** Define partial veneer crown. Write in detail step-by-step preparation of maxillary canine to receive 3/4 crown.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Path of insertion of an anterior three-quarter crown; Incisal offset; Avoiding metal display.
* **Brief Answers (2 Marks each):** (1) Depth of incisal reduction; (2) Offset in canine and incisor; (3) What breaks the contact? (4) Use of a contrabevel; (5) Two ways to gain retention with a short lingual wall."""
            },
            {
                "title": "2. Definition, Indications & Contraindications",
                "content": """> **Partial veneer crown:** "A restoration that restores all but one coronal surface of a tooth or dental implant abutment, usually not covering the facial surface (GPT8)." *(TPR Reference, p2036)*

| Indications | Contraindications *(TP2 p620)* |
| :--- | :--- |
| **Short-span** FPD with **caries-free** abutments *(TP2 p610)* | **Short** teeth |
| **Well-aligned, thick, square** tooth with good faciolingual bulk *(TP2 p610)* | **Nonvital** teeth |
| **Average or longer** crown *(TP2 p620)* | **High caries index**; **cervical caries** |
| **Labial surface** intact and supported by sound tooth *(TP2 p620)* | **Extensive** destruction |
| Tooth axis agrees with the **FPD path** *(TP2 p620)* | **Poor alignment**; **bulbous or thin** teeth |

**Main disadvantage:** **metal display** near the incisal edge *(TP2 p610)*. Other merits and demerits are those of partial veneer crowns in general, in the posterior topic."""
            },
            {
                "title": "3. Design: Avoiding Display of Metal",
                "content": """### Path of insertion

* **Parallel to the labial surface:** its incisal **one-third to two-thirds** *(TPR p2061)*; incisal **one-half to two-thirds** *(TP2 p610)*. **Not** the long axis.
* So the grooves lean slightly **lingually**. They become **longer**, and the base lies more **apical and labial** *(TP2 p610)*.

| Error *(TP2 p610)* | Result |
| :--- | :--- |
| Groove tilted **labially** | Labio-incisal corners over-reduced: **metal shows** |
| Base of the groove too far **lingual** | **Short** groove: less retention |

### Proximal extension

* Use **thin diamonds and hand instruments** *(both)*, from the **lingual** side. Large instruments or a labial approach **overextend** *(TP2 p610-611)*.

**Light trick** *(TP2 p613)*: well-finished walls reflect light **downwards**, so the incisal edge looks **dark** and blends with the mouth."""
            },
            {
                "title": "4. Armamentarium",
                "content": """**TPR** *(p2062)*: airotor; round-end tapering diamond; needle diamond; fine chamfer or torpedo diamond; flat-end tapering fissure bur; flame diamond and bur; enamel hatchet.

**TP2** *(p611)*: small wheel diamond; small round diamond; long needle; torpedo diamond and bur; Nos. **169L** and **170L** burs; flame diamond and bur; enamel hatchet."""
            },
            {
                "title": "5. Steps 1 & 2: Incisal & Lingual Reduction",
                "content": """### Incisal: 0.7 mm at the linguoincisal junction *(TPR p2063)*

* Round-end tapering diamond; small wheel in TP2 *(p612)*.
* Follow the edge: **flat** in incisors, **mesial and distal inclines** in canines.
* Taper to **barely break** the labioincisal line angle.

### Lingual fossa: 0.8-1 mm *(TPR p2064-2065)*

* Pot holes with a **No. 2 round** bur (1 mm, fully sunk), then **wheel or football** diamond. TP2 *(p611)*: at least **0.7 mm** clearance.
* **Canine:** two planes with a **slight ridge** incisogingivally. **Incisor:** one smooth **concave** plane *(both)*.
* Do not overcut the **cingulum**: the lingual wall becomes short and retention falls *(both)*.

### Lingual axial: 0.3-0.5 mm *(TPR p2068)*

* Round-end diamond (torpedo in TP2), parallel to the **incisal two-thirds of the labial surface**; **chamfer** to the proximal line angles.
* **Short lingual wall:** add a **shoulder with bevel** or a **cingulum pinhole** *(both)*."""
            },
            {
                "title": "6. Step 3: Proximal Reduction, Grooves & Flare",
                "content": """### Proximal: 0.8-1 mm, 0.3-0.5 mm cervically *(TPR p2069)*

* **Long needle** in a vertical sawing motion up to the contact, from the **lingual**. **Break the contact with an enamel hatchet**, not the diamond.
* Then the round-end diamond gives the **chamfer**. TP2 *(p612)*: a **long tapered** diamond first, so that the torpedo does not **bind** between the teeth.

### Grooves *(TPR p2070-2071)*

* Mesial and distal, in the **facial half**; **1 mm** wide, **0.3-0.5 mm** deep; end at the start of the chamfer. Parallel to the path.
* Method as for posterior teeth: pencil outline, **1 mm template** (No. 170L), then extend in stages. Place as far **labially** as possible without undermining enamel *(TP2 p612)*.
* A **box** may replace a groove in case of proximal **caries or restoration**. Keep it **narrow**: its lingual wall gets **shorter** as it moves lingually *(TP2 p612)*.

### Flare

* Flat plane from the groove to the labial surface; flame diamond, outward crisp strokes *(TPR p2071)*.
* Begin at the **gingival end** with the thin tip *(TP2 p612)*. Use an **enamel chisel** where extension must be minimal *(both)*."""
            },
            {
                "title": "7. Step 4: Incisal Offset (Incisal Groove)",
                "content": """* A **1 mm ledge** on the sloping lingual surface, joining the grooves. **0.3-0.5 mm** deep lingually, fading facially, at **90 degrees** to the lingual surface *(TPR p2072)*.
* **Canine: V shape. Incisor: straight line** *(both)*.
* At an even distance from the incisal edge.
* **Rotary:** flat-end tapering fissure bur *(TPR)*; No. 170L *(TP2 p613)*.
* **Function:** bulk of metal that prevents distortion *(TPR)* and strengthens the **linguoincisal margin** *(TP2)*.
* **Round** the angle between the incisal edge and its upright wall, and smooth where the incisal reduction meets the flares *(TP2 p613)*."""
            },
            {
                "title": "8. Step 5: Incisal Bevel & Finishing",
                "content": """* **0.5 mm** bevel on the labioincisal finish line, with a flame diamond *(TPR p2074)* or No. 170L *(TP2 p613)*.
* **Perpendicular to the path** along the **mesial incline**; blends into the flares *(both)*.
* A **contrabevel** may be placed on the **distal incline** of a canine, **never on incisors** *(TP2 p613)*.

**Finishing** *(TPR p2075)*: axial walls with a fine chamfer diamond or torpedo bur; offset with an end-cutting diamond.

**Criteria** *(TP2 p620)*

* Lingual clearance **1 mm**; metal at the bevel over **0.7 mm**; margin **0.5 mm**.
* Axial cut ends about **0.4 mm lingual** to the contact.
* The lingual wall of the groove meets the proximal wall at **90 degrees**. A cingulum pinhole is **2-3 mm** deep.
* The flare breaks the contact and ends at **90 degrees** with no unsupported enamel."""
            },
            {
                "title": "9. Features & Functions",
                "content": """| Feature *(TP2 p613)* | Function |
| :--- | :--- |
| **Proximal groove** | Structural durability, retention, resistance |
| **Axial reduction** | Structural durability, retention, resistance, periodontal preservation |
| **Lingual reduction; incisal offset** | Structural durability |
| **Chamfer** | Periodontal preservation, marginal integrity |
| **Proximal flare; incisal bevel** | Marginal integrity |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Path:** labial surface, incisal two-thirds.
* **0.7** incisal, **0.8-1** fossa, **0.3-0.5** cervical, **0.5** bevel.
* **Canine:** ridge, V offset, contrabevel allowed. **Incisor:** concave, straight offset, no contrabevel.
* **Hatchet** breaks the contact.
* **Offset and groove:** fissure bur. **Flare and bevel:** flame."""
            },
            {
                "title": "11. Must-Draw Diagram: Lingual View of the Canine",
                "content": """Draw a prepared maxillary canine in lingual view with two lingual planes, grooves, flares, V-shaped incisal offset, bevel and chamfer. Beside it, draw a side view with the path of insertion along the labial surface. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Canine vs Incisor Three-Quarter Preparation (TPR p2063-2072; TP2 p611-613)",
                "headers": ["Point", "Canine", "Incisor"],
                "rows": [
                    ["Incisal reduction", "Mesial and distal inclines", "Flat plane"],
                    ["Lingual fossa", "Two planes with a ridge", "One concave plane"],
                    ["Incisal offset", "V-shaped", "Straight"],
                    ["Contrabevel", "May be placed on the distal incline", "Never"]
                ]
            },
            {
                "title": "Anterior vs Posterior Three-Quarter Crown (TPR p2038-2076)",
                "headers": ["Point", "Anterior", "Posterior"],
                "rows": [
                    ["Path of insertion", "Incisal two-thirds of the labial surface", "Long axis of the tooth"],
                    ["Biting surface", "0.7 mm at the linguoincisal junction", "1 mm and 1.5 mm on cusps"],
                    ["Contact broken with", "Enamel hatchet", "Needle diamond"],
                    ["Offset", "Incisal", "Occlusal"],
                    ["Functional cusp bevel", "Not applicable", "Present"]
                ]
            }
        ],
        "must_draw": "Maxillary canine three-quarter preparation in lingual view with grooves, flare, V offset and bevel; side view with the path of insertion.",
        "viva_questions": [
            "What is the path of insertion of an anterior three-quarter crown? (Answer: Parallel to the incisal one-third to two-thirds of the labial surface, not the long axis [TPR p2061].)",
            "Why are the grooves inclined lingually? (Answer: They become longer, and their base is more apical and labial [TP2 p610].)",
            "What if the grooves are tilted labially? (Answer: The labio-incisal corners are over-reduced and metal shows [TP2 p610].)",
            "What is the main disadvantage of this crown? (Answer: Display of metal near the incisal edge [TP2 p610].)",
            "Which tooth form suits it? (Answer: Well-aligned, thick and square with good faciolingual bulk [TP2 p610].)",
            "How deep is the incisal reduction? (Answer: 0.7 mm at the linguoincisal junction [TPR p2063; TP2 p612].)",
            "How does the lingual fossa of a canine differ from an incisor? (Answer: Two planes with a slight ridge, instead of one concave plane [TPR p2065; TP2 p611].)",
            "Why must the cingulum not be overcut? (Answer: The lingual axial wall is shortened and retention falls [TPR p2065].)",
            "What can be done for a short lingual wall? (Answer: Shoulder with bevel or a cingulum pinhole [TPR p2069; TP2 p612].)",
            "How is the contact broken? (Answer: With an enamel hatchet, not the diamond [TPR p2069].)",
            "Why should a proximal box be narrow? (Answer: A wide box has a short lingual wall and less retention [TP2 p612].)",
            "Where should the flare be started? (Answer: At the gingival end with a thin flame diamond [TP2 p612].)",
            "What is the shape of the incisal offset? (Answer: V in a canine, straight in an incisor [TPR p2072; TP2 p613].)",
            "What does the incisal offset do? (Answer: It gives bulk of metal and strengthens the linguoincisal margin [TPR p2072; TP2 p613].)",
            "How wide is the incisal bevel? (Answer: 0.5 mm [TPR p2074; TP2 p613].)",
            "Where is a contrabevel used? (Answer: On the distal incline of a canine, never on incisors [TP2 p613].)",
            "How does careful finishing hide the edge? (Answer: Light is reflected downwards, so the edge looks dark [TP2 p613].)"
        ]
    },
    {
        "id": "fpd_ch35_pin_pinledge",
        "title": "Tooth Preparation XII: Pin-Modified Three-Quarter Crown & Pinledge Preparations",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Tooth Preparation",
        "reading_time": "15 min read",
        "key_points": [
            "Pinledge: a partial veneer retainer preparation incorporating pinholes to provide retention (TPR p2080).",
            "The labial surface and one or both proximal surfaces are left unprepared (TPR p2080).",
            "Three designs: conventional, with proximal slice, with proximal groove (TPR p2081).",
            "Conventional for a single tooth; the other two are FPD retainers (TPR p2081).",
            "Pinhole: dimple with No. 1/2 round bur, 0.6 mm twist drill, fissure bur, then countersink (TPR p2088-2089).",
            "Pinhole depth: 2 mm in TPR (p2088); 3 mm in TP2 text (p617) and 2-3 mm in its chart (p621).",
            "Three pinholes: two incisal and one cervical (TPR p2087-2089).",
            "More, deeper, wider or serrated pins hold better (TP2 p614)."
        ],
        "clinical_pearl": "Drill the first hole, stand a nylon bristle in it, and line up every other hole with the bristle. Parallelism is the whole preparation.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """The question bank has no separate question on pinledges. It supports the short note on **types of partial crowns** and the essays on partial veneer crowns *(TPR p3164-3166)*.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Define pinledge. Give its indications, contraindications and designs, and describe the conventional preparation on a maxillary central incisor.
* **Short Notes (5 Marks each):** Pin-modified three-quarter crown; Preparation of pinholes; Pinledge with proximal groove.
* **Brief Answers (2 Marks each):** (1) Define pinledge; (2) Depth of a pinhole; (3) Use of a nylon bristle; (4) Two functions of a ledge; (5) Why are two grooves better than a box?"""
            },
            {
                "title": "2. Definition & Names in the Two Books",
                "content": """> **Pinledge:** "Pinledge is a partial veneer retainer preparation incorporating pinholes to provide retention (GPT8)." *(TPR Reference, p2080)*

| Term | TPR | TP2 |
| :--- | :--- | :--- |
| **Pin-modified three-quarter crown** | An ordinary anterior three-quarter crown with **one cingulum pinhole** *(p2076)* | Covers the **lingual and one proximal** surface, with grooves and pins *(p613)* |
| **Pinledge** | Three designs with ledges and pinholes *(p2081)* | Only in a **summary chart** *(p621)* |

TP2's pin-modified crown is almost the same as TPR's **pinledge with proximal groove**. They are merged under "Pinledge as a Retainer" and "Grooves, Ledges, Offsets & Bevels"."""
            },
            {
                "title": "3. Merits, Indications & Contraindications",
                "content": """| Advantages | Disadvantages |
| :--- | :--- |
| **Conservative** *(both)*; short margin *(TP2 p621)* | Less resistance to **distortion** *(TPR p2080)* |
| Good **periodontal** response, supragingival line *(both)* | **Complex**; needs more than average skill *(both)*; alignment is difficult *(TP2)* |
| **Best aesthetics** *(TPR)*; little metal shows *(TP2 p614)* | **Limited** use *(TPR)* |
| Margins easy to finish and clean; adequate retention *(TP2 p621)* | Less retentive than complete coverage *(TP2 p621)* |

**Indications** *(TPR p2080; TP2 p614, p621)*

* **Unrestored** anterior teeth with **low caries**
* To rebuild **anterior guidance**, change the **lingual contour** or alter the occlusion
* Retainer for a **short-span** FPD
* **Splinting** of periodontally weak teeth
* **Lingual abrasion** of incisors and canines

**Contraindications** *(TPR p2081; TP2 p614, p621)*

* Poor hygiene, **high caries**, or a **carious or restored** tooth
* Young adults or small teeth with **large pulps**; **nonvital** teeth
* Need for **high retention**, such as long spans
* **Abnormal form**, **thin** or **malpositioned** teeth; path conflicts with the FPD"""
            },
            {
                "title": "4. Cingulum Pinhole & How to Drill Any Pinhole",
                "content": """**TPR's pin-modified crown** *(p2076-2080)*: one pinhole in the cingulum adds **retention and resistance**. It may be **central or off-centre**; off-centre increases resistance.

1. **Ledge:** half-moon shape, **2 mm** mesiodistally and **1 mm** faciolingually, with a flat-end tapering fissure bur.
2. **Dimple** in its centre with a **No. 1/2 round** bur.
3. **Pilot hole** with a **0.6 mm twist drill**, **1 mm** deep.
4. **Complete** it with a flat-end tapering fissure bur of **0.6 mm** tip.
5. **Countersink** the edge with a **1 mm round** bur.

**TP2 technique** *(p617)*

* **Low-speed contra-angle**, **0.6 mm (0.024 inch)** drill, parallel to the **proximal grooves**.
* **Start** the handpiece before touching the tooth, and **do not stop it** in the hole.
* Depth at least **3.0 mm**. Then use a **nylon bristle** and the groove as guides for the next hole.

**Pins** *(TP2 p614)*

* Retention rises with **number, depth and diameter**; **serrated** pins hold better than smooth.
* Length at least **2.0-3.0 mm**. **Short pins fail**, and the holes then let in **oral fluid and microbes**.

| Pinhole depth | Source |
| :--- | :--- |
| **2 mm** | TPR p2088 |
| **At least 3.0 mm** | TP2 p617 |
| **2-3 mm**, with **0.5 mm** of ledge around it | TP2 p621 |"""
            },
            {
                "title": "5. Conventional Pinledge I: Lingual Reduction",
                "content": """On a **maxillary central incisor**, for a **single** tooth *(TPR p2081-2082)*. **Instruments:** Nos. 1/2 and 2 round burs, small wheel, long needle, fine chamfer diamond, flat-end tapering fissure bur, flame diamond, enamel hatchet, **0.6 mm drill, nylon bristle**.

1. **Lingual fossa, 0.8-1 mm:** sink a **1.4 mm** round bur to **half**. This gives 0.7 mm, and finishing brings it to 0.8-1 mm. Join the cuts with a **small wheel** *(TPR p2083)*. The heading in TPR names a **No. 2** round bur, which elsewhere measures 1 mm *(p2004)*. TP2 *(p621)*: at least **0.7 mm** clearance.
2. **Lingual incisal bevel, 1.5 mm:** with a wheel, parallel to the uncut incisal surface. **Stop lingual** to the edge so that **no metal shows** *(both)*.
3. **Lingual axial:** round-end diamond, **chamfer**, parallel to the path of insertion."""
            },
            {
                "title": "6. Conventional Pinledge II: Ledges, Indentations & Pinholes",
                "content": """| Feature | Site | Dimensions *(TPR p2085-2088)* | Function |
| :--- | :--- | :--- | :--- |
| **Incisal ledge** | From one marginal ridge to the other | **2-2.5 mm** cervical to the incisal edge, or one-fourth of the height; depth 0.3-0.5 mm | **Rigidity**; flat floor for pinholes; positive seating |
| **Cervical ledge** | **Crest of the cingulum** | Centre of the cervical fourth | Same |
| **Two incisal indentations** | As **far apart** as possible | **0.5-1 mm** inside the lingual outline; depth 0.3-0.5 mm | Room for pinholes; stability |
| **One cervical indentation** | **Off-centre** | 0.5-1 mm inside the outline | More resistance |

* Ledges are parallel to the **incisal edge and each other**. Their facial wall is parallel to the **incisal two-thirds of the labial surface**. Maximum width **1 mm** *(TP2 p621)*.
* Walls of the indentations are parallel to the **path**; the floor is level with the ledge. They leave **0.5 mm** of space for metal around the hole *(TP2 p621)*.
* **Rotary** for both: flat-end tapering fissure bur.

**Pinholes** *(TPR p2088-2089)*: drill as under "Cingulum Pinhole". Put a **nylon bristle** in the first hole; drill the second at the **opposite end** of the incisal ledge, and the third in the **cervical ledge**."""
            },
            {
                "title": "7. Pinledge as a Retainer: Slice & Proximal Groove",
                "content": """**With proximal slice** *(TPR p2090-2091)*

* Same as the conventional type, plus a **slice** on the surface **next to the edentulous space**. The other proximal surface is untouched.
* Prepare the **slice first**: flat-end tapering fissure bur, parallel to the path.
* It makes room for the **connector**. Include the **contact area**, but do not reach the **labial surface**.

**With proximal groove** *(TPR p2091-2092; TP2 p613-615)*

* **One or two grooves** replace **one of the incisal pinholes**. Used when **more retention** is needed.
* The path is parallel to both **grooves and pinholes**.
* **Lingual reduction** as before. TP2 *(p614)*: stop the chamfer **lingual to the contact** on the side away from the space. For a **short cingulum**, raise the lingual wall or use a **bevelled shoulder**.
* **Proximal reduction** only next to the space: needle diamond, hatchet for the contact, then chamfer *(TPR p2092)*. Extend **facially** near the labioproximal angle. If it is short, the **connector is small and weak** and access is poor *(TP2 p615)*."""
            },
            {
                "title": "8. Grooves, Ledges, Offsets & Bevels of the Groove Design",
                "content": """| Feature | Details *(TPR p2093-2100; TP2 p615-617)* |
| :--- | :--- |
| **Two proximal grooves** (facial and lingual) | On the surface **next to the space**, parallel to each other. **Main retention**. Two grooves hold better than a **box**, because they have **two lingual walls** *(TP2)*, and are more conservative *(TPR)*. Use a box if there is caries |
| **Third, short groove** | On the **opposite side of the cingulum**. Resistance; **antirotation** *(TP2)*; metal to support the margin |
| **Flares** | On the **facial proximal and the third** groove; flame diamond. Wider **incisally** *(TP2 p616)* |
| **Incisal ledge (countersink)** | In the incisal corner **opposite the grooves**; gingival to the edge, in **dentine**, lingual to the finish line |
| **Cingulum ledge** | Middle of the cingulum. Both ledges are platforms for **pinholes** and give bulk at the pin base |
| **Incisal offset** | Joins the incisal ledge to the **facial groove**; narrow and flat |
| **Lingual offset (trough)** | **V-shaped**; joins the incisal ledge to the **third groove**; supports the linguoproximal margin |
| **Pinholes** | One in each ledge |
| **Bevels** | Junctions of the offsets with the outer surface; flame diamond. **Not too far facially**, or metal shows *(TP2 p617)* |

**Burs in TP2:** No. **170L** for grooves, countersink and offset; small **pilot grooves** first *(p616)*."""
            },
            {
                "title": "9. Features & Functions; Errors",
                "content": """| Feature *(TP2 p617)* | Function |
| :--- | :--- |
| **Axial reduction** | Durability, periodontal preservation, retention, resistance |
| **Proximal grooves** | Durability, retention, resistance |
| **Pinhole and ledge** | Retention, resistance |
| **Lingual reduction, trough, incisal offset** | Structural durability |
| **Chamfer** | Marginal integrity, periodontal preservation |
| **Incisal bevel, flare** | Marginal integrity |

| Error | Result |
| :--- | :--- |
| Short pins | Failure and leakage *(TP2 p614)* |
| Holes not parallel | The casting will not seat *(extra explanation)* |
| Drill stopped in the hole | It may bind or break *(extra explanation)* |
| Rough surfaces | The delicate wax pattern is hard to remove *(TP2 p621)* |
| Bevel carried onto the labial surface | Metal shows *(both)* |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Dimple, pilot, complete, countersink.**
* **Half round, 0.6 drill, 0.6 fissure, 1 mm round.**
* **Conventional:** 2 ledges, 3 indentations, 3 pinholes, no proximal cut.
* **Slice:** connector space. **Groove:** extra retention.
* **2 mm** TPR; **3 mm** TP2.
* **Nylon bristle:** the parallel guide."""
            },
            {
                "title": "11. Must-Draw Diagram: Pinledge",
                "content": """Draw the lingual view of a maxillary central incisor with the incisal and cervical ledges, three indentations and three pinholes. Beside it, draw the groove design with two proximal grooves, third groove, ledges, offsets and two pinholes. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Three Pinledge Designs (TPR p2081-2092)",
                "headers": ["Point", "Conventional", "Proximal slice", "Proximal groove"],
                "rows": [
                    ["Use", "Single restoration", "FPD retainer", "FPD retainer, more retention"],
                    ["Proximal surfaces cut", "None", "One, next to the space", "One, next to the space"],
                    ["Retention", "Three pinholes", "Three pinholes", "Pinholes with one or two grooves"],
                    ["First step", "Lingual reduction", "Slice", "Lingual reduction"]
                ]
            },
            {
                "title": "Two Proximal Grooves vs One Box in Anterior Teeth (TP2 p615; TPR p2094)",
                "headers": ["Point", "Two grooves", "Box"],
                "rows": [
                    ["Lingual walls", "Two; the facial one is long", "One, short"],
                    ["Retention", "Better in TP2; same in TPR", "Less in TP2; same in TPR"],
                    ["Tooth removed", "Less", "More"],
                    ["Use", "Sound tooth", "Proximal caries or restoration"]
                ]
            }
        ],
        "must_draw": "Conventional pinledge in lingual view with two ledges, three indentations and pinholes; groove design with offsets and ledges.",
        "viva_questions": [
            "Define pinledge. (Answer: A partial veneer retainer preparation incorporating pinholes to provide retention, GPT8 [TPR p2080].)",
            "Name the three designs. (Answer: Conventional, with a proximal slice and with a proximal groove [TPR p2081].)",
            "Which design is for a single tooth? (Answer: Conventional [TPR p2081].)",
            "Give three indications of a pinledge. (Answer: Short-span retainer, splinting and lingual abrasion of anterior teeth [TPR p2080].)",
            "Give three contraindications. (Answer: Large pulps, nonvital teeth and long spans [TPR p2081].)",
            "How large is the cingulum ledge? (Answer: 2 mm mesiodistally and 1 mm faciolingually [TPR p2079].)",
            "What is used to position a pinhole? (Answer: A No. 1/2 round bur, to make a dimple [TPR p2079].)",
            "What is the diameter of the twist drill? (Answer: 0.6 mm or 0.024 inch [TPR p2079; TP2 p617].)",
            "How deep is a pinhole? (Answer: 2 mm in TPR [p2088]; at least 3 mm in TP2 [p617].)",
            "Why is a nylon bristle used? (Answer: As a guide to keep the next pinhole parallel [TPR p2089; TP2 p617].)",
            "Where is the incisal ledge placed? (Answer: 2-2.5 mm cervical to the incisal edge [TPR p2085].)",
            "What are ledges for? (Answer: Rigidity and a flat surface for pinholes [TPR p2086].)",
            "What are indentations for? (Answer: Extra space for pinholes and stability of the restoration [TPR p2087].)",
            "What does the proximal slice provide? (Answer: Space for the connector [TPR p2091].)",
            "Why are two grooves better than a box in anterior teeth? (Answer: They have two lingual walls, and the facial one is long [TP2 p615].)",
            "What is the third groove for? (Answer: Resistance and prevention of rotation [TP2 p615; TPR p2094].)",
            "How is retention of pins increased? (Answer: More number, depth or diameter, and serrated pins [TP2 p614].)",
            "Why do short pins fail badly? (Answer: Pinholes become channels for oral fluids and microbes [TP2 p614].)",
            "How should the drill be handled? (Answer: Start it before it touches the tooth and do not stop it in the hole [TP2 p617].)"
        ]
    }
]
