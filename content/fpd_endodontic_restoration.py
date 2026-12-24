# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 3: Fixed Partial Dentures
Chapter 45: Restoration of Endodontically Treated Teeth
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 45, PDF pages 2618-2694
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 28 dowel cores, PDF pages 575-580

Batch F7 Scope, Chapter 45 (5 Essay Topics):

1. Principles, Treatment Options, Mutilated Teeth & Rationale for Posts (TPR p2620-2625 | TP2 p575-576)
2. Classification of Posts; Cast vs Prefabricated (TPR p2625-2631 | TP2 p576-577)
3. Post Selection & Tooth Preparation: Length, Diameter, Ferrule, Key-way (TPR p2631-2644 | TP2 p575-578)
4. Cast Post and Core, Molar Posts & Richmond Crown (TPR p2644-2662, p2692-2694 | TP2 p577-580)
5. Prefabricated Posts, Cementation & Cores (TPR p2662-2691 | TP2 p576-577)
"""

CHAPTERS = [
    {
        "id": "fpd_ch45_principles_rationale",
        "title": "Endodontically Treated Teeth I: Principles, Treatment Options, Mutilated Teeth & Why a Post Is Used",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Restoration of Endodontically Treated Teeth",
        "reading_time": "5 min read",
        "key_points": [
            "A root-treated tooth is weak mainly because tooth structure is lost; collagen-bound water and mechanoreception are lost too (TPR p2620).",
            "The complete coverage crown is the most ideal protection (TPR p2620).",
            "Anterior: intact crown, composite; under 25% lost, crown; over 25% lost, post, core and crown (TPR p2620-2621).",
            "Posterior: under 50% lost, core and crown; over 50% lost, post, core and crown (TPR p2621).",
            "The basic purpose of a post is to retain a core (TPR p2622).",
            "Posts do not reinforce the tooth (TPR p2694); TP2 says they weaken it (TP2 p575).",
            "Coronal seal and conservation of tooth are the first two principles (TPR p2620)."
        ],
        "clinical_pearl": "Ask one question before planning a post: is there enough crown left to hold a core? If yes, leave the root alone.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3173; not a past university paper):

* **Short notes:** Management of mutilated teeth; Rationale for use of posts; Post and core crown.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Discuss the principles and treatment options for restoring endodontically treated teeth.
* **Short Notes (5 Marks each):** Why root-treated teeth fracture; Ideal requirements of a post.
* **Brief Answers (2 Marks each):** (1) Define post; (2) When does an anterior tooth need a post? (3) When does a molar need a post? (4) Two parts of a dowel core; (5) Does a post strengthen the root?"""
            },
            {
                "title": "2. Definitions & Parts",
                "content": """**Post:** "It is that part of the prosthesis usually made of metal that is fitted into a prepared canal of a natural tooth." *(TPR p2622)*

**Dowel core (post core):** "A dowel core has two parts namely a dowel and a core. The dowel is the screw component that is inserted into the root canal and the core is the retentive component, which behaves like a prepared crown for the placement of a retainer." *(TP2 p575)*

| Part *(TPR p2622)* | What it is | Significance |
| :--- | :--- | :--- |
| **Core** | Replaces the lost coronal tooth | Holds the crown |
| **Post (dowel)** | Lies in the root canal | Holds the core |
| **Ferrule** | Ring of sound tooth below the core | Prevents fracture |
| **Apical seal** | Remaining root filling | Prevents leakage to the apex |"""
            },
            {
                "title": "3. Why Root-Treated Teeth Are Weak",
                "content": """**Vitality lost, properties fall** *(TPR p2620)*

1. **Loss of collagen-bound water**, so poorer physical properties
2. **Loss of tooth structure:** access preparation and caries
3. **Absence of pulp and moisture**
4. **Effect of root canal preparation**
5. **Loss of mechanoreception**

In full-crown preparation a further large amount of tooth is lost *(TP2 p575)*."""
            },
            {
                "title": "4. Principles of Restoration",
                "content": """1. Provide a good **coronal seal**.
2. **Protect and conserve** remaining tooth structure.
3. Satisfy **functional and aesthetic** needs.
4. **Reduce stresses** and distribute them favourably within the remaining tooth.

*(TPR p2620)*

The **complete coverage crown** is the most ideal restoration. The damaged crown of the tooth needs a **core**, or a **post and core**, to retain it. The choice depends on the **extent of damage** and the **location** of the tooth *(TPR p2620)*."""
            },
            {
                "title": "5. Treatment Options",
                "content": """| Tooth | Damage to the crown | Restoration |
| :--- | :--- | :--- |
| **Anterior** | Intact except for the access opening, no discolouration | **Composite resin** in the access |
| **Anterior** | **Less than 25%** | **Complete coverage crown** |
| **Anterior** | **More than 25%** | **Post, core and crown** |
| **Posterior** | **Less than 50%** | **Core and crown** |
| **Posterior** | **More than 50%** | **Post, core and crown** |

*(TPR p2620-2621)*

**TP2 differs:** dowels are **not indicated in anterior teeth** unless the coronal tooth is **completely destroyed**, because the forces there are lateral to the long axis and the dowel does not help to withstand them *(TP2 p576)*."""
            },
            {
                "title": "6. Management of Mutilated Teeth",
                "content": """A mutilated tooth is one with a badly damaged crown (extra wording). Work in this order *(built from TPR p2620-2621, p2635, p2638 and TP2 p575)*:

1. Remove **caries, old restorations, cements, bases and unsupported tooth**.
2. **Measure** what is left and use the 25% and 50% limits above.
3. **Vital tooth with proximal caries:** a **box** in place of a groove removes the caries and gives retention and resistance *(TP2 p575)*.
4. **Two boxes within 180 degrees weaken the tooth.** Use a **pin-retained amalgam core** and a full veneer crown instead *(TP2 p575)*.
5. **Root-treated tooth:** core, or post and core.
6. Keep a **ferrule** of sound tooth, then place the crown.

The vital damaged abutment is also discussed under Chapter 33, diagnosis and treatment planning."""
            },
            {
                "title": "7. Rationale for the Use of a Post",
                "content": """TPR lists these reasons *(p2622-2623)*:

1. Decreased **moisture** content
2. **Brittleness** of pulpless teeth
3. Loss of **internal and external** tooth structure
4. An unrestored tooth resists stress less and is an **undesirable abutment**
5. Greater resistance to **horizontal and vertical forces**
6. Covering the **entire occlusal surface** reduces **vertical fracture**
7. Internal reinforcement by **anchorage in the root** resists **horizontal fracture**

**Read this with the chapter's own summary:** "posts only retain a core and do not reinforce the tooth" *(TPR p2694)*. TP2 agrees: the dowel takes up **no masticatory load** and **weakens** the tooth *(TP2 p575)*. In an answer, list the reasons and finish with this statement."""
            },
            {
                "title": "8. Ideal Requirements of a Post",
                "content": """1. **Maximum retention** of the core with **minimum removal of dentine**
2. Physical properties **compatible with dentine and core**
3. **Even distribution** of functional forces along the root
4. **Aesthetic** compatibility with the final restoration and surrounding tissue
5. **Minimal stress** during placement and cementation
6. **Resists displacement**, yet easy to **retrieve**
7. **Easy to use, safe and reliable**
8. **Reasonable cost**

*(TPR p2624-2625)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **25 in front, 50 behind:** the damage limits for a post.
* **Post holds core, core holds crown, ferrule holds the tooth.**
* A post **does not strengthen** the root.
* **Seal, save, satisfy, spread stress:** the four principles."""
            },
            {
                "title": "10. Must-Draw Diagram: Parts of a Post and Core",
                "content": """Draw a root in section with crown, core, ferrule, post and apical seal labelled. Beside it, draw the decision chart with 25% for anterior and 50% for posterior teeth. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Anterior vs Posterior Root-Treated Tooth (TPR p2620-2621)",
                "headers": ["Point", "Anterior", "Posterior"],
                "rows": [
                    ["Least treatment", "Composite in the access opening", "Core and crown"],
                    ["Limit for a post", "More than 25% of the crown lost", "More than 50% of the crown lost"],
                    ["Main force (TP2 p576)", "Lateral to the long axis", "Along the long axis (extra)"]
                ]
            },
            {
                "title": "Does a Post Strengthen the Tooth?",
                "headers": ["Source", "Statement"],
                "rows": [
                    ["TPR rationale (p2623)", "Anchorage in the root resists horizontal fracture"],
                    ["TPR summary (p2694)", "Posts only retain a core and do not reinforce the tooth"],
                    ["TP2 (p575)", "Takes no masticatory load; weakens the tooth"]
                ]
            }
        ],
        "must_draw": "Section of a tooth with crown, core, ferrule, post and apical seal; decision chart with the 25% and 50% limits.",
        "viva_questions": [
            "Define a post. (Answer: That part of the prosthesis, usually made of metal, that is fitted into a prepared canal of a natural tooth [TPR p2622].)",
            "What is the basic purpose of a post? (Answer: To retain a core [TPR p2622].)",
            "Name the two parts of a dowel core. (Answer: The dowel in the root canal and the core that behaves like a prepared crown [TP2 p575].)",
            "Why do endodontically treated teeth fracture easily? (Answer: Tooth structure is lost to access, caries and canal preparation, with loss of moisture, pulp and mechanoreception [TPR p2620].)",
            "Which restoration is ideal for them? (Answer: The complete coverage crown [TPR p2620].)",
            "Give the principles of restoring them. (Answer: Good coronal seal, conservation of tooth, function and aesthetics, and reduced, well distributed stress [TPR p2620].)",
            "How is an intact anterior tooth restored after root canal treatment? (Answer: Composite resin in the access opening, if there is no discolouration [TPR p2620-2621].)",
            "When does an anterior tooth need a post? (Answer: When more than 25% of the coronal structure is damaged [TPR p2621].)",
            "When does a posterior tooth need a post? (Answer: When more than 50% of the coronal structure is damaged [TPR p2621].)",
            "What does TP2 say about dowels in anterior teeth? (Answer: Not indicated unless the coronal tooth is completely destroyed [TP2 p576].)",
            "Does a post reinforce the tooth? (Answer: No, it only retains a core [TPR p2694]; TP2 says it weakens the tooth [TP2 p575].)",
            "Why should two boxes not be placed within 180 degrees? (Answer: The tooth is weakened and fractures [TP2 p575].)",
            "What is used instead of two boxes? (Answer: A pin-retained amalgam core and a full veneer crown [TP2 p575].)",
            "Give four ideal requirements of a post. (Answer: Maximum core retention with minimum dentine removal, dentine-like properties, even force distribution and easy retrievability [TPR p2624].)",
            "How is vertical fracture reduced? (Answer: By covering the entire occlusal surface with a restoration [TPR p2623].)"
        ]
    },
    {
        "id": "fpd_ch45_post_classification",
        "title": "Endodontically Treated Teeth II: Classification of Posts & Radicular Retainers",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Restoration of Endodontically Treated Teeth",
        "reading_time": "4 min read",
        "key_points": [
            "Six features: shape, stiffness, surface, colour, pressure on the root, fabrication (TPR p2625).",
            "Parallel posts send force apically and hold better; tapered posts wedge but save tooth (TPR p2626).",
            "Rigid: cast alloy, stainless steel, titanium, zirconia. Zirconia is the stiffest (TPR p2627).",
            "Nonrigid: glass, quartz or carbon fibre in resin; must be bonded; fewer root fractures (TPR p2628).",
            "Retention: threaded, then serrated, then smooth. Only threaded is active (TPR p2628).",
            "The cast post is the only custom-made post and its use is declining (TPR p2630).",
            "Prefabricated posts need one appointment and no laboratory cost (TPR p2631)."
        ],
        "clinical_pearl": "Read any post by its label in this order: material, shape, surface. 'Metal, parallel, serrated' tells you at once that it is rigid, does not wedge and is passive.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3172-3173; not a past university paper):

* **Essay:** Classify retainers. Discuss in detail about radicular retainers.
* **Short notes:** Classification of posts; Radicular retainers.

For the classification of retainers (extracoronal, intracoronal, radicular), see the Chapter 32 topic on retainers. For radicular retainers, use this topic with the next three.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Fibre posts; Parallel versus tapered posts; Cast post versus prefabricated post.
* **Brief Answers (2 Marks each):** (1) Active and passive posts; (2) Stiffest post material; (3) What is FRC? (4) Define cast post and core; (5) Two aesthetic posts."""
            },
            {
                "title": "2. Classification by Feature",
                "content": """| Feature *(TPR p2625)* | Types |
| :--- | :--- |
| **Shape** | Parallel; tapered |
| **Stiffness** | Rigid; nonrigid |
| **Surface** | Smooth; serrated; threaded |
| **Colour** | Aesthetic; nonaesthetic |
| **Pressure on root** | Active; passive |
| **Fabrication** | Prefabricated; custom-made (cast post) |

**TP2:** prefabricated or custom made; parallel (cylindrical) or tapering; **passive (cemented)** or **active (threaded)**. Threaded are more retentive *(TP2 p576-577)*."""
            },
            {
                "title": "3. Combined Classification (Flowchart 45.1)",
                "content": """**A. Rigid** *(TPR p2626)*

* **Metal:** tapered or parallel; each smooth, serrated or threaded
* **Ceramic:** zirconia

**B. Nonrigid (FRC)**

* **Carbon**
* **Glass:** tapered or parallel; each smooth or serrated"""
            },
            {
                "title": "4. Parallel vs Tapered",
                "content": """* **Parallel:** directs occlusal force **apically**; **more retentive**.
* **Tapered:** directs force **laterally**, a **wedging effect**; **more conservative** of tooth.

*(TPR p2626)*"""
            },
            {
                "title": "5. Rigid vs Nonrigid",
                "content": """A post **stiffer than dentine** sends stress to the area next to its **bottom** and can fracture the root. A **too flexible** post distorts and **opens the crown margins**. "Hence, the post should be resilient enough to cushion an impact and strong enough to resist permanent deformation." *(TPR p2627)*

| Point *(TPR p2627-2628)* | Rigid | Nonrigid |
| :--- | :--- | :--- |
| **Material** | Crown and bridge alloys (cast); **stainless steel, titanium, zirconia** (prefabricated) | **Glass, quartz or carbon fibres** in a resin matrix |
| **Stiffness** | **Zirconia**, then steel and titanium alloy | Low |
| **Root fracture** | More | **Less** |
| **Cementation** | Conventional or resin | **Must be adhesively bonded** |
| **Tooth removal** | More | Less; keeps dentine strength |
| **Indicated** | Vertical height **under 3-4 mm**, or **under 25%** of tooth left | **More than 25%** of tooth left; **weak teeth with flared canals** |

**Dowel metals in TP2:** stainless steel, titanium, nickel or chromium containing alloys. **Titanium, high palladium and cobalt-chromium-molybdenum** are preferred for **corrosion resistance** *(TP2 p577)*."""
            },
            {
                "title": "6. Surface & Pressure",
                "content": """| Surface *(TPR p2628-2630)* | Retention | Pressure on root |
| :--- | :--- | :--- |
| **Smooth** | Least | Passive |
| **Serrated** | Better | Passive |
| **Threaded** | **Best** | **Active:** root may fracture |"""
            },
            {
                "title": "7. Aesthetic Posts",
                "content": """* **Metal** posts are **nonaesthetic**; they may show through an all-ceramic crown *(TPR p2628)*.
* **Zirconia** and **fibre-reinforced** posts are **aesthetic**; indicated with **all-ceramic** restorations *(TPR p2628)*.
* **Glass fibre** posts can also reinforce the root surface in a **very large canal** *(TPR p2628)*.
* **Carbon** is used for posteriors; a **quartz-coated** form for anteriors *(TPR p2665)*."""
            },
            {
                "title": "8. Cast Post vs Prefabricated Post",
                "content": """**Cast post and core (GPT8):** "A one-piece foundation restoration for an endodontically treated tooth that comprises a post within the root canal and a core replacing missing coronal structure to form the tooth preparation." *(TPR p2630)*

Also called the **one-piece post**.

**Advantages:** conservative of tooth; high strength *(TPR p2630)*.

**Disadvantages** *(TPR p2630)*

1. **Time:** two appointments
2. **Wedging:** can only be tapered, and is very rigid
3. **Porosity** and casting problems
4. **Fit** may not be accurate; it is an indirect method
5. **Unaesthetic:** cannot be used with all-ceramic
6. **Cost** of the laboratory

**Prefabricated posts** *(TPR p2630-2631)*

1. **Versatile:** many configurations
2. **Diameter matches the drill**, so the fit is accurate
3. Post and core are placed separately, but in **one appointment**
4. **No laboratory cost**"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Six S-words help:** shape, stiffness, surface, shade, stress (active or passive), source (made or bought).
* **Threaded = active.** Smooth and serrated = passive.
* **Zirconia:** rigid **and** aesthetic.
* **FRC** must be **bonded**.
* **Best all-round:** parallel, serrated, cemented *(TPR p2694)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Flowchart & Force Direction",
                "content": """Draw the flowchart: posts, rigid and nonrigid, then metal, zirconia, carbon and glass. Beside it, draw a parallel post with an arrow to the apex and a tapered post with arrows to the sides. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Parallel vs Tapered Post (TPR p2626, p2634)",
                "headers": ["Point", "Parallel", "Tapered"],
                "rows": [
                    ["Force", "Apical", "Lateral, wedging"],
                    ["Retention", "More", "Less"],
                    ["Tooth removal", "More", "Less"],
                    ["Use", "Routine", "Markedly tapered canal"]
                ]
            },
            {
                "title": "Cast vs Prefabricated Post (TPR p2630-2631)",
                "headers": ["Point", "Cast", "Prefabricated"],
                "rows": [
                    ["Appointments", "Two", "One"],
                    ["Post-core joint", "One piece, cannot separate", "Two parts"],
                    ["Shape", "Tapered only", "Parallel or tapered"],
                    ["Fit", "May be inaccurate", "Matches the drill"],
                    ["Laboratory cost", "Yes", "No"],
                    ["All-ceramic crown", "Not suitable", "Zirconia or fibre is suitable"]
                ]
            },
            {
                "title": "Active vs Passive Post (TPR p2628-2630)",
                "headers": ["Point", "Active", "Passive"],
                "rows": [
                    ["Surface", "Threaded", "Smooth, serrated"],
                    ["Retention", "Best", "Less"],
                    ["Root fracture", "May occur", "Less likely"],
                    ["Best use", "Short roots", "Most cases"]
                ]
            }
        ],
        "must_draw": "Flowchart of post classification; force arrows on parallel and tapered posts.",
        "viva_questions": [
            "Classify posts by feature. (Answer: By shape, stiffness, surface, colour, pressure on the root and fabrication [TPR p2625].)",
            "How do parallel and tapered posts direct force? (Answer: Parallel posts apically; tapered posts laterally with a wedging effect [TPR p2626].)",
            "Which shape is more retentive? (Answer: Parallel [TPR p2626].)",
            "Which shape conserves more tooth? (Answer: Tapered [TPR p2626].)",
            "What happens if a post is stiffer than dentine? (Answer: Stress passes next to the bottom of the post and the root may fracture [TPR p2627].)",
            "What happens if a post is too flexible? (Answer: It distorts and opens the crown margins [TPR p2627].)",
            "Which post material is the stiffest? (Answer: Zirconia [TPR p2627].)",
            "When is a rigid post indicated? (Answer: Vertical height under 3 to 4 mm or less than 25% of the tooth remaining [TPR p2627].)",
            "What is an FRC post? (Answer: A fibre-reinforced composite post of glass, quartz or carbon fibres in a resin matrix [TPR p2628].)",
            "Give two advantages of nonrigid posts. (Answer: Less preparation and less root fracture [TPR p2628].)",
            "Which posts are active? (Answer: Threaded posts, as they press on the root [TPR p2629].)",
            "Arrange post surfaces by retention. (Answer: Threaded best, serrated better, smooth least [TPR p2628].)",
            "Name the aesthetic posts. (Answer: Zirconia and fibre-reinforced composite posts [TPR p2628].)",
            "Define cast post and core. (Answer: A one-piece foundation restoration for an endodontically treated tooth that comprises a post within the root canal and a core replacing missing coronal structure to form the tooth preparation; GPT8 [TPR p2630].)",
            "Give four disadvantages of a cast post. (Answer: Two appointments, wedging, porosity and poor aesthetics [TPR p2630].)",
            "Why is the fit of prefabricated posts accurate? (Answer: Their diameters correspond to the size of the drill [TPR p2631].)",
            "Which alloys resist corrosion best? (Answer: Titanium, high palladium and cobalt-chromium-molybdenum [TP2 p577].)"
        ]
    },
    {
        "id": "fpd_ch45_selection_preparation",
        "title": "Endodontically Treated Teeth III: Post Selection, Ferrule, Post Space & Antirotation",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Restoration of Endodontically Treated Teeth",
        "reading_time": "6 min read",
        "key_points": [
            "Selection: length, diameter, shape, surface, location (TPR p2631).",
            "Length: two-thirds of the root, or equal to the crown; leave 4 mm of gutta-percha (TPR p2631-2632).",
            "Diameter: not more than one-third of the mesiodistal root diameter, with 1 mm dentine around (TPR p2632).",
            "Ferrule: 1.5 mm of sound tooth, 360 degrees, apical to the core (TPR p2638); TP2 1-2 mm (TP2 p576).",
            "Contrabevel for cast posts, with a flame-shaped diamond (TPR p2638).",
            "Peeso reamers and Gates Glidden drills are safe-ended (TPR p2638).",
            "Antirotation: pins 0.6 mm wide and 2 mm deep, or a key-way 0.6 mm deep and 4 mm long (TPR p2642)."
        ],
        "clinical_pearl": "Length holds the post, width breaks the root. When more retention is needed go longer, not wider.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3172-3173; not a past university paper):

* **Short notes:** Ferrule; Retention form for post-retained crown; Radicular retainers.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Discuss the factors in post selection and the preparation of the tooth to receive a post.
* **Short Notes (5 Marks each):** Length of post; Antirotational features; Peeso reamers and Gates Glidden drills.
* **Brief Answers (2 Marks each):** (1) Apical seal needed; (2) Diameter rule; (3) Contrabevel; (4) Key-way dimensions; (5) Why not silver cones?"""
            },
            {
                "title": "2. Length",
                "content": """As **long as possible** without harming the **apical seal** or the root *(TPR p2631)*.

**Guidelines** *(TPR p2631-2632)*

1. **Half** the remaining length of the tooth
2. **Two-thirds** of the root length
3. Equal to the length of the **crown**
4. **Half** the length of root **contained in bone**
5. At least **4 mm of gutta-percha** left at the apex

**TP2:** crown length or two-thirds of the root, **whichever is greater**, with at least **4.0 mm** of apical fill *(TP2 p575-576)*."""
            },
            {
                "title": "3. Diameter, Shape, Surface",
                "content": """**Diameter.** Fracture resistance depends on the **root left behind** *(TPR p2632)*:

1. **Not more than one-third** of the mesiodistal root diameter
2. At least **1 mm of dentine** all round

Limiting preparation to **removal of undercuts** has also been advised *(TPR p2634)*.

**TP2's wording differs:** the canal diameter should be "**at least** 1/3rd the width of the tooth", though its figure says enlarged **to a third** of the root width. It asks for at least 1 mm of tooth structure at the **apical end** *(TP2 p578)*. Use TPR's version, one-third as the maximum.

**Shape** *(TPR p2634-2635)*

* **Parallel** preferred: better retention and stress distribution.
* **Tapered** for a markedly tapered canal. Give a **flat seat** at the occlusal end to resist apical force and prevent wedging.

**Surface** *(TPR p2635)*

* **Parallel serrated** in general; **threaded** when the root is short."""
            },
            {
                "title": "4. Location",
                "content": """Choose roots that are **round, straight and long**. Anterior roots are mostly circular in section *(TPR p2635)*.

| Tooth | Best root *(TPR p2635)* |
| :--- | :--- |
| **Maxillary molar** | Palatal |
| **Maxillary premolar** | Palatal |
| **Mandibular molar** | Distal |

**TP2** *(p576-577)*

* **Only one canal** is used, as a second adds little retention; it serves as a **stop against rotation**.
* In **premolars** beware of **proximal root concavities**, thin walls and steep tapers: risk of perforation.
* It prints "distal root of maxillary premolars" as the usual site. This looks like a misprint, since these teeth have buccal and palatal roots (extra); follow TPR.
* A **mandibular premolar** is prepared like a central incisor."""
            },
            {
                "title": "5. Coronal Preparation, Ferrule & Contrabevel",
                "content": """**Coronal tooth** *(TPR p2635; TP2 p577)*

1. Prepare for the **planned crown**.
2. Remove **caries, restorations, cements, bases** and **unsupported enamel**.
3. **Keep** all sound tooth; it braces the tooth externally.

**Ferrule** *(TPR p2638)*

* "Minimum of 1.5 mm of sound tooth structure 360° around the tooth should be present, apical to the core."
* It improves **structural integrity** and **prevents fracture**.
* **TP2:** **1-2 mm** of tooth encircling the dowel *(TP2 p576)*.

**Contrabevel** *(TPR p2638; TP2 p578)*

* For **cast posts**. A **360 degree wide bevel** on the incisal part of the coronal portion, cut with a **flame-shaped diamond**.
* The casting forms a **metal collar** that braces the tooth against fracture."""
            },
            {
                "title": "6. Instruments for the Post Space",
                "content": """**Peeso reamers and Gates Glidden drills** remove gutta-percha. They are **safe-sided and not end-cutting** *(TPR p2638)*. The blunt tip follows the **path of least resistance**, so it does not perforate *(TP2 p577)*.

| Diameter (mm) | Peeso | Gates Glidden |
| :--- | :--- | :--- |
| 0.6 | - | 1 |
| 0.7 | 1 | 2 |
| 0.9 | 2 | 3 |
| 1.1 | 3 | 4 |
| 1.3 | 4 | 5 |
| 1.5 | 5 | 6 |
| 1.7 | 6 | - |

*(TPR Table 45.1, p2640)*

For the same number, a **Peeso is one step wider** than a Gates."""
            },
            {
                "title": "7. Preparing the Post Space",
                "content": """1. The canal should be filled with **gutta-percha, not silver cones**; removing silver cones can cause **lateral perforation** *(TP2 p575)*.
2. Fix length and diameter from a **radiograph**. Records of the **root filling** also help *(TPR p2640)*.
3. Put an **endodontic stopper** on the shank *(TPR p2640)*.
4. Start with the **largest** Peeso or Gates that **fits the canal** *(TPR p2641)*.
5. Take a **radiograph with the reamer in place** *(TPR p2641)*.
6. Remove remnants of gutta-percha with a **hot condenser** *(TP2 p578)*.
7. Enlarge with **successively larger** sizes *(TPR p2641)*.
8. Use the post system's **own matching drills**, when supplied *(TPR p2641)*."""
            },
            {
                "title": "8. Antirotational Features & Errors",
                "content": """| Feature | Used with | Where | Size |
| :--- | :--- | :--- | :--- |
| **Pins** | **Prefabricated** | Greatest bulk between canal and periphery; one or two | **0.6 mm** wide, **2 mm** deep |
| **Key-way** | **Cast** | Canal orifice, area of greatest bulk; **flat-end tapering fissure bur** | **0.6 mm** deep, **4 mm** long |

*(TPR p2642)*

**TP2:** key-way with a **No. 170 bur**, 4 mm long, as deep as the bur is wide. It also **guides** the dowel during seating *(TP2 p578)*.

| Error (compiled) | Result |
| :--- | :--- |
| Post too short | Loss of retention |
| Post too wide | Root fracture |
| Under 4 mm of gutta-percha | Loss of apical seal |
| No ferrule | Tooth fracture |
| No key-way or pin | Core rotates |
| End-cutting drill in gutta-percha | Perforation |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **2/3 long, 1/3 wide, 4 left, 1 around, 1.5 up:** the five rules in one line.
* **Key-way for cast, pins for prefabricated.**
* **0.6** mm occurs in both; **2** mm for pins, **4** mm for key-way.
* **Palatal above, distal below:** the roots chosen in molars."""
            },
            {
                "title": "10. Must-Draw Diagram: Post Dimensions",
                "content": """Draw a root in section with the post: mark two-thirds of the root, 4 mm of gutta-percha, 1 mm dentine each side, one-third width and the 1.5 mm ferrule. Add the key-way at the orifice. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Pins vs Key-way (TPR p2642)",
                "headers": ["Point", "Pins", "Key-way"],
                "rows": [
                    ["Post type", "Prefabricated", "Cast"],
                    ["Site", "Between canal and periphery", "Canal orifice"],
                    ["Width or depth", "0.6 mm diameter", "0.6 mm deep"],
                    ["Length", "2 mm", "4 mm"]
                ]
            },
            {
                "title": "Ferrule vs Contrabevel (TPR p2638)",
                "headers": ["Point", "Ferrule", "Contrabevel"],
                "rows": [
                    ["What", "1.5 mm band of sound tooth, 360 degrees", "Wide bevel, 360 degrees"],
                    ["Where", "Apical to the core", "Incisal part of the coronal tooth"],
                    ["Embraced by", "Crown (extra)", "Collar of the cast core"],
                    ["Needed in", "All cases", "Cast posts"]
                ]
            },
            {
                "title": "Where the Books Differ",
                "headers": ["Point", "TPR", "TP2"],
                "rows": [
                    ["Ferrule", "1.5 mm (p2638)", "1-2 mm (p576)"],
                    ["Diameter", "Not more than one-third (p2632)", "At least one-third (p578)"],
                    ["Key-way depth", "0.6 mm (p2642)", "Width of a No. 170 bur (p578)"],
                    ["Root in premolars", "Palatal (p2635)", "Printed as distal (p577)"]
                ]
            }
        ],
        "must_draw": "Root section with post length, diameter, dentine, apical seal and ferrule marked; key-way and pins.",
        "viva_questions": [
            "Which factors govern post selection? (Answer: Length, diameter, shape, surface configuration and location [TPR p2631].)",
            "How long should a post be? (Answer: Two-thirds of the root, or equal to the crown, as long as the apical seal is kept [TPR p2631].)",
            "How much gutta-percha is left at the apex? (Answer: At least 4 mm [TPR p2632].)",
            "What is the maximum diameter? (Answer: One-third of the mesiodistal root diameter [TPR p2632].)",
            "How much dentine should surround the post? (Answer: At least 1 mm [TPR p2632].)",
            "When is a tapered post chosen? (Answer: In a significantly tapered canal, where a parallel post would need vigorous dentine removal [TPR p2634].)",
            "How is wedging of a tapered post reduced? (Answer: With a flat seat at the occlusal end of the preparation [TPR p2634-2635].)",
            "Which roots suit a post in molars? (Answer: Palatal in maxillary and distal in mandibular molars [TPR p2635].)",
            "What is a ferrule? (Answer: A minimum of 1.5 mm of sound tooth structure, 360 degrees around the tooth, apical to the core [TPR p2638].)",
            "What is the function of the ferrule? (Answer: It improves structural integrity and prevents fracture [TPR p2638].)",
            "What is a contrabevel? (Answer: A 360 degree wide bevel on the incisal part of the coronal portion, made for cast posts [TPR p2638].)",
            "Why are Peeso reamers safe? (Answer: Their tips do not cut, so they follow the path of least resistance [TP2 p577].)",
            "Give the diameter of a No. 3 Peeso and a No. 3 Gates. (Answer: 1.1 mm and 0.9 mm [TPR p2640].)",
            "Why avoid silver cones? (Answer: Their removal can perforate the root laterally [TP2 p575].)",
            "Name the two antirotational features. (Answer: Pins for prefabricated posts and a key-way for cast posts [TPR p2642].)",
            "Give the size of the key-way. (Answer: 0.6 mm deep and 4 mm long [TPR p2642].)",
            "Give the size of the pin holes. (Answer: 0.6 mm in diameter and 2 mm deep [TPR p2642].)",
            "What are the special risks in a premolar? (Answer: Perforation near proximal root concavities and thin walls [TP2 p576].)"
        ]
    },
    {
        "id": "fpd_ch45_cast_post_richmond",
        "title": "Endodontically Treated Teeth IV: Cast Post and Core, Molar Posts & Richmond Crown",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Restoration of Endodontically Treated Teeth",
        "reading_time": "6 min read",
        "key_points": [
            "Cast posts are rigid, metal, tapered and smooth; made directly or indirectly (TPR p2644).",
            "Direct: 14-gauge plastic sprue, petroleum jelly, autopolymerizing resin; build the core, then cast (TPR p2645-2647).",
            "Indirect: putty and light body impression, pattern on the cast; for multiple posts and multirooted teeth (TPR p2652).",
            "Molar: one piece if canals are parallel or convergent, two pieces if divergent (TPR p2654).",
            "TP2: 1-2 cc extra water and no liner, so the dowel comes out slightly small (TP2 p579).",
            "Vent groove along the dowel lets cement escape (TP2 p580).",
            "Richmond crown: one-piece post crown for a deep incisal overbite (TPR p2712)."
        ],
        "clinical_pearl": "Pump the resin pattern when it is doughy. Leave it still and it locks into an undercut; pull it too early and it distorts.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3173; not a past university paper):

* **Short notes:** Post and core crown; Richmond crown.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the fabrication of a custom cast post and core for a maxillary central incisor.
* **Short Notes (5 Marks each):** Direct versus indirect technique; Cast post for a molar with divergent canals.
* **Brief Answers (2 Marks each):** (1) Gauge of the sprue; (2) Why is the pattern pumped? (3) Why is no casting liner used? (4) Use of a lentulo spiral; (5) Indication of the Richmond crown."""
            },
            {
                "title": "2. Types & Overall Sequence",
                "content": """**Two methods** *(TPR p2644)*: **direct**, with the pattern made in the mouth, and **indirect**, with the pattern made on a cast.

**TP2: types of custom dowel systems** *(TP2 p577)*

1. **Prefabricated noble metal dowels** that accept a custom core
2. **Resin** pattern: preferred for **strength and dimensional stability**
3. **Wax** pattern: made in the canal around a **brass wire or paper clip**

**Sequence:** tooth preparation, canal preparation, pattern, casting, finishing and cementation *(TP2 p577)*."""
            },
            {
                "title": "3. Direct Method: Steps",
                "content": """1. Trim a **14-gauge plastic sprue** (or plastic toothpick, or stainless steel wire) so that it fits the canal *(TPR p2645)* and **slides freely** *(TP2 p579)*.
2. Cut **grooves** on it for retention and a **facial notch** for orientation *(TPR p2645)*.
3. **Lubricate** canal and surroundings with **petroleum jelly** *(TPR p2646)*.
4. Mix **autopolymerizing acrylic** to a **running consistency**. Coat the sprue and insert *(TPR p2646)*. TP2 fills the canal with fluid resin (**Duralay**) and also covers the **contrabevel** before it sets *(TP2 p579)*.
5. At the **doughy** stage, **move it up and down** to free undercuts *(TPR p2646)*.
6. Remove, look for **voids**, add resin and reseat; let it finally set **outside the mouth** *(TPR p2646)*.
7. **Build the core** with a second mix, moulded with the fingers *(TPR p2647)*.
8. **Shape the core** as a prepared tooth *(TPR p2647)*, with green stone and garnet discs *(TP2 p579)*.
9. **Sprue at the cingulum**, invest and cast *(TPR p2650; TP2 p579)*.

**Disadvantages:** much **clinical time**; if casting fails, the work is **repeated in the mouth** *(TPR p2645)*.

**TP2 options:** **parallel pins** can be added for antirotation and retention, with **nylon bristles** in the pinholes for the pattern *(TP2 p577)*."""
            },
            {
                "title": "4. Casting, Finishing & Cementation",
                "content": """| Step *(TP2 p579-580)* | Reason |
| :--- | :--- |
| Wipe the pattern with **alcohol** | Removes lubricant |
| Add **1-2 cc extra water**; **no casting liner** | Dowel shrinks; a slightly **smaller** dowel does not bind |
| **30 minutes** more burnout | Pattern removed completely |
| Cut the sprue with a **carborundum disc** | |
| If it binds, **air-abrade** till the **shiny spots** go | Frees the fit |
| Polish the core to a **satin finish** (Burlew wheel) | |
| Cut a **groove** from the apical end to the contrabevel | **Escape way** for cement |
| Load the canal with a **lentulo spiral** and seat fully | Even cement layer (extra) |

**Then:** final impression, temporary crown, permanent crown later *(TP2 p580)*.

TPR uses **conventional definitive cement** and a lentulo spiral *(TPR p2647, p2652)*."""
            },
            {
                "title": "5. Indirect Method",
                "content": """**Indications:** **multiple posts** and **multirooted teeth** *(TPR p2652)*.

1. **Putty** impression of the prepared tooth and the whole arch
2. Create space, inject **light body** into the post space and make the second impression
3. Pour the **cast** and make the post pattern on it

*(TPR p2652-2654)*

**Advantages:** less **chairside time**; a failed casting is easily **repeated**, as the cast is available *(TPR p2654)*.

The alginate and other post space impressions of TP2 are in the Chapter 37 topic on special techniques."""
            },
            {
                "title": "6. Cast Post in a Molar",
                "content": """**Convergent or parallel canals:** **one piece**, for example the palatal and distobuccal canals of an upper molar *(TPR p2654-2656)*.

**Divergent canals:** **two pieces**. Lower molar *(TPR p2662)*:

1. Prepare the mesiobuccal, distobuccal and distal canals; make the impression and cast.
2. Make the **distal post first**, overextended occlusally.
3. Wax the **other posts with the core** around it; withdraw the distal post.
4. Cast. Check that the distal post passes through the large casting.
5. Seat the **large casting**, then cement the **distal post** through it.
6. **Trim** the excess of the distal post after the cement sets.

**TP2 differs:** custom dowels are **not used in molars**, because the roots diverge *(TP2 p577)*. In a **maxillary premolar with two canals**, the second canal prevents rotation *(TP2 p577)*."""
            },
            {
                "title": "7. Post Crown (Richmond Crown)",
                "content": """"This is a one-piece post crown. It is also called 'Richmond crown'." *(TPR p2712)*

* **Indication:** **deep incisal overbite**, where there is no room for a separate core and crown.
* **Steps shown:** coronal preparation, canal preparation, post crown by the **indirect method**, cementation *(TPR p2694)*.
* **Limits (extra):** crown and post cannot be replaced separately."""
            },
            {
                "title": "8. Errors & Corrections",
                "content": """| Error (compiled from TPR p2645-2654; TP2 p579-580) | Result | Correction |
| :--- | :--- | :--- |
| No lubricant | Pattern locks | Petroleum jelly |
| Not pumped at the doughy stage | Locks into undercuts | Move up and down |
| Voids in the resin | Defective casting | Add resin, reseat |
| Normal investment expansion | Dowel binds, root stress (extra) | Extra water, no liner |
| No vent groove | Dowel does not seat | Cut the groove |
| No key-way | Dowel rotates | Key-way 4 mm |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **14 gauge, facial notch, fluid mix, pump at dough.**
* **Crown castings expand; dowel castings shrink.** That is why there is extra water and no liner.
* **Divergent = two pieces, distal cemented last.**
* **Deep bite = Richmond.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Direct Pattern & Two-Piece Molar Post",
                "content": """Draw four small roots in a row: notched sprue in the canal, sprue with resin, core built up, cast post cemented with a vent groove. Below, draw a lower molar with the distal post passing through the main casting. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Direct vs Indirect Method (TPR p2644-2654)",
                "headers": ["Point", "Direct", "Indirect"],
                "rows": [
                    ["Pattern made", "In the mouth", "On a cast"],
                    ["Chairside time", "More", "Less"],
                    ["If casting fails", "Repeat in the mouth", "Repeat on the cast"],
                    ["Best for", "Single canal (extra)", "Multiple posts, multirooted teeth"],
                    ["Impression", "None for the post", "Putty and light body"]
                ]
            },
            {
                "title": "Cast Post and Core vs Richmond Crown (TPR p2630, p2712)",
                "headers": ["Point", "Cast post and core", "Richmond crown"],
                "rows": [
                    ["Pieces", "Post-core, then a separate crown", "Post and crown in one piece"],
                    ["Space needed", "For core and crown", "Less"],
                    ["Indication", "Badly damaged crown", "Deep incisal overbite"]
                ]
            },
            {
                "title": "Resin vs Wax Pattern (TP2 p577)",
                "headers": ["Point", "Resin", "Wax"],
                "rows": [
                    ["Support in the canal", "Plastic sprue", "Brass wire or paper clip"],
                    ["Strength", "More", "Less"],
                    ["Dimensional stability", "More", "Less"]
                ]
            }
        ],
        "must_draw": "Stages of the direct resin pattern; two-piece cast post in a mandibular molar.",
        "viva_questions": [
            "How are custom-made posts categorized? (Answer: Rigid, metal, tapered and smooth [TPR p2644].)",
            "Which sprue is used in the direct method? (Answer: A 14-gauge plastic sprue [TPR p2645].)",
            "Why is a facial notch cut on the sprue? (Answer: To allow re-orientation [TPR p2645].)",
            "Which lubricant is used? (Answer: Petroleum jelly [TPR p2646].)",
            "Why is the pattern moved up and down at the doughy stage? (Answer: To free it from undercuts [TPR p2646].)",
            "Why is resin preferred to wax? (Answer: Greater strength and dimensional stability [TP2 p577].)",
            "Where is the pattern sprued? (Answer: At the cingulum [TP2 p579].)",
            "Why is extra water added and the liner omitted? (Answer: To make the dowel slightly small so that it does not bind [TP2 p579].)",
            "How long is burnout extended? (Answer: By 30 minutes [TP2 p579].)",
            "What is done if the dowel binds? (Answer: Air abrasion till the shiny spots are removed [TP2 p580].)",
            "Why is a groove cut along the dowel? (Answer: As an escape way for the luting cement [TP2 p580].)",
            "When is the indirect method indicated? (Answer: For multiple posts and posts in multirooted teeth [TPR p2652].)",
            "Give an advantage of the indirect method. (Answer: Less chairside time, and casting problems are easily repeated on the cast [TPR p2654].)",
            "How is a cast post made for divergent canals? (Answer: In two pieces [TPR p2654].)",
            "Which post is made first in a lower molar with divergent canals? (Answer: The distal post, overextended occlusally [TPR p2662].)",
            "What does TP2 say about custom dowels in molars? (Answer: They are not used because the roots are divergent [TP2 p577].)",
            "What is a Richmond crown? (Answer: A one-piece post crown [TPR p2712].)",
            "When is the Richmond crown indicated? (Answer: Deep incisal overbite with no space for a separate core and crown [TPR p2712].)"
        ]
    },
    {
        "id": "fpd_ch45_prefabricated_cementation_cores",
        "title": "Endodontically Treated Teeth V: Prefabricated Posts, Post Cementation & Cores",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Restoration of Endodontically Treated Teeth",
        "reading_time": "5 min read",
        "key_points": [
            "Dentatus: metal, tapered, threaded; screwed in, not cemented (TPR p2667-2668).",
            "ParaPost: metal, parallel, serrated; cemented; cut to length at the apical end (TPR p2673).",
            "Fibre post: etch, bond, dual-cure resin cement, light cure, composite core (TPR p2686).",
            "Cements: zinc phosphate, glass ionomer, resin; resin is indicated for FRC posts (TPR p2686-2688).",
            "Resin-modified GIC is not used for posts: expansion may fracture the root (TPR p2687).",
            "Core materials: cast, amalgam, glass ionomer, composite (TPR p2689).",
            "Post-core retention is critical with prefabricated posts (TPR p2690)."
        ],
        "clinical_pearl": "Shorten a parallel post from its apical end, never from the head. The head is what holds the core.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3173; not a past university paper):

* **Short notes:** Cementation of posts; Cores; Post and core crown.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the placement of a prefabricated post and core. Add a note on core materials.
* **Short Notes (5 Marks each):** Placement of a fibre post; Threaded posts; Retention of the post to the core.
* **Brief Answers (2 Marks each):** (1) Why is RMGIC avoided? (2) Two disadvantages of an amalgam core; (3) Foundation restoration; (4) Example of a parallel serrated post; (5) Which cement for FRC posts?"""
            },
            {
                "title": "2. Common Examples",
                "content": """| Post *(TPR p2663-2667)* | Type |
| :--- | :--- |
| **Dentatus** | Rigid, metal, **tapered, threaded** |
| **Flexi-Post** | Rigid, metal, **parallel, threaded** |
| **ParaPost** | Rigid, metal, **parallel, serrated** |
| **Mirafit** | Nonrigid **carbon**, posteriors; **quartz-coated** for anteriors |
| **Glass fibre** post | Nonrigid, tapered, smooth |
| **ParaPost Fibre Lux** | Nonrigid glass, **parallel, serrated** |
| **ParaPost Taper Lux** *(p2678)* | Nonrigid glass, **tapered, serrated** |"""
            },
            {
                "title": "3. Threaded Post (Dentatus)",
                "content": """1. **Sizes 1-6**; **short, medium, long**. Choose from a **radiograph** *(TPR p2667)*.
2. Remove **gutta-percha only with safe-sided** Peeso or Gates, with a rubber stopper *(TPR p2668)*.
3. **Final drill:** **Peeso one size more** than the post; **Gates two sizes more**. Post 4: Peeso 5, Gates 6 *(TPR p2668, p2673)*.
4. **Screw** it in with the driver until the ledged top is **flush with the incisal edge**. **No cement** is needed *(TPR p2668)*.
5. **Open the slit** at the top to hold the core *(TPR p2668)*.
6. Build up the **core** *(TPR p2668)*; reinforced glass ionomer in the case shown *(TPR p2673)*."""
            },
            {
                "title": "4. Parallel Serrated Post (ParaPost)",
                "content": """**Commonly used:** parallel walls do not wedge, serrations are passive and hold well *(TPR p2673)*.

1. Remove gutta-percha with **Peeso or Gates**.
2. Enlarge in sequence with the **kit's drills**.
3. **Try in** the post matching the final drill.
4. Too long: cut from the **apical end**.
5. Place cement in the canal with a **lentulo spiral** and **coat the post**.
6. Insert, then build the **core**, for example in composite.

*(TPR p2673, p2678)*"""
            },
            {
                "title": "5. Aesthetic Fibre Post",
                "content": """Used with **all-ceramic crowns**, by **adhesive cementation** *(TPR p2678)*.

1. Remove gutta-percha with a **Gates** drill
2. Enlarge with the **matching drills**
3. **Try in**
4. **Etch** the canal with **phosphoric acid**
5. Apply **bonding agent**; **do not cure**
6. Place **dual-cure resin cement** in the canal and on the post
7. Insert and **light cure**
8. Build a **composite core**
9. **Provisional** restoration

*(TPR p2686)*"""
            },
            {
                "title": "6. Cementation of Posts",
                "content": """**Retention in the canal depends on** *(TPR p2686)*: the **post** (material, length, surface); the **tooth left**; the **cement**.

| Cement | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Zinc phosphate** | Economical; widely used; easy to use; **easy to remove** | **Mechanical retention only**; brittle |
| **Glass ionomer** | **Adheres to dentine**; fluoride release | **Days to full strength**; water soluble; brittle; **RMGIC not used: expansion may fracture the root** |
| **Resin** | Adheres to dentine; no expansion; low solubility; **elastic, fewer root fractures**; **immediate strength**; bonds to most posts; self, light and dual cure | **Conditioning step**; **sealers may affect the bond**; expensive |

*(TPR Tables 45.2 to 45.4, p2687)*

**Selection** *(TPR p2687-2688)*

* With **enough tooth**, the type of cement has **little effect** on retention or fracture resistance.
* **Resin** improves the retention of posts.
* **Resin** is indicated for **FRC posts**.

More on each cement is in the Chapter 41 topics on luting agents."""
            },
            {
                "title": "7. Cores & Foundation Restoration",
                "content": """**Foundation restoration** is the core build-up that forms the tooth preparation (from the GPT8 wording of cast post and core, *TPR p2630*).

**Ideal requirements** *(TPR p2689)*: easy to use; **high compressive strength**; easy to manipulate; **short setting time**; **dimensional stability**; **less microleakage**; **bonds to tooth and post**.

| Material | For | Against |
| :--- | :--- | :--- |
| **Cast core** *(p2689)* | **Cannot separate** from the post | Not with all-ceramic; all drawbacks of cast posts |
| **Amalgam** *(p2690)* | High strength and modulus; easy to manipulate; good setting time and retention | **Corrosion; discolours** gingiva and dentine; **use declining** for legal, safety and environmental reasons |
| **Glass ionomer** *(p2690)* | **Anticariogenic** | **Low strength**, brittle. **Small** build-ups, mostly posterior with much dentine |
| **Resin-modified GIC** *(p2690)* | Better: **moderate** build-ups | **Not under all-ceramic** crowns |
| **Composite** *(p2690)* | Bonds; easy; rapid set; translucent or opaque; good compressive strength; **protects teeth with metal posts from fracture better** than amalgam and GIC | None listed |

**TP2 differs:** **amalgam** cores are said to be **more successful** than composite or GIC; **composite is more popular**, being easier and needing **less bulk**, so it suits smaller teeth *(TP2 p576-577)*."""
            },
            {
                "title": "8. Retention of the Post to the Core",
                "content": """* **Extremely critical** for survival of the restoration.
* A concern with **prefabricated** posts, **not** with cast ones.
* **Mechanical:** interlocking heads and roughened texture.
* **Adhesive:** fibre and zirconia posts **bond chemically** to composite.

*(TPR p2690-2691)*

**Overall choice** *(TPR p2694)*

| Situation | Post |
| :--- | :--- |
| Most cases | **Parallel, serrated, cemented** |
| Short root | **Threaded** |
| Aesthetic, all-ceramic | **Fibre-reinforced**, bonded |
| Cast post | Declining: rigid, wedging, unaesthetic, slow |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Threaded screws, serrated cements, fibre bonds.**
* **Plus one Peeso, plus two Gates.**
* **RMGIC:** never around a post, never as a core under all-ceramic.
* **Cut the apical end**, keep the head."""
            },
            {
                "title": "10. Must-Draw Diagram: Three Prefabricated Posts",
                "content": """Draw three roots side by side: a tapered threaded post with a split head and no cement; a parallel serrated post with a cement line; a fibre post with bond, resin cement and composite core. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Threaded vs Serrated vs Fibre Post (TPR p2667-2686)",
                "headers": ["Point", "Threaded (Dentatus)", "Serrated (ParaPost)", "Fibre"],
                "rows": [
                    ["Held by", "Screw threads", "Cement", "Adhesive resin"],
                    ["Pressure", "Active", "Passive", "Passive"],
                    ["Final drill", "Peeso +1, Gates +2", "Kit drill", "Kit drill"],
                    ["Best for", "Short roots", "Most cases", "All-ceramic crowns"]
                ]
            },
            {
                "title": "Amalgam vs Composite Core (TPR p2690; TP2 p576-577)",
                "headers": ["Point", "Amalgam", "Composite"],
                "rows": [
                    ["Bond to tooth", "Not listed", "Adhesive"],
                    ["Setting", "Good setting time", "Rapid"],
                    ["Colour", "Discolours tissue", "Translucent or opaque"],
                    ["Bulk (TP2)", "More", "Less, suits small teeth"],
                    ["Success", "More successful (TP2)", "Protects against fracture better (TPR)"]
                ]
            },
            {
                "title": "Zinc Phosphate vs Resin Cement for Posts (TPR p2687)",
                "headers": ["Point", "Zinc phosphate", "Resin"],
                "rows": [
                    ["Retention", "Mechanical only", "Adheres to dentine and most posts"],
                    ["Steps", "Simple", "Extra conditioning"],
                    ["Removal", "Easy", "Difficult (extra)"],
                    ["Cost", "Low", "High"]
                ]
            }
        ],
        "must_draw": "Threaded, serrated and fibre posts in section; adhesive cementation sequence for a fibre post.",
        "viva_questions": [
            "Give an example of a tapered threaded post. (Answer: Dentatus [TPR p2667].)",
            "Give an example of a parallel serrated post. (Answer: ParaPost [TPR p2664].)",
            "Is a Dentatus post cemented? (Answer: No, it is screwed in and does not need cement [TPR p2668].)",
            "Which final drill is used for a size 4 threaded post? (Answer: Peeso size 5 or Gates size 6 [TPR p2673].)",
            "How does the head of a threaded post hold the core? (Answer: Its slit is opened with an instrument [TPR p2668].)",
            "From which end is a long ParaPost cut? (Answer: The apical end [TPR p2673].)",
            "Why is the ParaPost commonly used? (Answer: Parallel walls do not wedge, and the serrated sides are passive with good retention [TPR p2673].)",
            "Give the steps for a fibre post after try-in. (Answer: Etch, bond without curing, dual-cure resin cement, insert, light cure and composite core [TPR p2686].)",
            "On what does retention of a post in the canal depend? (Answer: The post, the remaining tooth structure and the cement [TPR p2686].)",
            "Which cements are used for posts? (Answer: Zinc phosphate, glass ionomer and resin [TPR p2686-2687].)",
            "Why is resin-modified glass ionomer not used for posts? (Answer: Its expansion may fracture the root [TPR p2687].)",
            "Which cement is indicated for FRC posts? (Answer: Resin cement [TPR p2688].)",
            "What may affect resin bonding in the canal? (Answer: Root canal sealers [TPR p2687].)",
            "Name the core materials. (Answer: Cast metal, amalgam, glass ionomer and composite resin [TPR p2689].)",
            "Why is the use of amalgam cores declining? (Answer: Legislative, safety and environmental reasons [TPR p2690].)",
            "When is a glass ionomer core used? (Answer: Small build-ups, mostly posterior, where much sound dentine remains [TPR p2690].)",
            "Which core material does TP2 call most successful? (Answer: Amalgam, although composite is more popular [TP2 p576].)",
            "How do fibre posts hold a composite core? (Answer: By chemical bonding [TPR p2691].)",
            "Which post suits most clinical situations? (Answer: A parallel, serrated, cemented post [TPR p2694].)"
        ]
    }
]
