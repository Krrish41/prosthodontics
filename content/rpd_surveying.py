# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 2: Removable Partial Dentures
Chapter 23: Surveying
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 23, PDF pages 1322-1385
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 18, PDF pages 327-347 (first column)

Batch R4 Scope, Chapter 23 (6 Essay Topics):

1. Surveying I: Dental Surveyor, Parts, Tools & Uses (TPR p1324-1337; TP2 p327-333)
2. Surveying II: Step-by-Step Survey of the Diagnostic Cast & Tripoding (TPR p1338-1341, p1365-1373; TP2 p332-338)
3. Surveying III: Path of Insertion & Factors Affecting It (TPR p1342-1363; TP2 p341-344)
4. Surveying IV: Guiding Planes (TPR p1364-1365; TP2 p344-347)
5. Surveying V: Survey Lines & Undercut Gauges (TPR p1373-1377; TP2 p330-332, p334)
6. Surveying VI: Master Cast, Block Out, Relief, Crowns & Attachments (TPR p1334-1337, p1377-1384; TP2 p334-340)

Major connectors, which start on TP2 p347, are in Chapter 21.
"""

CHAPTERS = [
    {
        "id": "rpd_ch23_surveyor_parts_uses",
        "title": "Surveying I: Dental Surveyor, Its Parts, Tools & Uses",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Surveying",
        "reading_time": "13 min read",
        "key_points": [
            "A surveyor is a paralleling instrument that locates and delineates the contours and relative positions of abutment teeth (TPR p1325).",
            "First used by Dr A.J. Fortunati (TPR p1324), in 1918 (TP2 p327). First commercial surveyor: Ney, 1923 (TPR p1324).",
            "Horizontal arm: fixed in Ney, swivels in Jelenko (Wills), jointed in Williams (TPR p1326).",
            "Six parts: platform, table, vertical arm, horizontal arm, surveying arm, tools (TPR p1326-1327).",
            "Four tools: analysing rod, carbon marker, undercut gauge, wax trimmer (TPR p1327-1328).",
            "The analysing rod is always the first tool used (TPR p1327; TP2 p329).",
            "The cast is never tilted more than 10 degrees (TPR p1339; TP2 p328)."
        ],
        "clinical_pearl": "Every tool of the surveyor stays vertical. Only the cast moves. So the vertical rod is the path of insertion, and tilting the cast is how you choose it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3155-3156; not a past university paper):

* **Long Essays:** (a) Define surveyor. What are the principles of surveying. Draw the diagram of surveyor and list out its uses. (b) Define surveyor. Write parts and explain the uses of surveyor. (c) Write in brief the importance of dental cast surveyor in designing biologically acceptable removable partial denture.
* **Short Notes:** Surveyor; Surveyor draw figure and mark parts; Undercut gauge and their application in surveying.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define surveying; (2) Name three types of surveyor; (3) What is the analysing rod? (4) Sizes of undercut gauge; (5) Who first used a surveyor?

> **Survey:** "The procedure of locating and delineating the contour and position of the abutment teeth and associated structures before designing a removable partial denture." *(TPR Reference, p1325)*

> **Survey:** "The procedure of locating or delineating the contour and position of the abutment teeth and associated structures before designing a removable partial denture" (GPT-1). *(TP2 Reference, p327)*

> **Surveying:** "An analysis and comparison of the prominence of intraoral contours associated with the fabrication of a dental prosthesis." *(TPR Reference, p1325)*

> **Surveying:** "An analysis and comparison of the prominence of intraoral contours associated with the fabrication of a prosthesis" (GPT). *(TP2 Reference, p327)*

> **Surveyor:** "A paralleling instrument used in construction of a dental prosthesis to locate and delineate the contours and relative positions of abutment teeth and associated structures." *(TPR Reference, p1325)*

> **Surveyor:** "An instrument used in the construction of a removable partial denture to locate and delineate the contours and relative positions of abutment teeth and associated structures" (GPT). *(TP2 Reference, p327)*

> **Denture design:** "A planned visualization of the form and extent of a dental prosthesis arrived at after a study of all factors involved" (GPT). *(TP2 Reference, p327)*

TP2 also quotes three general meanings of survey *(p327)*: "To examine as to condition, value, or situation; to appraise"; "To determine the form and position of a given entity by means of taking linear and angular measurements"; "To inspect or scrutinize". It calls the dental one the most relevant."""
            },
            {
                "title": "2. History & Why a Surveyor Is Needed",
                "content": """*(TPR p1324; TP2 p327)*

* Until the **1950s** most partial dentures were designed by **eyeballing**. This was arbitrary.
* **Dr A.J. Fortunati** is thought to be the first to use a mechanical device to find the parallelism of tooth surfaces. TP2 gives the year as **1918**.
* The **J.M. Ney Company** made the first commercial dental surveyor in **1923** (Ney surveyor).
* An acrylic partial denture can be trimmed until it fits. A **cast metal** one cannot. Guesswork creates **uncontrolled forces** on teeth and ridge.

### Importance in a biologically acceptable denture

This is a question bank essay. The points are collected from TPR p1324, p1364 and p1384, and TP2 p327 and p342:

1. **One clear path.** The denture goes in and comes out as a single unit, without interference.
2. **Controlled retention.** The clasp tip enters a **measured** undercut, so the force on the abutment is known.
3. **Rigid parts above, flexible parts below** the height of contour.
4. **Lower height of contour.** The clasp sits lower, so there is **less rotational force** on the tooth.
5. **Guiding planes** reduce wedging forces and food entrapment.
6. **Undesirable undercuts** are blocked out or removed, so tissue is not injured.
7. **Relief** protects thin mucosa from pressure.
8. **Surgery and mouth preparation** are planned before they are done."""
            },
            {
                "title": "3. Principles & Objectives of Surveying",
                "content": """### Principles

Neither book gives a list called "principles". These are the rules both follow *(TPR p1339-1346; TP2 p327-335)*:

1. The surveyor is a **parallelometer**. It compares surfaces with **one vertical line**.
2. The vertical arm **represents the path of insertion**.
3. Survey starts with the **occlusal plane horizontal (0 degree tilt)**.
4. **Dislodging forces** act perpendicular to the horizontal plane. So a **retentive undercut must exist at 0 degree tilt**.
5. An undercut is **relative**. It changes with the angle of view, that is, with the tilt.
6. Tilt no more than **10 degrees**. More would need excessive mouth opening.
7. The final tilt must be **recorded** by tripoding.

### Objectives *(TP2 p327)*

1. Position the **rigid and flexible** components for good retention and bracing.
2. Find a **path of insertion** without interference.
3. Mark the **height of contour** of hard or soft tissue above an undercut.
4. Mark the **survey lines** on the teeth.
5. Mark the **undesirable undercuts**, which the denture must not enter."""
            },
            {
                "title": "4. Types of Surveyor",
                "content": """*(TPR p1326-1327; TP2 p327-330)*

| Feature | Ney | Jelenko (Wills) | Williams |
| :--- | :--- | :--- | :--- |
| **Horizontal arm** | **Fixed** | **Swivels** around the vertical arm | **Split and jointed** in the middle; revolves |
| **Surveying arm** | **Passive**; positioned by a locking device | **Spring loaded** | Spring mounted; locks at any position *(TP2)* |
| **Carbon marker** | **Circular** in section | **Triangular** in section | Not stated |
| **Undercut gauge** *(TP2)* | **Circular bead**; one gauge for each size | **Fan-shaped bead**; one gauge measures several sizes | Not stated |
| **Table** *(TP2)* | Ball and socket joint | Ball and socket joint | **Gimbal stage** table |
| **Remark** *(TP2)* | **Most widely used** | Swivel arm introduced by **Dr Nobel Wills** | **More flexible**; used for **precision attachments** |"""
            },
            {
                "title": "5. Parts of a Surveyor",
                "content": """*(TPR p1326-1327; TP2 p328-329)*

| Part | What it is | Function |
| :--- | :--- | :--- |
| **1. Surveying platform** | Metal base **parallel to the floor** | Carries the table and the vertical arm |
| **2. Surveying table** | **Base and cast holder**, joined by a **ball and socket joint** | Locks the cast; lets it **tilt** in any direction. TP2: its height can also change |
| **3. Vertical arm** | Rises from the platform | Supports the horizontal arm |
| **4. Horizontal arm** | At **right angles** to the vertical arm | Carries the surveying arm at its free end |
| **5. Surveying arm** | Drops vertically from the horizontal arm; moves **up and down** | Carries the **mandrel** at its lower end |
| **6. Surveying tools** | Held in the **mandrel** | Analyse, mark, measure and trim |

In some surveyors the vertical arm has a **small chamber** to store the tools *(TP2 Fig 18.3)*."""
            },
            {
                "title": "6. Surveying Tools",
                "content": """*(TPR p1327-1328; TP2 p329-330)*

| Tool | What it is | Use |
| :--- | :--- | :--- |
| **Analysing rod** (paralleling tool) | Solid cylindrical **metal rod**; touches the tooth like a **tangent** | **First tool.** Finds the height of contour, parallelism and undercuts; first idea of the path of insertion |
| **Carbon marker** | Like a pencil lead | Draws the **survey line**. Replaces the rod in the same relation to the cast |
| **Undercut gauge** | Vertical rod with a **circular metal plate** at the tip | Measures the **amount and location** of the undercut |
| **Wax trimmer (wax knife)** | Blade | Trims **block out wax** and **wax patterns** parallel to the path |

### Undercut gauge: a short note

1. The **shank** touches the **height of contour**. The **projection (bead)** touches the tooth in the undercut *(TPR p1327-1328)*.
2. The undercut equals the **distance between the edge of the bead and the shank** *(TP2 Fig 18.7b)*.
3. All gauges have the same shank. Only the size of the bead varies.
4. **Application:** the gauge is chosen first, for the alloy. The place where the bead and shank both touch is where the **retentive terminal** ends.

| Source | Sizes (inch) |
| :--- | :--- |
| **TPR** *(p1328)* | 0.010, 0.020, 0.030 |
| **McCracken**, in TP2 *(p330)* | 0.010, 0.020, 0.030 |
| **Stewart**, in TP2 *(p330)* | 0.010, 0.015, 0.020 |

A **0.010 inch** undercut is ideal for chrome alloys. Gold and wrought alloys can use more *(TPR p1346)*."""
            },
            {
                "title": "7. Uses of a Surveyor",
                "content": """| Use | TPR *(p1333)* | TP2 *(p333)* |
| :--- | :--- | :--- |
| 1. Survey the **diagnostic cast** (TP2: and the primary cast) | Yes | Yes |
| 2. **Tripoding** | Yes | Yes |
| 3. **Transfer** the tripod marks to another cast | Under tripoding | Yes |
| 4. Survey the **master cast** | Yes | Yes |
| 5. Contour **wax patterns** | Yes | Yes |
| 6. Contour **crowns** and cast restorations | Yes | Yes |
| 7. Place **internal attachments** | Yes | Yes |
| 8. Place **internal rests** | Yes | Yes |
| 9. Do **mouth preparation on the cast** to see the result | Not listed | Yes |
| 10. Survey **ceramic veneer crowns** before the final glaze | Under crowns | Yes |

* **Diagnostic cast:** finds the most favourable tilt.
* **Tripoding:** see the next topic.
* **Master cast:** beading, block out and relief.
* The other uses are described in **Surveying VI**."""
            },
            {
                "title": "8. Errors & Corrections",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Marking before analysing | Survey line drawn for the wrong tilt | Always start with the analysing rod *(TP2 p329)* |
| Tilt over 10 degrees | Mouth cannot open enough | Use surgery, recontouring or crowns *(TPR p1339)* |
| Undercut created only by tilting | No resistance to vertical dislodging force | Undercut must exist at 0 degrees *(TPR p1345)* |
| Undercut measured by eye | Wrong force on the abutment | Use the gauge *(TPR p1346)* |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Fortunati, 1918. Ney, 1923.**
* **Ney** fixed and circular; **Jelenko** swivel, spring loaded, triangular; **Williams** jointed.
* **Mandrel** holds the tool.
* **Order of tools:** rod, carbon, gauge, trimmer.
* **Gauges:** 0.010, 0.020, 0.030 inch.
* **Chrome:** 0.010 inch.
* **Tilt:** 10 degrees at most."""
            },
            {
                "title": "10. Must-Draw Diagram: Parts of a Surveyor",
                "content": """Draw the platform, the table with a cast on its ball and socket joint, the vertical arm, horizontal arm, surveying arm and mandrel. Beside it draw the four tools. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Ney vs Jelenko vs Williams Surveyor (TPR p1326-1327; TP2 p328-330)",
                "headers": ["Point", "Ney", "Jelenko (Wills)", "Williams"],
                "rows": [
                    ["Horizontal arm", "Fixed", "Swivels", "Split and jointed"],
                    ["Surveying arm", "Passive, locked", "Spring loaded", "Spring mounted, locks anywhere (TP2)"],
                    ["Carbon marker", "Circular", "Triangular", "Not stated"],
                    ["Undercut gauge", "Circular bead", "Fan-shaped bead", "Not stated"],
                    ["Special use", "Most widely used", "Swivel arm by Dr Nobel Wills", "Precision attachments"]
                ]
            },
            {
                "title": "Analysing Rod vs Carbon Marker (TPR p1327; TP2 p329)",
                "headers": ["Point", "Analysing rod", "Carbon marker"],
                "rows": [
                    ["Order", "First", "After the tilt is fixed"],
                    ["Leaves a mark", "No", "Yes, the survey line"],
                    ["Use", "Find undercuts and parallelism", "Record the height of contour"],
                    ["Material", "Metal", "Carbon, like a pencil lead"]
                ]
            }
        ],
        "must_draw": "Labelled surveyor (platform, table, vertical arm, horizontal arm, surveying arm, mandrel and tool) with the four tools beside it.",
        "viva_questions": [
            "Define surveyor. (Answer: A paralleling instrument used in construction of a dental prosthesis to locate and delineate the contours and relative positions of abutment teeth and associated structures [TPR p1325].)",
            "Define surveying. (Answer: An analysis and comparison of the prominence of intraoral contours associated with the fabrication of a dental prosthesis [TPR p1325].)",
            "Who first used a surveyor? (Answer: Dr A.J. Fortunati [TPR p1324], in 1918 [TP2 p327].)",
            "Which was the first commercial surveyor? (Answer: The Ney surveyor, 1923 [TPR p1324].)",
            "How were dentures designed before? (Answer: By eyeballing, until the 1950s [TPR p1324].)",
            "Name three types of surveyor. (Answer: Ney, Jelenko or Wills, and Williams [TPR p1326].)",
            "How do they differ? (Answer: The horizontal arm is fixed in Ney, swivels in Jelenko, and is split and jointed in Williams [TPR p1326].)",
            "Which surveyor has a spring loaded surveying arm? (Answer: Jelenko; it is passive in Ney [TPR p1327].)",
            "Name the parts of a surveyor. (Answer: Platform, table, vertical arm, horizontal arm, surveying arm and tools [TPR p1326-1327].)",
            "Which joint lets the table tilt? (Answer: Ball and socket joint [TPR p1326].)",
            "What is the mandrel? (Answer: The holder for the tools at the lower end of the surveying arm [TPR p1326].)",
            "Which tool is used first? (Answer: The analysing rod [TPR p1327].)",
            "What is its other name? (Answer: Paralleling tool [TPR p1327].)",
            "What shape is the carbon marker? (Answer: Circular in Ney and triangular in Jelenko surveyors [TPR p1327].)",
            "How does an undercut gauge work? (Answer: The rod touches the height of contour while the circular projection touches the undercut [TPR p1327-1328].)",
            "What sizes of gauge are available? (Answer: 0.010, 0.020 and 0.030 inch [TPR p1328]; Stewart gives 0.010, 0.015 and 0.020 inch [TP2 p330].)",
            "Which gauge is ideal for chrome alloys? (Answer: 0.010 inch [TPR p1346].)",
            "Give the uses of a surveyor. (Answer: Survey the diagnostic cast, tripoding, survey the master cast, contour wax patterns and crowns, place internal attachments and internal rests [TPR p1333].)",
            "Why is a surveyor called a parallelometer? (Answer: It determines the relative parallelism of surfaces of teeth or other areas on a cast [TP2 p327].)"
        ]
    },
    {
        "id": "rpd_ch23_surveying_tripoding",
        "title": "Surveying II: Step-by-Step Survey of a Diagnostic Cast & Tripoding",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Surveying",
        "reading_time": "12 min read",
        "key_points": [
            "Start at 0 degree tilt, with the occlusal plane parallel to the base (TPR p1338; TP2 p332).",
            "Tilt is named from the view of a person behind the cast: lowering the front is an anterior tilt (TPR p1339).",
            "Anteroposterior tilt changes the guiding planes; lateral tilt changes the undercuts (TPR p1341).",
            "Order: rod, tilt, tripod, carbon marker, undercut gauge (TPR p1338-1377).",
            "Tripoding: three widely spaced marks in one horizontal plane (TPR p1367-1368; TP2 p336).",
            "Two methods: tissue surface indexing and art portion indexing (TPR p1366-1371).",
            "Transfer landmarks: distal marginal ridge and lingual cusp tip of first premolars, incisal edge of lateral incisor (TPR p1372; TP2 p338)."
        ],
        "clinical_pearl": "Three points fix a plane. A stool with three legs never rocks, and a cast with three marks can always be put back in exactly the same position.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3155-3156; not a past university paper):

* **Long Essays:** (a) What is a surveyor? Mention its uses and describe step-by-step procedure of surveying a diagnostic cast. (b) Discuss in detail how surveyor is utilized in selecting the path of insertion and removable of RPD. Add a note on tripoding.
* **Short Note:** Tripodisation.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define tripoding; (2) What is zero tilt? (3) What is an anterior tilt? (4) Name the two methods of tripoding; (5) Landmarks used to transfer tripod marks.

> **Tripod marking:** "Those marks or lines drawn on a cast in a single plane perpendicular to the survey rod to assist with repositioning the cast on a dental surveyor in a previously defined orientation." *(TPR Reference, p1365)*

> **Path of placement:** "Path of placement is the direction in which the restoration moves from the point of initial contact of its rigid parts with the supporting teeth to its terminal resting position, with rest seated and the denture base in contact with the tissues". *(TP2 Reference, p333)*

> **Scribe:** "to write, trace, or mark by making a line or lines with a pointed instrument" (GPT). *(TP2 Reference, p330)*"""
            },
            {
                "title": "2. Objectives of Surveying the Diagnostic or Primary Cast",
                "content": """**Main objective** *(TPR p1338)*: find the **most desirable path of placement**, which removes or reduces interference to placement and removal. In practice this means the **most favourable tilt** of the cast. It is done **before the treatment plan** is made.

**TP2 lists** *(p333-334)*

1. Path of placement with the **least interference and best aesthetics**.
2. Proximal surfaces that can become **guiding planes**.
3. Locate and measure the **retentive areas**.
4. Soft tissue and bony **interferences** to be removed.
5. The **height of contour**.
6. Undesirable undercuts for **block out**.
7. **Record the cast position**.
8. Plan the **mouth preparation:** guiding planes and rest seats.

**Which cast?** The **diagnostic cast** is surveyed before the plan. The **primary cast** is surveyed after preprosthetic preparation. If no such preparation is needed, the diagnostic cast serves as the primary cast *(TP2 p333)*."""
            },
            {
                "title": "3. Step-by-Step Procedure",
                "content": """*(TPR p1338-1377; TP2 p332-336)*

1. **Mount the cast.** Lock it in the holder with the **occlusal plane parallel to the base**. The **anterior teeth face the vertical arm**. This is the **horizontal, or 0 degree, tilt**.
2. **Position the arms.** Set the height so that the tool can reach at least **three spaced points** on the cast, down to the soft tissue undercuts. Lock it *(TP2)*. TP2 notes that the horizontal arm of a Ney surveyor cannot be adjusted vertically, so its surveying arm is adjusted instead.
3. **Analyse.** Fix the **analysing rod** in the mandrel. Move the cast against it. Look for **favourable and unfavourable** undercuts, parallel proximal surfaces and interferences.
4. **Create what is missing.** If there is no retentive undercut at 0 degrees, plan **recontouring, dimpling or a crown**.
5. **Choose the tilt.** Tilt the cast only to improve the result, up to **10 degrees**. Balance retentive undercuts, interferences, aesthetics and guiding planes.
6. **Tripod** the cast to record the final tilt.
7. **Mark the survey line** on all the remaining teeth with the **flat side of the carbon marker** *(TP2)*.
8. **Measure the undercut** with the gauge where the retentive terminal will end. Mark the spot. This need **not** be at the gingival crevice *(TP2 p334)*.
9. **Survey the soft tissue** that the denture will cover. Mark its height of contour. Add any surgery to the plan.
10. **Draw the design** on the cast. It then guides the **mouth preparation**.

### Why the teeth are surveyed *(TP2 p334-335)*

| Aim | Point to remember |
| :--- | :--- |
| **Height of contour** | Rigid parts above it; flexible parts below it. If it is absent, make a **dimple** or a **crown** |
| **Depth of undercut** | Deeper undercut needs a **more flexible** alloy; so it guides the choice of alloy |
| **Undesirable undercuts** | **Blocked out** up to the height of contour |
| **Parallelism of abutments** | Path is usually parallel to their **long axis**; correct it by enamel contouring or restorations |
| **Path of insertion** | Tilt until the long axis of the abutment is **vertical** |"""
            },
            {
                "title": "4. Tilting the Cast",
                "content": """*(TPR p1339-1341; TP2 p332-336)*

**Named from behind.** The operator looks at the cast **from the rear**. The side that is **lowered** gives the name.

| Tilt | What is lowered | Main effect |
| :--- | :--- | :--- |
| **Anterior** | Front of the cast | **Guiding planes** |
| **Posterior** | Back of the cast | **Guiding planes**; reduces an anterior labial undercut *(p1354)* |
| **Right lateral** | Right side | Increases **buccal undercuts on the right** *(p1346)* |
| **Left lateral** | Left side | Increases **buccal undercuts on the left** |

**Limit:** 10 degrees from the horizontal. Tilting the cast is the same as **opening the jaw** by that angle *(TP2 p336)*.

**When to tilt:** only after analysing the cast at 0 degrees *(TP2 p332)*. For a deep **unilateral** soft tissue undercut, tilt until it disappears when viewed from above *(TP2 p333)*.

**Aim** *(TPR p1374; TP2 p333)*: as many teeth as possible should have a **medium survey line**.

TP2 *(p332-333)* does **not prefer** tilting as a way to **create** a retentive undercut. It is done only to improve the position of the **non-retentive** clasps."""
            },
            {
                "title": "5. Tripoding: Method 1, Tissue Surface Indexing",
                "content": """**Purpose:** to put the cast back on the surveyor in the **same tilt**. If the tilt is lost, the rest seats, guiding planes and dimples prepared for it become useless *(TP2 p336)*.

### TPR method *(p1366-1371)*

1. Lock the cast on the table at the **final tilt**.
2. Lock the **vertical height** of the tool so that it touches the **tissue surface**. The **horizontal arm stays free**.
3. Fix an **undercut gauge** in the mandrel. Press it to make **three widely divergent marks**.
4. Highlight each mark in pencil with a **cross inside a circle**.
5. Keep the marks **away from the framework design**.

The three marks are in **one horizontal plane**. A carbon marker may be used, but it can **smudge**.

### TP2 method *(p336-337)*

1. Use a **carbon marker trimmed to 45 degrees**.
2. Touch the tissue **lingual to the teeth**. Lock the horizontal arm at that height.
3. Swing the surveying arm and mark **two more points**.
4. Use the **side, not the tip**, of the marker. The tip wears and gives a false reading.
5. Accentuate each point with two crossing lines about **4 mm** long inside a circle."""
            },
            {
                "title": "6. Tripoding: Method 2, Art Portion Indexing",
                "content": """*(TPR p1371; TP2 p337)*

1. Hold the **analysing rod** against the side of the cast **base (art portion)**.
2. Scribe a line beside it with a **sharp instrument**.
3. Make **three lines:** one on the **posterior** surface and one on **each lateral** surface.
4. To reposition the cast, tilt it until **all three lines are parallel** to the surveyor blade.

TP2 also gives scribing a vertical line on the base as an alternative to tripoding."""
            },
            {
                "title": "7. Transferring Tripod Marks",
                "content": """*(TPR p1372-1373; TP2 p337-338)*

| Transfer | Method |
| :--- | :--- |
| **Master cast to refractory cast** | The cast is **duplicated**. **Scored** marks copy themselves; pencil or carbon marks do not |
| **Diagnostic (primary) cast to master cast** | No duplication. Use **three extra marks on anatomic landmarks** |

### The three landmarks

1. **Distal marginal ridge** of the first premolar on one side.
2. **Lingual cusp tip** of the first premolar on the **opposite** side.
3. **Incisal edge** of the lateral incisor.

### Steps

1. Reposition the diagnostic cast by its tripod marks.
2. Mark the three landmarks **in one plane**.
3. Replace it with the master cast.
4. Tilt the master cast until the marker touches the **same three landmarks** in the same way.
5. Lock it. The orientation is now the same."""
            },
            {
                "title": "8. Errors & Corrections",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Cast tilted before analysis | Undercut may not exist at 0 degrees | Analyse first *(TP2 p332)* |
| Tripod marks close together | Position is not precise | Spread them widely *(TPR p1367)* |
| Marks inside the design | They are lost or covered | Place them elsewhere *(TPR p1367)* |
| Horizontal height moved during marking | Points are not in one plane | Lock it *(TP2 p337)* |
| Marker tip used | It wears; false reading | Use the side *(TP2 p337)* |
| Pencil marks only | Do not transfer to a refractory cast | Score the cast *(TPR p1372)* |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Zero tilt:** occlusal plane parallel to the base; front teeth face the vertical arm.
* **View from behind.** Lowered part names the tilt.
* **Anteroposterior:** guiding planes. **Lateral:** undercuts.
* **Tripod:** three marks, one plane, cross in a circle.
* **Two methods:** tissue surface; art portion.
* **Transfer:** distal marginal ridge, lingual cusp tip, incisal edge.
* **Score**, do not only draw."""
            },
            {
                "title": "10. Must-Draw Diagram: Tilts & Tripoding",
                "content": """Draw a cast at zero, anterior and lateral tilt under a vertical rod. Below, draw a cast from above with three circled crosses, and the base with three scribed lines. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Tissue Surface vs Art Portion Indexing (TPR p1366-1371)",
                "headers": ["Point", "Tissue surface indexing", "Art portion indexing"],
                "rows": [
                    ["Marks", "Three points", "Three lines"],
                    ["Site", "Tissue surface of the cast", "Posterior and two lateral surfaces of the base"],
                    ["Tool", "Undercut gauge or carbon marker", "Analysing rod and a sharp instrument"],
                    ["Repositioning", "Tool touches all three marks", "All three lines parallel to the blade"]
                ]
            },
            {
                "title": "Anteroposterior vs Lateral Tilt (TPR p1339-1346)",
                "headers": ["Point", "Anterior or posterior tilt", "Right or left tilt"],
                "rows": [
                    ["Main effect", "Guiding planes", "Amount of retentive undercut"],
                    ["Used for", "Proximal surfaces; anterior ridge undercut", "Even retention; unilateral interference"],
                    ["Limit", "10 degrees", "10 degrees"]
                ]
            },
            {
                "title": "Tripoding: TPR vs TP2 (TPR p1366-1371; TP2 p336-337)",
                "headers": ["Point", "TPR Reference", "TP2 Reference"],
                "rows": [
                    ["Preferred tool", "Undercut gauge", "Carbon marker trimmed to 45 degrees"],
                    ["Carbon marker", "Possible, but smudges", "Use the side, not the tip"],
                    ["Mark", "Cross and circle", "Two 4 mm lines in a circle"]
                ]
            }
        ],
        "must_draw": "Cast at zero, anterior and lateral tilt under a vertical rod; three circled tripod marks in one plane; three lines on the art portion.",
        "viva_questions": [
            "What is the objective of surveying a diagnostic cast? (Answer: To determine the most desirable path of placement that eliminates or minimizes interference [TPR p1338].)",
            "What is zero tilt? (Answer: The occlusal plane is parallel to the base [TPR p1338].)",
            "Which way do the anterior teeth face? (Answer: They face the vertical arm of the surveyor [TPR p1338].)",
            "From where is tilt described? (Answer: From the view of a person looking at the cast from the rear [TPR p1339].)",
            "What is an anterior tilt? (Answer: The anterior part of the cast is lowered [TPR p1339].)",
            "Why not tilt beyond 10 degrees? (Answer: The patient could not open the mouth sufficiently [TPR p1339].)",
            "What does an anteroposterior tilt change? (Answer: The guiding planes [TPR p1341].)",
            "What does a lateral tilt change? (Answer: The amount of retentive undercut [TPR p1341].)",
            "What does a right lateral tilt do? (Answer: Increases undercuts on the buccal surfaces of the teeth on the right [TPR p1346].)",
            "What is tripoding? (Answer: Recording the final tilt so that the cast can be placed back on the surveyor in the same position [TPR p1334, p1366].)",
            "Name the two methods. (Answer: Tissue surface indexing and art portion indexing [TPR p1366, p1371].)",
            "Where must tripod marks not be placed? (Answer: On areas involved in the framework design [TPR p1367].)",
            "Why is an undercut gauge preferred to a carbon marker? (Answer: Carbon may smudge [TPR p1371].)",
            "Which part of the carbon marker is used for tripoding? (Answer: The side, because the tip may abrade [TP2 p337].)",
            "Where are the lines in art portion indexing? (Answer: One posterior and one on each lateral surface of the base [TPR p1371].)",
            "Why score the cast rather than draw? (Answer: Scored marks transfer when the cast is duplicated [TPR p1372].)",
            "Which landmarks are used to transfer the marks? (Answer: Distal marginal ridge of a first premolar, lingual cusp tip of the opposite first premolar, incisal edge of the lateral incisor [TPR p1372].)",
            "What happens if the tilt is lost? (Answer: Rest seats, guiding planes and dimples made for that path become useless [TP2 p336].)",
            "Where is the depth of the undercut measured? (Answer: At the level where the retentive terminal will be placed, not always at the gingival crevice [TP2 p334].)"
        ]
    },
    {
        "id": "rpd_ch23_path_of_insertion",
        "title": "Surveying III: Path of Insertion & Factors Affecting It",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Surveying",
        "reading_time": "11 min read",
        "key_points": [
            "Path of placement: the specific direction in which a prosthesis is placed on the abutment teeth, GPT8 (TPR p1325).",
            "The path is always parallel to the vertical arm of the surveyor (TPR p1342).",
            "Class III, Class II with a modification, and usually Class IV: single path. Class I: multiple paths (TPR p1342; TP2 p341).",
            "Four factors: retentive undercuts, interferences, aesthetics, guiding planes (TPR p1334).",
            "TP2 adds the denture base, the vertical minor connector and the origin of the approach arm (TP2 p342).",
            "Retentive undercuts must be present at 0 degree tilt (TPR p1345).",
            "A posterior tilt closes an unsightly anterior space (TPR p1360)."
        ],
        "clinical_pearl": "Think of a drawer. With two side walls it slides one way only. With no back wall it can swing. Class III is the drawer with walls; Class I is the one without.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3155; not a past university paper):

* **Long Essay:** Discuss in detail how surveyor is utilized in selecting the path of insertion and removable of RPD. Add a note on tripoding.
* **Short Notes:** Path of insertion in RPD; Factors influencing the path of insertion on removable prosthesis.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define path of insertion; (2) Why does Class I have multiple paths? (3) Name the factors; (4) What is a gum fit denture? (5) Interferences in the mandible.

> **Path of placement:** "the specific direction in which a prosthesis is placed on the abutment teeth" (GPT8). *(TPR Reference, p1325)*

> **Path of insertion:** "the direction in which a prosthesis is placed upon and removed from the abutment teeth" (GPT). *(TP2 Reference, p341)*

> **Aesthetics:** "Aesthetics is a pleasure feeling obtained due to the visual perception of an object." *(TP2 Reference, p342)*

TP2 describes the path of insertion, or **path of withdrawal**, as the **angle** made by the direction of the denture with the remaining teeth during insertion *(p341)*."""
            },
            {
                "title": "2. Single or Multiple Paths",
                "content": """*(TPR p1342; TP2 p341)*

| Kennedy class | Paths | Reason |
| :--- | :--- | :--- |
| **Class I** | **Multiple** | No posterior guide plane |
| **Class II, modification 1** | **Single** | The tooth-bound side has two guide planes; the **rigid major connector** joins the sides |
| **Class III** | **Single** | Guide planes on the abutments at **both ends** |
| **Class IV** | **Usually single** | Parallel to the proximal surfaces of the abutments |

**To reduce the paths in Class I:** prepare **additional guide planes on the lingual surfaces** of the remaining teeth.

**Where abutments are not parallel** *(TP2 Fig 18.35)*:

* Do **not** simply relieve the denture. Reduce or upright the **teeth**, so that retention is kept.
* If the teeth are tipped but **parallel to each other**, change the path to match their long axis."""
            },
            {
                "title": "3. Factors Affecting the Path: Overview",
                "content": """| Factor | TPR *(p1334, p1345)* | TP2 *(p342)* |
| :--- | :--- | :--- |
| Retentive undercuts | Yes | Yes |
| Interferences | Yes | Yes |
| Aesthetics | Yes | Yes |
| Guiding planes | Yes | Yes |
| **Denture base** | Not listed | Yes |
| **Location of the vertical minor connector** | Not listed | Yes |
| **Origin of the approach arm** | Not listed | Yes |

It may be impossible to get the best of **every** factor. One may have to be compromised. **Clinical judgment** decides, without loss of quality *(TPR p1345)*."""
            },
            {
                "title": "4. Factor 1: Retentive Undercuts",
                "content": """*(TPR p1345-1346; TP2 p342)*

**The most important rule:** a retentive undercut must be present at **horizontal (0 degree) tilt**. Dislodging forces are **perpendicular to the horizontal plane**. An undercut made only by tilting does not resist them.

1. Check the **buccal surface** of the abutments with the **analysing rod**.
2. **No undercut?** Create one. **Recontour** the buccal surface if the change is slight. Otherwise make a **crown**.
3. **Undercut present?** The tilt may be changed to:
    * increase desirable and decrease undesirable undercuts;
    * **share the undercuts evenly** between abutments, for uniform retention;
    * **lower the height of contour**, so that the clasp sits in the gingival third.
4. Draw the survey line, then find the spot with the **undercut gauge:** **0.010 inch** for chrome; more for gold and wrought alloys.
5. Place the retentive terminal at the **mesiobuccal or distobuccal line angle**, in the **gingival third** of the clinical crown.

**Advantages of a height of contour between the gingival and middle thirds** *(TP2 p342)*

* Aesthetic position of the clasp.
* Less **rotational force** on the abutment.
* Less force transferred to the abutment."""
            },
            {
                "title": "5. Factor 2: Interferences",
                "content": """**Causes:** teeth, soft tissue undercuts, and bony prominences or exostoses. Remove them by **tilting**, or rarely by **surgery** *(TPR p1349-1350)*. If surgery cannot be done, alter the path *(TP2 p342)*.

### Mandible *(TPR p1350; TP2 p342)*

| Interference | Problem | Solution |
| :--- | :--- | :--- |
| **Lingual tori** | Relief under the connector makes it thin, or it crowds the tongue | Relief if possible; otherwise **surgery** |
| **Lingual tilt of posterior teeth** (drift mesiolingually) | If bilateral, the connector stands away from the mucosa: tongue interference and **food entrapment** | **Unilateral:** tilt. **Bilateral:** labial bar, lingual retention, recontouring, crowns or orthodontic uprighting |
| **Area lingual to the retromolar pad** | Undercut | **Unilateral:** lateral tilt. **Bilateral:** trim the acrylic base; rarely surgery |
| **Bony prominence** buccal to canine and premolars | Blocks the base and the bar clasp | **Mild:** tilt. **Severe:** surgery |

### Maxilla *(TPR p1353-1354; TP2 p342)*

| Interference | Problem | Solution |
| :--- | :--- | :--- |
| **Palatal torus** | Under the major connector | **Change the connector** (horseshoe) or surgery |
| **Bony undercut** buccal to a posterior ridge | Relief leaves a space: food entrapment, less stability | **Surgery** |
| **Facial tipping of posterior teeth** | **High** survey line: clasp is unaesthetic and overloads the tooth; tissue undercut prevents a **bar clasp** | **Unilateral:** tilt. **Bilateral, slight:** recontour. **Severe:** crown |
| **Anterior ridge undercut** | Blocks the flange | **Posterior tilt**, or no flange: teeth placed directly on the ridge, a **gum fit** denture |"""
            },
            {
                "title": "6. Factor 3: Aesthetics",
                "content": """*(TPR p1358-1363; TP2 p342-343)*

### Hide the clasp

1. **Tilt** to lower the height of contour. The tip then sits in the **gingival third**.
2. Choose a clasp with less metal, such as an **I-bar**.

TP2 reminds you to **balance aesthetics and function**.

### Place the front teeth naturally

| Problem | Result | Solution |
| :--- | :--- | :--- |
| Teeth beside the space have **drifted** (space not filled early) | Replacement teeth look too small | **Recontour or disk** the proximal surfaces. This also makes guide planes. Otherwise crowns |
| **Large undercut** on the proximal surfaces beside an anterior space | With a vertical path, a **visible space** and food entrapment | **Posterior tilt**. The path becomes more **labial** and the space closes. TP2 adds selective grinding |

TP2 mentions drifting especially in **Kennedy Class IV**, where the space has become shorter."""
            },
            {
                "title": "7. Factor 4 & the Three Extra Factors of TP2",
                "content": """| Factor | How it affects the path |
| :--- | :--- |
| **Guiding planes** | The path is always **parallel** to them. More guide planes mean **fewer paths** *(TPR p1364; TP2 p343)* |
| **Denture base** *(TP2 p343)* | A distal extension base that extends **anteriorly** on both sides embraces the abutments and limits the paths |
| **Vertical minor connector** *(TP2 p343-344)* | Joins the auxiliary rest to the major connector. It lies parallel to a guide plane, so it limits the paths |
| **Origin of the approach arm** *(TP2 p344)* | The loop of a bar clasp can **catch on a tissue undercut**. If the arm cannot be changed, the path is altered |

**When the path is altered for a bar clasp** *(TP2 p344)*: the clasp no longer resists **vertical** displacement. It resists only along the new path. **Guide planes** and other factors then resist the vertical pull.

Guiding planes have their own topic, **Surveying IV**."""
            },
            {
                "title": "8. How the Surveyor Selects the Path",
                "content": """1. Mount at **0 degrees** and use the analysing rod.
2. **Undercuts:** check that each abutment has one.
3. **Interferences:** find what blocks the path.
4. **Guide planes:** tilt **anteroposteriorly** to find the most parallel proximal surfaces.
5. **Balance:** tilt **laterally** to even out the undercuts.
6. **Aesthetics:** check the anterior space and the clasp height.
7. Accept a tilt within **10 degrees**. List what still needs surgery, recontouring or crowns.
8. **Tripod** the cast.

*(Sequence arranged from TPR p1338-1364.)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Class I:** multiple. **II mod 1, III, IV:** single.
* **Four factors** *(TPR)*; **seven** *(TP2)*.
* **Undercut at 0 degrees** is the first rule.
* **Tori:** relief or surgery. **Palatal torus:** horseshoe.
* **Bilateral lingual tilt:** labial bar.
* **Anterior ridge undercut:** posterior tilt or gum fit.
* **Ugly mesial space:** posterior tilt.
* **I-bar:** least metal."""
            },
            {
                "title": "10. Must-Draw Diagram: Paths & Interferences",
                "content": """Draw a bounded space with one vertical arrow and a free end with several arrows. Below, draw an anterior tooth with a mesial undercut and the space left, then the same tooth tilted posteriorly with no space. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Single vs Multiple Paths of Insertion (TPR p1342; TP2 p341)",
                "headers": ["Point", "Single path", "Multiple paths"],
                "rows": [
                    ["Seen in", "Class III, II with modification, usually IV", "Class I"],
                    ["Guide planes", "At both ends of the space", "At one end only"],
                    ["Support", "Tooth borne side controls", "Distal extension"],
                    ["To control", "No extra step", "Extra lingual guide planes"]
                ]
            },
            {
                "title": "Unilateral vs Bilateral Interference (TPR p1350-1354)",
                "headers": ["Interference", "Unilateral", "Bilateral"],
                "rows": [
                    ["Lingual tilt of lower teeth", "Tilt the cast", "Labial bar, recontouring, crowns, uprighting"],
                    ["Lingual to the retromolar pad", "Lateral tilt", "Trim the base; rarely surgery"],
                    ["Facial tipping of upper teeth", "Tilt the cast", "Recontour, or crown if severe"]
                ]
            }
        ],
        "must_draw": "Single path in a bounded space and multiple paths in a free end; anterior mesial undercut before and after a posterior tilt.",
        "viva_questions": [
            "Define path of placement. (Answer: The specific direction in which a prosthesis is placed on the abutment teeth, GPT8 [TPR p1325].)",
            "Define path of insertion according to TP2. (Answer: The direction in which a prosthesis is placed upon and removed from the abutment teeth, GPT [TP2 p341].)",
            "The path is parallel to which part of the surveyor? (Answer: The vertical arm [TPR p1342].)",
            "Which class has multiple paths? (Answer: Kennedy Class I [TPR p1342].)",
            "How are they reduced? (Answer: By additional guide planes on the lingual surfaces of other teeth [TPR p1342].)",
            "Why does Class II modification 1 have a single path? (Answer: The guide planes on the tooth-bound side control it [TPR p1342].)",
            "Name the factors affecting the path. (Answer: Retentive undercuts, interferences, aesthetics and guiding planes [TPR p1345].)",
            "What does TP2 add? (Answer: Denture base, location of the vertical minor connector and origin of the approach arm [TP2 p342].)",
            "Why must undercuts exist at zero tilt? (Answer: Dislodging forces are perpendicular to the horizontal plane [TPR p1345].)",
            "What if there is no undercut? (Answer: Recontour the buccal surface, or make a crown [TPR p1346].)",
            "Where is the retentive terminal placed? (Answer: At the mesiobuccal or distobuccal line angle in the gingival third [TPR p1346].)",
            "Name three causes of interference. (Answer: Teeth, soft tissue undercuts and bony prominences [TPR p1349].)",
            "How are bilateral lingually tilted lower molars managed? (Answer: Labial bar, lingual retention, recontouring, crowns or orthodontic uprighting [TPR p1350].)",
            "What is done for a palatal torus? (Answer: Change the major connector design or remove it surgically [TPR p1353].)",
            "Why not relieve a buccal bony undercut? (Answer: The space traps food and reduces stability [TPR p1353].)",
            "What is a gum fit denture? (Answer: Teeth are placed directly on the ridge without a denture flange [TPR p1354].)",
            "How is an anterior mesial undercut managed? (Answer: By a posterior tilt, which makes the path more labial and closes the space [TPR p1360].)",
            "Which clasp shows the least metal? (Answer: The I-bar [TPR p1359].)",
            "How does the denture base limit the paths? (Answer: By extending anteriorly on both sides to embrace the abutment [TP2 p343].)"
        ]
    },
    {
        "id": "rpd_ch23_guiding_planes",
        "title": "Surveying IV: Guiding Planes",
        "badge": "5-Mark Short Note",
        "category": "Removable Partial Dentures: Surveying",
        "reading_time": "7 min read",
        "key_points": [
            "Guiding planes are vertically parallel surfaces on abutment teeth that direct the path of placement and removal (TPR p1325).",
            "They are prepared on proximal or axial surfaces; they do not occur naturally (TPR p1364; TP2 p346).",
            "Height: 2-3 mm occlusogingivally, about two-thirds of the crown from the marginal ridge (TPR p1364).",
            "Width: two-thirds of the distance between the cusp tips, or one-third of the tooth width (TPR p1364).",
            "The metal that slides on them is the proximal plate (TP2 p344-345).",
            "They reduce wedging, resist horizontal forces and add retention (TPR p1364-1365).",
            "Contact in the occlusal third is preferred (TP2 p345)."
        ],
        "clinical_pearl": "A guiding plane is a rail, and the proximal plate is the wheel that runs on it. Rails must be parallel to each other or the train will not move.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3155; not a past university paper):

* **Short Note:** Guide planes.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define guiding planes; (2) Dimensions of a guiding plane; (3) What is a proximal plate? (4) Four functions of guiding planes; (5) Advantages of guiding planes on anterior teeth.

> **Guiding planes:** "Vertically parallel surfaces on abutment teeth oriented so as to contribute to the direction of the path of placement and removal of a removable dental prosthesis" (GPT8). *(TPR Reference, p1325)*

> **Guiding planes:** "Two or more vertically parallel surfaces of abutment teeth so oriented as to direct the path of placement and removal of removable partial dentures" (GPT). *(TP2 Reference, p344)*"""
            },
            {
                "title": "2. Where They Are & What Touches Them",
                "content": """*(TPR p1364; TP2 p344-345)*

* On the **proximal or axial** surfaces of **primary and secondary** abutments.
* **Rigid** parts of the denture, such as minor connectors, touch them.
* They must be **parallel to the path of insertion**.

| Proximal plate | What it is | Touches |
| :--- | :--- | :--- |
| **Of the direct retainer** | Tissue surface of the **clasp body** | Guide plane on the **primary** abutment |
| **Of the minor connector** | Surface of the minor connector to the **auxiliary rest**, in the embrasure | Guide plane on the **secondary** abutment |

When the denture is seated, the plate and the plane are in **intimate contact**. TP2 prefers contact in the **occlusal third, near the marginal ridge**, because this area is easy to recontour. A **long** plane needs excessive reduction of the tooth *(Fig 18.50)*."""
            },
            {
                "title": "3. Form & Dimensions",
                "content": """| Dimension | Value | Source |
| :--- | :--- | :--- |
| **Width** | **Two-thirds** of the distance between the buccal and lingual cusp tips, **or one-third** of the buccolingual width of the tooth | TPR p1364 |
| **Height** | About **two-thirds** of the crown length, from the marginal ridge cervically | TPR p1364 |
| **Height in general** | **2-3 mm** occlusogingivally | TPR p1364; TP2 p346 |
| **Surface** | **Flat**, with **no undercuts** | TP2 p346 |

**Where the books pull apart:** TPR's two-thirds of the crown can be more than 2-3 mm. Both books then give **2-3 mm** as the working figure."""
            },
            {
                "title": "4. How They Are Prepared",
                "content": """*(TPR p1364; TP2 p346)*

1. Use the **analysing rod**. Tilt the cast **anteroposteriorly** until the proximal surfaces are as parallel as possible.
2. **Recontour the enamel** (enameloplasty) on those surfaces.
3. Rarely, a **crown** is needed. The plane is then shaped in the **wax pattern** or the cast restoration.
4. On the **lingual** surface of a crown, a **ledge** in the wax pattern gives a plane for the **reciprocal arm**.

This is done during **prosthetic mouth preparation**. The clinical procedure is in Chapter 25."""
            },
            {
                "title": "5. Types",
                "content": """**By function and location** *(TP2 p346)*

1. On abutments of a **tooth-supported** partial denture.
2. On abutments of a **distal extension** base.
3. On the **lingual surfaces** of abutments, next to the minor connector of an auxiliary rest.
4. On **anterior** abutments.

### Advantages on anterior teeth *(TP2 p346)*

1. **Parallelism** for stabilization.
2. Less **wedging** between teeth.
3. Less **space** between the abutment and the denture.
4. More **retention**.
5. Better **aesthetics**, because no space is seen."""
            },
            {
                "title": "6. Functions",
                "content": """| Function | Source |
| :--- | :--- |
| 1. **Easier** insertion and removal | TPR p1364; TP2 p346 |
| 2. **Resist horizontal forces** (stabilize the denture) | TPR p1365; TP2 p347 |
| 3. Reduce **wedging forces** on the abutments | TPR p1365; TP2 p346 |
| 4. **Stabilize individual teeth** | TPR p1365; TP2 p347 |
| 5. Reduce the **space** and food entrapment; TP2: less block out, better hygiene | TPR p1365; TP2 p347 |
| 6. Contribute to **retention**. TP2: **frictional and indirect** retention | TPR p1365; TP2 p347 |
| 7. **Limit multiple paths** of insertion | TP2 p343 |"""
            },
            {
                "title": "7. Errors & Corrections",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Planes not parallel | Denture binds, or teeth are wedged | Check with the surveyor *(TP2 p340)* |
| Plane not parallel to the path | Undesirable force on the abutment | Same tilt for all *(TPR p1364)* |
| Plane too long | Excess tooth reduction | Keep to the occlusal third, 2-3 mm *(TP2 p345-346)* |
| Too few planes in Class I | Multiple paths | Add lingual planes *(TPR p1342)* |

"Denture binds" is added here; the books say only that parallelism is essential."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Never natural.** Always prepared.
* **Width:** two-thirds between the cusp tips.
* **Height:** 2-3 mm.
* **Proximal plate** slides on it.
* **Clasp body:** primary abutment. **Minor connector:** secondary abutment.
* **Path is always parallel** to the guide planes."""
            },
            {
                "title": "9. Must-Draw Diagram: Guiding Planes",
                "content": """Draw two abutments beside a bounded space with flat, parallel proximal planes 2-3 mm high, and the proximal plates sliding down them. Beside it draw an occlusal view with the width marked. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Guiding Plane vs Proximal Plate (TP2 p344-345)",
                "headers": ["Point", "Guiding plane", "Proximal plate"],
                "rows": [
                    ["Part of", "The tooth", "The denture"],
                    ["Made of", "Enamel or crown surface", "Metal of the framework"],
                    ["Form", "Flat, 2-3 mm high", "Fits the plane closely"],
                    ["Role", "Rail", "Slides on the rail"]
                ]
            },
            {
                "title": "Primary vs Secondary Abutment Guide Planes (TP2 p344-345)",
                "headers": ["Point", "Primary abutment", "Secondary abutment"],
                "rows": [
                    ["Contacts", "Body of the clasp", "Vertical minor connector"],
                    ["Linked to", "Direct retainer", "Auxiliary rest"],
                    ["Site", "Proximal surface beside the space", "Embrasure or lingual surface"]
                ]
            }
        ],
        "must_draw": "Bounded space with parallel proximal guiding planes 2-3 mm high and proximal plates; occlusal view showing the width of the plane.",
        "viva_questions": [
            "Define guiding planes. (Answer: Vertically parallel surfaces on abutment teeth oriented so as to contribute to the direction of the path of placement and removal of a removable dental prosthesis, GPT8 [TPR p1325].)",
            "On which surfaces are they prepared? (Answer: Proximal or axial surfaces of the teeth [TPR p1364].)",
            "Do they occur naturally? (Answer: No, the clinician prepares them [TP2 p346].)",
            "How wide is a guiding plane? (Answer: Two-thirds of the distance between the buccal and lingual cusp tips, or one-third of the buccolingual width [TPR p1364].)",
            "How high is it? (Answer: In general 2 to 3 mm occlusogingivally [TPR p1364].)",
            "Which tilt is used to find them? (Answer: Anteroposterior tilt, with the analysing rod [TPR p1364].)",
            "What is a proximal plate? (Answer: The surface of the clasp body or minor connector that contacts the guide plane [TP2 p345].)",
            "Which third of the tooth should it contact? (Answer: Preferably the occlusal third, near the marginal ridge [TP2 p345].)",
            "Give four functions. (Answer: Easy insertion, resistance to horizontal force, less wedging, stabilization of teeth, less food entrapment, more retention [TPR p1364-1365].)",
            "What kinds of retention do they add? (Answer: Indirect and frictional retention [TP2 p347].)",
            "How are they made in a crown? (Answer: In the wax pattern, parallel to the path; a lingual ledge serves the reciprocal arm [TPR p1364].)",
            "Name the types. (Answer: For tooth-supported dentures, for distal extension bases, on lingual surfaces, and on anterior abutments [TP2 p346].)",
            "Advantage on anterior teeth? (Answer: Better aesthetics, because the space between tooth and denture is avoided [TP2 p346].)",
            "Why does Class I need extra planes? (Answer: To limit multiple paths of insertion [TPR p1342].)"
        ]
    },
    {
        "id": "rpd_ch23_survey_lines",
        "title": "Surveying V: Survey Lines, Near Zone & Far Zone",
        "badge": "10-Mark Essay Model",
        "category": "Removable Partial Dentures: Surveying",
        "reading_time": "9 min read",
        "key_points": [
            "A survey line is the height of contour marked on the cast by the carbon marker (TPR p1325; TP2 p330).",
            "Blatterfein divided the tooth into a near zone, next to the space, and a far zone (TPR p1373; TP2 p330).",
            "Four survey lines: high, medium, low, diagonal (TPR p1374-1376; TP2 p331).",
            "Medium is the most desirable; both circumferential and bar clasps suit it (TPR p1374).",
            "High: wrought wire combination clasp, or a ring clasp on a lone tilted tooth (TPR p1376).",
            "Diagonal: reverse circlet, hairpin, T or modified T (TPR p1375).",
            "Low: difficult to place any retentive arm; change the contour (TPR p1376)."
        ],
        "clinical_pearl": "The survey line is a coastline. Rigid metal stays on land, above it. Only the flexible tip may go into the water, below it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3155-3156; not a past university paper):

* **Short Notes:** Survey lines; Near zone and far zone.

**Predicted** (no past university papers available):

* **Long Essay:** Define survey line. Describe Blatterfein's classification and the clasps used for each.
* **Brief Answers (2 Marks each):** (1) Define survey line; (2) Define height of contour; (3) What is the near zone? (4) Clasp for a high survey line; (5) Which survey line is most desirable?

> **Survey line:** "A line produced on a cast by a surveyor marking the greatest prominence of contour in relation to the planned path of placement of a restoration." *(TPR Reference, p1325)*

> **Survey line:** "A line drawn on a tooth or teeth of a cast by means of a surveyor for the purpose of determining the positions of the various parts of a clasp or clasps" (GPT). *(TP2 Reference, p330)*

> **Survey line:** "A line produced on a cast of a tooth by a surveyor or scriber marking the greatest height of contour in relation to the chosen path of insertion of a planned restoration" (GPT). *(TP2 Reference, p330)*

> **Height of contour:** "A line encircling a tooth and designating its greatest circumference at a selected axial position determined by a dental surveyor." *(TPR Reference, p1325)*

> **Height of contour:** "A line encircling a tooth designating it's greatest circumference at a selected position" (GPT). *(TP2 Reference, p330)*"""
            },
            {
                "title": "2. How a Survey Line Is Marked",
                "content": """*(TPR p1377; TP2 p329-330, p334)*

1. Fix the **final tilt** and **tripod** the cast.
2. Replace the analysing rod with the **carbon marker**. It keeps the same relation to the cast.
3. Move the cast against the **flat surface** of the marker.
4. A line forms on the **most convex** part of each tooth.
5. Mark **every** remaining tooth separately. The line varies with the shape of the tooth.

**Why it matters:** rigid parts of the clasp go **above** the line. Flexible parts go **below** it.

**The line changes when the tilt changes.** It belongs to one path of insertion only."""
            },
            {
                "title": "3. Near Zone & Far Zone",
                "content": """*(TPR p1373; TP2 p330-331)*

**Blatterfein** divided the abutment into two halves by a **vertical line through the centre** of the tooth.

| Zone | Where it is |
| :--- | :--- |
| **Near zone** | The half **next to the edentulous space** |
| **Far zone** | The half **away from the space**, next to the adjacent tooth |

TP2 applies this to both the **buccal and lingual** surfaces. It also calls the proximal surface beside the space the near zone, and the other proximal surface the far zone.

**Significance:** the zone that holds the undercut decides the clasp. An undercut in the **far zone** suits a simple circlet. An undercut in the **near zone** suits a bar, reverse circlet or hairpin clasp. *(The second and third sentences link this to the clasp topics of Chapter 21.)*"""
            },
            {
                "title": "4. Blatterfein's Classification of Survey Lines",
                "content": """| Line | TPR: near zone to far zone *(p1374-1376)* | TP2: near zone to far zone *(p331)* |
| :--- | :--- | :--- |
| **Medium** | **Middle** third to **gingival** third | **Occlusal** third to **middle** third |
| **Diagonal** | Near the **occlusal** third to the **gingival** third | **Occlusal** third to **cervical** third |
| **High** | **Occlusal** third in both | **Occlusal** third in both |
| **Low** | **Gingival** third in both | Closer to the **cervical** third in both |

**The books differ only on the medium line.** TPR's line is one third lower than TP2's. **Answer: from the occlusal third near the rest to the middle third**, the usual medium line."""
            },
            {
                "title": "5. Each Line: Where It Occurs & Its Clasp",
                "content": """*(TPR p1374-1376; TP2 p331-332)*

| Line | Seen in | Clasp in TPR | Clasp in TP2 |
| :--- | :--- | :--- | :--- |
| **Medium** | Produced by a good tilt | **Circumferential and bar** | Aker's or Roach; **Aker's preferred** |
| **Diagonal** | **Buccal** surface of **canines and premolars** | **Reverse circlet, hairpin; T, modified T** | Reverse circlet; reverse action (hairpin) or ring; **L or T** Roach clasp |
| **High** | **Inclined** teeth; TP2: also a crown much wider at the occlusal level than at the cemento-enamel junction | **Wrought wire combination** clasp for the deep undercut; **ring** clasp on a lone-standing tilted abutment | **Wrought wire** clasp |
| **Low** | **Opposite side** of a tilted tooth with a high line | **Reciprocal arm** only; retentive arm is difficult | **Modified T** clasp *(p331)*; or see below |

### Managing a high line *(TPR p1376)*

Change it to a medium line by **tilting, recontouring or crowning**.

### Managing a low line

The undercut is very close to the gingiva, so hygiene is difficult *(TP2 p331)*.

1. TPR: change the contour by **tilting, recontouring or crowning**.
2. TP2 gives four designs:
    * A **bracing arm** on the low line, with a **retentive wrought wire** clasp on the opposite side.
    * An **extended clasp**.
    * **Recontouring** with a crown.
    * Using a **proximal undercut**.

**Goal of tilting:** give the **greatest number of teeth a medium survey line** *(TP2 p331)*."""
            },
            {
                "title": "6. No Survey Line, No Undercut",
                "content": """*(TP2 p334)*

A flat surface has no height of contour and no undercut. Two solutions:

1. **Dimpling:** a small depression in the enamel for the clasp tip.
2. **Crown** with the right contour.

The **depth** of the undercut then guides the **alloy**. A deeper undercut needs a more flexible material."""
            },
            {
                "title": "7. Errors & Corrections",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Tilt changed after marking | Line is no longer valid | Mark after tripoding *(TPR p1373)* |
| Cast clasp in a deep high-line undercut | Too rigid | Wrought wire clasp *(TP2 p331)* |
| Bar clasp with a high line and tissue undercut | Arm cannot seat | Avoid it *(TPR p1353-1354)* |
| Retentive tip on a low line | Tip near the gingiva; poor hygiene | Reciprocal arm there; retention elsewhere *(TP2 p331)* |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Blatterfein:** zones and lines.
* **Near:** beside the space. **Far:** beside the next tooth.
* **Medium:** best; any clasp.
* **High:** wrought wire or ring.
* **Diagonal:** canines and premolars; reverse circlet, hairpin, T.
* **Low:** opposite a high line; reciprocal arm."""
            },
            {
                "title": "9. Must-Draw Diagram: Four Survey Lines",
                "content": """Draw five teeth: one with near and far zones, and one each for the medium, diagonal, high and low lines. Write the clasp under each. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Four Survey Lines (TPR p1374-1376)",
                "headers": ["Line", "Near zone", "Far zone", "Clasp"],
                "rows": [
                    ["Medium", "Middle third", "Gingival third", "Circumferential or bar"],
                    ["Diagonal", "Near the occlusal third", "Gingival third", "Reverse circlet, hairpin, T, modified T"],
                    ["High", "Occlusal third", "Occlusal third", "Wrought wire combination; ring"],
                    ["Low", "Gingival third", "Gingival third", "Reciprocal arm; change the contour"]
                ]
            },
            {
                "title": "Near Zone vs Far Zone (TPR p1373; TP2 p330-331)",
                "headers": ["Point", "Near zone", "Far zone"],
                "rows": [
                    ["Position", "Next to the edentulous space", "Away from the space"],
                    ["Neighbour", "Denture", "Adjacent tooth"],
                    ["In a diagonal line", "Line is high", "Line is low"]
                ]
            },
            {
                "title": "High vs Low Survey Line (TPR p1376; TP2 p331)",
                "headers": ["Point", "High", "Low"],
                "rows": [
                    ["Undercut", "Deep", "Very close to the gingiva"],
                    ["Tooth", "Surface toward which it leans", "Opposite surface"],
                    ["Clasp", "Wrought wire", "Reciprocal arm; modified T (TP2)"],
                    ["Correction", "Tilt, recontour or crown", "Tilt, recontour or crown"]
                ]
            }
        ],
        "must_draw": "Tooth with near and far zones; medium, diagonal, high and low survey lines with the clasp for each.",
        "viva_questions": [
            "Define survey line. (Answer: A line produced on a cast by a surveyor marking the greatest prominence of contour in relation to the planned path of placement of a restoration [TPR p1325].)",
            "Define height of contour. (Answer: A line encircling a tooth and designating its greatest circumference at a selected axial position determined by a dental surveyor [TPR p1325].)",
            "Who described the near and far zones? (Answer: Blatterfein [TPR p1373].)",
            "What is the near zone? (Answer: The half of the tooth adjacent to the edentulous space [TPR p1373].)",
            "Name the four survey lines. (Answer: Medium, diagonal, high and low [TPR p1374-1376].)",
            "Describe the medium line. (Answer: Middle third in the near zone to gingival third in the far zone [TPR p1374]; TP2 says occlusal third to middle third [TP2 p331].)",
            "Which clasps suit a medium line? (Answer: Both circumferential and bar clasps [TPR p1374]; Aker's is preferable [TP2 p331].)",
            "Where is a diagonal line common? (Answer: On the buccal surface of canines and premolars [TPR p1375].)",
            "Which clasps suit a diagonal line? (Answer: Reverse circlet, hairpin, T or modified T [TPR p1375].)",
            "What produces a high line? (Answer: Inclined teeth [TPR p1376].)",
            "Which clasp suits a high line? (Answer: A wrought wire combination clasp, for the deep undercut [TPR p1376].)",
            "When is a ring clasp used? (Answer: On a lone-standing, tilted abutment with a high survey line [TPR p1376].)",
            "Where does a low line occur? (Answer: On the side opposite a high survey line in a tilted tooth [TPR p1376].)",
            "What can be placed on a low line? (Answer: The reciprocal arm [TPR p1376].)",
            "Why is a retentive tip avoided there? (Answer: The undercut is very close to the gingiva and hygiene is difficult [TP2 p331].)",
            "How is a high line made medium? (Answer: By tilting, recontouring or crowning [TPR p1376].)",
            "What is dimpling? (Answer: Creating a small depression in the tooth to engage the clasp tip when there is no undercut [TP2 p334].)",
            "When is the line marked? (Answer: After the final path is selected and the cast is tripoded [TPR p1373].)"
        ]
    },
    {
        "id": "rpd_ch23_master_cast_blockout_relief",
        "title": "Surveying VI: Master Cast, Block Out, Relief, Crowns & Attachments",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Surveying",
        "reading_time": "11 min read",
        "key_points": [
            "The master cast is retripoded to the same tilt as the diagnostic cast (TPR p1378).",
            "Block out eliminates undesirable undercuts on a cast (TPR p1378).",
            "Three types: parallel, arbitrary and shaped (TPR p1379-1382).",
            "Parallel block out: 0 degree for tooth-bound, tapered for distal extension (TPR p1379).",
            "Relief makes the framework stand away from the master cast (TPR p1383).",
            "A crown changes in casting and ceramic work, so it is resurveyed before the glaze (TPR p1335; TP2 p340).",
            "Internal rests are contraindicated with a distal extension base (TPR p1336-1337)."
        ],
        "clinical_pearl": "Block out and relief both add wax, but for opposite reasons. Block out fills a hole so metal cannot go in. Relief lifts the metal so it does not press.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3155-3156; not a past university paper):

* **Short Note:** Block out.
* This topic also completes the long essays on the **uses of a surveyor**.

**Predicted** (no past university papers available):

* **Short Notes:** Survey of the master cast; Relief; Internal rest; Placing an internal attachment.
* **Brief Answers (2 Marks each):** (1) Define block out; (2) Define relief; (3) Types of block out; (4) Areas of parallel block out; (5) Two differences between block out and relief.

> **Block out:** "The process of applying wax or another similar temporary substance to undercut portions of a cast so as to leave only those undercuts essential to the planned construction of prosthesis (or) elimination of undesirable undercuts on a cast." *(TPR Reference, p1378)*

> **Relief:** "The reduction or elimination of undesirable pressure or force from a specific region under a denture base" (GPT8). *(TPR Reference, p1383)*

TPR adds that relief also means **creating space for a material**."""
            },
            {
                "title": "2. Survey of the Master Cast",
                "content": """The master cast is made after **prosthetic mouth preparation**. The designed diagnostic cast is sent to the laboratory with it *(TPR p1377-1378; TP2 p340)*.

### Steps *(TPR p1334, p1378)*

1. **Retripod** it in the same relation as the diagnostic cast.
2. **Transfer the design** to it.
3. **Beading**.
4. **Block out**.
5. **Relief**.

### What is checked *(TP2 p340)*

All the objectives for the diagnostic cast apply. In addition:

| Check | Tool |
| :--- | :--- |
| **Parallelism of guiding planes** | Surveyor blade and diagnostic stylus; tilt laterally and anteroposteriorly |
| **Depth of undercuts and retention** | Undercut gauge |
| **Height of contour** | Carbon marker |
| **Interference** | Analysing rod |"""
            },
            {
                "title": "3. Block Out: Materials & Technique",
                "content": """**Materials** *(TPR p1378)*

1. One sheet of **baseplate wax** with one stick of **green inlay wax**.
2. 4 1/2 sheets of **baseplate wax**, 4 1/2 sticks of **gutta percha**, 3 sticks of **sticky wax**, 1/2 teaspoon of **kaolin** and 1/2 tube of **lipstick** (for colour).
3. Any **commercial** block out material.

**Technique** *(TPR p1379; TP2 p334-335)*

1. Add the wax with a **wax spatula**.
2. Fix the **wax trimmer** in the surveying arm. Warm it slightly.
3. Trim the wax **parallel to the path** and **flush with the height of contour**.
4. **Duplicate** the cast. The **refractory cast** now has none of the blocked undercuts."""
            },
            {
                "title": "4. Types of Block Out",
                "content": """*(TPR p1379-1382)*

| Type | Made with | Purpose |
| :--- | :--- | :--- |
| **1. Parallel** | Surveyor, with a parallel or tapered stylus | Lets rigid parts pass undercuts along the path |
| **2. Arbitrary** | By hand; not contoured with an instrument | Less **distortion during duplication** |
| **3. Shaped** | Ledges on buccal and lingual surfaces; surveyor not needed | Guides placement of **clasp patterns**. **Not essential** |

### Choice of stylus for parallel block out

| Stylus | Indication | Reason |
| :--- | :--- | :--- |
| **0 degree** | **Tooth-bound** denture (Class III) | No movement wanted |
| **2 or 4 degree taper** | **Distal extension** | Allows some movement in function |

Figure 23.56 in TPR labels the last stylus **6 degrees**, while the text says **4 degrees**. Follow the text.

### Areas

| Parallel block out *(p1380-1381)* | Arbitrary block out *(p1381-1382)* |
| :--- | :--- |
| **Proximal** tooth surfaces, cervical to the guiding planes | All **gingival crevices** |
| Beneath all **minor connectors** | Gross tissue undercuts **below** the design area |
| Tissue undercuts crossed by **rigid connectors**; origin of **bar clasps** | Tissue undercut **distal** to the framework |
| Deep **interproximal spaces** covered by minor connectors or linguoplates | **Labial and buccal** tooth and tissue undercuts not in the design |
| Beneath **bar clasp arms**, to the gingival crevice | |"""
            },
            {
                "title": "5. Relief",
                "content": """*(TPR p1383-1384)*

**What it is:** wax is added so that the framework **stands away** from the master cast.

| Where | Why |
| :--- | :--- |
| Under the **lattice or meshwork** of the denture base | Space for **acrylic resin**, which locks round the metal |
| Beneath the **lingual bar** and the bar of a **linguoplate** | Less pressure on the mucosa |
| **Thin tissue** under a major connector: **mandibular lingual ridges** and **median palatal raphe** | Less pressure on the mucosa |"""
            },
            {
                "title": "6. Contouring Wax Patterns & Crowns",
                "content": """**When:** an abutment needs a crown *(TPR p1334-1335; TP2 p338-340)*.

### Wax pattern

1. Place the working cast on the surveyor in the **same tilt**, using the tripod marks.
2. Fix the **wax trimmer**.
3. Shape **guiding planes** on every proximal surface beside a space, **parallel to the path**.
4. Adjust the **height of contour** for the right undercut and for the reciprocal arm.
5. **Keep the favourable undercut** *(TP2 p339)*.

### Crown

1. Contours **change** during casting and ceramic work.
2. Return the **metal or unglazed ceramic** crown to the surveyor in the same tilt.
3. Fix a **handpiece holder** to the surveying arm. It carries a **straight handpiece** with a **cylindrical stone**.
4. Refine the guiding planes and the contour.
5. **Polish or glaze after** this step.

**Ceramic veneer crown** *(TP2 p340)*: the facial contour is developed in the surveyor. The height of contour is verified **before the final glaze**."""
            },
            {
                "title": "7. Internal Attachments & Internal Rests",
                "content": """### Placing an internal attachment *(TPR p1335-1336; TP2 p339)*

1. Find a path of insertion with the **least interference**.
2. **Check the space** by cutting a recess in the stone tooth of the diagnostic cast. The pulp must not be endangered. TP2: use **radiographs**.
3. Carve the **recess in the wax pattern**.
4. Position the attachment with the **surveyor**.
5. **Verify** the path again after casting.

All attachments in one denture must be **absolutely parallel**. The attachment works by **friction**, which comes from the parallel male and female parts *(TP2)*.

### Internal rest *(TPR p1336-1337; TP2 p339-340)*

* **What it is:** an exaggerated **box-shaped occlusal rest**, with **vertical walls and a flat floor**.
* **How it is made:** in the wax pattern, with the straight handpiece on the surveyor.
* **Advantage:** good **support and stabilization**. The **taper** of the walls controls retention.
* **Contraindication:** **distal extension** bases. The interlock puts more **torque** on the abutment.

| Point | Internal attachment | Internal rest |
| :--- | :--- | :--- |
| **Origin** | **Prefabricated** metal parts | **Not prefabricated** |
| **Keyway** | Metal | The rest seat itself (TP2: formed by sound tooth structure) |
| **Principle** | Friction of parallel parts | Support; retention depends on the taper |"""
            },
            {
                "title": "8. Block Out vs Relief, and Errors",
                "content": """| Point | Block out | Relief |
| :--- | :--- | :--- |
| **Purpose** | Remove **undercuts** | Remove **pressure**, or make space |
| **Where** | In undercuts, below the height of contour | On surfaces that metal will cover |
| **Trimmed on the surveyor** | Yes, when parallel | Not described |
| **Effect** | Denture can be inserted | Framework stands away from the tissue |

*(Arranged from TPR p1378-1384.)*

| Error | Result | Correction |
| :--- | :--- | :--- |
| No block out | Rigid metal enters an undercut; denture will not seat | Block out up to the height of contour *(TP2 p335)* |
| Retentive undercut blocked out | No retention | Leave the undercut needed for the clasp *(definition, TPR p1378)* |
| 0 degree block out in a distal extension | No freedom of movement | Use a tapered stylus *(TPR p1379)* |
| Crown glazed before the resurvey | Contour cannot be refined | Resurvey first *(TPR p1335)* |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Master cast:** retripod, transfer, bead, block out, relieve.
* **Parallel, arbitrary, shaped.**
* **0 degree:** Class III. **2 or 4 degrees:** distal extension.
* **Shaped** block out is not essential.
* **Relief:** mesh, lingual bar, thin mucosa, palatal raphe.
* **Internal rest:** box shape; never with a distal extension.
* **Glaze last.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Block Out & Relief",
                "content": """Draw a tooth with wax below the guiding plane trimmed by a vertical blade. Beside it draw 0, 2 and 4 degree styli. Below, draw a lingual bar with a thin relief space, and an internal rest with vertical walls. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Block Out vs Relief (TPR p1378-1384)",
                "headers": ["Point", "Block out", "Relief"],
                "rows": [
                    ["Removes", "Undesirable undercuts", "Undesirable pressure"],
                    ["Site", "Undercuts", "Under metal on thin mucosa; under mesh"],
                    ["Also gives", "Clean duplication", "Space for acrylic"],
                    ["Types", "Parallel, arbitrary, shaped", "For pressure, for space"]
                ]
            },
            {
                "title": "Parallel vs Arbitrary vs Shaped Block Out (TPR p1379-1382)",
                "headers": ["Point", "Parallel", "Arbitrary", "Shaped"],
                "rows": [
                    ["Area", "Crossed by the framework", "Not in the framework", "Clasp ledges"],
                    ["Surveyor", "Needed", "Not used for contouring", "Not needed"],
                    ["Purpose", "Free insertion", "Less distortion in duplication", "Guides clasp patterns"],
                    ["Essential", "Yes", "Yes", "No"]
                ]
            },
            {
                "title": "Internal Attachment vs Internal Rest (TPR p1335-1337; TP2 p339-340)",
                "headers": ["Point", "Internal attachment", "Internal rest"],
                "rows": [
                    ["Made", "Prefabricated", "Carved in the wax pattern"],
                    ["Shape", "Key and keyway", "Box with vertical walls and a flat floor"],
                    ["Main role", "Retention by friction", "Support and stabilization"],
                    ["Distal extension", "Needs a stress-breaker (Chapter 21)", "Contraindicated"]
                ]
            }
        ],
        "must_draw": "Parallel block out below a guiding plane with a vertical trimmer; 0, 2 and 4 degree styli; relief under a lingual bar; internal rest.",
        "viva_questions": [
            "Define block out. (Answer: The process of applying wax or another similar temporary substance to undercut portions of a cast so as to leave only those undercuts essential to the planned construction of prosthesis; or elimination of undesirable undercuts on a cast [TPR p1378].)",
            "Define relief. (Answer: The reduction or elimination of undesirable pressure or force from a specific region under a denture base, GPT8 [TPR p1383].)",
            "Which procedures are done on the master cast? (Answer: Beading, block out and relief, after retripoding and transfer of the design [TPR p1334, p1378].)",
            "Name the types of block out. (Answer: Parallel, arbitrary and shaped [TPR p1379-1382].)",
            "Which stylus is used for a tooth-bound denture? (Answer: 0 degree [TPR p1379].)",
            "Which is used for a distal extension? (Answer: A tapered stylus, 2 or 4 degrees, to allow some movement in function [TPR p1379].)",
            "Name the areas of parallel block out. (Answer: Proximal surfaces, beneath minor connectors, tissue undercuts crossed by rigid connectors, deep interproximal spaces, beneath bar clasp arms [TPR p1380-1381].)",
            "Why is arbitrary block out done? (Answer: To minimize distortion during duplication [TPR p1381].)",
            "Is shaped block out essential? (Answer: No; it only guides the clasp patterns [TPR p1382].)",
            "Name a block out material. (Answer: One sheet of baseplate wax with one stick of green inlay wax [TPR p1378].)",
            "Where is relief given? (Answer: Under mesh or lattice, beneath the lingual bar, and over thin mucosa such as the median palatal raphe [TPR p1383-1384].)",
            "Why is relief given under the mesh? (Answer: To provide space for acrylic resin and help its attachment [TPR p1383].)",
            "Why is a crown resurveyed? (Answer: Contours change during casting and ceramic application [TPR p1335].)",
            "When is the crown glazed? (Answer: After the contour is refined on the surveyor [TPR p1335].)",
            "What attaches a handpiece to the surveyor? (Answer: A handpiece holder on the surveying arm [TPR p1335].)",
            "What is an internal rest? (Answer: A box-shaped exaggerated occlusal rest with vertical walls and a flat floor [TPR p1336].)",
            "When is it contraindicated? (Answer: With a distal extension base, because it applies more torque [TPR p1336-1337].)",
            "How does an internal rest differ from an internal attachment? (Answer: It is not prefabricated [TP2 p340].)",
            "What checks the parallelism of guiding planes on the master cast? (Answer: The surveyor blade and the diagnostic stylus [TP2 p340].)"
        ]
    }
]
