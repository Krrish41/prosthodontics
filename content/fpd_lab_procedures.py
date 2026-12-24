# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 3: Fixed Partial Dentures
Chapter 40: Lab Procedures
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 40, PDF pages 2298-2445
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 33, PDF pages 672-690

Batch F5 Scope, Chapter 40 (10 Essay Topics):

1. Working Casts, Die Materials & Separate Dies (TPR p2301-2310, p2333-2335; TP2 p672, p675)
2. Removable Dies: Dowel Pins, Pindex, Di-Lok (TPR p2310-2333; TP2 p672-675)
3. Inlay Wax, Instruments, Coping & Axial Contours (TPR p2336-2359; TP2 p675-678)
4. Occlusal Waxing, Margins & Pattern Removal (TPR p2359-2370; TP2 p678-681)
5. Anterior Patterns, Wax Cutback & Pontics (TPR p2370-2377; TP2 p681-682)
6. Spruing, Crucible Former, Rings & Liners (TPR p2378-2396; TP2 p682-685)
7. Investing, Burnout & Casting (TPR p2397-2411; TP2 p685-686)
8. Recovery, Finishing, Gold Alloys & Casting Defects (TPR p2412-2425; TP2 p686)
9. Ceramic & Resin Veneering, Metal-Ceramic Bond (TPR p2426-2432; TP2 p689-690)
10. Soldering (TPR p2433-2445; TP2 p686-689)
"""

CHAPTERS = [
    {
        "id": "fpd_ch40_casts_die_materials",
        "title": "Lab Procedures I: Working Casts, Die Materials, Separate Dies & Die Spacer",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "8 min read",
        "key_points": [
            "Seven laboratory steps: casts and dies, wax patterns, spruing, investing, casting, veneering, soldering (TPR p2301).",
            "Working cast: the whole arch. Die: only the prepared tooth (TPR p2302).",
            "Type IV gypsum (die stone) is the most used die material; type V if more expansion is needed (TPR p2303).",
            "Gypsum is weak in abrasion resistance: use hardeners or a resin surface treatment (TPR p2304).",
            "Electroformed dies: silver or copper plated in the impression; silver bath contains toxic cyanide (TPR p2305).",
            "Divestment is both die and investment material; for conventional gold alloys only (TPR p2305).",
            "Separate die: impression poured twice; octagonal handle, about 1 inch (TPR p2306-2307).",
            "Die spacer: 20-40 micrometres, kept about 1 mm away from the finish line (TPR p2333-2334)."
        ],
        "clinical_pearl": "Trim the die below the margin like a natural root. A bulky or hollowed die misleads the technician, and the crown is overcontoured at the gingiva.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169-3170; not a past university paper):

* **Essay:** Define 'die'. Describe any one technique of making separable dies for fixed partial prosthesis. *(definition here; techniques in the next topic)*
* **Short notes:** Die materials; Die spacer; Divestment; Electroformed dies; Foundation restoration.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Requirements of a die; Working cast with separate dies; Accutrac system.
* **Brief Answers (2 Marks each):** (1) Define die; (2) Thickness of die spacer; (3) Shape of the die handle; (4) Two gypsum hardeners; (5) Why is divestment not used for base metal alloys?

**Foundation restoration:** neither book describes it in this chapter. The term appears only in the definition of a cast post and core, "A one-piece foundation restoration for an endodontically treated tooth that comprises a post within the root canal and a core replacing missing coronal structure to form the tooth preparation (GPT8)" *(TPR p2630)*. In short, it is the **core build-up** that restores a broken tooth so that it can be prepared for a crown (extra). It belongs with the restoration of endodontically treated teeth, Chapter 45."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Die:** "The die is a positive reproduction of only the prepared teeth (abutments)." *(TPR Reference, p2302)*

> **Die:** "A die is a positive replica of the individual prepared tooth on which the margins of the wax patterns are finished." *(TP2 Reference, p672)*

> **Die (glossary):** "the positive reproduction of the form of a prepared tooth in any suitable substance." *(TP2 Reference, p792)*

> **Working cast:** "Working cast is a master cast that reproduces the entire arch including the prepared and unprepared teeth, relevant soft tissues and edentulous areas." *(TPR Reference, p2302)*

> **Die spacer:** "An agent applied to a die to provide space for the luting agent in the finished casting (GPT8)." *(TPR Reference, p2333)*

**How they work together** *(TPR p2302)*: the pattern is waxed and its **margins finished on the die**. On the articulated **working cast** the **occlusion, axial contours and interproximal contacts** are checked."""
            },
            {
                "title": "3. Requirements",
                "content": """| Item | Requirements |
| :--- | :--- |
| **Working cast** *(TPR p2302)* | Accurate copy of prepared and unprepared teeth; **no voids** in critical areas; allows proper articulation; records soft tissues and ridges |
| **Die** *(TPR p2302-2303)* | Accurate in size and detail, no voids; copies the **unprepared tooth cervical to the finish line** (guides cervical contour); margins **visible and accessible**; easy to handle |
| **Die system** *(TP2 p672)* | Die easy to **remove and replace** in its original position; **stable** in the cast; easy to mount on the articulator |
| **Die material** *(TPR p2303)* | Accurate; strong and **abrasion resistant**; easy to section and trim; colour **contrasts with the wax**; compatible with the impression material; wettable by wax; compatible with separating agents |"""
            },
            {
                "title": "4. Die Materials",
                "content": """| Material | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Gypsum: type IV (die stone)**; type V for more expansion *(TPR p2303-2304)* | Easy, cheap; works with **all impression materials**; adequate detail and accuracy | **Poor abrasion resistance** |
| **Resins: epoxy, polyurethane** *(TPR p2304)* | High strength and abrasion resistance; good detail | Expensive; **polymerization shrinkage** (less with newer materials and polyurethanes); not compatible with **polysulphides and hydrocolloids** |
| **Electroformed: silver or copper** *(TPR p2305)* | Good abrasion resistance and detail | May distort; slow; special equipment; incompatible with **polyethers** and some silicones; **silver bath contains toxic cyanide** |

**To harden gypsum** *(TPR p2304)*:

* Replace the water with **colloidal silica** or a **soluble resin solution**.
* Treat the surface with **epoxy, acrylic or cyanoacrylate** resin. This may leave a layer that is too thick.

**Choice:** type IV gypsum is the most popular die material for fixed prosthodontics *(TPR p2305)*."""
            },
            {
                "title": "5. Electroformed Dies & Divestment",
                "content": """### Electroformed die *(TPR p2305)*

1. Place the impression in an **electroplating bath**.
2. **Pure silver or copper** is deposited on it.
3. Pour the rest in **type IV gypsum or resin**.

### Divestment *(TPR p2305)*

* A **gypsum-bonded** material used as **both die and investment**, mixed with **colloidal silica**.
* The pattern is made on it, and pattern and cast are invested together in the **same material**.
* **Advantage:** the pattern is **never removed**, so it does not distort.
* **Limit:** not for high-fusing alloys (base metal, metal-ceramic). Only for **conventional gold alloys**."""
            },
            {
                "title": "6. Working Cast With Separate Dies",
                "content": """**Principle:** the impression is **poured twice**. The first pour gives the die, the second gives the full arch cast *(TPR p2306; TP2 p672)*.

1. Dry the impression: **surfactant** for elastomers, **air** for hydrocolloids.
2. Pour die stone in the prepared area and its neighbours, built up about **1 inch (2.5 cm)** for a handle.
3. Set for **1 hour**; remove.
4. Shape the handle: **octagonal**, slightly wider than the preparation, **parallel to the long axis**, about **1 inch** long.
5. Trim below the margin with an **acrylic bur**; finish near the margin with a **scalpel**. The contour below the finish line should look like a **natural root**. Avoid sharp undercuts in the base *(TP2)*.
6. Pour the **full arch working cast** with a base and articulate it.
7. Wax on the die, transfer to the cast for contour, contact and occlusion, and **return to the die** to refine the margins.

| Advantages | Disadvantages |
| :--- | :--- |
| Simple *(both)* | Delicate patterns are hard to transfer and seat *(TPR)* |
| Little trimming of the cast *(TPR)* | **Distortion** of the pattern *(both)* |
| **Gingival tissue stays intact** on the cast and guides the cervical contour *(TPR)* | Proximal margins tend to be **overcontoured** *(TP2)* |"""
            },
            {
                "title": "7. Die Spacer & the Accutrac System",
                "content": """### Die spacer *(TPR p2333-2334)*

* Painted on the die **before waxing** to leave room for cement.
* **20-40 micrometres** is adequate; thickness depends on the **number of coats**.
* Leave a band of about **1 mm next to the finish line** uncoated, for marginal adaptation.
* Its solvent evaporates, so a **thinner** is supplied.

### Accutrac system *(TP2 p675)*

Used only for **laminate veneers**. Two casts are made.

1. The **master cast** is sectioned into dies and used to prepare the coping. The dies are put back and the cast is blocked out with wax.
2. It is duplicated in **addition silicone**. The second, **refractory cast** is poured in a special stone whose expansion makes up for the **shrinkage of porcelain** on firing."""
            },
            {
                "title": "8. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Void in the die | Wrong fit | Surfactant, careful pouring |
| Die hollowed or left bulky below the margin | Wrong axial contour | Root-like trimming |
| Spacer over the margin | Open margin | 1 mm uncoated band |
| Margin scraped while waxing | Short or poor margin | Hardened die, blunt instruments |
| Polyether in a plating bath | Failed electroforming | Use gypsum |

*(compiled from TPR p2302-2334)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Working cast = arch; die = tooth.**
* **Type IV** routinely, **type V** for expansion.
* **Octagonal, 1 inch, 1 hour.**
* **Spacer 20-40 micrometres, 1 mm short.**
* **Silver plating: cyanide.**
* **Divestment: die + investment, gold only.**"""
            },
            {
                "title": "10. Must-Draw Diagram: The Trimmed Die",
                "content": """Draw a die with a prepared crown, a clear finish line, a root-like neck and an octagonal handle one inch long. Show the spacer stopping 1 mm above the margin. Beside it, draw an overcontoured crown on a badly trimmed die. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Separate Die vs Removable Die (TPR p2306-2310; TP2 p672)",
                "headers": ["Point", "Separate die", "Removable die"],
                "rows": [
                    ["Pours", "Impression poured twice", "Die is part of one cast"],
                    ["Pattern transfer", "Die to cast and back", "Stays on the die"],
                    ["Distortion", "More risk", "Less risk"],
                    ["Gingival tissue on the cast", "Intact", "Cut away"],
                    ["Emergence profile", "Easy to judge", "Hard to judge"]
                ]
            },
            {
                "title": "Gypsum vs Resin vs Electroformed Die (TPR p2303-2305)",
                "headers": ["Point", "Gypsum", "Resin", "Electroformed"],
                "rows": [
                    ["Abrasion resistance", "Poor", "High", "Good"],
                    ["Cost and time", "Low", "Expensive", "Slow, equipment"],
                    ["Avoid with", "None", "Polysulphide, hydrocolloid", "Polyether, some silicones"],
                    ["Main worry", "Wear", "Shrinkage", "Cyanide, distortion"]
                ]
            }
        ],
        "must_draw": "Trimmed die with octagonal one-inch handle, root-like neck and spacer ending 1 mm from the finish line; correct and incorrect trimming.",
        "viva_questions": [
            "Define die. (Answer: A positive reproduction of only the prepared teeth [TPR p2302].)",
            "How does a working cast differ from a die? (Answer: It reproduces the entire arch, with unprepared teeth, soft tissues and edentulous areas [TPR p2302].)",
            "List the laboratory steps in making an FPD. (Answer: Casts and dies, wax patterns, spruing, investing, casting, veneering and soldering [TPR p2301].)",
            "Which is the most commonly used die material? (Answer: Type IV gypsum, die stone [TPR p2303].)",
            "When is type V gypsum used? (Answer: When higher expansion is required [TPR p2303].)",
            "What is the main drawback of gypsum dies? (Answer: Poor abrasion resistance [TPR p2304].)",
            "How can it be improved? (Answer: Colloidal silica or resin solution instead of water, or a surface resin treatment [TPR p2304].)",
            "Name two resins used for dies. (Answer: Epoxy resin and polyurethane [TPR p2304].)",
            "What is an electroformed die? (Answer: One in which silver or copper is electroplated in the impression, then backed with type IV gypsum or resin [TPR p2305].)",
            "What is the danger of silver electroplating? (Answer: The bath contains cyanide, which is extremely toxic [TPR p2305].)",
            "What is divestment? (Answer: A gypsum-bonded material used as both die and investment [TPR p2305].)",
            "Why can divestment not be used for base metal alloys? (Answer: It is gypsum-bonded and unsuitable for high-fusing alloys [TPR p2305].)",
            "Describe the handle of a separate die. (Answer: Octagonal, slightly wider than the preparation, parallel to the long axis, about 1 inch long [TPR p2307].)",
            "How long is the die stone left to set? (Answer: 1 hour [TPR p2307].)",
            "Give the main advantage of a working cast with separate dies. (Answer: The gingival tissue on the cast stays intact and guides cervical contour [TPR p2306].)",
            "What thickness of die spacer is adequate? (Answer: About 20 to 40 micrometres [TPR p2334].)",
            "Why is the margin not coated with spacer? (Answer: To allow adequate marginal adaptation; about 1 mm is left uncoated [TPR p2333-2334].)",
            "What is the Accutrac system used for? (Answer: Laminate veneers [TP2 p675].)"
        ]
    },
    {
        "id": "fpd_ch40_removable_dies",
        "title": "Lab Procedures II: Removable (Separable) Dies: Dowel Pins, Pindex & Di-Lok Tray",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "9 min read",
        "key_points": [
            "A removable die is part of the working cast, so the pattern need not leave the die (TPR p2310).",
            "Its drawback: the gingival part is cut away, so the emergence profile is hard to judge (TPR p2310).",
            "Systems: dowel pins and Di-Lok trays (TPR p2310); TP2 lists the Pindex separately (p672).",
            "Prepour: pins are placed in the impression with bobby pins before pouring (TPR p2312-2313).",
            "Postpour: holes are drilled in the set cast and pins are cemented (TPR p2318-2319).",
            "Pindex: a postpour method with a machine that drills parallel holes from below (TPR p2327-2328).",
            "Di-Lok: a sectional tray with grooves holds the sectioned cast; no pins (TPR p2330-2331; TP2 p674).",
            "Saw cuts converge towards the base (TPR p2314)."
        ],
        "clinical_pearl": "A die must go back to exactly the same place every time. Flat sides, two pins, a sleeve or a groove all do one job: they stop it from rotating.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169; not a past university paper):

* **Essay:** Define 'die'. Describe any one technique of making separable dies for fixed partial prosthesis.
* **Short notes:** Die lock trays; Dowel pin; Pindex; Separable die.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Prepour versus postpour technique; Curved dowel pins; Advantages of removable dies.
* **Brief Answers (2 Marks each):** (1) Define dowel pin; (2) Use of a bobby pin; (3) Why is a groove cut in the base of the cast? (4) What fixes the pin in the postpour technique? (5) Purpose of the red light in the Pindex.

The definition of a **die** is in the previous topic."""
            },
            {
                "title": "2. Definition & Classification",
                "content": """> **Dowel pin:** "A metal pin used in stone casts to remove die sections and replace them accurately in the original position (GPT8)." *(TPR Reference, p2310)*

Dowel pins are also called **die pins**.

| Source | Removable die systems |
| :--- | :--- |
| **TPR** *(p2310)* | 1. Dowel pins (prepour; postpour, which includes the **Pindex**); 2. Di-Lok trays |
| **TP2** *(p672)* | 1. Dowel pin (straight, curved); 2. Di-Lok tray; 3. Pindex. The **Accutrac** is listed separately |

**Types of dowel pin** *(TPR p2310-2312)*: flat-sided single; curved; straight double with a common head; two separate parallel; dowel with a plastic or metal **sleeve**. They differ only in how they **prevent rotation**."""
            },
            {
                "title": "3. Removable Dies: For and Against",
                "content": """* **Advantage:** the pattern stays on the die when it goes back to the working cast, so there is **less distortion** *(TPR p2310)*.
* **Disadvantage:** the **gingival portion** of the abutment is destroyed when the die is cut, so the **emergence profile** is difficult to verify *(TPR p2310)*."""
            },
            {
                "title": "4. Prepour Technique",
                "content": """Pins are placed **before** the impression is poured. Any type of pin can be used *(TPR p2312-2314; TP2 p672-673)*.

1. Hold the pin between the arms of a **bobby pin** (or use anaesthetic needles, paper clips or paper matches).
2. Place it **buccolingually** across the impression. The dowel is **centred over the preparation**, along its **long axis**, and **does not touch the impression**. Fix with **sticky wax**.
3. Pour die stone over the **knurled end**, at least **3-4 mm** beyond the gingival margins. Put **paper clips** in other areas to hold the base.
4. After setting, remove the bobby pins. Put a **5 mm ball of soft utility wax** on each dowel tip. Cut a **V-shaped groove** buccolingually from each dowel to guide reseating.
5. Cover the open lingual or palatal space with **baseplate wax** or a paper towel.
6. **Lubricate** around each dowel with Vaseline or separating medium.
7. Pour the **base** in dental stone. After setting, trim until the wax balls show; remove the wax to expose the pin tips.
8. **Saw** on both sides of the prepared tooth, vertically, **converging towards the base**.
9. **Tap** the exposed end with an instrument handle to free the die.

* **Advantage:** simple, no elaborate equipment *(both)*.
* **Disadvantage:** pins may **move while the cast is poured** *(both)*.

**Why vertical cuts are enough** *(TP2 p673)*: the separating medium between the two pours acts as the **horizontal section**. The hole left in the cast guides the pin back."""
            },
            {
                "title": "5. Postpour Technique (Cemented Pin)",
                "content": """Pins are placed **after** the first pour has set *(TPR p2318-2319; TP2 p673)*.

1. Pour the arch; TP2 fills only to the level of the crowns of the teeth.
2. Remove and trim. Leave at least **5 mm** of base beyond the gingival margins *(TPR)*.
3. Drill **parallel holes** in the base with a **fissure bur**, under the centre of the prepared teeth and in other areas.
4. Cement the pins with **cyanoacrylate** or a luting cement such as **zinc phosphate**.
5. Add wax balls and grooves, apply separating medium, **box** and pour the base.
6. Section and remove the die as before.

| Advantages *(TPR p2319)* | Disadvantage *(TPR p2319)* |
| :--- | :--- |
| The final impression is poured **at once**, with no pins in the way | The first pour may **fracture** if it is too thin |
| The removable section is planned on the cast, not in the impression | |"""
            },
            {
                "title": "6. Curved Dowel Pins",
                "content": """As for the straight pin, but the curved pin comes out at the **side of the base**. **Pressing the projecting pin** pops the die out. **Disadvantage:** special equipment *(TP2 p674)*."""
            },
            {
                "title": "7. Pindex System",
                "content": """A **postpour** method in which a **drill press** makes accurately **parallel holes** *(TPR p2327-2328; TP2 p674-675)*.

**Machine:** a **spring-mounted platform** with a slot. Pressing it down starts the drill, which comes up through the slot. A **red light** above points exactly to the drill.

1. Trim the cast. TP2 uses a base of **15 mm**.
2. **Mark** the pin positions on the occlusal surfaces: **two pins for each die**, and one for each edentulous area and each segment of unprepared teeth.
3. Line up the **red dot** with the pencil dot and press the cast down. The hole is made in the **base**, directly below.
4. Cement the pins with **cyanoacrylate**.
5. Place the **sleeves** with their flat sides facing each other.
6. Add the base by **boxing** or with a **base former**.
7. Section the dies, but **not through the base** *(TP2)*. Add die hardener and spacer, and mount.

* **Advantage:** accurate, **parallel** pins *(both)*.
* **Disadvantage:** special equipment *(both)*.

TPR *(p2328)* prints "two pins for each die, each for an edentulous area and the segment containing unprepared teeth". It is read here as one for each of the other segments; check this if your teacher differs."""
            },
            {
                "title": "8. Di-Lok Tray System",
                "content": """A special tray holds a **sectioned cast** in place by **grooves**. No pins are used. The question bank calls it the "die lock tray".

| Step | TPR *(p2330-2331)* | TP2 *(p674)* |
| :--- | :--- | :--- |
| **First pour** | Die stone to **1 inch (2.5 cm)**; the U-shaped cast has an **open lingual area** and is trimmed to fit the tray | Poured to the level of the impression |
| **Second pour** | Tray filled **three-quarters** with stone; cast seated with the cervical lines about **4 mm above** the tray edge | Rim of the tray is placed over the impression, base poured, and the tray base assembled **before the stone sets** |
| **Removal** | Tap the front of the base with a laboratory knife handle | Dismantle the tray |
| **Section** | Saw between the prepared and adjacent teeth | Use the **grooves** on the cast as a guide |
| **Articulation** | By **undercut rails** on the tray | Cast can be mounted |

* **Advantage:** simple *(both)*; can be mounted *(TP2)*.
* **Disadvantage:** the tray is **large**, which makes articulation and handling clumsy *(TPR p2331)*."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Prepour:** bobby pin, before pouring, pins may move.
* **Postpour:** drill, cyanoacrylate, 5 mm base.
* **Pindex:** red light, drill from below, two pins.
* **Di-Lok:** tray, no pins, three-quarters full, 4 mm above.
* **V groove and flat sides** stop rotation.
* **After any method:** trim the die below the margin like a root *(TPR p2333)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Sectioned Cast With Dowel Pin",
                "content": """Draw a cast in cross-section: first pour with the prepared tooth, dowel pin along its long axis, base below, and two saw cuts converging towards the base. Label the V groove, separating medium and exposed pin tip. Add a Di-Lok tray outline. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Prepour vs Postpour vs Pindex vs Di-Lok (TPR p2312-2331; TP2 p672-675)",
                "headers": ["Point", "Prepour", "Postpour", "Pindex", "Di-Lok"],
                "rows": [
                    ["Orientation by", "Bobby pin", "Drilled hole", "Machine-drilled hole", "Grooves of the tray"],
                    ["Fixed with", "Stone", "Cyanoacrylate, zinc phosphate", "Cyanoacrylate", "No pin"],
                    ["Special equipment", "None", "Handpiece, bur", "Pindex machine", "Tray"],
                    ["Advantage", "Simple", "Pour at once", "Parallel pins", "Simple"],
                    ["Disadvantage", "Pins move", "Thin pour breaks", "Cost of equipment", "Bulky"]
                ]
            },
            {
                "title": "Straight vs Curved Dowel Pin (TPR p2310-2314; TP2 p674)",
                "headers": ["Point", "Straight", "Curved"],
                "rows": [
                    ["Tip appears", "Under the base", "At the side of the base"],
                    ["Released by", "Tapping", "Pressing"],
                    ["Special equipment", "No", "Yes"]
                ]
            }
        ],
        "must_draw": "Cross-section of a working cast with dowel pin, groove, two pours and converging saw cuts; Pindex platform with red light and drill; Di-Lok tray.",
        "viva_questions": [
            "Define dowel pin. (Answer: A metal pin used in stone casts to remove die sections and replace them accurately in the original position, GPT8 [TPR p2310].)",
            "What is the main advantage of a removable die? (Answer: The pattern stays on the die during transfer, so it distorts less [TPR p2310].)",
            "What is its main disadvantage? (Answer: The gingival portion is destroyed, so the emergence profile is hard to verify [TPR p2310].)",
            "Name the types of dowel pin. (Answer: Flat-sided single, curved, double with a common head, two separate parallel pins, and sleeved [TPR p2312].)",
            "What does the design of a dowel pin aim to prevent? (Answer: Rotation of the die [TPR p2310].)",
            "What is a bobby pin used for? (Answer: To hold and position the dowel pin across the impression in the prepour technique [TPR p2313].)",
            "How far beyond the gingival margins is the first pour taken in the prepour technique? (Answer: At least 3 to 4 mm [TPR p2313].)",
            "Why is a wax ball put on the pin? (Answer: To expose the tip after the base is poured, so the die can be tapped out [TPR p2313].)",
            "Why is a V-shaped groove cut? (Answer: To help the die reseat completely and accurately [TPR p2313].)",
            "In which direction do the saw cuts converge? (Answer: Towards the base [TPR p2314].)",
            "Why are vertical cuts alone enough? (Answer: The separating medium between the pours acts as the horizontal section [TP2 p673].)",
            "What is the main drawback of the prepour technique? (Answer: The pins may be displaced while pouring [TPR p2314; TP2 p674].)",
            "What cements the pins in the postpour technique? (Answer: Cyanoacrylate or a luting cement such as zinc phosphate [TPR p2319].)",
            "Give two advantages of the postpour technique. (Answer: The impression can be poured immediately and the section is planned on the cast [TPR p2319].)",
            "What does the red light of the Pindex show? (Answer: The point directly above the drill [TPR p2328; TP2 p674].)",
            "How many pins are placed for each die in the Pindex? (Answer: Two [TPR p2328].)",
            "What base thickness does TP2 use with the Pindex? (Answer: 15 mm [TP2 p674].)",
            "How is the die positioned in a Di-Lok tray? (Answer: By the orientation grooves of the tray, without pins [TPR p2330; TP2 p674].)",
            "Give the disadvantage of the Di-Lok tray. (Answer: Its large size makes articulation and handling cumbersome [TPR p2331].)"
        ]
    },
    {
        "id": "fpd_ch40_wax_coping_axial",
        "title": "Lab Procedures III: Inlay Wax, PKT Instruments, Coping & Axial Contours",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "9 min read",
        "key_points": [
            "Direct pattern: in the mouth, type I inlay wax, small restorations. Indirect: on a die, type II inlay wax (TPR p2336; TP2 p676).",
            "Paraffin is 40-60% of inlay wax (TPR p2337).",
            "Flow: type I not above 1% at 37 degrees C; type II not above 1% at 30 degrees C; both 70-90% at 45 degrees C (TPR p2337-2338).",
            "Invest the pattern as soon as it is complete (TPR p2338).",
            "PKT 1 and 2 add wax, 3 burnishes, 4 and 5 carve (TPR p2338-2339).",
            "Melt the previous layer before adding the next, to prevent voids and flow lines (both).",
            "Proximal contact: occlusal third, except maxillary molars, middle third (both).",
            "Below the contact the surface is flat or slightly concave, never convex (both)."
        ],
        "clinical_pearl": "The interdental papilla lives below the contact. A flat or slightly concave surface leaves it room; a convex one pushes food and plaque on to it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169-3170): no question is set on wax patterns.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the fabrication of a wax pattern for a posterior full crown.
* **Short Notes (5 Marks each):** Inlay casting wax; Wax distortion; PKT instruments; Emergence profile.
* **Brief Answers (2 Marks each):** (1) Type of wax for the indirect technique; (2) Main ingredient of inlay wax; (3) Function of gum dammar; (4) Where is the contact of a maxillary molar? (5) Use of die lubricant."""
            },
            {
                "title": "2. Direct vs Indirect Pattern",
                "content": """A wax pattern is essential for any casting made by the **lost wax process** *(TPR p2336)*.

> **Wax pattern (glossary):** "a wax form that is the positive likeness of an object to be fabricated." *(TP2 Reference, p848)*

| Point | Direct | Indirect |
| :--- | :--- | :--- |
| **Made** | On the tooth, in the mouth | On a die |
| **Wax** | **Type I** inlay wax | **Type II** inlay wax |
| **Use** | Small restorations: inlays, posts | **All fixed partial dentures** |
| **Drawbacks or advantages** | Cumbersome, technique sensitive, long chairside time | Better view; margins accessible; less chairside time; standardized; a technician can do it *(TP2)* |

*(TPR p2336; TP2 p676)*"""
            },
            {
                "title": "3. Inlay Wax: Requirements & Composition",
                "content": """**Ideal requirements** *(TPR p2337; TP2 p676)*:

* Softens **uniformly**; flows readily when heated without losing its properties *(TP2)*.
* **Contrasting colour** to the die.
* Does not **flake or chip** when carved.
* **Burns out without residue** *(TPR)*.
* Rigid and dimensionally stable; **no flow at room temperature**.
* **ADA specification No. 4**; melting point slightly lower than type I *(TP2)*.

| Ingredient *(TPR p2337)* | Function |
| :--- | :--- |
| **Paraffin wax (40-60%)** | Main ingredient |
| **Carnauba, ceresin, candelilla** | Reduce flow at mouth temperature |
| **Gum dammar** | Reduces flaking |
| **Synthetic waxes** | Replace carnauba; better working |
| **Dyes** | Colour |"""
            },
            {
                "title": "4. Properties & Distortion",
                "content": """| Temperature *(TPR p2337-2338)* | Flow |
| :--- | :--- |
| **45 degrees C** | Types I and II: **70-90%** |
| **37 degrees C** | Type I: not more than **1%** |
| **30 degrees C** | Type II: not more than **1%** |

* **Low thermal conductivity:** slow, uneven heating and cooling.
* **High coefficient of thermal expansion:** expands and contracts with temperature.

**Wax distortion** *(TPR p2338)*: in bent wax the inner molecules are in **compression** and the outer ones in **tension**. As stress is released, the wax **straightens**.

**To minimize it** *(TPR p2338)*:

1. Add wax in **melted increments** or drops, or by **dipping**.
2. **Remake the margins** just before investing.
3. **Invest as soon as** the pattern is complete."""
            },
            {
                "title": "5. Waxing Instruments",
                "content": """| Instrument *(TPR p2338-2339)* | Use |
| :--- | :--- |
| **PKT No. 1 and No. 2** | Adding wax |
| **PKT No. 3** | Burnishing |
| **PKT No. 4 and No. 5** | Carving |
| **No. 7 wax spatula** | Adding large amounts |
| **Electric waxing unit** | Precise temperature; little carbon build-up |

**PKT** = Dr **Peter K. Thomas**."""
            },
            {
                "title": "6. Step 1: Coping",
                "content": """The coping copies the **retentive features** of the preparation. Wax is usual; heated resin sheet is the other choice *(TPR p2345-2348; TP2 p676)*.

1. Coat the die with **lubricant**.
2. Add wax with a **No. 7 spatula**, or **dip** the die in molten wax.
3. **Melt the previous layer** each time, to avoid **voids and flow lines**.
4. Leave **extra bulk proximally**. TPR: helps removal from the die. TP2: preserves the contacts after finishing and soldering.
5. Trim excess from the margin so that the coping comes off for inspection.

**For metal-ceramic** *(TP2 p676)*: only the coping is waxed and cast, and the contours are built in ceramic. With a facing, metal areas are waxed to full contour and a **sharp cutback** marks the junction. TPR *(p2371)* waxes the full contour first and then cuts back."""
            },
            {
                "title": "7. Step 2: Proximal Contours",
                "content": """**Establish the contact first** *(both)*.

| View | Contact of posterior teeth *(TPR p2349; TP2 p676-677)* | Exception |
| :--- | :--- | :--- |
| **Occlusal** | Maxillary: **facial**. Mandibular: **centre** *(TPR)* | **Maxillary molars: centre**, so facial and lingual embrasures are equal *(TP2)* |
| **Buccal** | **Occlusal third** | **Maxillary first and second molars: middle third** |

| Contact size | Result |
| :--- | :--- |
| Too **narrow** | **Food wedging** |
| Too **wide** | Injury to the **gingiva** |

* **Below the contact: flat or slightly concave** *(both)*. Overcontour hinders flossing *(TPR)*; a convex surface forces food into the sulcus *(TP2)*.

**Note:** the text of TP2 *(p676)* agrees with TPR, but the captions of its Figs 33.13a and b are printed the other way round."""
            },
            {
                "title": "8. Step 2 Continued: Buccal, Lingual & Emergence Profile",
                "content": """| Surface | Height of contour *(TPR p2354; TP2 p678)* |
| :--- | :--- |
| **Buccal, all posteriors** | Cervical third |
| **Lingual, maxillary** | Cervical third |
| **Lingual, mandibular** | **Middle third**; more prominent *(TP2)* |

* Follow the **adjacent and contralateral** teeth.

**Emergence profile**

> "Emergence profile is the contour of a tooth in relation to the gingival tissues or below the height of contour." *(TPR Reference, p2354)*

> "the part of the axial contour that extends from the base of the gingival sulcus past the free margin of the gingiva" *(TP2 Reference, p678, after Stein and Kuwata)*

* It should be **straight or concave** *(TPR)*; a **straight plane** up to the height of contour *(TP2)*.
* Overcontour causes **inflammation and hyperplasia** *(TPR)*, food entrapment *(TP2)*.
* **Fill depressions with wax**; smoothing them away changes the contour. A **smooth** surface matters more than a high polish *(TP2 p678)*."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Type I mouth, type II die.** 37 and 30 degrees, 1%.
* **PKT:** 1-2 add, 3 burnish, 4-5 carve.
* **Maxillary molars are the exception:** contact central and in the middle third.
* **Mandibular lingual is the exception:** height of contour in the middle third.
* **Narrow contact wedges food; wide contact hurts gingiva.**
* **Flat or concave** below the contact."""
            },
            {
                "title": "10. Must-Draw Diagram: Contacts, Heights of Contour & Emergence Profile",
                "content": """Draw a maxillary and a mandibular molar from the side with the height of contour marked. Draw two adjacent crowns with the contact and a flat surface below it. Add a straight line for the emergence profile. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Type I vs Type II Inlay Wax (TPR p2336-2338; TP2 p676)",
                "headers": ["Point", "Type I", "Type II"],
                "rows": [
                    ["Technique", "Direct", "Indirect"],
                    ["Used on", "Tooth", "Die"],
                    ["Flow limit 1% at", "37 degrees C", "30 degrees C"],
                    ["Melting point", "Higher", "Slightly lower (TP2)"],
                    ["Use", "Inlays, posts", "FPD patterns"]
                ]
            },
            {
                "title": "Maxillary vs Mandibular Posterior Contours (TPR p2349-2354)",
                "headers": ["Point", "Maxillary", "Mandibular"],
                "rows": [
                    ["Contact, occlusal view", "Facial; molars central", "Central"],
                    ["Contact, buccal view", "Occlusal third; molars middle", "Occlusal third"],
                    ["Buccal height of contour", "Cervical third", "Cervical third"],
                    ["Lingual height of contour", "Cervical third", "Middle third"]
                ]
            }
        ],
        "must_draw": "Heights of contour of maxillary and mandibular molars; correct, narrow and wide contacts; straight emergence profile.",
        "viva_questions": [
            "Which wax is used for a direct pattern? (Answer: Type I inlay wax [TPR p2336; TP2 p676].)",
            "Which wax is used for an indirect pattern? (Answer: Type II inlay wax [TPR p2336; TP2 p676].)",
            "Why is the indirect technique preferred? (Answer: Better view and margin access, less chairside time and better standardization [TPR p2336].)",
            "What is the main ingredient of inlay wax? (Answer: Paraffin wax, 40 to 60% [TPR p2337].)",
            "What does gum dammar do? (Answer: Reduces flaking [TPR p2337].)",
            "What does carnauba wax do? (Answer: Decreases flow at mouth temperature [TPR p2337].)",
            "Give the flow limits of types I and II. (Answer: Not more than 1% at 37 degrees C for type I and at 30 degrees C for type II [TPR p2337-2338].)",
            "Why does a wax pattern distort? (Answer: Internal compression and tension are released and the wax tends to straighten [TPR p2338].)",
            "How is wax distortion minimized? (Answer: Add melted increments, remake margins before investing, and invest at once [TPR p2338].)",
            "Who designed the PKT instruments? (Answer: Dr Peter K. Thomas [TPR p2338].)",
            "State the use of each PKT instrument. (Answer: 1 and 2 add wax, 3 burnishes, 4 and 5 carve [TPR p2338-2339].)",
            "Why is the previous layer melted before adding wax? (Answer: To avoid voids and flow lines [TPR p2346; TP2 p676].)",
            "Where is the contact of maxillary molars seen from the buccal side? (Answer: In the middle third [TPR p2349; TP2 p676].)",
            "What does a narrow contact cause? (Answer: Wedging of food [TPR p2349; TP2 p677].)",
            "What does a wide contact cause? (Answer: Injury to the gingival tissue [TPR p2349; TP2 p677].)",
            "What is the contour below the contact point? (Answer: Flat or slightly concave [TPR p2349; TP2 p677].)",
            "Where is the lingual height of contour of mandibular posteriors? (Answer: In the middle third [TPR p2354; TP2 p678].)",
            "What is the ideal emergence profile? (Answer: Straight or concave [TPR p2354].)",
            "Who described the emergence profile, according to TP2? (Answer: Stein and Kuwata [TP2 p678].)"
        ]
    },
    {
        "id": "fpd_ch40_occlusal_waxing_margins",
        "title": "Lab Procedures IV: Occlusal Waxing Schemes, Remargination & Removal of the Pattern",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "9 min read",
        "key_points": [
            "Functional cusps: maxillary palatal and mandibular buccal (TPR p2359).",
            "Cusp-marginal ridge: one tooth to two teeth; 95% of adults; E.V. Payne (TPR p2360).",
            "Cusp-fossa: one tooth to one tooth; full mouth reconstruction; P.K. Thomas (TPR p2361).",
            "Order: cusp cones, marginal and cusp ridges, triangular ridges, then pits and grooves (TPR p2361-2364).",
            "Zinc stearate powder shows the contacts (TPR p2364) and stops sticking (TP2 p679).",
            "Remargination: remelt and refill the margin just before investing (TPR p2365).",
            "No sharp instruments near the die margin (both).",
            "Hold the pattern and die with thumb and forefinger of opposite hands and pull (TPR p2369)."
        ],
        "clinical_pearl": "Correct the margin in wax, not in metal. A good margin does not guarantee a good casting, but a poor one guarantees failure (TP2 p680).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169-3170): no question is set on occlusal waxing.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the wax-adding technique for the occlusal surface of a posterior retainer. Compare cusp-fossa and cusp-marginal ridge schemes.
* **Short Notes (5 Marks each):** Cusp-fossa occlusion; Remargination; Marginal discrepancies in a wax pattern.
* **Brief Answers (2 Marks each):** (1) Name the functional cusps; (2) Who devised cusp-fossa waxing? (3) Use of zinc stearate; (4) Effect of an overextended margin; (5) What decides the height of a nonfunctional cusp?"""
            },
            {
                "title": "2. Functional & Nonfunctional Cusps",
                "content": """| Point | Functional | Nonfunctional |
| :--- | :--- | :--- |
| **Which** | **Maxillary palatal, mandibular buccal** | Maxillary buccal, mandibular lingual |
| **Contact** | Opposing fossa or marginal ridge | None |
| **Function** | **Grind** food | Stop food from overflowing; **protect cheek and tongue** |

*(TPR p2359)*"""
            },
            {
                "title": "3. Two Occlusal Schemes",
                "content": """| Point | Cusp-marginal ridge *(TPR p2360)* | Cusp-fossa *(TPR p2361)* |
| :--- | :--- | :--- |
| **Contact** | Functional cusp on the **embrasure** of two teeth | Functional cusp in a **fossa** |
| **Arrangement** | **One tooth to two teeth** | **One tooth to one tooth** |
| **In nature** | **95%** of adults | Rare |
| **Used for** | Most short span replacements | **Full mouth reconstruction**; only when several teeth are replaced |
| **Force** | | **Along the long axis**; **tripod contact**, more stable |
| **Food** | Impaction in lingual embrasures may displace teeth | Less impaction |
| **Waxing by** | **E.V. Payne** | **P.K. Thomas** |

The concepts themselves are in Chapter 34, concepts of occlusion."""
            },
            {
                "title": "4. Where Each Functional Cusp Contacts",
                "content": """**Table 40.1: mandibular buccal cusps on maxillary teeth** *(TPR p2360)*

| Mandibular cusp | Cusp-marginal ridge | Cusp-fossa |
| :--- | :--- | :--- |
| First premolar | Mesial marginal ridge of first premolar | Mesial fossa of first premolar |
| Second premolar | Distal marginal ridge of first premolar and mesial marginal ridge of second premolar | Mesial fossa of second premolar |
| Distobuccal, first molar | Central fossa of first molar | Central fossa of first molar |
| Distal, first molar | Usually nonfunctional | Distal fossa of first molar |
| Mesiobuccal, second molar | Distal marginal ridge of first molar and mesial marginal ridge of second molar | Mesial fossa of second molar |
| Distobuccal, second molar | Central fossa of second molar | Central fossa of second molar |
| Distal, second molar | Usually not present | Usually nonfunctional |

TPR prints no row for the mesiobuccal cusp of the first molar.

**Table 40.2: maxillary lingual cusps on mandibular teeth** *(TPR p2361)*

| Maxillary cusp | Cusp-marginal ridge | Cusp-fossa |
| :--- | :--- | :--- |
| First premolar | Distal fossa of first premolar | Distal fossa of first premolar |
| Second premolar | Distal fossa of second premolar | Distal fossa of second premolar |
| Mesiolingual, first molar | Central fossa of first molar | Central fossa of first molar |
| Distolingual, first molar | Distal marginal ridge of first molar and mesial marginal ridge of second molar | Distal fossa of first molar |
| Mesiolingual, second molar | Central fossa of second molar | Central fossa of second molar |"""
            },
            {
                "title": "5. Step 3: Building the Occlusal Surface",
                "content": """1. **Cusp cones** with **PKT No. 1** *(TPR p2361)*. TP2 uses the tail end of the PKT instrument, and **five cones** for a mandibular molar *(p678)*.
    * **Functional** cusp: place and height come from its **contact with the antagonist**.
    * **Nonfunctional** cusp: from the **curves of Spee and Wilson**, the adjacent teeth and the clearance in excursions.
2. **Marginal and cusp ridges** join the cones, same instrument. Close the articulator; the vertical dimension must not rise. Carve the axial surface with **PKT No. 4** *(TPR p2363)*. Carry the curve of the axial surface up to the cusp tip *(TP2 p678-679)*.
3. TP2 *(p679)*: the surface now looks like a **fish's mouth**.
4. **Triangular ridges**, one per cusp: **apex at the cusp tip, base at the centre** of the tooth. They are **convex** *(TPR p2363)*, to give a **point** of contact and not an area *(TP2 p679)*.
5. Fill the **pits** with **PKT No. 2**. Carve **secondary and supplemental grooves** with **PKT No. 3** *(TPR p2364)*.
6. Dust with **zinc stearate**, close the articulator and check the contacts.

**Check often** by remounting. The restoration must not interfere in any mandibular movement *(TP2 p679)*."""
            },
            {
                "title": "6. Step 4: Remargination",
                "content": """**What:** the margin is refabricated and finished **just before investing** to get the best fit *(TPR p2365)*.

1. Lubricate the die and reseat the pattern.
2. **Remelt** the whole margin with **PKT No. 1**, through to the die. A **depression** forms all round.
3. **Fill** the depression with wax.
4. **Carve** the excess with **PKT No. 4** *(TPR)*. TP2 *(p680)* prefers a **beaver tail burnisher** and finishes to a fine edge.

**No sharp instrument:** it can destroy the margin of the die *(both)*."""
            },
            {
                "title": "7. Marginal Discrepancies",
                "content": """| Discrepancy | Consequence |
| :--- | :--- |
| **Overextended** (overwaxed) | Casting does **not seat** *(TPR)* |
| **Short** | Inadequate **marginal seal** *(both)* |
| **Thick** | **Overcontour** *(TPR)*; poor seal and axial contour *(TP2)* |
| **Rough** (ripples) | **Plaque** *(TPR)*; food entrapment *(TP2)* |
| **Open** | Poorly adapted margin *(TP2)* |

*(TPR p2368; TP2 p681)*. Examine the margin by looking in an **apical direction** *(TP2 Fig. 33.29)*."""
            },
            {
                "title": "8. Steps 5 & 6: Finishing & Removing the Pattern",
                "content": """**Finishing** *(TPR p2368-2369; TP2 p680)*:

* **Occlusal:** cotton pellet in tweezers, dipped in **die lubricant**.
* **Axial:** wet **silk cloth** and liquid detergent *(TPR)*, or a **cotton roll** dipped in lubricant, then buffed with a dry one *(both)*.
* Remove the lubricant afterwards *(TP2)*.

**Removal** *(TPR p2369)*: hold the pattern with the thumb and forefinger of one hand and the die with those of the other. Apply force in **opposite directions**. A piece of **rubber dam** improves the grip."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Payne:** ridge, two teeth, 95%. **Thomas:** fossa, one tooth, full mouth.
* **Cones, ridges, triangles, grooves.**
* **Fish's mouth** comes before the internal inclines.
* **PKT here:** 1 cones and margin, 2 pits, 3 grooves, 4 axial and margin.
* **Overextended does not seat; short does not seal.**
* **Rubber dam** for grip."""
            },
            {
                "title": "10. Must-Draw Diagram: Stages of Occlusal Waxing",
                "content": """Draw four occlusal views of a molar: cones, ridges, triangular ridges, completed surface. Beside them, draw the two schemes: a cusp between two teeth and a cusp in a fossa. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Cusp-Marginal Ridge vs Cusp-Fossa (TPR p2360-2361)",
                "headers": ["Point", "Cusp-marginal ridge", "Cusp-fossa"],
                "rows": [
                    ["Teeth in contact", "One to two", "One to one"],
                    ["Natural dentition", "95% of adults", "Rare"],
                    ["Indication", "Short spans", "Full mouth reconstruction"],
                    ["Food impaction", "Possible", "Less"],
                    ["Devised by", "E.V. Payne", "P.K. Thomas"]
                ]
            },
            {
                "title": "Marginal Discrepancies (TPR p2368; TP2 p681)",
                "headers": ["Margin", "Effect"],
                "rows": [
                    ["Overextended", "Casting does not seat"],
                    ["Short", "Poor seal"],
                    ["Thick", "Overcontour"],
                    ["Rough", "Plaque"],
                    ["Open", "Poor adaptation"]
                ]
            }
        ],
        "must_draw": "Four stages of the occlusal wax-up (cones, ridges, triangular ridges, grooves) and the two occlusal schemes; marginal discrepancies.",
        "viva_questions": [
            "Which are the functional cusps? (Answer: Maxillary palatal and mandibular buccal cusps [TPR p2359].)",
            "What do nonfunctional cusps do? (Answer: Prevent food overflow and protect the cheek and tongue [TPR p2359].)",
            "Which scheme is found in 95% of adults? (Answer: Cusp-marginal ridge [TPR p2360].)",
            "Who devised the cusp-marginal ridge waxing technique? (Answer: E.V. Payne [TPR p2360].)",
            "Who devised the cusp-fossa waxing technique? (Answer: P.K. Thomas [TPR p2361].)",
            "When is cusp-fossa indicated? (Answer: In full mouth reconstruction, when several teeth are replaced [TPR p2361].)",
            "Why is cusp-fossa more stable? (Answer: Tripod contact and force along the long axis [TPR p2361].)",
            "What is the disadvantage of cusp-marginal ridge? (Answer: Food impaction in the lingual embrasures, which may displace teeth [TPR p2360].)",
            "List the steps of occlusal waxing. (Answer: Cusp cones, marginal and cusp ridges, triangular ridges, then pits and grooves [TPR p2361-2364].)",
            "What decides the height of a nonfunctional cusp? (Answer: Curves of Spee and Wilson, adjacent teeth and excursive clearance [TPR p2361].)",
            "How many cones are built for a mandibular molar? (Answer: Five [TP2 p678].)",
            "Where are the apex and base of a triangular ridge? (Answer: Apex at the cusp tip, base at the centre of the tooth [TPR p2363].)",
            "Why should the ridges be convex? (Answer: To give a point of contact instead of an area [TP2 p679].)",
            "Why is zinc stearate used? (Answer: To verify contacts [TPR p2364] and stop wax from sticking to the opposing cast [TP2 p679].)",
            "What is remargination? (Answer: Refabricating and finishing the margin just before investing [TPR p2365].)",
            "Why is a sharp instrument avoided at the margin? (Answer: It may destroy the margin of the die [TPR p2365; TP2 p680].)",
            "What does an overextended margin cause? (Answer: The casting does not seat [TPR p2368].)",
            "What does a short margin cause? (Answer: Inadequate marginal seal [TPR p2368; TP2 p681].)",
            "What improves the grip while removing the pattern? (Answer: A small piece of rubber dam [TPR p2369].)"
        ]
    },
    {
        "id": "fpd_ch40_anterior_cutback_pontic",
        "title": "Lab Procedures V: Anterior Wax Patterns, Wax Cutback & Pontic Patterns",
        "badge": "Short Notes Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "6 min read",
        "key_points": [
            "Incisors need two cones, mesioincisal and distoincisal; canines need a third at the cusp tip (TPR p2370).",
            "Maxillary incisors: even contact in protrusion, none in lateral movement, slightly out of contact in maximum intercuspation (TPR p2371).",
            "Cutback: wax the full contour first, then remove uniform space for ceramic or resin (TPR p2371).",
            "Cutback design depends on ceramic facing, full ceramic coverage or resin facing (TPR p2375).",
            "Resin facing: undercut needed and the incisal edge is not covered (TPR p2375, p2432).",
            "Pontic: retainers are joined with inlay wax; the occlusal surface starts flat (TPR p2376; TP2 p681).",
            "In metal-ceramic pontics, ceramic covers the gingival surface for biocompatibility (TP2 p681).",
            "Cast in one piece, or section with a ribbon saw or 3-0 silk and solder later (TPR p2376)."
        ],
        "clinical_pearl": "Never guess the cutback on a bare coping. Wax the whole tooth first; then every millimetre removed becomes an even layer of supported porcelain.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169-3170): no question is set on these points.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Wax cutback; Wax pattern for a pontic; Wax pattern of an anterior crown.
* **Brief Answers (2 Marks each):** (1) Advantages of a full contour wax pattern; (2) Number of cones for a canine; (3) Instrument for depth grooves; (4) How is a pontic pattern sectioned? (5) Why is ceramic placed on the gingival surface of a pontic?"""
            },
            {
                "title": "2. Anterior Crown or Retainer",
                "content": """Make a **coping** first, as for posterior teeth *(TPR p2370-2371)*.

1. **Cones:** two for an incisor, at the **mesioincisal and distoincisal** angles. A **third**, to the cusp tip, for a canine.
2. **Proximal contour:** add wax between the margin and each cone. **Reseat while the wax is soft**, so that the adjacent teeth push away the excess. Then set the contact and embrasures.
3. **Incisal edge:** a rim of wax between the cones. Its position comes from the **adjacent teeth, arch form and eccentric occlusion**.
4. **Labial surface:** in harmony with the adjacent teeth, arch form and aesthetics.
5. **Lingual surface:** see below."""
            },
            {
                "title": "3. Lingual Surface & Occlusion",
                "content": """| Position of the mandible *(TPR p2371)* | Contact of maxillary incisors |
| :--- | :--- |
| **Protrusion** | **Even** contact with the lower incisors |
| **Lateral movement** | **None** |
| **Maximum intercuspation** | **Slightly out** of contact |

* A lingual **concavity** makes this possible.
* The lingual surface of **mandibular** anteriors is shaped for **plaque control**."""
            },
            {
                "title": "4. Wax Cutback",
                "content": """**What:** a full contour pattern is made, then wax is removed to leave space for **resin or ceramic**. All anterior teeth need a veneer; posterior teeth may *(TPR p2371)*.

**Advantages of a full contour pattern** *(TPR p2371-2372)*:

* Shows the **form of the final restoration**.
* **Cervical areas** are reproduced better.
* The veneer is **better supported**.

**Procedure**

1. **Outline** with a BP blade *(TPR p2375)* or a sharp explorer *(TP2 p682)*.
2. Cut **depth-orientation grooves** with a **discoid carver** *(TPR)*.
3. Remove the wax between the grooves to a **uniform thickness** *(both)*."""
            },
            {
                "title": "5. Designs of Cutback",
                "content": """| Restoration *(TPR p2375, Fig. 40.48)* | Cutback |
| :--- | :--- |
| **Metal with ceramic facing** | Visible (labial or buccal) area only |
| **Metal with complete ceramic coverage** | All surfaces to be covered |
| **Metal with resin facing** | Labial only; **undercut** for retention; **incisal edge stays in metal** |

**All-metal** restorations have **no cutback** *(TP2 p682)*."""
            },
            {
                "title": "6. Pontic Pattern",
                "content": """1. Finish the **retainers** to full contour on the working cast *(TPR p2375)*.
2. Join them with a piece of **softened inlay wax**, like a bridge over the space *(both)*.
3. **Posterior:** make the occlusal surface **flat**, then build it with **wax cones** *(both)*.
4. Shape the **gingival surface** to the pontic design. TP2 *(p681-682)* uses an index of **quick setting plaster** poured under the pontic, trimmed free of the occlusal surface.
5. Contour the axial and proximal surfaces to match the neighbours.
6. **Cut back** if a veneer is planned.

**Metal-ceramic pontic:** the ceramic should cover the **gingival surface** for the best biocompatibility *(TP2 p681)*.

Pontic designs are in Chapter 32."""
            },
            {
                "title": "7. One Piece or Sectioned",
                "content": """| Point | One-piece casting | Cast separately, then soldered |
| :--- | :--- | :--- |
| **How** | Whole pattern is cast | Cut at the connector with a **ribbon saw** or **3-0 silk suture** *(TPR p2376)* |
| **Use** | More popular *(TPR p2433)* | Large castings, in two or three pieces |
| **Fit** | Defects increase with length *(TP2 p686)* | **Better marginal adaptation** *(TPR p2433)* |"""
            },
            {
                "title": "8. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Cutback without full contour | Uneven, unsupported veneer | Wax to full contour first |
| No depth grooves | Uneven space | Discoid carver |
| Resin over the incisal edge | Chipping and wear (extra) | Keep the edge in metal |
| Flat lingual surface | Contact in the wrong movement | Lingual concavity |
| Metal on the tissue side of a metal-ceramic pontic | Poorer tissue response | Cover it with ceramic |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Two cones incisor, three cones canine.**
* **Even, none, out:** protrusion, lateral, intercuspation.
* **Outline, groove, reduce.**
* **Ceramic on the gingival side** of a pontic.
* **Ribbon saw or 3-0 silk.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Three Cutback Designs",
                "content": """Draw three sections of an anterior crown: ceramic facing, complete ceramic coverage and resin facing with an undercut and metal incisal edge. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Cutback for Ceramic vs Resin (TPR p2375, p2432)",
                "headers": ["Point", "Ceramic", "Resin"],
                "rows": [
                    ["Area", "Facing or full coverage", "Labial only"],
                    ["Incisal edge", "May be ceramic", "Metal"],
                    ["Retention", "Chemical bond", "Undercuts, beads, loops"]
                ]
            },
            {
                "title": "Incisor vs Canine vs Molar Cones (TPR p2370; TP2 p678)",
                "headers": ["Tooth", "Cones"],
                "rows": [
                    ["Incisor", "Two, at the incisal angles"],
                    ["Canine", "Three, one at the cusp tip"],
                    ["Mandibular molar", "Five"]
                ]
            }
        ],
        "must_draw": "Three cutback designs in section: ceramic facing, complete ceramic coverage, resin facing with undercut and metal incisal edge; pontic wax bar between retainers.",
        "viva_questions": [
            "How many cones are used for an incisor? (Answer: Two, at the mesioincisal and distoincisal angles [TPR p2370].)",
            "How many for a canine? (Answer: Three; the third extends to the cusp tip [TPR p2370].)",
            "Why is the pattern reseated while the wax is soft? (Answer: So that the adjacent teeth displace the excess wax [TPR p2370].)",
            "What contact should maxillary incisors have in protrusion? (Answer: Even contact with the opposing incisors [TPR p2371].)",
            "And in maximum intercuspation? (Answer: Slightly out of contact [TPR p2371].)",
            "What is wax cutback? (Answer: Removal of wax from a full contour pattern to make space for resin or ceramic [TPR p2371].)",
            "Give three advantages of a full contour pattern. (Answer: Shows final form, reproduces cervical areas better and supports the veneer better [TPR p2371-2372].)",
            "Which instrument makes the depth grooves? (Answer: A discoid carver [TPR p2375].)",
            "What decides the design of the cutback? (Answer: Whether it is ceramic facing, complete ceramic coverage or resin facing [TPR p2375].)",
            "What is special about the cutback for resin? (Answer: It has undercuts and does not cover the incisal edge [TPR p2375].)",
            "How is a pontic pattern started? (Answer: The retainers are joined with a piece of inlay wax [TPR p2376; TP2 p681].)",
            "Why is its occlusal surface made flat first? (Answer: So that the occlusal scheme can be built with wax cones [TPR p2376; TP2 p681].)",
            "How does TP2 shape the gingival surface of the pontic? (Answer: With an index of quick setting plaster [TP2 p681-682].)",
            "What cuts the pattern at the connector? (Answer: A ribbon saw or 3-0 silk suture [TPR p2376].)",
            "Why does ceramic cover the gingival surface of a metal-ceramic pontic? (Answer: For the best biocompatibility [TP2 p681].)"
        ]
    },
    {
        "id": "fpd_ch40_spruing_rings",
        "title": "Lab Procedures VI: Sprue, Crucible Former, Casting Rings & Ring Liners",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "9 min read",
        "key_points": [
            "The sprue is the channel; the sprue former is the pattern that makes it (TPR p2379; TP2 p683).",
            "Three needs: let wax out, let metal in without turbulence, act as a reservoir (both).",
            "Attach at the thickest part, on a nonfunctional cusp, never at a margin or centric contact (TPR p2380).",
            "Diameter: 2.5 mm (10 gauge) for molars, 2 mm (12 gauge) for premolars and partial veneers (both).",
            "Length: 2 to 6 mm. Short gives back pressure porosity; long gives shrinkage porosity (TPR p2384-2385).",
            "Pattern to the end of the ring: 6 mm, so that gases can escape (both).",
            "Liner: cellulose or silica-alumina, wet, 2 mm short of the open end; not asbestos (TPR p2390).",
            "Ringless casting: phosphate-bonded investment and base metal alloys (TPR p2392)."
        ],
        "clinical_pearl": "Metal that freezes first in the sprue cannot feed the crown. That is why the sprue is thicker than the thickest part of the pattern, or has a reservoir close to it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169; not a past university paper):

* **Short notes:** Sprue; Crucible former; Ring liners; Casting rings.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Define sprue. Discuss the materials, requirements and placement of a sprue former.
* **Short Notes (5 Marks each):** Spruing of multiple units; Ringless casting; Reservoir.
* **Brief Answers (2 Marks each):** (1) Diameter of a sprue for a molar; (2) Effect of a long sprue; (3) Why was asbestos replaced? (4) Distance of the pattern from the end of the ring; (5) Use of a vent."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Sprue:** "The channel or hole through which plastic or metal is poured or cast into a gate or reservoir and then into a mould (GPT8)." *(TPR Reference, p2378)*

> **Sprue (second meaning):** "The cast metal or plastic that connects a casting to the residual sprue button" (GPT). *(TP2 Reference, p683)*

> **Sprue former:** "A wax, plastic or metal pattern used to form the channel or channels allowing molten metal to flow into a mould to make a casting (GPT8)." *(TPR Reference, p2378)*

> **Sprue button:** "The material remaining in the reservoir of the mold after a dental casting" (GPT). *(TP2 Reference, p683)*

> **Crucible former:** "The base to which a sprue former is attached while the wax pattern is being invested in refractory investment; a convex rubber, plastic or metal base that forms a concave depression or crucible in the refractory investment (GPT8)." *(TPR Reference, p2388)*

> **Casting ring:** "a metal tube in which a refractory mould is made for casting dental restorations (GPT8)." *(TPR Reference, p2390)*

> **Casting ring:** "The inferior portion of the refractory flask that provides a negative likeness or dimple into which a metal is cast in the refractory investment" (GPT). *(TP2 Reference, p685)*

The two books quote **different** definitions of the casting ring. TPR describes the ring in daily use."""
            },
            {
                "title": "3. Requirements & Materials",
                "content": """**Requirements** *(TPR p2379; TP2 p683)*:

1. Let **molten wax escape**.
2. Let metal flow in with **little turbulence**.
3. Act as a **reservoir**: metal in the sprue stays molten a little longer and makes up for shrinkage.

| Material *(TPR p2379-2380; TP2 p683)* | Points |
| :--- | :--- |
| **Wax** (preferred) | Any shape, size and length; melts at the **same rate** as the pattern; wax escapes easily |
| **Plastic** | More **rigid**, less distortion; for one-piece castings. **Solid** plastic softens later than wax and blocks its escape: **rough casting**. **Hollow** plastic solves this |
| **Metal** | **Noncorroding**; **hollow**, for more contact and a stronger joint. Remove **before casting**, with the crucible former. Loose bits of investment may block the channel: **incomplete casting** |"""
            },
            {
                "title": "4. Placement: Location & Angle",
                "content": """**Location** *(TPR p2380)*: the **thickest** part of the pattern. Not on **margins** or **centric contacts**; **nonfunctional cusps** are preferred.

**Angle**

* Metal should reach every part **without flowing backwards** *(TPR p2380)*.
* **Not perpendicular to a flat part**, because this causes turbulence. So do not attach it to a **proximal** surface *(TPR p2380)*.
* TP2 *(p684)*: **45 degrees** near the bulk, with the axial walls at an obtuse angle of **135 degrees** to the sprue. This prevents trapped air and **suck back porosity**.

**Attachment:** smooth, no pits; may be **flared** *(both)*."""
            },
            {
                "title": "5. Placement: Diameter & Length",
                "content": """| Dimension | Value | If wrong |
| :--- | :--- | :--- |
| **Diameter** | Thicker than the thickest part. **2.5 mm (10 gauge)** molar; **2 mm (12 gauge)** premolar, partial veneer *(both)* | Thin: **shrinkage porosity** |
| **Length** | **2 to 6 mm** *(TPR p2384)* | Short: gases cannot escape, **back pressure porosity**. Long: **shrinkage porosity** |
| **Pattern to the open end** | **6 mm** *(both)* | Thicker investment holds the gas back |

* **Long sprue:** add a **reservoir** *(TPR p2385)*.
* **Narrow sprues** are enough for **centrifugal** machines. The air in them holds back the metal until the spring is released *(TP2 p684)*.

**Books differ on 6 mm:** TPR *(p2394)* asks for **at least** 6 mm in the procedure, but p2384 says the far end should be 6 mm from the base of the mould. TP2 *(p684)* gives a **maximum** of 6 mm. Say "about 6 mm"."""
            },
            {
                "title": "6. Vents & Multiple Units",
                "content": """* **Auxiliary sprue or vent:** helps to cast critical areas of **thin patterns** *(TPR p2385)* and lets gases escape *(TP2 p684)*.
* **Multiple units** *(TPR p2386-2388)*: join the sprue formers to a **runner bar**, slightly larger. One or two **feeder sprues**, larger again, join the bar to the crucible former.
* **Example** *(Fig. 40.58)*: individual **12 gauge**, runner bar **10 gauge**, feeder **8 gauge**. A smaller number is a **thicker** sprue.
* **Two units:** angle the two sprue formers towards each other, or use a runner bar.
* TP2 *(Fig. 33.35)*: one sprue to each retainer and to **each cusp of the pontic**."""
            },
            {
                "title": "7. Crucible Former, Ring & Liner",
                "content": """**Crucible former** *(TPR p2388-2389; TP2 p684)*: a cone on a base, usually rubber. It is removed after the investment sets, **before burnout**. The **conical hollow** it leaves leads the metal into the sprue.

**Casting ring** *(TPR p2390)*: confines the fluid investment, and lets the hard investment be handled safely. It stands high heat.

**Ring liner** *(TPR p2390; TP2 p685)*

| Point | Detail |
| :--- | :--- |
| **Purpose** | Room for **setting expansion**; uniform expansion of the mould |
| **Material** | **Cellulose** or **silica-alumina** compound. **Asbestos** was given up because it is carcinogenic |
| **Use** | On the inner wall, **wet**; wetting increases **hygroscopic expansion** *(TP2)* |
| **Length** | Ends **2 mm short** of the open end |

**Ringless casting** *(TPR p2392)*: a **paper, rubber or plastic** ring holds the investment only until it hardens. For strong **phosphate-bonded** investments and **base metal** alloys, which shrink more. It allows more expansion."""
            },
            {
                "title": "8. Procedure",
                "content": """1. Readapt the margins; check smoothness and contour *(TP2 p683)*.
2. Attach the sprue former; lift the pattern off the die with it *(both)*.
3. Clean the crucible former and coat it with **petroleum jelly**.
4. Put **sticky wax** on the tip of its cone. Hold the sprue former in it until hard. Keep the joint **smooth**.
5. Spray the pattern with **surfactant** for better wetting.
6. **Centre** the pattern in the ring, about **6 mm** from the open end. Shorten the sprue or use a longer ring if needed.
7. Invest **at once** *(TP2 p683)*.

*(TPR p2393-2394)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Out, in, reserve:** wax out, metal in, reservoir.
* **10 gauge = 2.5 mm; 12 gauge = 2 mm.**
* **Short: back pressure. Long or thin: shrinkage.**
* **45 and 135 degrees** *(TP2)*.
* **6 mm** to the end; liner **2 mm** short.
* **12, 10, 8:** individual, runner, feeder."""
            },
            {
                "title": "10. Must-Draw Diagram: The Casting Assembly",
                "content": """Draw a casting ring in section with liner, crucible former, sprue former and pattern. Mark 6 mm above the pattern and 2 mm above the liner. Beside it, draw a runner bar with three units. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Wax vs Plastic vs Metal Sprue Former (TPR p2379-2380; TP2 p683)",
                "headers": ["Point", "Wax", "Plastic", "Metal"],
                "rows": [
                    ["Rigidity", "Low", "High", "Highest"],
                    ["Escape of wax", "Easy", "Blocked if solid", "Removed first"],
                    ["Best form", "Solid wax", "Hollow", "Hollow, noncorroding"],
                    ["Risk", "Distortion", "Rough casting", "Loose investment"]
                ]
            },
            {
                "title": "Short vs Long Sprue (TPR p2384-2385)",
                "headers": ["Point", "Too short", "Too long"],
                "rows": [
                    ["Problem", "Gases cannot escape", "Metal freezes in the sprue (reason extra)"],
                    ["Porosity", "Back pressure", "Shrinkage"],
                    ["Remedy", "Pattern 6 mm from the end", "Reservoir"]
                ]
            }
        ],
        "must_draw": "Sectioned casting ring with liner 2 mm short, crucible former, sprue at an angle and pattern 6 mm from the open end; runner bar for multiple units.",
        "viva_questions": [
            "Define sprue. (Answer: The channel or hole through which plastic or metal is poured or cast into a gate or reservoir and then into a mould, GPT8 [TPR p2378].)",
            "How does a sprue former differ from a sprue? (Answer: The former is the pattern; the sprue is the channel it leaves [TPR p2379; TP2 p683].)",
            "Give the three requirements of a sprue. (Answer: Let wax escape, let metal flow without turbulence and act as a reservoir [TPR p2379; TP2 p683].)",
            "Which sprue material is preferred? (Answer: Wax [TPR p2379; TP2 p683].)",
            "Why do solid plastic sprues give rough castings? (Answer: They soften at a higher temperature than wax and block its escape [TPR p2379; TP2 p683].)",
            "Why are metal sprues hollow? (Answer: For more contact area and a stronger attachment [TPR p2380; TP2 p683].)",
            "Where is the sprue attached? (Answer: At the thickest part, preferably a nonfunctional cusp [TPR p2380].)",
            "Where must it not be attached? (Answer: Margins, centric contacts and flat proximal surfaces [TPR p2380].)",
            "At what angle does TP2 place the sprue? (Answer: 45 degrees, with 135 degrees to the axial walls [TP2 p684].)",
            "What sprue diameter suits a molar? (Answer: 2.5 mm, 10 gauge [TPR p2383; TP2 p684].)",
            "What sprue diameter suits a premolar? (Answer: 2 mm, 12 gauge [TPR p2384; TP2 p684].)",
            "What porosity follows a sprue that is too short? (Answer: Back pressure porosity [TPR p2384].)",
            "What porosity follows a sprue that is too long? (Answer: Shrinkage porosity, prevented by a reservoir [TPR p2385].)",
            "Why is the pattern about 6 mm from the end of the ring? (Answer: So that air in the mould can escape through the pores of the investment [TP2 p684].)",
            "What is a runner bar? (Answer: A transverse bar that joins the individual sprue formers of multiple units [TPR p2386].)",
            "What is the purpose of a ring liner? (Answer: To allow setting expansion of the investment [TPR p2390].)",
            "Why is asbestos no longer used? (Answer: It is carcinogenic [TPR p2390].)",
            "How far short of the ring does the liner end? (Answer: 2 mm below the open end [TPR p2390].)",
            "When is ringless casting used? (Answer: With phosphate-bonded investment and base metal alloys, which shrink more [TPR p2392].)"
        ]
    },
    {
        "id": "fpd_ch40_investing_burnout_casting",
        "title": "Lab Procedures VII: Investment Materials, Burnout, Casting Machines & Casting Technique",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "10 min read",
        "key_points": [
            "Investment = refractory + binder + modifiers (TPR p2397).",
            "Gypsum-bonded for noble alloys; phosphate-bonded for base metal and metal-ceramic; silica-bonded for high heat RPD alloys (TPR p2397).",
            "Three expansions: setting, hygroscopic, thermal (TPR p2397).",
            "Bench set 1 hour; hygroscopic: water bath at 38 degrees C for 1 hour (TPR p2398).",
            "Burnout with the sprue hole down (TPR p2400).",
            "Gypsum: 200 degrees C for 30 min, then 480 or 650 degrees C; limit 700 (TPR p2401), 650 (TP2 p685).",
            "Phosphate: 815 degrees C in 1 h, held 2 h (TPR p2401).",
            "Lost wax casting: Taggart, 1907 (TP2 p682). Melt in the reducing zone (both)."
        ],
        "clinical_pearl": "Preheat the crucible. A cold crucible freezes the alloy on its way out, and the result is a short, incomplete casting.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169-3170; not a past university paper):

* **Short notes:** Investment material; Casting machines.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe investing, burnout and casting of a wax pattern for a fixed partial denture.
* **Short Notes (5 Marks each):** Gypsum-bonded investment; Burnout; Centrifugal casting machine; Heat sources for casting.
* **Brief Answers (2 Marks each):** (1) Define investing; (2) Three types of expansion; (3) Why not heat gypsum-bonded investment above its limit? (4) Zones of the flame; (5) Alloy needed for a molar casting."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Investing:** "The process of covering or enveloping, wholly or in part, an object such as a denture, tooth, wax form, crown, etc. with a suitable investment material before processing, soldering or casting (GPT8)." *(TPR Reference, p2397)*

> **Burnout (wax elimination):** "The removal of wax from a mould, usually by heat (GPT8)." *(TPR Reference, p2400)*

> **Casting:** "An object formed by the solidification of a fluid that has been poured or injected into a mould (GPT8)." *(TPR Reference, p2402)*

> **Crucible:** "A vessel or container made of any refractory material (frequently porcelain) used for melting or calcining any substance that requires a high degree of heat (GPT8)." *(TPR Reference, p2403)*

The **lost wax technique** was introduced by **Taggart in 1907** *(TP2 p682)*."""
            },
            {
                "title": "3. Investment Materials",
                "content": """Made of a **refractory material, a binder and modifiers**; classified by **binder** *(TPR p2397)*.

| Investment | Used for *(TPR p2397)* |
| :--- | :--- |
| **Gypsum-bonded** | **Noble** metal alloys |
| **Phosphate-bonded** | **Base metal** and **metal-ceramic** alloys |
| **Silica-bonded** | High heat alloys for **cast partial dentures** |

TP2 *(p685)*: high noble alloys use gypsum-bonded investment with **hygroscopic** expansion; noble alloys, gypsum-bonded with **thermal** expansion; base metal alloys, phosphate-bonded with thermal expansion.

**Expansion makes up for casting shrinkage** *(TPR p2397)*: **setting, hygroscopic, thermal**. It is changed by the **powder-liquid ratio**, the **liner thickness** and **setting in water**.

**Ideal requirements** *(TPR p2397-2398)*: smooth castings; controllable expansion; stable at high temperature; strong enough for casting forces; **porous** enough to let gases out; easy recovery."""
            },
            {
                "title": "4. Investing",
                "content": """1. Mix by hand or, better, under **vacuum** (preference extra).
2. **Paint** the pattern with investment, using a brush.
3. Place the ring and fill it under **vibration**.
4. Let it set for **1 hour** *(both)*.
5. **Hygroscopic technique:** put the ring **at once** in a water bath at **38 degrees C for 1 hour**.

*(TPR p2398)*"""
            },
            {
                "title": "5. Burnout",
                "content": """Remove the crucible former. Place the ring with the **sprue hole down**, so that the wax runs out *(TPR p2400)*.

| Investment | TPR *(p2401)* | TP2 *(p685)* |
| :--- | :--- | :--- |
| **Gypsum-bonded** | **200 degrees C, 30 min**; then **480** (hygroscopic) or **650** (thermal), held **1 h** | **200 degrees C, 30 min**; then **650, 45 min** |
| **Upper limit** | **700 degrees C** | **650 degrees C** |
| **Phosphate-bonded** | Cold furnace to **815 degrees C in 1 h**, held **2 h** | |

**Overheating gypsum:** the investment breaks down and releases **sulphur dioxide**, which contaminates and discolours the alloy *(both)*.

TP2 *(p685)* says that wax does **not melt but sublimes** into gases that leave through the pores. TPR *(p2400)* speaks of wax being **flushed out** through the sprue hole."""
            },
            {
                "title": "6. Heat Sources & Crucibles",
                "content": """**Equipment** *(TPR p2402)*: heat source, casting machine, crucible.

| Heat source | Points *(TPR p2402)* |
| :--- | :--- |
| **Torch: single orifice** | Noble metal alloys |
| **Torch: multiorifice** | Metal-ceramic and base metal alloys |
| **Electricity** (resistance or induction) | Even, controlled heat; little change in the alloy; **expensive** |

| Fuel | TPR *(p2402)* | TP2 *(p685)* |
| :--- | :--- | :--- |
| **Gas-air** | Low-melting noble alloys | |
| **Gas-oxygen** | Metal-ceramic alloys | Oxygen gas for metal-ceramic alloys |
| **Oxyacetylene** | Base metal alloys | "Ordinary alloys" |

**Crucibles:** clay, quartz, zirconium. **Quartz and zirconium** are for high-melting alloys *(TPR p2403)*. Its opening must line up with the **sprue opening** *(both)*. Do not confuse the crucible with the **crucible former** *(TP2 p685)*."""
            },
            {
                "title": "7. Casting Machines",
                "content": """| Machine *(TPR p2403)* | Melted by | Driven by | Note |
| :--- | :--- | :--- | :--- |
| **Air pressure** | Torch; premelted on charcoal, then in the hollow of the investment | **Piston with air pressure**, plus vacuum | Noble alloys; rarely used now |
| **Centrifugal** (broken arm) | Torch, separate crucible | **Spring** arm, 3-4 turns | Common |
| **Induction** | **Induction field** | Centrifugal force | Details with RPD fabrication, Chapter 27 |
| **Electrical resistance** | Resistance conductor | Spring wound machine | |

**Parts of the centrifugal machine** *(Fig. 40.70)*: base, pin, arm, counterweight, crucible, cradle, ring."""
            },
            {
                "title": "8. Casting With a Torch & Centrifugal Machine",
                "content": """1. Give the arm **three turns** and lock it with the pin. **Four turns** for metal-ceramic and base metal alloys, which are **less dense** than gold.
2. Check the cradle for the ring size; **balance** the counterweights.
3. Light the torch; make a **conical flame**. Heat with the **reducing zone**, the hottest part. It also prevents oxidation *(TP2)*.
4. **Preheat the crucible**, or the alloy freezes and the casting is incomplete.
5. Weigh the alloy: **6 g** premolar (and anterior, *TPR*), **9 g** molar, **12 g** pontic.
6. Melt. **Flux** may be added: TPR for noble alloys; TP2 for metal-ceramic alloys.
7. **Ready when:** gold is **mirror-like**; it balls up and seems to spin *(TP2)*. Base metal: ingot **edges round off**.
8. Move the ring from furnace to cradle. **Keep the flame on the metal.**
9. **Release** the arm.

*(TPR p2405-2406; TP2 p685-686)*

**Zones of the flame** *(Fig. 40.72)*, from the nozzle outward: **mixing, combustion, reducing, oxidizing**."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **G-noble, P-base, S-RPD.**
* **Setting, hygroscopic, thermal.**
* **38 degrees C** water bath; **200** first, then **480 or 650**; **815** for phosphate.
* **6, 9, 12 grams.** **3 or 4 turns.**
* **Gold shines; base metal rounds off.**
* **Taggart, 1907.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Flame Zones & Centrifugal Machine",
                "content": """Draw a flame with mixing, combustion, reducing and oxidizing zones. Draw the broken arm machine with base, pin, arm, counterweight, crucible, cradle and ring. Add a temperature graph for burnout. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Gypsum-Bonded vs Phosphate-Bonded Investment (TPR p2397, p2401, p2412)",
                "headers": ["Point", "Gypsum-bonded", "Phosphate-bonded"],
                "rows": [
                    ["Alloy", "Noble", "Base metal, metal-ceramic"],
                    ["Burnout", "480 or 650 degrees C", "815 degrees C"],
                    ["Overheating", "Sulphur dioxide", "Withstands more heat"],
                    ["Recovery", "Breaks up in water", "Tough; must be broken away"]
                ]
            },
            {
                "title": "Torch vs Electrical Melting (TPR p2402)",
                "headers": ["Point", "Torch", "Electrical"],
                "rows": [
                    ["Control", "Operator dependent", "Even"],
                    ["Alloy composition", "May change", "Little change"],
                    ["Cost", "Low", "High"]
                ]
            }
        ],
        "must_draw": "Four zones of the flame; broken arm centrifugal machine with parts; burnout graph (200 to 480 or 650 degrees C; 815 degrees C for phosphate-bonded).",
        "viva_questions": [
            "What are the components of an investment? (Answer: Refractory material, binder and modifiers [TPR p2397].)",
            "Which investment is used for base metal alloys? (Answer: Phosphate-bonded [TPR p2397; TP2 p685].)",
            "Which investment is used for noble metal alloys? (Answer: Gypsum-bonded [TPR p2397; TP2 p685].)",
            "Name the three types of expansion. (Answer: Setting, hygroscopic and thermal [TPR p2397].)",
            "Why is expansion needed? (Answer: To compensate for casting shrinkage [TPR p2397].)",
            "How is hygroscopic expansion obtained? (Answer: By immersing the ring in a water bath at 38 degrees C for 1 hour [TPR p2398].)",
            "How long does the investment bench set? (Answer: At least 1 hour [TPR p2398; TP2 p685].)",
            "Why is the sprue hole placed down in the furnace? (Answer: To help the wax flow out [TPR p2400].)",
            "Give the burnout temperatures for gypsum-bonded investment. (Answer: 200 degrees C for 30 min, then 480 for hygroscopic or 650 for thermal expansion, for 1 h [TPR p2401].)",
            "What happens if it is overheated? (Answer: It breaks down and releases sulphur dioxide, which contaminates the alloy [TPR p2401; TP2 p685].)",
            "What is the burnout temperature for phosphate-bonded investment? (Answer: 815 degrees C, reached in 1 h and held for 2 h [TPR p2401].)",
            "Who introduced the lost wax technique? (Answer: Taggart, in 1907 [TP2 p682].)",
            "Name four casting machines. (Answer: Air pressure, centrifugal, induction and electrical resistance-heated [TPR p2403].)",
            "Which zone of the flame is used and why? (Answer: The reducing zone; it is the hottest [TPR p2406] and prevents oxidation [TP2 p686].)",
            "Why is the arm given four turns for base metal? (Answer: The alloy is less dense than gold [TPR p2405].)",
            "Why is the crucible preheated? (Answer: To avoid freezing of the alloy and an incomplete casting [TPR p2406; TP2 p685].)",
            "How much alloy is needed for a premolar, a molar and a pontic? (Answer: 6 g, 9 g and 12 g [TPR p2406; TP2 p686].)",
            "How do you know that gold alloy is ready? (Answer: Its surface is mirror-like and shiny [TPR p2406].)",
            "How do you know that base metal alloy is ready? (Answer: The edges of the ingots become rounded [TPR p2406; TP2 p686].)"
        ]
    },
    {
        "id": "fpd_ch40_recovery_finishing_defects",
        "title": "Lab Procedures VIII: Casting Recovery, Finishing, Gold Alloys & Casting Defects",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "9 min read",
        "key_points": [
            "Quench in cold water once the glow disappears (TPR p2412).",
            "Gypsum-bonded investment breaks up; pickle with 50% hydrochloric acid (TPR p2412).",
            "Phosphate-bonded: break away; base metal alloys cannot be pickled; sandblast with 200-250 micrometre alumina (TPR p2412).",
            "Short margins: discard the casting (TPR p2416).",
            "Check the fit, cut the sprue, adjust proximal contact, then occlusion (TPR p2414-2418).",
            "Metal under ceramic: 0.2 mm for base metal, 0.3 mm for gold (TPR p2422).",
            "Polish gold with tripoli and rouge (TPR p2419).",
            "Neither book has a separate section on casting defects; the list here is collected from both, with extras marked."
        ],
        "clinical_pearl": "Look inside the casting before you force it on the die. One small nodule on the fitting surface can hold the whole crown off its margin and scrape the die.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169-3170; not a past university paper):

* **Short notes:** Casting defects; Casting failures; Gold alloys in FPDs.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the recovery, finishing and polishing of a casting. Add a note on casting defects.
* **Short Notes (5 Marks each):** Pickling; Finishing of metal for ceramic application; Porosity in castings.
* **Brief Answers (2 Marks each):** (1) Pickling solution; (2) Grit size for sandblasting; (3) Metal thickness under ceramic; (4) Define back pressure porosity; (5) Why are gold alloys burnished?"""
            },
            {
                "title": "2. Casting Recovery",
                "content": """1. When the machine stops, lift the ring with **tongs**.
2. When the **glow disappears**, hold it under **cold running water**.
3. Clean according to the investment:

| Step | Gypsum-bonded *(TPR p2412; TP2 p686)* | Phosphate-bonded *(TPR p2412; TP2 p686)* |
| :--- | :--- | :--- |
| **In water** | Breaks up quickly | Does **not** break up easily |
| **Removal** | Brush, then **ultrasonic** cleaning | Trim round the ring to show the liner, push the mould out, break it with a **blunt instrument** |
| **Final** | **Pickling: 50% hydrochloric acid** | **No pickling** of base metal. Fissure bur, then **sandblast, 200-250 micrometre alumina** |"""
            },
            {
                "title": "3. Finishing All-Metal Restorations",
                "content": """Go from **coarse to fine** abrasives. Discard a casting with gross defects *(TPR p2414-2420)*.

1. **Fitting surface:** find irregularities and remove them with a **small round bur**. A **coloured liquid** painted on the die marks the obstructions.
2. **Margins:** if **short, discard**. Slight burnishing is possible with **noble** alloys.
3. **Sprue:** cut with a **carborundum disc**; restore the contour with the disc or stones.
4. **Proximal contact:** **cuttle disc** or fine rubber wheel.
5. **Occlusion:** **two colours** of articulating paper, one centric, one eccentric. Adjust with **medium-grit stones**; do not lose the **centric contact**.
6. **Final polish:** abrasive discs, rubber points and wheels, **tripoli** on a brush, **rouge** on a chamois wheel.

**Base metal alloys** need **coarser and harder** abrasives: aluminium oxide coral wheel, then rubber wheels and mounted points."""
            },
            {
                "title": "4. Finishing Metal for Ceramic",
                "content": """As above up to cutting the sprue, then *(TPR p2422-2423)*:

| Point | Base metal alloy | Gold alloy |
| :--- | :--- | :--- |
| **Thickness of the veneering surface** | **0.2 mm** | **0.3 mm** |
| **Cleaning** | Sandblast with **50 micrometre alumina**, then **ultrasonic, 20 min** | **52% hydrofluoric acid** and **ultrasonic, 20 min** |

* Check the thickness with a **metal caliper**.
* Do **not** use instruments that ground conventional alloys: they **contaminate** metal-ceramic alloys.
* The veneering surface is **rounded and smooth**, with a **distinct margin** for the ceramic joint.
* **Hydrofluoric acid** is highly dangerous; it needs trained handling (extra)."""
            },
            {
                "title": "5. Gold Alloys in FPDs",
                "content": """The books have no single section on this. Points from both:

| Point | Gold alloy |
| :--- | :--- |
| **Die and investment** | **Divestment** can be used, only for conventional gold *(TPR p2305)*; gypsum-bonded investment *(TPR p2397)* |
| **Casting** | Denser than base metal, so **three turns** *(TPR p2405)*; mirror-like when ready *(TPR p2406)* |
| **Margins** | Can be **burnished**, which improves the fit; **only gold alloys** can *(TPR p1934)* |
| **Clearance** | **1.5 mm** functional cusp, **1.0 mm** nonfunctional cusp *(TP2 p590)* |
| **Under ceramic** | At least **0.3 mm**; needs an **oxidizing** firing *(TPR p2422, p2426)* |
| **Finishing** | **Tripoli and rouge** *(TPR p2419)* |
| **Soldering** | Joined with **gold solder**; easier than base metal *(TPR p2434)* |

**Extra (not in either chapter):** dental casting gold alloys are graded type I soft (small inlays), type II medium (inlays, onlays), type III hard (crowns, FPDs) and type IV extra hard (long spans, partial denture frameworks)."""
            },
            {
                "title": "6. Casting Defects & Failures: Porosity",
                "content": """**Definitions from the glossary of TP2:**

> **Back pressure porosity:** "porosity produced in dental castings thought to be due to the inability of gases in the mold to escape during the casting procedure." *(TP2 Reference, p774)*

> **Shrink-spot porosity:** "an area of porosity in cast metal that is caused by shinkage of a portion of the metal as it solidifies from the molten state without flow of additional molten metal from surrounding areas." *(TP2 Reference, p838; "shinkage" is printed so)*

> **Occluded gas porosity:** "a porosity produced in castings due to the inability of gases in the mold to escape." *(TP2 Reference, p821)*

| Porosity | Cause | Prevention |
| :--- | :--- | :--- |
| **Shrinkage** | Sprue thin, long, or not at the thickest part *(TPR p2380, p2383, p2385)* | Thick sprue, right place, **reservoir** |
| **Back pressure** | **Short sprue**, gases trapped *(TPR p2384)* | Pattern **6 mm** from the end; vents; porous investment |
| **Suck back** | Wrong sprue angle *(TP2 p684)* | **45 degrees**, flared joint |"""
            },
            {
                "title": "7. Other Casting Defects",
                "content": """| Defect | Cause | Prevention |
| :--- | :--- | :--- |
| **Rough surface** | Solid plastic sprue blocks the wax *(TPR p2379)*; poor wetting (extra) | Wax or hollow sprue; surfactant |
| **Incomplete casting** | Loose investment in the sprue *(TPR p2380)*; **cold crucible** *(TPR p2406)*; too little alloy | Clean the sprue; preheat; weigh the alloy |
| **Discoloured, contaminated casting** | Gypsum investment overheated: **sulphur dioxide** *(both)* | Keep to the temperature limit |
| **Oxidized alloy** | Wrong part of the flame | **Reducing zone**, flux |
| **Does not seat** | Overextended margin *(TPR p2368)*; irregular fitting surface | Correct the wax; adjust the inside |
| **Short or open margin** | Faulty pattern *(both)* | Remargination |
| **Distortion** | Stress released in the wax *(TPR p2338)* | Invest at once |
| **Nodules** | **Air bubbles** on the pattern (extra) | Surfactant, brush, vacuum mixing |
| **Fins** | **Cracked investment** (extra) | Gradual heating |

Casting defects **weaken the connector** and can cause a failure in use *(TPR p2516)*. They increase when **long patterns** are cast *(TP2 p686)*."""
            },
            {
                "title": "8. What to Do With a Defective Casting",
                "content": """| Finding | Action |
| :--- | :--- |
| Gross defect | Discard *(TPR p2414)* |
| Short margin | Discard *(TPR p2416)*; try burnishing only with noble alloy |
| Small irregularity inside | Round bur *(TPR p2414)* |
| Void, open contact, poor seating of a one-piece FPD | **Soldering** can repair it *(TPR p2433)* |
| Minor defect in the cutback area | Correct it before the porcelain *(TP2 p689)* |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **50% HCl pickles gold; never pickle base metal.**
* **200-250** to clean the investment, **50** before porcelain.
* **0.2 base, 0.3 gold.**
* **Two colours** of paper: centric, eccentric.
* **Tripoli, then rouge.**
* **Thin or long: shrinkage. Short: back pressure. Bad angle: suck back.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Casting Defects",
                "content": """Draw a crown casting with its sprue and label the site of shrinkage porosity, rounded short margin from back pressure, a nodule, a fin and a rough surface. Write the cause beside each. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Finishing Gold vs Base Metal (TPR p2412-2423)",
                "headers": ["Point", "Gold alloy", "Base metal alloy"],
                "rows": [
                    ["Pickling", "50% hydrochloric acid", "Not possible"],
                    ["Investment removal", "Brush, ultrasonic", "Bur, 200-250 micrometre alumina"],
                    ["Margin", "Can be burnished", "Cannot"],
                    ["Under ceramic", "0.3 mm", "0.2 mm"],
                    ["Before ceramic", "52% hydrofluoric acid", "50 micrometre alumina"],
                    ["Abrasives", "Tripoli, rouge", "Coarser, harder"]
                ]
            },
            {
                "title": "Shrinkage vs Back Pressure Porosity (TPR p2380-2385; TP2 p774, p838)",
                "headers": ["Point", "Shrinkage", "Back pressure"],
                "rows": [
                    ["Cause", "No molten metal to feed the shrinkage", "Gases cannot escape"],
                    ["Sprue fault", "Thin or long", "Short"],
                    ["Remedy", "Thicker sprue, reservoir", "6 mm of investment, vent"]
                ]
            }
        ],
        "must_draw": "Crown casting with sprue showing shrinkage porosity, short rounded margin, nodule, fin and rough surface, each with its cause.",
        "viva_questions": [
            "When is the casting quenched? (Answer: Once the glow disappears [TPR p2412].)",
            "What is used for pickling? (Answer: 50% hydrochloric acid [TPR p2412].)",
            "Can base metal alloys be pickled? (Answer: No [TPR p2412].)",
            "How is phosphate-bonded investment removed? (Answer: It is broken away with a blunt instrument, then a bur and sandblasting [TPR p2412].)",
            "What alumina size is used to clean the casting? (Answer: 200 to 250 micrometres [TPR p2412].)",
            "How are obstructions on the fitting surface found? (Answer: By painting a coloured liquid on the die that rubs off on the casting [TPR p2414].)",
            "What do you do with a short margin? (Answer: Discard the casting; burnishing can be attempted with noble alloys [TPR p2416].)",
            "What separates the sprue? (Answer: A carborundum disc [TPR p2416].)",
            "Why are two colours of articulating paper used? (Answer: One for centric and the other for eccentric contacts [TPR p2418].)",
            "What gives the final polish to gold? (Answer: Tripoli on a brush and rouge on a chamois wheel [TPR p2419].)",
            "What is the metal thickness under ceramic? (Answer: 0.2 mm for base metal and 0.3 mm for gold alloys [TPR p2422].)",
            "How is it measured? (Answer: With a metal caliper [TPR p2422].)",
            "How is the base metal surface prepared for ceramic? (Answer: Sandblasting with 50 micrometre alumina and ultrasonic cleaning for 20 min [TPR p2423].)",
            "Which alloys can be burnished? (Answer: Only gold alloys [TPR p1934].)",
            "Define back pressure porosity. (Answer: Porosity thought to be due to the inability of gases in the mould to escape during casting [TP2 p774].)",
            "What causes shrinkage porosity? (Answer: A sprue that is thin, too long or not at the thickest part [TPR p2380-2385].)",
            "How is suck back porosity prevented? (Answer: By placing the sprue at 45 degrees near the bulk of the pattern [TP2 p684].)",
            "Give two causes of an incomplete casting. (Answer: Investment debris in the sprue channel and a cold crucible [TPR p2380, p2406].)",
            "What contaminates the alloy if gypsum investment is overheated? (Answer: Sulphur dioxide [TPR p2401; TP2 p685].)"
        ]
    },
    {
        "id": "fpd_ch40_veneering",
        "title": "Lab Procedures IX: Ceramic & Resin Veneering and the Metal-Ceramic Bond",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "8 min read",
        "key_points": [
            "Ceramic is the most used veneer: aesthetic, wear resistant, colour stable (TPR p2426).",
            "Ceramic bonds chemically to metal through an oxide layer (TPR p2426).",
            "Gold alloys are oxidized before porcelain; base metal alloys need no oxidation step (TPR p2426).",
            "Order: opaque (thin, then thicker), dentine and enamel, glaze and stains (TPR p2426-2430).",
            "TP2 adds cervical porcelain on the gingival surface, then cervical, body and incisal layers (p689).",
            "Resin: cheap and easy, but wears, discolours and holds only mechanically (TPR p2431-2432).",
            "Resin retention: 27 or 28 gauge wire loops or beads in the wax pattern (TPR p2432).",
            "Resin covers only the labial surface; not the incisal edge (TPR p2432)."
        ],
        "clinical_pearl": "The first opaque layer is thin on purpose. It wets the oxide and starts the bond. The second layer hides the metal (the wetting role is extra).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169; not a past university paper):

* **Short notes:** Bonding between metal and porcelain.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the laboratory procedure of ceramic veneering of a metal framework.
* **Short Notes (5 Marks each):** Opaque porcelain; Resin veneering; Ceramic versus resin veneer.
* **Brief Answers (2 Marks each):** (1) Why are gold alloys oxidized? (2) Function of opaque porcelain; (3) Gauge of wire loops for resin; (4) What is glazing? (5) Why is resin not placed on the incisal edge?"""
            },
            {
                "title": "2. Bonding Between Metal & Porcelain",
                "content": """**What the books say**

* The bond is **chemical, through oxide formation** *(TPR p2426)*.
* **Gold alloys** are heated in a porcelain furnace to make a **controlled oxide layer** *(TPR p2426)*.
* **Base metal alloys** need **no oxidation step** *(TPR p2426)*.
* The surface is **rounded, smooth and clean**, with a distinct margin *(TPR p2422)*.
* **Contamination** by instruments used on other alloys must be avoided *(TPR p2422)*.
* With **resin** the bond is only **mechanical** and much weaker *(TP2 p690)*.

**Extra (standard theory, not in either chapter)**

| Mechanism | Meaning |
| :--- | :--- |
| **Chemical** | Oxide on the metal joins with the porcelain; the main mechanism |
| **Mechanical** | Porcelain locks into fine surface roughness made by sandblasting |
| **Compression** | Metal shrinks slightly more than porcelain on cooling and leaves it in compression |
| **Van der Waals forces** | Weak attraction between the two surfaces |

An oxide layer that is **too thick** weakens the bond (extra)."""
            },
            {
                "title": "3. Ceramic Veneering: For and Against",
                "content": """| Advantages *(TPR p2426)* | Disadvantages *(TPR p2426)* |
| :--- | :--- |
| Excellent aesthetics | **Wears the opposing tooth** |
| Good wear resistance and colour stability | Difficult to repair |
| **Chemical bond** to metal | Expensive |"""
            },
            {
                "title": "4. Ceramic Veneering: Procedure",
                "content": """1. **Prepare the metal** (0.2 or 0.3 mm; see the previous topic). Correct small defects in the cutback area *(TP2 p689)*. Reduce the **gingival surface of the pontic**, but it must always end up **covered with porcelain** *(TP2)*.
2. **Oxidize** gold alloys, following the instructions for the alloy; cool.
3. Choose the **shade** of powder.
4. **Opaque, first layer:** mix with modelling liquid (or use a paste) and brush on **thin**; TP2 calls it the "**wash layer**". Fire.
5. **Opaque, second layer:** **thicker**, brushed with light **vibration**, to **mask the metal** completely. Fire.
6. **Cervical porcelain** on the gingival surface *(TP2 p689)*.
7. **Dentine and enamel** powders build the contour. TP2: **cervical, body and incisal** layers.
8. **Cut between units** in the interdental area, when adjacent units are built together *(TP2)*.
9. **Fire.** A **second application** corrects the contour. Check the occlusion.
10. **Glaze** for a glass-like surface; add **stains** for characterization.

*(TPR p2426-2430; TP2 p689-690)*

Apply a **release agent** to the die (TPR) or a separating liquid on the ridge (TP2) before adding porcelain under pontics and cervical areas."""
            },
            {
                "title": "5. What Each Porcelain Does",
                "content": """| Layer | Function |
| :--- | :--- |
| **Opaque** | Masks the metal *(TPR p2427)*; bonds to the oxide (extra) |
| **Cervical** | Colour at the neck; covers the gingival surface *(TP2 p689)* |
| **Dentine (body)** | Main shape and colour |
| **Enamel (incisal)** | Translucent edge |
| **Glaze** | Glass-like, smooth surface *(TPR p2430)* |
| **Stains** | Characterization *(TPR p2430)* |"""
            },
            {
                "title": "6. Resin Veneering",
                "content": """**Materials:** acrylic and composite resins *(TPR p2431)*.

| Advantages | Disadvantages |
| :--- | :--- |
| Low cost | Poor **wear** resistance |
| Easy to handle | **Colour** instability |
| | Only **mechanical** retention |

*(TPR p2431-2432)*

**Design** *(TPR p2432)*: resin covers the **labial surface only**. Proximal contact and the occlusal or lingual surface are in **metal**. The **incisal edge is not covered**.

**Retention in the wax pattern:** **27 or 28 gauge wire loops** or **beads** *(TPR)*; plastic **retentive pearls** sprinkled on the wax *(TP2 p690)*. The metal-resin margin is also **undercut** *(TPR)*. TP2 roughens the metal with **alumina air abrasion**."""
            },
            {
                "title": "7. Resin Veneering: Two Procedures",
                "content": """**Heat-cured, flasked** *(TPR p2432)*

1. Cast and finish the metal.
2. Build the labial contour in **wax**.
3. **Flask and dewax.**
4. Paint **opaque resin** on the metal.
5. Pack **heat-cure tooth-coloured acrylic**; cure under heat and pressure.
6. Finish and polish.

Heat or light activated **laboratory composites** can also be used.

**Layered** *(TP2 p690)*

1. A little **opaque resin** on the metal.
2. **Body shade** resin, contoured with a modelling instrument.
3. Polymerize **under pressure in a warm water bath**, or use light-cured resin.
4. Carve back to make space; add **incisal shade** resin.
5. Polymerize, finish and polish."""
            },
            {
                "title": "8. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Contaminated metal | Weak bond, bubbles (bubbles extra) | Separate instruments; clean the surface |
| Opaque too thin | Metal shows through | Second, thicker layer |
| Units not separated | Shrinkage cracks between units (extra) | Cut the interdental porcelain |
| No release agent | Porcelain sticks to the cast | Use separating liquid |
| Smooth metal under resin | Facing comes off | Loops, beads, undercut margin |
| Resin on the incisal edge | Wear, fracture (extra) | Metal edge |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Oxide is the bridge** between metal and porcelain.
* **Oxidize gold, not base metal.**
* **Opaque twice:** thin, then thick.
* **O-C-B-I-G:** opaque, cervical, body, incisal, glaze.
* **Loops: 27 or 28 gauge.**
* **Resin:** labial only."""
            },
            {
                "title": "10. Must-Draw Diagram: Layers of a Metal-Ceramic Crown",
                "content": """Draw a section of an anterior metal-ceramic crown: metal, oxide layer, opaque, dentine, enamel and glaze. Beside it, draw a resin facing with beads, an undercut margin and a metal incisal edge. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Ceramic vs Resin Veneer (TPR p2426-2432; TP2 p690)",
                "headers": ["Point", "Ceramic", "Resin"],
                "rows": [
                    ["Bond to metal", "Chemical, by oxide", "Mechanical"],
                    ["Wear resistance", "Good; wears the opposing tooth", "Poor"],
                    ["Colour stability", "Good", "Poor"],
                    ["Cost", "High", "Low"],
                    ["Repair", "Difficult", "Easier (extra)"],
                    ["Coverage", "Facing or full", "Labial only"]
                ]
            },
            {
                "title": "Gold vs Base Metal Before Porcelain (TPR p2422-2426)",
                "headers": ["Point", "Gold alloy", "Base metal alloy"],
                "rows": [
                    ["Metal thickness", "0.3 mm", "0.2 mm"],
                    ["Cleaning", "52% hydrofluoric acid, ultrasonic", "50 micrometre alumina, ultrasonic"],
                    ["Oxidizing firing", "Needed", "Not needed"]
                ]
            }
        ],
        "must_draw": "Layers of a metal-ceramic crown (metal, oxide, opaque, dentine, enamel, glaze) and a resin facing held by beads with a metal incisal edge.",
        "viva_questions": [
            "How does porcelain bond to metal? (Answer: Chemically, through oxide formation [TPR p2426].)",
            "Why are gold alloys oxidized? (Answer: To produce a controlled oxide layer for bonding [TPR p2426].)",
            "Do base metal alloys need oxidation? (Answer: No; porcelain is applied immediately after metal finishing [TPR p2426].)",
            "Give three advantages of ceramic veneers. (Answer: Aesthetics, wear resistance with colour stability, and a chemical bond [TPR p2426].)",
            "Give three disadvantages. (Answer: Wear of the opposing tooth, difficult repair and cost [TPR p2426].)",
            "What does opaque porcelain do? (Answer: It masks the metal [TPR p2427].)",
            "Why is opaque applied twice? (Answer: First a thin layer, then a thicker one that masks the metal completely [TPR p2426-2427].)",
            "What does TP2 call the first opaque layer? (Answer: The wash layer [TP2 p689].)",
            "Which porcelain is placed on the gingival surface of the pontic? (Answer: Cervical porcelain [TP2 p689].)",
            "Which powders build the contour? (Answer: Dentine and enamel powders [TPR p2428].)",
            "Why is a release agent used? (Answer: So that porcelain added under pontics and cervical areas does not stick to the die [TPR p2430].)",
            "What does glazing do? (Answer: Produces a glass-like surface [TPR p2430].)",
            "Give two advantages of resin veneers. (Answer: Low cost and ease of manipulation [TPR p2431-2432].)",
            "Give three disadvantages of resin veneers. (Answer: Poor wear resistance, colour instability and only mechanical retention [TPR p2432].)",
            "How is resin retained? (Answer: By 27 or 28 gauge wire loops or beads and an undercut margin [TPR p2432].)",
            "Which surface does resin cover? (Answer: Only the labial surface; the incisal edge stays in metal [TPR p2432].)",
            "How is the layered resin polymerized in TP2? (Answer: Under pressure in a warm water bath, or by light [TP2 p690].)"
        ]
    },
    {
        "id": "fpd_ch40_soldering",
        "title": "Lab Procedures X: Soldering: Solders, Flux, Index & Pre- and Postceramic Techniques",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Lab Procedures",
        "reading_time": "10 min read",
        "key_points": [
            "Soldering joins two metals with a filler of lower fusion temperature (both).",
            "Solder must fuse at least 55 degrees C below the parent alloy (TPR p2433).",
            "Fineness: parts of pure gold in 1000; 600 fine for conventional crown and bridge gold (TPR p2434).",
            "Flux: borax glass 55, boric acid 35, silica 10 (both). Antiflux: graphite, or rouge in chloroform (both).",
            "Joint gap: 0.2 mm (TPR p2436); 0.25 mm (TP2 p688).",
            "Index: intraoral or on the working cast; intraoral is safer if abutments have moved (TPR p2436).",
            "Heat with the reducing flame; never point the flame at the solder (TPR p2443).",
            "Preceramic 1075-1120 degrees C; postceramic 920 degrees C (TP2 p687)."
        ],
        "clinical_pearl": "Solder flows towards heat. Lay it on the lingual side and heat the buccal side, and it is drawn through the joint.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3169; not a past university paper):

* **Short notes:** Soldering techniques; Soldering index.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Define soldering. Discuss the materials and technique of soldering a fixed partial denture.
* **Short Notes (5 Marks each):** Flux and antiflux; Preceramic and postceramic soldering; Laser welding.
* **Brief Answers (2 Marks each):** (1) Define flux; (2) What is fineness? (3) Width of the joint gap; (4) Composition of soldering flux; (5) What is a sluiceway?"""
            },
            {
                "title": "2. Definitions",
                "content": """> **Soldering:** "Soldering is the act of uniting two pieces of metal/alloy by a filler metal whose fusion temperature is lower than the metals/alloys being soldered." *(TPR Reference, p2433)*

> **Soldering:** "Soldering involves joining two components of metal with an intermediate metal whose melting temperature is lower than the parent metal." *(TP2 Reference, p686)*

> **Flux:** "Any substance applied to surfaces to be joined by brazing, soldering or welding to clean and free them from oxides and promote union (GPT8)." *(TPR Reference, p2434)*

> **Antiflux:** "Antifluxes are materials that prevent or confine solder attachment or flow (GPT8)." *(TPR Reference, p2435)*

> **Soldering index:** "A mould used to record the relative position of multiple cast restorations prior to investing for a soldering procedure (GPT8)." *(TPR Reference, p2436)*

**Uses** *(TPR p2433)*: making **connectors**; adding a **proximal contact**; repairing **casting voids**; repairing a one-piece FPD that **does not seat**. Large castings fit better at the margin when made in **two or three pieces** and soldered."""
            },
            {
                "title": "3. Requirements & Types of Solder",
                "content": """**Requirements** *(TPR p2433-2434; TP2 p686)*: fuses at least **55 degrees C lower** *(TPR)*, or safely below the **sag or creep temperature** *(TP2)*; resists tarnish and corrosion; **strong**; **nonpitting**; **free flowing**; same **colour** as the metal.

| Solder *(TPR p2434)* | Composition | Use |
| :--- | :--- | :--- |
| **Gold-based** | Au-Ag-Cu, with zinc, tin, indium | Gold alloys: **600 fine** for crown and bridge; much lower for metal-ceramic gold |
| **Silver-based** | Ag-Cu-Zn, a little tin | Base metal alloys |

**Fineness** = parts of pure gold in **1000**. Pure gold is 1000 fine.

**Composition of gold solders** *(TP2 p686)*

| Fineness | Au | Ag | Cu | Sn | Zn | Flow (degrees C) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 490 | 49 | 17.5 | 23 | 4.5 | 6 | 780 |
| 585 | 58.5 | 14 | 19 | 3.5 | 4.5 | 780 |
| 615 | 61.5 | 13 | 17.5 | 3.5 | 4.5 | 790 |
| 650 | 65.0 | 12 | 16.0 | 3.0 | 4.0 | 790 |
| 730 | 73.0 | 9.0 | 12.5 | 2.5 | 3.0 | 830 |"""
            },
            {
                "title": "4. Flux, Antiflux & Investment",
                "content": """**Flux** means "flow" in Latin.

* **Functions** *(TP2 p687)*: **protector** (covers the metal), **reducer** (reduces oxides), **solvent** (dissolves and removes oxides).
* **For noble metals** *(both)*: **borax glass 55, boric acid 35, silica 10**.
* **For base metals** *(TPR p2434)*: **fluoride based**; the exact composition is not published. Soldering base metal is **unpredictable**.
* **Forms:** powder, liquid, paste. **Petrolatum** in the paste prevents oxidation, then burns off *(TPR p2435)*.

**Antiflux** *(both)*: **graphite** (pencil), which is lost at high temperature; **iron oxide (rouge)** in chloroform, or turpentine *(TPR)*.

**Soldering investment** *(both)*: contains **fused quartz**, which has the **lowest thermal expansion**."""
            },
            {
                "title": "5. Heat Sources & Types",
                "content": """| Type | How | Advantage | Drawback |
| :--- | :--- | :--- | :--- |
| **Torch** *(TPR p2435; TP2 p688)* | Gas-air or gas-oxygen, **reducing** part | Most common | Operator dependent (extra) |
| **Oven** *(TPR p2435; TP2 p687-688)* | Furnace, **vacuum or air** | **Strong** joint | Solder cannot be watched; long heating **weakens or sags** the parent metal |
| **Infrared** *(TP2 p688)* | Infrared heat, low-fusing connectors | Accurate, controlled; strength like conventional | **Protective eyewear** |
| **Laser welding** *(TPR p2435; TP2 p688)* | Pulsed high power **neodymium** laser | Strong, less corrosion, **low heat**, hand held; suits **titanium** | **Fatigue** failure *(TPR)*; depth only **2.5 mm** *(TP2)* |"""
            },
            {
                "title": "6. Step 1: Soldering Index",
                "content": """### Intraoral index *(TPR p2436-2437)*

1. Try in each part; correct fit and occlusion.
2. Fix the retainers with **light body** material or **zinc oxide eugenol**. Attach the pontic with **sticky wax**. Leave a gap of **0.2 mm**.
3. Tray: baseplate wax or a sectional stock tray, **one tooth beyond** each retainer and **6 mm** beyond the parts facially and lingually.
4. Load with **impression plaster** or **zinc oxide eugenol paste**. Cover the **occlusal surfaces** with little facial or lingual overlap; keep it out of undercuts.
5. After setting, remove: the parts come out in the index.

**Green stick compound** and **pattern resin** are also used. TP2 *(p688)* moulds a **thick mix of quick setting plaster** over the units, with a uniform, parallel gap of **0.25 mm**.

### Working cast index *(TPR p2437)*

1. Seat the parts with **sticky wax**; flow wax in the **0.2 mm** gap.
2. Block out with **modelling clay**, leaving the occlusal surface free.
3. Box and pour **model plaster**, **5 mm** high.
4. Remove; the parts come with it.

**Which is better?** Both are accurate. If the abutments **moved after the impression**, a prosthesis from the working cast will **not fit** *(TPR p2436)*."""
            },
            {
                "title": "7. Steps 2 & 3: Investing & Soldering",
                "content": """**Investing** *(TPR p2439-2441)*

1. Fix the parts in the index with **sticky wax**; trim to leave **6 mm** of plaster round them.
2. Flow **wax in the joint** to keep the investment out. Add **triangular wax** facially and lingually to form **sluiceways**, which lead the flame through the joint.
3. Separating medium; box; pour investment to **12 mm** above the margins.
4. After setting, flush out the wax with **boiling water**; TP2 also uses chloroform. For metal-ceramic units, wax over the porcelain protects it *(TP2 p688)*.

**Soldering all-metal units** *(TPR p2441-2444)*

1. Outline the joint with a **graphite pencil** (antiflux). Put **flux** in the joint.
2. **Preheat** in the furnace to **650 or 850 degrees C**, depending on the alloy. Place on a wire mesh over a Bunsen flame.
3. Heat with a **brush flame**, then the hotter **reducing flame**; keep it **moving**.
4. At a **reddish glow**, dip the solder in flux and lay it on the **lingual** side.
5. Point the flame at the **buccal** notch, so the solder flows towards it. **Never point it at the solder.**
6. Cool **5 min**, then **quench** in water.

**TP2 differs** *(p688)*: the solder is melted with the **soft brush flame**, swept over it for **4 to 5 minutes** and never held still."""
            },
            {
                "title": "8. Preceramic vs Postceramic Soldering",
                "content": """| Point | Preceramic | Postceramic |
| :--- | :--- | :--- |
| **When** | Before the porcelain | After the porcelain is fired |
| **Temperature** *(TP2 p687)* | **1075-1120 degrees C** | **920 degrees C** |
| **Advantages** | Try-in unglazed; porcelain can be adjusted *(TPR p2444)*; small casting errors covered by ceramic *(TP2)* | Proximal surfaces shaped well *(TPR)*; better access *(TP2)* |
| **Disadvantages** | Embrasures hard to contour *(TPR)*; ceramic hard to build on joined units *(TP2)* | No porcelain adjustment later *(TPR)*; technique sensitive, joint reglazed and refired *(TP2)* |

**Books differ**

* **Sag:** TPR *(p2445)* gives it to **preceramic** (long span fired with porcelain) and says postceramic has none. TP2 *(p687)* gives it to **postceramic** (metal and porcelain at high soldering heat).
* **Finishing the porcelain:** TPR *(p2445)* completes it **before** postceramic soldering. TP2 *(p687)* finishes it only **after**.

TP2 *(p689)* adds that soldering is **not economical**."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **55 below; 0.2 gap** (0.25 in TP2).
* **55-35-10:** borax, boric acid, silica.
* **Protector, reducer, solvent.**
* **6-6-12:** 6 mm tray, 6 mm plaster, 12 mm investment.
* **Solder lingual, flame buccal.**
* **Titanium: laser**, 2.5 mm deep.
* **1075-1120 before, 920 after.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Soldering Assembly",
                "content": """Draw a retainer and a pontic in investment with a 0.2 mm gap. Mark flux in the joint, antiflux round it, solder on the lingual side and the flame on the buccal side. Add the sluiceway. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Flux vs Antiflux (TPR p2434-2435; TP2 p687)",
                "headers": ["Point", "Flux", "Antiflux"],
                "rows": [
                    ["Effect", "Helps solder flow", "Stops solder flow"],
                    ["Placed", "In the joint", "Round the joint"],
                    ["Example", "Borax, boric acid, silica", "Graphite, rouge"]
                ]
            },
            {
                "title": "Intraoral vs Working Cast Index (TPR p2436-2437)",
                "headers": ["Point", "Intraoral", "Working cast"],
                "rows": [
                    ["Made on", "Abutments", "Cast"],
                    ["If abutments moved", "Still fits", "Does not fit"],
                    ["Material", "Plaster, zinc oxide eugenol", "Model plaster, 5 mm"],
                    ["Chairside time", "More", "Less"]
                ]
            },
            {
                "title": "Soldering vs Laser Welding (TPR p2433-2435; TP2 p688)",
                "headers": ["Point", "Soldering", "Laser welding"],
                "rows": [
                    ["Filler", "Solder", "None needed (extra)"],
                    ["Heat", "High, whole assembly", "Low, local"],
                    ["Suits", "Gold alloys", "Titanium"],
                    ["Limit", "Sag, base metal", "Depth 2.5 mm, fatigue"]
                ]
            }
        ],
        "must_draw": "Soldering assembly: two units in investment with a 0.2 mm gap, flux, antiflux, lingual solder, buccal flame and sluiceway; index stages.",
        "viva_questions": [
            "Define soldering. (Answer: Uniting two pieces of metal by a filler metal whose fusion temperature is lower than theirs [TPR p2433].)",
            "Give three uses besides connectors. (Answer: Adding proximal contact, repairing casting voids and repairing one-piece FPDs that seat poorly [TPR p2433].)",
            "How much lower should the solder fuse? (Answer: At least 55 degrees C lower than the alloys [TPR p2433].)",
            "What is fineness? (Answer: Parts of pure gold in 1000 parts of alloy [TP2 p686].)",
            "Which solder suits conventional crown and bridge gold? (Answer: 600 fine [TPR p2434].)",
            "Which solder can be used for base metal alloys? (Answer: Silver-based solder [TPR p2434].)",
            "Define flux. (Answer: A substance applied to surfaces to be joined to free them from oxides and promote union, GPT8 [TPR p2434].)",
            "Give the composition of flux for noble metals. (Answer: Borax glass 55%, boric acid 35% and silica 10% [TPR p2434; TP2 p687].)",
            "Name the three functions of a flux. (Answer: Protector, reducer and solvent [TP2 p687].)",
            "What is an antiflux? (Answer: A material that prevents or confines solder flow, such as graphite or rouge [TPR p2435].)",
            "Why does soldering investment contain fused quartz? (Answer: To reduce thermal expansion [TPR p2435; TP2 p687].)",
            "What is a soldering index? (Answer: A mould that records the relative position of cast restorations before investing for soldering, GPT8 [TPR p2436].)",
            "What gap is left for solder? (Answer: 0.2 mm [TPR p2436]; 0.25 mm [TP2 p688].)",
            "When is an intraoral index better? (Answer: When the abutments have changed position after the impression [TPR p2436].)",
            "What is a sluiceway? (Answer: A triangular channel made in wax beside the joint to lead the flame through it [TPR p2439-2440].)",
            "Where are the solder and the flame placed? (Answer: Solder on the lingual side, flame at the buccal notch [TPR p2442-2443].)",
            "Give the temperatures of pre- and postceramic soldering. (Answer: 1075 to 1120 degrees C and 920 degrees C [TP2 p687].)",
            "Give one advantage of preceramic soldering. (Answer: The prosthesis can be tried in unglazed and the porcelain adjusted [TPR p2444].)",
            "Which metal is best joined by laser? (Answer: Titanium [TPR p2435-2436; TP2 p688].)",
            "What is the maximum depth of laser welding? (Answer: 2.5 mm [TP2 p688].)"
        ]
    }
]
