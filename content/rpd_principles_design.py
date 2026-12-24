# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 2: Removable Partial Dentures
Chapter 24: Principles and Design
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 24, PDF pages 1386-1445
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 18, PDF pages 400-418; splinting from Ch 17, PDF pages 324-325

Batch R5 Scope, Chapter 24 (6 Essay Topics):

1. Design I: Biomechanics, Levers & Fulcrum Lines (TPR p1388-1396; TP2 p400-404)
2. Design II: Factors Influencing Stress on Abutment Teeth (TPR p1396-1403; TP2 p404-406)
3. Design III: Controlling Stress by Retention, Clasps & Splinting (TPR p1403-1415; TP2 p406-409, p324-325)
4. Design IV: Controlling Stress by the Other Components (TPR p1415-1421; TP2 p409-412)
5. Design V: Principles & Philosophies of Design, Stress Breakers (TPR p1422-1429; TP2 p400, p412-415)
6. Design VI: Essentials for Each Kennedy Class & Design Procedure (TPR p1429-1445; TP2 p415-418)
"""

CHAPTERS = [
    {
        "id": "rpd_ch24_biomechanics_fulcrum_lines",
        "title": "Design I: Biomechanics, Levers & Fulcrum Lines",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Principles and Design",
        "reading_time": "12 min read",
        "key_points": [
            "A partial denture acts as two simple machines: the lever and the inclined plane (TPR p1389).",
            "Distal extension denture: class I lever. Indirect retention: class II lever. Class III lever: not seen (TPR p1390-1391; TP2 p402-403).",
            "Three fulcrum lines: horizontal, sagittal and vertical (TPR p1392-1396).",
            "Rotation is greatest around the horizontal line (TPR p1393).",
            "That movement is the greatest; it harms most when the ridge is poorly supported (TPR p1393; TP2 p403).",
            "Periodontal fibres resist vertical forces better than horizontal ones (TPR p1393).",
            "Class III dentures rarely receive rotational stress, because there is no fulcrum line (TP2 p401)."
        ],
        "clinical_pearl": "Two different tissues support a distal extension denture. The mucosa sinks more than the tooth. Every problem in design starts from this one difference.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3156-3157; not a past university paper):

* **Long Essay:** Discuss the various biomechanical considerations in designing a RPD.
* **Short Notes:** Fulcrum axis and its importance in RPD design; Problems of Kennedy class I and class II partial dentures.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Define lever; (2) Name six simple machines; (3) Which lever is a distal extension denture? (4) Name three fulcrum lines; (5) What is the neutral zone?

> **Lever:** "A lever is a long bar with a single support around which it rotates when a load is applied to any one of its ends." *(TP2 Reference, p402)*

> **Lever:** "Lever is a rigid bar supported somewhere along its length." *(TPR Reference, p1389)*

> **Fulcrum:** "Support point of the lever is called the fulcrum and lever can move around the fulcrum." *(TPR Reference, p1389)*

> **Stress:** "The response of an object to any force is called stress." *(TP2 Reference, p402)*

The GPT definitions of **fulcrum line** are in the topic **Indirect Retainers** (Chapter 21)."""
            },
            {
                "title": "2. Why Design Matters: Fixed vs Removable",
                "content": """*(TPR p1388; TP2 p401)*

| Prosthesis | Support | How force travels |
| :--- | :--- | :--- |
| **Fixed partial denture** | Teeth | Along the **long axis** of the abutments. The prosthesis does **not move** |
| **Class III**, short span, tooth supported | Teeth | Mostly along the long axis. Limited movement |
| **Class I, II, IV** (TP2: long-span IV) | Teeth **and** soft tissue | Shared by two tissues of different resilience. **Greater stress** |

### Three ways to control the force *(TPR p1388; TP2 p401)*

1. **Maximum coverage** of the soft tissue.
2. **Proper use** of the components, above all the direct retainer.
3. **Placement** of the components in their most favourable positions.

### What a proper design achieves *(TPR p1388)*

1. **Preserves** the remaining natural teeth.
2. Maintains **tooth position and occlusion**.
3. Restores **mastication**.
4. Improves **phonation**.
5. Enhances **appearance**.

Design must start on the **diagnostic cast**, so that all mouth preparation is planned for one specific design."""
            },
            {
                "title": "3. Forces Inside the Mouth",
                "content": """*(TP2 p400-401)*

| Force | Direction | Result if excessive |
| :--- | :--- | :--- |
| **Occlusal** (very high magnitude) | Pushes the denture onto the ridge | **Residual ridge resorption** |
| **Tongue** | Pushes **buccally and labially** | Frequent displacement |
| **Lips and cheeks** | Balance the tongue | Displacement |

The buccinator and the tongue balance each other in a **"dead zone of nil force"**. It is called the **neutral zone** or **zone of minimal conflict**, also the zone of equilibrium. **Set artificial teeth here** for the best stability."""
            },
            {
                "title": "4. Simple Machines & Levers",
                "content": """**Six simple machines** *(TPR p1389)*: lever, wedge, screw, wheel and axle, pulley, inclined plane. A **complex machine** combines simple ones.

A partial denture acts as a **lever** and an **inclined plane**. TP2 *(p402)* adds that it may act as a **wedge**, but this is not common.

| Lever | Middle | Example in a partial denture |
| :--- | :--- | :--- |
| **Class I** | **Fulcrum** | **Distal extension denture** |
| **Class II** | **Resistance (load)** | **Indirect retention** |
| **Class III** | **Effort** | **Does not occur**. Example outside the mouth: **tweezers** *(TP2)* |

### Class I lever in a distal extension denture

| Part | TPR *(p1390)* | TP2 *(p402)* |
| :--- | :--- | :--- |
| **Effort** | Downward force on the denture base | Masticatory force where the artificial teeth lie |
| **Fulcrum** | Occlusal rest | Direct retainer |
| **Resistance** | Clasp, which tries to leave the undercut | Anterior end of the major connector, which lifts |

This is the **most efficient and most easily controlled** lever, but it puts deleterious force on the abutment.

### Class II lever *(TP2 p402-403)*

1. **Sticky food** lifts the denture base (**effort**).
2. The front end of the major connector or the **auxiliary rest** becomes the **fulcrum**.
3. The body of the denture in between is the **load**.

An auxiliary rest in front of the fulcrum therefore **converts a class I lever to a class II lever**, which is better for the prosthesis."""
            },
            {
                "title": "5. Inclined Plane Effect",
                "content": """*(TPR p1391; TP2 p404)*

An inclined plane is **two inclined surfaces in close alignment** *(TP2)*.

**Where it occurs**

1. **Minor connectors and direct retainers** against the **guiding planes**.
2. **Occlusal rests** in their rest seats *(TPR)*.

It happens when these surfaces are **incorrectly prepared**.

**What force on an incline can do**

1. **Deflect the part applying the force**: the denture moves.
2. **Move the plane itself**: the abutment tooth moves."""
            },
            {
                "title": "6. The Three Fulcrum Lines",
                "content": """A tooth-supported denture rarely rotates. A distal extension denture rotates around **three** lines *(TPR p1392-1396; TP2 p403)*.

| Point | Horizontal | Sagittal | Vertical |
| :--- | :--- | :--- | :--- |
| **Runs** | Through the rests on the **two main abutments**, one on each side | From the rest on the **terminal abutment**, back along the **crest of the ridge** | In the **midline, lingual to the anterior teeth** |
| **Axis** *(TP2)* | x-axis | z-axis | y-axis |
| **Number** | One | **Two in Class I**, one on each side | One |
| **Plane of movement** *(TPR)* | **Sagittal** | **Vertical** | **Horizontal** |
| **Movement** | Base moves **towards or away from** the ridge | **Rocking**, side to side | **Flat circular** movement |
| **Magnitude** *(TPR)* | **Greatest** | Not great | Not stated |
| **Direction of force** *(TPR)* | Vertical, directed **apically** | Nearly **horizontal**; tissues resist it poorly | Not stated |
| **Control** *(TPR)* | **Difficult** | **Easier** | Not stated |

TP2 runs the sagittal line back to the **retromolar pad**, and says it also has severe effects on the soft tissues.

### How damaging is it?

**Answer:** it is the **greatest** movement; it damages most when the base is poorly supported and the clasp grips rigidly.

* **TPR** *(p1393)*: movement around the horizontal line is the **greatest but not the most damaging**, because it loads the abutments vertically.
* **TP2** *(p403)*: forces across this line produce the **most deleterious effect** on the tissues and abutments."""
            },
            {
                "title": "7. Importance of the Fulcrum Axis in Design",
                "content": """This answers the question bank short note. Points are collected from both books *(TPR p1392-1396, p1415-1420; TP2 p403, p409-410)*:

1. It shows **which way** the denture will rotate.
2. It decides the **position of the indirect retainer**: as far from the line as possible, and perpendicular to its midpoint *(TP2)*.
3. **Horizontal line:** controlled by the indirect retainer, full base coverage and a clasp that releases under load.
4. **Sagittal line:** controlled by rigid connectors and well-extended flanges.
5. **Vertical line:** controlled by parts that brace horizontally, such as minor connectors on guiding planes.
6. **Vertical force** uses most of the periodontal fibres. **Oblique force** uses only some, and can **damage the abutment** *(TP2)*.

The pairing of points 3 to 5 with each line is **extra**: the books describe each control, but not in this table form."""
            },
            {
                "title": "8. Problems of Kennedy Class I & II Dentures",
                "content": """This also answers a question bank short note *(TPR p1388-1395; TP2 p401-403, p413)*:

| Problem | Cause | Answer in the design |
| :--- | :--- | :--- |
| **Two kinds of support** | Mucosa compresses more than the periodontal ligament | Functional or selective pressure impression |
| **Rotation** in three planes | No posterior abutment | Indirect retainer, rigid connector |
| **Torque on the terminal abutment** | Class I lever | Reverse circlet, bar or combination clasp |
| **Ridge resorption** | High load on a small base | Maximum coverage |
| **Lifting of the base** | Sticky food | Direct and indirect retention |
| **Stress on one side** (Class II) | One free end | Tripod clasping, cross-arch stabilization |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Two machines:** lever and inclined plane.
* **Levers:** I distal extension, II indirect retention, III never.
* **Fulcrum in the middle** is class I. Remember **F, R, E** for classes I, II, III (extra).
* **Horizontal line** gives sagittal movement. **Vertical line** gives horizontal movement.
* **Class I arch** has two sagittal lines.
* **Neutral zone:** the place for the teeth."""
            },
            {
                "title": "10. Must-Draw Diagram: Levers & Fulcrum Lines",
                "content": """Draw the three levers with F, R and E. Then draw a Class I arch three times, with one fulcrum line and one movement arrow in each. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Class I vs II vs III Lever (TPR p1390-1391; TP2 p402-403)",
                "headers": ["Point", "Class I", "Class II", "Class III"],
                "rows": [
                    ["In the middle", "Fulcrum", "Resistance", "Effort"],
                    ["In a partial denture", "Distal extension base under load", "Indirect retention", "Not seen"],
                    ["Remark", "Most efficient, easily controlled", "More beneficial for the prosthesis", "Example: tweezers"]
                ]
            },
            {
                "title": "Horizontal vs Sagittal vs Vertical Fulcrum Line (TPR p1392-1396; TP2 p403)",
                "headers": ["Point", "Horizontal", "Sagittal", "Vertical"],
                "rows": [
                    ["Course", "Between the two principal abutments", "Terminal rest to the back of the ridge", "Midline, lingual to anterior teeth"],
                    ["Movement", "Towards and away from the ridge", "Rocking", "Flat circular"],
                    ["Magnitude", "Greatest", "Not great", "Not stated"],
                    ["Control", "Difficult", "Easier", "Not stated"]
                ]
            },
            {
                "title": "Tooth-Supported vs Distal Extension Denture (TPR p1388-1392; TP2 p401)",
                "headers": ["Point", "Tooth supported", "Distal extension"],
                "rows": [
                    ["Support", "Teeth", "Teeth and mucosa"],
                    ["Force direction", "Long axis of the teeth", "Leverage and rotation"],
                    ["Fulcrum lines", "None", "Three"],
                    ["Stress", "Low", "High"]
                ]
            }
        ],
        "must_draw": "Three classes of lever (F, R, E) and the three fulcrum lines of a Class I arch with the movement around each.",
        "viva_questions": [
            "Which simple machines does a partial denture act as? (Answer: Lever and inclined plane [TPR p1389].)",
            "Name the six simple machines. (Answer: Lever, wedge, screw, wheel and axle, pulley and inclined plane [TPR p1389].)",
            "Define lever. (Answer: A lever is a long bar with a single support around which it rotates when a load is applied to any one of its ends [TP2 p402].)",
            "What is a fulcrum? (Answer: The support point of the lever [TPR p1389].)",
            "Which lever is a distal extension denture? (Answer: Class I, with the occlusal rest as fulcrum [TPR p1390].)",
            "Where is a class II lever seen? (Answer: In indirect retention [TPR p1391].)",
            "Which lever is not seen in partial dentures? (Answer: Class III [TPR p1391; TP2 p403].)",
            "Give an example of a class III lever. (Answer: Tweezers [TP2 p403].)",
            "Where does the inclined plane effect occur? (Answer: Between minor connectors or direct retainers and guiding planes, and between rests and rest seats, if incorrectly prepared [TPR p1391].)",
            "What two results can it have? (Answer: The denture is deflected, or the abutment tooth moves [TPR p1391; TP2 p404].)",
            "Name the three fulcrum lines. (Answer: Horizontal, sagittal and vertical [TPR p1392-1395].)",
            "Where does the horizontal fulcrum line run? (Answer: Through the rests on the two main abutments, one on each side of the arch [TPR p1392].)",
            "Around which line is the rotation greatest? (Answer: The horizontal line [TPR p1393].)",
            "Is it the most damaging? (Answer: No according to TPR, because the forces are directed apically [p1393]; yes according to TP2 [p403].)",
            "What movement occurs around the sagittal line? (Answer: Rocking or side-to-side movement in the vertical plane [TPR p1395].)",
            "Where is the vertical fulcrum line? (Answer: In the midline, lingual to the anterior teeth [TPR p1395].)",
            "What movement occurs around it? (Answer: Flat circular movement in the horizontal plane [TPR p1396].)",
            "How many sagittal fulcrum lines has a Class I arch? (Answer: Two, one on each side [TPR p1394].)",
            "Why is a tooth-supported denture rarely stressed? (Answer: There is no leverage and no fulcrum line [TP2 p401].)",
            "What is the neutral zone? (Answer: The zone where forces of the tongue and the buccinator balance; artificial teeth are placed here [TP2 p401].)"
        ]
    },
    {
        "id": "rpd_ch24_stress_factors",
        "title": "Design II: Factors Influencing Stress on Abutment Teeth",
        "badge": "10-Mark Essay Model",
        "category": "Removable Partial Dentures: Principles and Design",
        "reading_time": "9 min read",
        "key_points": [
            "TPR lists five factors: span, ridge support, clasp, abutment surface, occlusal harmony (TPR p1396-1397).",
            "TP2 lists nine, and adds the response of oral structures to previous stress (TP2 p404-405).",
            "Healthy mucosa 1 mm thick absorbs force better than thin atrophic mucosa (TPR p1398; TP2 p405).",
            "A more flexible clasp puts less stress on the tooth and more on the ridge (TPR p1398).",
            "Doubling the length of a clasp increases flexibility five times (TP2 p406).",
            "Chrome alloy stresses the abutment more than gold. A gold crown gives more friction than enamel (TPR p1400-1402).",
            "Load should fall on the second premolar and first molar region (TPR p1402; TP2 p405)."
        ],
        "clinical_pearl": "Ask one question before you choose a clasp: which needs protection, the tooth or the ridge? A flexible clasp saves the tooth and loads the ridge.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3156-3157; not a past university paper):

* **Long Essay (part of):** Discuss the various biomechanical considerations in designing a RPD.
* **Short Notes:** Factors affecting support in distal extension situation; Requirements of clasp design.

**Predicted** (no past university papers available):

* **Long Essay (10 Marks):** Discuss the factors that influence the magnitude of stress transmitted to the abutment teeth.
* **Brief Answers (2 Marks each):** (1) Effect of clasp length; (2) Ideal area for occlusal load; (3) Chrome vs gold clasp; (4) Support from a flabby ridge; (5) Ideal thickness of mucosa."""
            },
            {
                "title": "2. The Two Lists",
                "content": """| TPR *(p1396-1397)* | TP2 *(p404-405)* |
| :--- | :--- |
| 1. Length of span | 1. Length of the edentulous span |
| 2. Quality of support of ridge | 2. Quality of support of the ridge |
| Not listed | 3. **Response of oral structures to previous stress** |
| 5. Occlusal harmony | 4. **Occlusal relationship** of the remaining teeth and **orientation of the occlusal plane** |
| 3. Clasp: qualities | 5. Qualities of a clasp |
| 3. Clasp: design | 6. Clasp design |
| 3. Clasp: length | 7. Length of the clasp |
| 3. Clasp: material | 8. Material used in clasp construction |
| 4. Abutment tooth surface | 9. Abutment tooth surface |"""
            },
            {
                "title": "3. Length of Span & Quality of the Ridge",
                "content": """### Length of span *(TPR p1397; TP2 p405)*

A **longer span** means a longer base and **more force** on the abutments. Preserve **posterior teeth** wherever possible.

### Quality of ridge support *(TPR p1398; TP2 p405)*

| Ridge | Support | Stability |
| :--- | :--- | :--- |
| **Large, well formed** | Absorbs **more stress** | **Good** |
| **Flat** | **Good** | **Poor** |
| **Sharp, spiny** | **Poor** | **Poor to fair** |
| **Soft, flabby, displaceable** | **Poor** | **Poor** |

* **Broad ridges with parallel sides** allow **longer flanges**, which resist lateral force *(TP2)*.
* **Mucoperiosteum:** healthy mucosa about **1 mm** thick absorbs force better than thin atrophic mucosa.

### Response to previous stress *(TP2 p405)*

Three findings show how the mouth has coped with stress so far. They affect the **prognosis** of the new denture.

1. The **periodontal condition** of the remaining teeth.
2. The **need for splinting**.
3. The amount of **abutment support** left."""
            },
            {
                "title": "4. Clasp: Qualities, Design, Length & Material",
                "content": """### 1. Qualities *(TPR p1398-1399; TP2 p405)*

* **More flexible** clasp: **less stress on the abutment**, but **more on the ridge**.
* A **wrought wire combination clasp** protects the tooth, but gives **poor horizontal stabilization**.

| What needs protection | Clasp *(TPR p1399)* |
| :--- | :--- |
| Abutment is **periodontally sound** (protect the ridge) | Less flexible clasp, such as a **bar clasp** |
| Abutment is **weak** (protect the tooth) | **Combination clasp** |

### 2. Design *(TPR p1399; TP2 p405-406)*

1. The clasp must be **passive** when fully seated. A clasp that is always active **injures** the abutment.
2. The retentive clasp is **active only during insertion and removal**.
3. The **reciprocal arm touches the tooth first**, before the retentive tip crosses the greatest bulge.
4. The reciprocal arm is also the **last to leave** the tooth on removal *(TP2)*.
5. **Disclosing wax** can test whether the framework is properly seated *(TP2)*.

### 3. Length *(TPR p1399-1400; TP2 p406)*

* A **longer** clasp is more flexible and stresses the tooth less.
* **Doubling the length increases the flexibility five times** *(TP2)*.
* A **curved** path is longer than a straight one, and reaches the same undercut.

### 4. Material *(TPR p1400; TP2 p406)*

| Point | Chrome alloy | Gold (noble) alloy |
| :--- | :--- | :--- |
| **Rigidity** | **More** | Less |
| **Stress on the tooth** | **More** | Less |
| **Clasp diameter** | **Smaller** | Larger |
| **Undercut used** | **Smaller** | Larger |"""
            },
            {
                "title": "5. Abutment Surface & Occlusal Harmony",
                "content": """### Abutment tooth surface *(TPR p1401-1402; TP2 p406)*

A **gold crown** or restoration resists clasp movement **more than enamel** does. So a restored tooth receives **more stress** than intact enamel. TPR calls this *frictional* resistance; TP2 calls it *functional* resistance.

### Occlusal harmony *(TPR p1402; TP2 p405)*

1. **Deflective contacts** send destructive **horizontal** force to the abutment and ridge.
2. A **steep occlusal plane** increases the force on the denture *(TP2)*. A poor occlusal relationship allows opposing teeth to **supraerupt** *(TP2)*.
3. **Opposing arch:** a partial denture against a **complete denture** receives **much less** load than one against natural teeth.

| Teeth | Force *(TP2 p405)* |
| :--- | :--- |
| **Natural teeth** | 300 pounds |
| **Artificial teeth** | About 30 pounds |

4. **Where the load falls:** load at the **distal end** of the base stresses the abutment more than load next to it *(TPR)*.
5. **Ideal position:** the **centre of the denture-bearing area**, both anteroposteriorly and buccolingually. This is the **second premolar and first molar region**."""
            },
            {
                "title": "6. Support in a Distal Extension Situation",
                "content": """This answers the question bank short note. Points are collected from this chapter *(TPR p1397-1402, p1420, p1426; TP2 p405, p410, p414)*:

| Factor | Better support |
| :--- | :--- |
| **Ridge form** | Large, broad, well formed |
| **Mucosa** | Healthy, firm, about 1 mm thick |
| **Span** | Short |
| **Base coverage** | Maximum; covers the **retromolar pad** or the **tuberosity** |
| **Fit of the base** | Accurate adaptation |
| **Impression** | Functional or selective pressure |
| **Occlusal load** | Reduced; on the second premolar and first molar region |

The impression methods are described in Chapter 26."""
            },
            {
                "title": "7. Errors & Results",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Clasp active at rest | Constant force injures the abutment | Make it passive when seated |
| Retentive tip crosses the bulge before the reciprocal arm touches | Unopposed lateral force | Place the reciprocal arm to touch first |
| Short, straight chrome clasp | Rigid; high stress | Lengthen by curving; use a smaller diameter |
| Artificial teeth set too far back | More stress on the abutment | Load the second premolar and first molar region |
| Deflective contact left in place | Horizontal force | Correct the occlusion |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Flexible clasp:** tooth relieved, ridge loaded.
* **Flat ridge:** good support, poor stability.
* **1 mm** mucosa.
* **Twice** the length, **five times** the flexibility *(TP2)*.
* **300 vs 30 pounds** *(TP2)*.
* **Second premolar and first molar:** place for the load.
* **Gold clasp** is kind; **gold crown** grips."""
            },
            {
                "title": "9. Must-Draw Diagram: Ridge Forms & Clasp Length",
                "content": """Draw the ridge forms in section with their support and stability. Beside them draw a straight and a curved clasp to the same undercut, and mark the ideal area of load. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Flexible vs Rigid Clasp (TPR p1398-1399; TP2 p405)",
                "headers": ["Point", "Flexible", "Rigid"],
                "rows": [
                    ["Stress on the abutment", "Less", "More"],
                    ["Stress on the ridge", "More", "Less"],
                    ["Horizontal stabilization", "Poor", "Better"],
                    ["Use", "Weak abutment", "Sound abutment"]
                ]
            },
            {
                "title": "Chrome vs Gold Clasp (TPR p1400; TP2 p406)",
                "headers": ["Point", "Chrome alloy", "Gold alloy"],
                "rows": [
                    ["Rigidity", "More", "Less"],
                    ["Diameter", "Smaller", "Larger"],
                    ["Undercut", "Smaller", "Larger"],
                    ["Stress on the tooth", "More", "Less"]
                ]
            }
        ],
        "must_draw": "Ridge forms in section (well formed, flat, spiny, flabby); straight versus curved clasp to the same undercut; ideal load area.",
        "viva_questions": [
            "Name five factors that affect stress on the abutment. (Answer: Length of span, quality of ridge support, clasp, abutment tooth surface and occlusal harmony [TPR p1396-1397].)",
            "Which factor does TP2 add? (Answer: Response of oral structures to previous stress [TP2 p405].)",
            "How does span length matter? (Answer: The longer the span, the greater the force on the abutments [TPR p1397].)",
            "What does a flat ridge give? (Answer: Good support but poor stability [TPR p1398].)",
            "What does a sharp spiny ridge give? (Answer: Poor support and poor to fair stability [TPR p1398].)",
            "What does a flabby ridge give? (Answer: Poor support and poor stability [TPR p1398].)",
            "Ideal thickness of the mucosa? (Answer: About 1 mm, healthy [TPR p1398; TP2 p405].)",
            "What does a flexible clasp do? (Answer: Reduces stress on the abutment and increases it on the ridge [TPR p1398].)",
            "Drawback of a wrought wire combination clasp? (Answer: Poor horizontal stabilization [TPR p1399].)",
            "Clasp for a weak abutment? (Answer: Combination clasp [TPR p1399].)",
            "When must a clasp be passive? (Answer: When it is completely seated [TPR p1399].)",
            "Which arm touches the tooth first? (Answer: The reciprocal arm [TPR p1399].)",
            "How do you make a clasp longer without changing the undercut? (Answer: Curve its path [TPR p1400].)",
            "What happens when clasp length is doubled? (Answer: Flexibility increases five times [TP2 p406].)",
            "Why is a chrome clasp made thinner? (Answer: It is more rigid, so a smaller diameter reduces the stress [TPR p1400; TP2 p406].)",
            "Which gives more frictional resistance, gold or enamel? (Answer: Gold, so the tooth gets more stress [TPR p1401-1402].)",
            "Where should the masticatory load fall? (Answer: In the centre of the denture-bearing area, the second premolar and first molar region [TPR p1402].)",
            "Force on natural and artificial teeth? (Answer: 300 pounds and about 30 pounds [TP2 p405].)",
            "Which opposing arch gives less stress? (Answer: A complete denture [TPR p1402].)"
        ]
    },
    {
        "id": "rpd_ch24_stress_control_clasps",
        "title": "Design III: Controlling Stress by Retention, Clasps & Splinting",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Principles and Design",
        "reading_time": "14 min read",
        "key_points": [
            "Keep clasp retention to the minimum that is adequate (TPR p1403).",
            "Four other sources help: adhesion and cohesion, atmospheric pressure, friction, neuromuscular control (TPR p1404).",
            "Position of the clasp matters more than the number of clasps (TPR p1404; TP2 p407).",
            "Quadrilateral: Class III. Tripod: Class II. Bilateral: Class I (TPR p1405-1408).",
            "Never use a simple circlet to a mesiobuccal undercut beside a distal extension (TPR p1409).",
            "Distobuccal undercut: reverse circlet or bar. Mesiobuccal undercut: combination clasp (TPR p1409-1412).",
            "Do not splint an extremely weak tooth to a strong one (TPR p1413)."
        ],
        "clinical_pearl": "Test any clasp for a distal extension with one question: when the base sinks, does the tip move into the undercut or out of it? If it moves out and up, it pulls on the tooth.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3156-3157; not a past university paper):

* **Long Essays:** (a) Define direct retainer. Write the various principles of designing a clasp. Add a note on various types of clasps. (b) Discuss direct and indirect retention in RPD.
* **Short Notes:** Requirements of clasp design; Compare between direct versus indirect retention in RPD.

The definition of **direct retainer**, the clasp assembly and the types of clasp are in the **Direct Retainers** topics (Chapter 21). This topic adds how the clasp is used to control stress.

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Quadrilateral configuration; (2) Why avoid a simple circlet in distal extension? (3) Fixed splinting; (4) Adhesion vs cohesion; (5) Disadvantage of a mesial rest.

> **Adhesion:** "The physical attraction of unlike molecules for one another" (GPT). *(TP2 Reference, p406)*

> **Cohesion:** "The physical attraction of like molecules for one another" (GPT). *(TP2 Reference, p406)*

> **Adhesion:** "Adhesion is the attraction of unlike molecules for one another." *(TPR Reference, p1404)*

> **Cohesion:** "Cohesion is the attraction of like molecules to each other." *(TPR Reference, p1404)*

> **Splinting of abutments:** "The joining of two or more teeth into a rigid unit by means of fixed restorations" (GPT). *(TP2 Reference, p324)*

> **Splint:** "A prosthesis which maintains a hard and/or soft tissue in a predetermined position" (GPT). *(TP2 Reference, p324)*"""
            },
            {
                "title": "2. Direct Retention: Use Less Clasp, More of the Rest",
                "content": """The **retentive clasp arm** sends most of the destructive force to the abutment. A partial denture always has some harmful effect; design only **minimizes** it *(TP2 p406)*. So clasp retention is kept **just enough** to prevent dislodgement, and is active only on insertion and removal.

| Other source | How it retains | How to get the most *(TPR p1404; TP2 p406-407)* |
| :--- | :--- | :--- |
| **1. Adhesion and cohesion** | Saliva to denture and tissue; saliva to saliva | **Maximum area**, **accurate** impression and fit |
| **2. Atmospheric pressure** | Seal at the margin | **Beading** the margins, mainly a **complete palatal plate** |
| **3. Frictional control** | Parts slide on **guiding planes** | Prepare guiding planes on **as many teeth as possible**, on enamel or on restorations |
| **4. Neuromuscular control** | Lips, cheeks and tongue hold the base | **Proper contour**, **no overextension** |

An **overextended** base is lifted again and again by the muscles. Retention is lost and the abutments are stressed."""
            },
            {
                "title": "3. Clasp Position",
                "content": """The **position** of the clasp is more important than the **number** *(TPR p1404)*. TP2 *(p407)* means position **in relation to the height of contour**.

**TP2's example:** a pole in sand is easier to pull by its tip than from just above the sand. In the same way, a clasp **deep in the undercut** is harder to remove.

| Configuration | Kennedy class | Clasps | Effect on leverage |
| :--- | :--- | :--- | :--- |
| **Quadrilateral** | **III**, best with a modification space on the opposite side | 4 | **Most effective** |
| **Tripod** | **II** | 3 | Less than quadrilateral, but the best for Class II |
| **Bilateral** | **I** | 2 | **Little** effect |

### Quadrilateral *(TPR p1404-1406; TP2 p407)*

* **With modification space:** a clasp on **each abutment next to a space**.
* **Without it:** on the dentulous side, one clasp **as far posterior** as possible, and one **as far anterior** as space and aesthetics permit.
* Load is shared by both sides and all abutments, so the denture usually does not deflect *(TP2)*.

### Tripod *(TPR p1406-1408; TP2 p407-408)*

* **With modification space:** clasp all teeth next to the spaces.
* **Without it:** on the dentulous side, one as far **posterior** and one as far **anterior** as interocclusal space, undercut and aesthetics permit. The third is on the terminal abutment.

### Bilateral *(TPR p1408; TP2 p408)*

* The **terminal abutment on each side** must be clasped, wherever it is.
* Stress must be controlled **by other means**.
* TP2: extra **anterior clasps** can turn it into a **quadrilateral**."""
            },
            {
                "title": "4. Clasp Design for a Distal Extension",
                "content": """*(TPR p1409-1412; TP2 p408-409)*

| Clasp | Undercut | When the base sinks | Verdict |
| :--- | :--- | :--- | :--- |
| **Simple circlet** from a distal rest | **Mesiobuccal** | Tip tries to **come out** of the undercut: **torque** | **Avoid** |
| **Reverse circlet** | **Distobuccal** | Tip moves **gingivally**, free of the tooth | **Preferred cast circumferential clasp** |
| **Bar clasp** | **Distobuccal** | Tip moves **gingivally** | Good; **no wedging** *(TP2)* |
| **Bar clasp** | **Mesiobuccal** | Acts like a simple circlet | **Not indicated** |
| **Combination clasp** (wrought wire arm) | **Mesiobuccal** | Wire **flexes** | Indicated |

### Points to remember

1. **Reverse circlet** may **wedge** the abutment and the next tooth apart. Prevent it with a **rest on the adjacent tooth**.
2. The **T-bar with a distal occlusal rest and a rigid circumferential arm** causes the **least stress** on the abutment *(TPR)*.
3. **Mesial rest instead of distal:** some clinicians feel that it directs forces more vertically, by moving the fulcrum forward. But it can cause **food impaction** beside the space.
4. TP2 *(p408)*: **flexible** clasps cause the **least** stress. **Rigid cast circumferential** clasps cause the **most**."""
            },
            {
                "title": "5. Requirements of Clasp Design",
                "content": """This answers the question bank short note. The points that control stress are *(TPR p1399, p1403-1412; TP2 p405-409)*:

1. **Passive** when seated.
2. **Reciprocal arm** touches first and leaves last.
3. **Minimum** adequate retention.
4. **Flexible enough** for the abutment: consider length, curve, alloy and diameter.
5. **Correct undercut:** the tip must **release** the tooth when a distal extension base sinks.
6. **Correct position** in the arch: quadrilateral, tripod or bilateral.
7. **Simplest** clasp that does the job *(TPR p1429)*.

The general requirements (retention, stability, support, reciprocation, encirclement, passivity) are in **Direct Retainers II**, Chapter 21."""
            },
            {
                "title": "6. Fixed Splinting",
                "content": """Adjacent teeth are joined by **crowns**. This increases the **periodontal attachment area** and spreads the stress *(TPR p1412)*.

### Indications

| TPR *(p1413)* | TP2 *(p409, p325)* |
| :--- | :--- |
| Loss of **periodontal attachment** by disease or therapy | Same |
| **Tapered or short** roots | Same |
| **Terminal abutment stands alone** | **Terminal abutment** beside a distal extension base |
| Not listed | Any tooth that gives **too little support** for the denture |

**Lone-standing canine** *(TPR p1413)*: the lateral incisor is also missing. Join the canine to the **central incisor** with a **three-unit fixed partial denture**. Then replace the distal teeth with a removable partial denture.

### Contraindications to splinting with a strong tooth

It may **weaken the strong tooth**. TPR: never join an **extremely weak** tooth to a strong one. TP2 *(p325)*:

1. **More than 50 percent** bone loss.
2. Crown root ratio printed as **less than 1:1**.
3. The teeth **cannot be immobilized**.

### Procedure *(TP2 p325)*

1. Solder two adjacent **full** or **partial coverage crowns**. **Pin-retained** restorations can also be used.
2. This gives **anteroposterior** stability, **not buccolingual**. TP2 *(p409)* also says splinting stabilizes weak teeth **mesiodistally**.
3. For **lateral** stability, extend the splint to the **canine**, so that it includes the **turn of the arch**.
4. The **major connector** also gives lateral stability."""
            },
            {
                "title": "7. Removable Splinting",
                "content": """**How:** clasp **more than one tooth on each side** and use **many rests**. Most of the clasp arms are **not retentive** *(TPR p1414; TP2 p409)*.

**Advantages**

1. **Cross-arch stabilization**: the main advantage *(TPR p1415)*.
2. Reduces mobility, or at least **stops it from increasing** *(TP2 p325)*.
3. Keeps the teeth, so **no new modification spaces** are added *(TP2 p325)*.
4. Extra clasps bring extra **guiding planes** *(TP2 p409)*.

**Limit:** it is a **compromise**. Do not use it when fixed splinting is possible.

**Materials of a splint** *(TP2 p324)*: **rigid** (wood, metal, plaster) or **flexible** (fabric, adhesive tape). A splint may protect, immobilize, support, brace or restrict motion."""
            },
            {
                "title": "8. Errors & Results",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Simple circlet to a mesiobuccal undercut in Class I | Torque on the abutment | Reverse circlet, bar or combination clasp |
| Reverse circlet with one rest | Wedging | Rest on the adjacent tooth too |
| Mesial rest beside a distal space | Food impaction | Distal rest |
| Overextended base | Loss of neuromuscular retention | Correct the borders |
| Very weak tooth splinted to a strong one | Strong tooth is weakened | Extract, or use as an overdenture abutment |
| Splint in a straight line only | No lateral stability | Extend to the canine |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Unlike** molecules: adhesion. **Like**: cohesion.
* **4, 3, 2 clasps** for Class **III, II, I**.
* **DB undercut:** reverse circlet or bar. **MB undercut:** wrought wire.
* **T-bar with distal rest:** least stress *(TPR)*.
* **Splint to the canine** to turn the corner.
* **Fixed splint** is better: no patient cooperation needed *(TP2 p325)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Clasp Configurations",
                "content": """Draw three arches: Class III with four clasps, Class II with three, Class I with two. Join the clasps with lines. Add a molar with a simple circlet and a reverse circlet, and arrows to show the tip as the base sinks. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Quadrilateral vs Tripod vs Bilateral (TPR p1404-1408; TP2 p407-408)",
                "headers": ["Point", "Quadrilateral", "Tripod", "Bilateral"],
                "rows": [
                    ["Kennedy class", "III", "II", "I"],
                    ["Clasps", "Four", "Three", "Two"],
                    ["Control of leverage", "Best", "Good for Class II", "Little"],
                    ["Further help needed", "No", "Some", "Yes"]
                ]
            },
            {
                "title": "Direct vs Indirect Retention (TPR p1403, p1415; TP2 p406, p409)",
                "headers": ["Point", "Direct", "Indirect"],
                "rows": [
                    ["Resists", "Displacement away from the tissues", "Rotation of the free end around the fulcrum line"],
                    ["Part", "Clasp or attachment", "Rest or other part beyond the fulcrum line"],
                    ["Principle", "Engages an undercut", "Lever: moves the fulcrum away from the force"],
                    ["Needed in", "All classes", "Class I, II and IV; not III"],
                    ["Works alone", "Yes", "No, it assists the direct retainer"]
                ]
            },
            {
                "title": "Simple vs Reverse Circlet in Distal Extension (TPR p1409)",
                "headers": ["Point", "Simple circlet", "Reverse circlet"],
                "rows": [
                    ["Undercut", "Mesiobuccal", "Distobuccal"],
                    ["Under load", "Tip pulls against the tooth", "Tip moves gingivally, free"],
                    ["Problem", "Torque", "Wedging, prevented by an extra rest"],
                    ["Use", "Avoid", "Preferred"]
                ]
            },
            {
                "title": "Fixed vs Removable Splinting (TPR p1412-1415; TP2 p324-325)",
                "headers": ["Point", "Fixed", "Removable"],
                "rows": [
                    ["Means", "Joined crowns", "Many clasps and rests"],
                    ["Prognosis", "Better", "Compromise"],
                    ["Patient cooperation", "Not needed", "Needed"],
                    ["Main gain", "More attachment area", "Cross-arch stabilization"]
                ]
            }
        ],
        "must_draw": "Quadrilateral, tripod and bilateral clasp configurations; simple versus reverse circlet on a distal extension abutment under load.",
        "viva_questions": [
            "How much retention should a clasp give? (Answer: The minimum that prevents dislodgement [TPR p1403].)",
            "Name other sources of retention. (Answer: Adhesion and cohesion, atmospheric pressure, frictional control and neuromuscular control [TPR p1404].)",
            "Define adhesion. (Answer: The physical attraction of unlike molecules for one another, GPT [TP2 p406].)",
            "Define cohesion. (Answer: The physical attraction of like molecules for one another, GPT [TP2 p406].)",
            "Which major connector uses atmospheric pressure? (Answer: A maxillary complete palatal plate with beaded posterior margins [TPR p1404].)",
            "Is number or position of clasps more important? (Answer: Position [TPR p1404].)",
            "What is the clasp configuration in Class III? (Answer: Quadrilateral [TPR p1405].)",
            "And in Class II? (Answer: Tripod [TPR p1406].)",
            "And in Class I? (Answer: Bilateral [TPR p1408].)",
            "Which configuration controls leverage best? (Answer: Quadrilateral [TPR p1406].)",
            "Can a bilateral design be improved? (Answer: Yes, extra anterior clasps make it quadrilateral [TP2 p408].)",
            "Why avoid a simple circlet in a distal extension? (Answer: As the base sinks the tip tries to leave the mesiobuccal undercut and torques the abutment [TPR p1409].)",
            "Which cast circumferential clasp is preferred? (Answer: Reverse circlet to a distobuccal undercut [TPR p1409].)",
            "What is its drawback? (Answer: Wedging between the abutment and the next tooth; add a rest on the adjacent tooth [TPR p1409].)",
            "Which design puts the least stress on the abutment? (Answer: A T-bar clasp with a distal occlusal rest and rigid circumferential arm [TPR p1411].)",
            "Problem with a mesial rest? (Answer: Food impaction beside the space [TPR p1411].)",
            "Clasp for a mesiobuccal undercut in distal extension? (Answer: Combination clasp [TPR p1411].)",
            "Indications for fixed splinting? (Answer: Loss of attachment, tapered or short roots, and a lone-standing terminal abutment [TPR p1413].)",
            "How do you splint a lone canine? (Answer: Three-unit fixed partial denture to the central incisor, replacing the lateral incisor [TPR p1413].)",
            "Main advantage of removable splinting? (Answer: Cross-arch stabilization [TPR p1415].)",
            "How do you get lateral stability from a fixed splint? (Answer: Extend it to the canine to include the turn of the arch [TP2 p325].)"
        ]
    },
    {
        "id": "rpd_ch24_stress_control_components",
        "title": "Design IV: Controlling Stress by the Other Components",
        "badge": "10-Mark Essay Model",
        "category": "Removable Partial Dentures: Principles and Design",
        "reading_time": "11 min read",
        "key_points": [
            "Class I: two indirect retainers, as far anterior as possible (TPR p1415).",
            "Class III: none needed. Class IV: as far posterior as possible (TPR p1418).",
            "Natural teeth must make the first contact, and contact the same with or without the denture (TPR p1419).",
            "Cover the retromolar area and the tuberosity in a distal extension (TPR p1420; TP2 p410).",
            "Broad palatal connector above, lingual plate with rests below (TPR p1420; TP2 p410).",
            "Major connector design uses three ideas: L-beam, circular and strut (TP2 p410-412).",
            "Rest seat floor is less than 90 degrees to the long axis; saucer shaped in distal extension (TPR p1421)."
        ],
        "clinical_pearl": "The clasp is only one of nine controls. If the base, the occlusion and the connectors do their share, the clasp can be light.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definition",
                "content": """**From the textbook's question bank** (TPR p3156; not a past university paper):

* **Long Essay:** Discuss direct and indirect retention in RPD.
* **Short Note:** Principles of indirect retention.

**Predicted** (no past university papers available):

* **Long Essay (10 Marks):** How is stress on the abutment controlled by the design of the components?
* **Brief Answers (2 Marks each):** (1) L-beam principle; (2) Indirect retainer in Class IV; (3) Extent of a distal extension base; (4) Shape of the rest seat in Class I; (5) Role of a lingual plate.

> **Indirect retainer:** "An indirect retainer is one, which helps the direct retainer to prevent displacement of the distal extension denture by resisting the rotational movement of the denture around the fulcrum line passing through the occlusal rests on the terminal abutment." *(TP2 Reference, p409)*

The GPT definitions, factors and types are in the topic **Indirect Retainers** (Chapter 21)."""
            },
            {
                "title": "2. Indirect Retention by Kennedy Class",
                "content": """**Principle:** it works as a **lever**. It moves the **axis of rotation away from the force** *(TPR p1415; TP2 p409)*.

| Class | Needed | Position *(TPR p1415-1419)* | TP2 *(p409-410)* |
| :--- | :--- | :--- | :--- |
| **I** | **Mandatory** | **One on each side**, as far **anterior** as possible | Same |
| **II**, no modification | Not critical | The **most anterior clasp with its rest** on the opposite side acts as the retainer | Rest **perpendicular** to the fulcrum line, which joins the terminal abutment to the most posterior abutment on the dentulous side |
| **II**, with modification | Not critical | The **mesial abutment** of the modification space. If it is not far enough forward, add **another rest** in front | Same principle |
| **III** | **Not needed**: no rotation | None | If the denture rotates **buccolingually**, add a rest on the opposite side |
| **IV** | Yes | One on each side, as far **posterior** as possible | Posterior to the fulcrum line *(p416)* |

For best effect the retainer lies on a line **perpendicular to the midpoint** of the terminal abutment axis *(TP2)*."""
            },
            {
                "title": "3. Occlusion",
                "content": """*(TPR p1419-1420)*

1. In harmony with the **temporomandibular joint** and the **neuromusculature**.
2. The **first contact** is always on the **remaining natural teeth**.
3. Metal or artificial teeth must **not guide** the mandible in protrusive or lateral movement.
4. Natural teeth contact **the same with and without** the denture.
5. Reduce the **buccolingual width** and the **number** of teeth replaced.
6. **Sharp cutting surfaces** and **sluiceways** reduce the chewing force.
7. Avoid **steep cusps**: they set up **horizontal** forces."""
            },
            {
                "title": "4. Denture Base",
                "content": """*(TPR p1420; TP2 p410)*

| Rule | Reason |
| :--- | :--- |
| **Maximum coverage** | Spreads the load |
| **Flanges as long as possible** | Resist **horizontal** movement |
| **No overextension** | Muscles would lift it |
| Cover the **retromolar area** and the **tuberosity** | They absorb stress better *(TPR)* |
| **Accurate adaptation** | Less movement, less stress |
| **Polished surface** in harmony with cheeks, lips and tongue | Less stress transmitted |
| **Functional impression** *(TP2)* | The base displaces tissue under load |

TP2 names the **retromolar pad** and the **entire tuberosity**."""
            },
            {
                "title": "5. Major & Minor Connectors",
                "content": """### Major connector *(TPR p1420; TP2 p410)*

| Arch | Connector | How it controls stress |
| :--- | :--- | :--- |
| **Mandible** | **Lingual plate** supported by **rests** | Shares functional stress; supports **weak anterior teeth**; its rigidity gives **cross-arch stabilization** |
| **Maxilla** | **Broad palatal** connector | Covers the hard palate; adds **support, stability and retention** |

TP2 gives its functions as **rigidity, retention and stability**.

### Minor connector *(TPR p1420; TP2 p412)*

1. Joins the major connector to the **clasp assembly** and the **guiding plane**.
2. Close contact with the tooth gives **horizontal stability** to the denture **and** to the abutment.
3. Must not interfere with the artificial teeth or the tongue *(TP2)*.
4. With an auxiliary rest it helps **indirect retention** *(TP2)*."""
            },
            {
                "title": "6. Three Principles for a Rigid Major Connector",
                "content": """These come from **TP2 only** *(p410-412)*. They make a connector rigid **without adding bulk**.

### 1. L-bar, L-beam or linear beam principle

The **flexibility of a bar** is directly proportional to its **length** and inversely proportional to its **thickness**.

| Part of a bar supported at both ends | Extent | Stress |
| :--- | :--- | :--- |
| **Parabolic** | Middle **2/4** | **Maximum**, greatest at the centre |
| **Quartic** | Outer **1/4 on each side** | **Minimum or zero** |

**Bend the bar down** at both ends. More of its length then lies in the quartic part. In TP2's example the flat part falls to about **one third**, so the whole bar flexes less.

**In the palate:** the flat vault is the parabolic part, and the two **lateral slopes** are the quartic parts. Place the connector over the **steeper slopes**. A broad palatal connector or strap can then be thinner, because it lies in **three planes**.

### 2. Circular configuration

A circle has **no end**, so force spreads all round it. A **circular bar is more rigid** than a straight bar of the same cross-section.

**Used in:** anteroposterior double palatal bar, closed horseshoe.

### 3. Strut configuration

A straight bar **bent near its supports** is more rigid. The slopes carry the load of the flat part. L-beam explains stress **concentration**; struts explain stress **distribution**.

* A connector on a **narrow vault** is more rigid than one on a shallow vault.
* A connector in **two planes** is more rigid. Example: the anterior plate of the double palatal bar over the **rugae**."""
            },
            {
                "title": "7. Rests",
                "content": """*(TPR p1420-1421; TP2 p412)*

1. Direct force down the **long axis** of the abutment.
2. The floor of the seat makes an angle of **less than 90 degrees** with the long axis. This **holds the tooth** and stops it from migrating.
3. In **Class I and II**, the seat is **saucer shaped**. The rest can move a little, so force is not passed to the abutment.
4. **More rests** on more teeth reduce the load on each tooth *(TP2)*.

Rest forms are in Chapter 21. Rest seat preparation is in Chapter 25."""
            },
            {
                "title": "8. Summary: Which Part Controls What",
                "content": """| Component | What it does for the abutment |
| :--- | :--- |
| **Direct retainer** | Minimum force; releases under load |
| **Clasp position** | Neutralizes leverage |
| **Splinting** | Shares the load between teeth |
| **Indirect retainer** | Stops rotation of the base |
| **Occlusion** | Reduces the size of the force; keeps it vertical |
| **Denture base** | Moves load to the ridge |
| **Major connector** | Spreads load across the arch |
| **Minor connector** | Braces against lateral force |
| **Rests** | Turn force along the long axis |"""
            },
            {
                "title": "9. Errors & Results",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Indirect retainer close to the fulcrum line | Little effect | Move it as far away as possible |
| First contact on the artificial teeth | Extra load on ridge and abutments | Natural teeth contact first |
| Steep cusps | Horizontal force | Reduce the cusp inclines |
| Box-shaped seat in Class I | Force locked onto the abutment | Saucer-shaped seat |
| Seat floor over 90 degrees | Rest slips; tooth migrates | Floor under 90 degrees |
| Flexible major connector | No cross-arch effect | Use L-beam, circle or strut form |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Class I** forward, **Class IV** backward, **Class III** none.
* **Natural teeth first.**
* **Parabolic** part flexes. **Quartic** part does not.
* **Circle** is stiffer than a line.
* **Saucer** in distal extension.
* **Less than 90 degrees** for every seat."""
            },
            {
                "title": "11. Must-Draw Diagram: Indirect Retainers & the L-Beam",
                "content": """Draw Class I, II and IV arches with the fulcrum line and the indirect retainer. Then draw a straight and a bent bar with the parabolic and quartic parts marked. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Indirect Retainer in Class I vs II vs III vs IV (TPR p1415-1419)",
                "headers": ["Class", "Need", "Position"],
                "rows": [
                    ["I", "Mandatory", "Both sides, far anterior"],
                    ["II", "Not critical", "Anterior clasp or mesial abutment of the opposite side"],
                    ["III", "Not needed", "None"],
                    ["IV", "Yes", "Both sides, far posterior"]
                ]
            },
            {
                "title": "Parabolic vs Quartic Part of a Bar (TP2 p410-411)",
                "headers": ["Point", "Parabolic", "Quartic"],
                "rows": [
                    ["Place", "Middle half", "Outer quarter on each side"],
                    ["Stress", "Maximum", "Minimum or zero"],
                    ["Flexes", "Yes", "No"],
                    ["In the palate", "Flat vault", "Lateral slopes"]
                ]
            }
        ],
        "must_draw": "Indirect retainers in Class I, II and IV with the fulcrum line; straight versus bent bar showing parabolic and quartic parts.",
        "viva_questions": [
            "What does an indirect retainer do? (Answer: It assists the direct retainer by moving the fulcrum farther from the force [TPR p1415].)",
            "How many in Class I? (Answer: Two, one on each side, as far anterior as possible [TPR p1415].)",
            "Which part acts as indirect retainer in Class II without modification? (Answer: The most anterior clasp with its rest on the opposite side [TPR p1415].)",
            "Is it needed in Class III? (Answer: No, there are no rotational forces [TPR p1418].)",
            "Where is it placed in Class IV? (Answer: As far posterior as possible on both sides [TPR p1418].)",
            "Where should the first occlusal contact be? (Answer: On the remaining natural teeth [TPR p1419].)",
            "How do you reduce load from the artificial teeth? (Answer: Reduce their number and buccolingual width, and give sharp cutting surfaces and sluiceways [TPR p1419].)",
            "Why avoid steep cusps? (Answer: They set up horizontal forces [TPR p1419-1420].)",
            "How far should a mandibular distal extension base go? (Answer: Over the retromolar pad [TPR p1420; TP2 p410].)",
            "And in the maxilla? (Answer: Over the entire tuberosity [TP2 p410].)",
            "How does a lingual plate control stress? (Answer: With rests it shares load, supports weak anterior teeth and gives cross-arch stabilization [TPR p1420].)",
            "Maxillary connector of choice for stress? (Answer: Broad palatal major connector [TP2 p410].)",
            "State the L-beam theory. (Answer: Flexibility of a bar is directly proportional to its length and inversely proportional to its thickness [TP2 p410].)",
            "What is the parabolic part? (Answer: The middle half of a supported bar, where stress is maximum [TP2 p410].)",
            "What is the quartic part? (Answer: The outer quarter on each side, with minimum or zero stress [TP2 p410].)",
            "Why is a circular connector rigid? (Answer: It is continuous without an end, so force spreads around it [TP2 p411].)",
            "Example of strut action? (Answer: Anterior plate of the double palatal bar over the rugae [TP2 p412].)",
            "Shape of the rest seat in a distal extension? (Answer: Saucer shaped, to allow slight movement of the rest [TPR p1421].)",
            "Angle of the rest seat floor? (Answer: Less than 90 degrees to the long axis [TPR p1421].)"
        ]
    },
    {
        "id": "rpd_ch24_philosophies_stress_breakers",
        "title": "Design V: Principles & Philosophies of Design, Stress Breakers",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Principles and Design",
        "reading_time": "14 min read",
        "key_points": [
            "Five principles of design: A.H. Schmidt, 1956 (TPR p1422; TP2 p400).",
            "TPR gives three philosophies; TP2 adds a fourth, the conventional rigid design (TPR p1422; TP2 p412).",
            "Stress equalization: a movable joint or flexible connection between base and direct retainer (TPR p1423).",
            "Examples of hinges: Dalbo, Crismani, ASC 52 (TPR p1423; TP2 p413).",
            "Physiologic basing: the ridge is recorded in functional form (TPR p1426).",
            "Broad stress distribution: more teeth and more tissue share the load; most widely used (TPR p1428-1429).",
            "No philosophy is backed by scientific research or statistics (TPR p1422)."
        ],
        "clinical_pearl": "A stress breaker saves the tooth and spends the ridge. That is why it has few advocates: a weak abutment can sometimes be replaced, but lost ridge cannot.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """**From the textbook's question bank** (TPR p3156-3157; not a past university paper):

* **Long Essays:** (a) Discuss in detail the principles and philosophies of designing a cast partial denture. (b) Discuss the indications for RPD. Discuss the advantages, disadvantages and principles in designing an RPD.
* **Short Notes:** Stress breakers; Design philosophies.

For essay (b), the indications are in the topic **Removable Partial Dentures II: Indications & Contraindications** (Chapter 18).

**Predicted** (no past university papers available):

* **Brief Answers (2 Marks each):** (1) Who gave the principles of design? (2) Two types of stress breaker; (3) Two hinge attachments; (4) What is physiologic basing? (5) Broad stress distribution.

> **Stress breaker:** "A device which relieves the abutment teeth of all or part of the occlusal forces" (GPT). *(TP2 Reference, p413)*

> **Stress director:** "A stress director is a device that allows movement between the denture base and the direct retainer which may be intracoronal or extracoronal." *(TP2 Reference, p413)*

**Other names:** stress equalizer, **articulated prosthesis** *(TPR p1423)*; **broken stress partial denture** *(TP2 p413)*."""
            },
            {
                "title": "2. Principles of Design (A.H. Schmidt, 1956)",
                "content": """*(TPR p1422; TP2 p400. The wording of the two books is almost the same; this is TPR.)*

1. "Dentist must have a **thorough knowledge** of both the mechanical and biologic factors involved in removable partial denture design."
2. "The treatment plan must be based on a **complete examination and diagnosis** of the individual patient."
3. "Dentist must **correlate the pertinent factors** and determine a proper plan of treatment."
4. "The prosthesis should **restore form and function without injury** to the remaining oral structure."
5. "A removable prosthesis is a **form of treatment and not a cure**."

### TP2 adds *(p400)*

* Principle 1 includes the **forces** on the denture and the tissues, and their response.
* Principle 2: neglect in diagnosis leads to **failure**.
* Principle 3: do the **necessary modifications** before designing.
* Principle 4: aesthetics and function must not harm the **soft tissues**.
* Principle 5: **recall and review** the patient even after insertion."""
            },
            {
                "title": "3. Advantages & Disadvantages of a Removable Partial Denture",
                "content": """Needed for question bank essay (b). **Neither book gives a ready list.** These points are collected from different chapters, mostly from comparisons with a fixed partial denture.

| Advantages | Disadvantages |
| :--- | :--- |
| **No cutting of sound healthy teeth** for retainers *(TPR p1010; TP2 p289)* | **Less aesthetic** than a fixed denture *(TPR p1712)* |
| **Lower cost** *(TPR p1009-1010; TP2 p289)* | Patient feels **less secure** *(TPR p1712)* |
| Can restore **distal extension** and **long spans** *(TPR p1008)* | **Moves in function**, so stress is greater in Class I, II and IV *(TPR p1388)* |
| **Cross-arch stabilization** *(TPR p1008)* | Always has some **destructive effect** in the mouth; design only minimizes it *(TP2 p406)* |
| **Easily taken out**, for example during contact sport *(TPR p1009)* | More tooth coverage can lead to **caries** if hygiene is poor *(TPR p1429)* |
| **Shorter, less demanding appointments** *(TP2 p289)* | Excessive load can cause **ridge resorption** *(TP2 p401)* |"""
            },
            {
                "title": "4. Philosophies of Design: Overview",
                "content": """*(TPR p1422; TP2 p412)*

* These are ideas of dentists with **long clinical experience**. **None is backed by research or statistics**.
* If the **physiologic limits** of the tissues are respected, **almost any design can succeed**.
* The challenge is **Class I and II**, and to some extent **Class IV**: how to share force between **teeth and soft tissue**.

| Philosophy | Main idea | Source |
| :--- | :--- | :--- |
| **Conventional rigid design** | Rigid parts act like a **raft foundation** | **TP2 only** |
| **1. Stress equalization** | A joint lets the base move freely | Both |
| **2. Physiologic basing** | Record the ridge in **functional form** | Both |
| **3. Broad stress distribution** | Spread force over **more teeth and tissue** | Both |

**TPR's verdict** *(p1429)*: stress equalization has **few advocates**. **Broad stress distribution** is the **most widely used**."""
            },
            {
                "title": "5. Conventional Rigid Design",
                "content": """*(TP2 p412-413; not listed in TPR)*

All parts are **rigid**, and act like a raft. The **only flexible part** is the **retentive terminal**. Used in all general cases.

| Advantages | Disadvantages |
| :--- | :--- |
| Easy to construct, economical | **More torque** on the abutments |
| Equal stress on abutment and ridge | Rigid continuous clasping may **damage** the abutments |
| **Less relining**, as ridge and abutment share the load | **Dovetail intracoronal retainers cannot be used**: tipping forces go straight to the abutment |
| Indirect retainers prevent rotation and stabilize horizontally | **Tapered wrought wire arm cannot be used**: difficult to construct |
| Less likely to distort | Relining is **difficult**; poor relining damages the abutments |"""
            },
            {
                "title": "6. Stress Equalization: Rationale & Types",
                "content": """**Rationale** *(TPR p1423; TP2 p413)*: the mucosa is **more resilient** than the periodontal ligament. When the base is loaded, the ridge tissue sinks but the tooth hardly moves. A **rigid** joint would put the extra stress on the tooth. A **stress breaker** replaces the rigid connection and moves the load to the ridge.

With the breaker, the combined resiliency of the periodontal ligament and the stress director **equals that of the mucosa** *(TP2)*.

| Point | Type I | Type II |
| :--- | :--- | :--- |
| **Connection** | **Movable joint** between direct retainer and base | **Flexible connection** between direct retainer and base |
| **Forms** | **Hinge**, **sleeve and cylinder**, **ball and socket** | **Wrought wire connector**, **divided (split) major connector**; TP2 adds a movable joint between two major connectors |
| **Movement** | Vertical and hinge action | Base moves on its own |
| **Examples** | **Dalbo, Crismani, ASC 52** | Split lingual plate or bar |

**Split major connector** *(TP2 p414)*: an incomplete cut, **parallel to the occlusal surface**, divides it into two units.

* **Upper unit**, nearer the teeth: carries the **rests and direct retainers**.
* **Lower unit**: carries the **denture base**.

The example "split lingual plate or bar" is **extra**; the books only name the split major connector."""
            },
            {
                "title": "7. Stress Equalization: Merits & Demerits",
                "content": """**Advantages** *(TPR p1425; TP2 p414)*

1. **Minimal direct retention**, as the base acts independently.
2. Less **tipping force** on the abutments, so their **alveolar support** is preserved.
3. Stress is said to be **balanced** between abutment and ridge.
4. Movement of the base **massages** the soft tissue.
5. **Weak teeth** can be splinted.
6. If relining is neglected, the **abutment** is not damaged as quickly.
7. TP2: avoids the need for **frequent relining and rebasing**.

**Disadvantages** *(TPR p1425; TP2 p414)*

1. **Complex and costly**.
2. Constant **maintenance**; difficult or impossible to **repair**.
3. Vertical and horizontal forces concentrate on the **ridge**: **rapid resorption**.
4. If relining is neglected, **excessive ridge resorption**.
5. **Indirect retention** is lost (TP2: reduced).
6. **Food** collects in the joint or split.
7. **Distorts** easily with rough handling. TP2: weak, fractures easily.
8. TP2: counters only **vertical** force; less stable against **horizontal** force."""
            },
            {
                "title": "8. Physiologic Basing",
                "content": """**Idea** *(TPR p1426; TP2 p414)*: depress the ridge mucosa **during the impression**, or by **relining** the finished base. The tissue surface is recorded in **functional**, not anatomic, form. Tissue that is already compressed resists further load about as much as the **periodontal ligament** does *(TP2)*.

**Result at rest:** the denture sits **above the plane of occlusion**. So clasps must be **few** and have **minimum retention**, to let the base move from rest to function.

**Requirements** *(TP2 p415)*

1. **Rigid** metal framework.
2. Functional **occlusal rests**.
3. **Indirect retainers** for extra stability.
4. Well-adapted, **broad coverage** bases.

| Advantages | Disadvantages |
| :--- | :--- |
| Movement **stimulates** bone and soft tissue *(TPR)* | Not well stabilized against **lateral** force *(TPR)*; fewer retainers, less stability *(TP2)* |
| **Less relining** and rebasing *(TPR)* | **Premature contact** whenever the mouth closes; uncomfortable |
| Simple, economical, little maintenance | **Indirect retention** is hard to achieve |
| Loose clasp means **less force** on the tooth | Compresses tissue **even at rest**: may cause **ridge resorption** *(TP2)* |
| **Good adaptation** of the base *(TP2)* | |"""
            },
            {
                "title": "9. Broad Stress Distribution",
                "content": """**Idea** *(TPR p1428; TP2 p415)*: spread occlusal force over **as many teeth and as much soft tissue** as possible. Use **additional rests, indirect retainers, clasps and broad bases**.

| Advantages | Disadvantages |
| :--- | :--- |
| Teeth are **splinted**. TP2: a form of removable splinting that improves abutment health | **Bulky**; less comfortable |
| Easier and **cheaper** to construct | More tooth coverage: **caries** if hygiene is poor |
| **No moving parts**, so less distortion | Hygiene is difficult *(TP2)* |
| Rigid parts give excellent **horizontal stabilization** | |
| **Less relining** | |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Schmidt 1956:** five principles.
* **Treatment, not a cure.**
* **Dalbo, Crismani, ASC 52:** hinges.
* **Stress breaker:** good for the tooth, bad for the ridge.
* **Physiologic basing:** premature contact at rest.
* **Broad stress:** most used; watch for caries.
* **Raft foundation:** rigid design *(TP2)*."""
            },
            {
                "title": "11. Must-Draw Diagram: Philosophies of Design",
                "content": """Draw four small sections of a terminal abutment with its base: rigid, hinged, functionally recorded ridge, and broad coverage with extra rests. Label where the load goes. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Stress Equalization vs Physiologic Basing vs Broad Stress Distribution (TPR p1422-1429; TP2 p413-415)",
                "headers": ["Point", "Stress equalization", "Physiologic basing", "Broad stress distribution"],
                "rows": [
                    ["Method", "Joint or flexible connector", "Functional impression or reline", "More rests, clasps and coverage"],
                    ["Protects", "Abutment", "Abutment", "Both"],
                    ["Construction", "Complex, costly", "Simple", "Easier, less expensive"],
                    ["Indirect retention", "Lost", "Difficult", "Excellent stabilization"],
                    ["Main drawback", "Ridge resorption, repair", "Premature contact at rest", "Bulk, caries"],
                    ["Popularity", "Few advocates", "Not stated", "Most widely used"]
                ]
            },
            {
                "title": "Type I vs Type II Stress Breaker (TPR p1423; TP2 p413-414)",
                "headers": ["Point", "Type I", "Type II"],
                "rows": [
                    ["Connection", "Movable joint", "Flexible connector"],
                    ["Forms", "Hinge, sleeve and cylinder, ball and socket", "Wrought wire, split major connector"],
                    ["Examples", "Dalbo, Crismani, ASC 52", "Divided major connector"]
                ]
            },
            {
                "title": "Rigid Design vs Stress Breaker (TP2 p412-414)",
                "headers": ["Point", "Rigid design", "Stress breaker"],
                "rows": [
                    ["Flexible part", "Retentive terminal only", "Joint or split connector"],
                    ["Torque on the abutment", "More", "Less"],
                    ["Load on the ridge", "Shared", "Concentrated"],
                    ["Construction", "Easy, economical", "Complicated, expensive"],
                    ["Distortion", "Less", "Distorts easily"]
                ]
            }
        ],
        "must_draw": "Terminal abutment and base in four versions: rigid, hinge stress breaker, physiologic basing, broad stress distribution; split major connector.",
        "viva_questions": [
            "Who gave the principles of partial denture design? (Answer: A.H. Schmidt, in 1956 [TPR p1422].)",
            "How many principles are there? (Answer: Five [TPR p1422; TP2 p400].)",
            "State the last principle. (Answer: A removable prosthesis is a form of treatment and not a cure [TPR p1422].)",
            "Name the philosophies of design. (Answer: Stress equalization, physiologic basing and broad stress distribution [TPR p1422-1428]; TP2 adds conventional rigid design [p412].)",
            "Are they supported by research? (Answer: No, none is backed by scientific research or statistics [TPR p1422].)",
            "Define stress breaker. (Answer: A device which relieves the abutment teeth of all or part of the occlusal forces, GPT [TP2 p413].)",
            "Other names for a denture with a stress breaker? (Answer: Articulated prosthesis or broken stress partial denture [TPR p1423; TP2 p413].)",
            "Two types of stress breaker? (Answer: Movable joint, and flexible connection between direct retainer and base [TPR p1423].)",
            "Name three hinge attachments. (Answer: Dalbo, Crismani and ASC 52 [TPR p1423].)",
            "What is a split major connector? (Answer: A connector cut incompletely, parallel to the occlusal surface; the upper unit carries the retainers and the lower the base [TP2 p414].)",
            "Main disadvantage of a stress breaker? (Answer: Forces concentrate on the ridge and cause rapid resorption [TPR p1425].)",
            "What happens to indirect retention with a stress breaker? (Answer: Its effectiveness is lost [TPR p1425].)",
            "What is physiologic basing? (Answer: Stress is shared by depressing the ridge mucosa during impression making or by relining the base [TPR p1426].)",
            "Why are clasps few in physiologic basing? (Answer: The base must move vertically from rest to function [TPR p1426].)",
            "What does the patient complain of? (Answer: Premature contact whenever the mouth closes [TPR p1428].)",
            "What is broad stress distribution? (Answer: Spreading occlusal force over as many teeth and as much soft tissue as possible [TPR p1428].)",
            "Which philosophy is most widely used? (Answer: Broad stress distribution [TPR p1429].)",
            "Its disadvantages? (Answer: Bulk and discomfort, and caries if hygiene is poor [TPR p1428-1429].)",
            "What is the rigid design compared to? (Answer: A raft foundation [TP2 p412].)",
            "Which part is flexible in a rigid design? (Answer: Only the retentive terminal [TP2 p412-413].)"
        ]
    },
    {
        "id": "rpd_ch24_essentials_design_procedure",
        "title": "Design VI: Essentials for Each Kennedy Class & Design Procedure",
        "badge": "15-Mark Essay Model",
        "category": "Removable Partial Dentures: Principles and Design",
        "reading_time": "14 min read",
        "key_points": [
            "Class I: two clasp assemblies. Class II: three retentive arms. Class III and IV: quadrilateral (TPR p1429-1432).",
            "Class II without modification: one anterior and one posterior embrasure clasp on the dentulous side (TPR p1430).",
            "Class I and II: selective pressure impression. Class III: functional impression not needed (TPR p1431-1432).",
            "Class IV: teeth may lie in front of the ridge crest, so tilting leverage develops (TPR p1432).",
            "Colours: red for preparation, black for survey lines, blue for acrylic, brown for metal (TPR p1433-1434).",
            "Tripod marks: red in TPR, black in TP2 (TPR p1433; TP2 p416).",
            "Symbols: T, F, M, RAP, and none for a denture tooth; WW for wrought wire (TPR p1437, p1443)."
        ],
        "clinical_pearl": "No colour code is universal. Write your key on the cast, and the technician will never have to guess.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3156-3157; not a past university paper):

* **Long Essay (part of):** Discuss in detail the principles and philosophies of designing a cast partial denture.
* **Short Note:** Problems of Kennedy class I and class II partial dentures.

**Predicted** (no past university papers available):

* **Long Essays (15 Marks):** (a) Discuss the design considerations for each Kennedy class. (b) Describe the step-by-step procedure of designing a cast partial denture on the diagnostic cast.
* **Short Notes (5 Marks each):** Colour coding; Design of Kennedy Class IV.
* **Brief Answers (2 Marks each):** (1) Colour for metal; (2) Symbol for a tube tooth; (3) What does WW mean? (4) Clasps in Class II; (5) What is unification?"""
            },
            {
                "title": "2. Essentials for Class I & II",
                "content": """*(TPR p1429-1431; TP2 p415-416)*

| Factor | Class I | Class II |
| :--- | :--- | :--- |
| **Direct retention** | **Not the prime objective**. Use base contour, close adaptation, accurate fit and guide planes | Same |
| **Clasps** | **Two** assemblies, one on **each terminal abutment** | **Three** retentive arms |
| **Rests** | Next to the edentulous space, with few exceptions; on the tooth with the **best support** | Same |
| **Indirect retention** | **Two** | **One** on the dentulous side *(TP2)* |
| **Impression** | **Selective pressure**; ridge in functional form | Same |

**Clasp by undercut:** distobuccal, use a **reverse circlet or bar**. Mesiobuccal, use a **combination clasp**.

**Class II, dentulous side** *(TPR p1430)*

* **With modification:** **simple circlet** clasps on the teeth in front of and behind the space.
* **Without modification:** one **anterior** and one **posterior embrasure clasp**.

**Occlusion** *(TPR p1431)*: enough centric stops, use **maximal intercuspal position**. Not enough, use **centric occlusion** at centric relation. TP2 *(p415)* says the occlusion should coincide with **centric relation**, with no premature contacts.

**Connectors** must meet all their requirements. TP2: a **lingual plate** may be given.

### Retention in perspective

**Answer:** support and stability first, then just enough retention; **one clasp assembly on each side**.

* **TPR**: "Retention should not be the prime objective." **TP2** calls direct retention "very important", because the undercut decides the clasp.
* **TP2** prints "two clasps on each terminal abutment" for Class I. TPR gives **one** assembly on each. The bilateral configuration in TP2 itself *(p407)* has **two clasps in all**, so take one on each side."""
            },
            {
                "title": "3. Essentials for Class III",
                "content": """*(TPR p1431-1432; TP2 p416)*

| Factor | Design |
| :--- | :--- |
| **Direct retention** | Much less harm to abutments. **Position of the undercut is not critical** |
| **Clasps** | **Quadrilateral**; simplest type that suits contour and aesthetics |
| **Rests** | Next to the space when possible |
| **Indirect retention** | **Not required**. TP2: needed if the **posterior tooth is not clasped**, as in Class I and II |
| **Occlusion** | **Maximal intercuspal position** |
| **Denture base** | Functional impression **not required** |"""
            },
            {
                "title": "4. Essentials for Class IV",
                "content": """*(TPR p1432-1433; TP2 p416)*

**The problem:** for aesthetics, the teeth are often set **in front of the ridge crest**. This creates **tilting leverage** on the abutments.

**Reduce it before extraction**

1. **Preserve the labial alveolar process.**
2. **Keep a tooth** as an intermediate or **overdenture abutment**.
3. Keep the **span short**.

**Design**

1. **Quadrilateral:** anterior clasps as far **anterior**, posterior clasps as far **posterior** as possible.
2. **Rigid** major connector with **broad palatal coverage** in the maxilla.
3. **Indirect retainer** as far **posterior** to the fulcrum line as possible. An ideal quadrilateral may make an extra one unnecessary *(TPR)*.
4. **Functional impression** if the space is **extensive**."""
            },
            {
                "title": "5. Armamentarium & Colour Coding",
                "content": """**Armamentarium** *(TPR p1433; TP2 p416)*

1. **Surveyor** with its tools.
2. **Articulator:** plasterless if possible, or a simple hinge or mean value type. TP2 names the **Galetti-Luongo** type: clamps hold the casts, so no plaster is needed, and the casts can be moved in three dimensions.
3. **Coloured pencils.** TP2: red, blue, brown or green, and a black lead pencil (**2H or 3H**).

**Why colour code:** the technician understands the design easily. There is **no universally accepted system** *(TPR)*.

| Colour | TPR *(p1433-1434)* | TP2 *(p416)* |
| :--- | :--- | :--- |
| **Red** | **Required action**. **Solid**: rest seats. **Diagonal lines**: recontouring. **Tripod marks**. Areas to be relieved | **Solid**: rest seats. **Outline only**: surfaces to be contoured |
| **Black** | Survey lines on teeth and soft tissue; written instructions (tooth type, clasp type, undercut depth) | Survey lines, **tripod marks**, soft tissue undercuts, tooth type, wrought wire |
| **Blue** | **Acrylic**: bases and teeth | Acrylic |
| **Brown** | **Metal** | Metal (**green** also used) |

**Difference:** tripod marks are **red** in TPR and **black** in TP2."""
            },
            {
                "title": "6. Design Procedure, Steps 1 to 5",
                "content": """*(TPR p1434-1439; TP2 p416-417)*

**1. Occluded diagnostic casts**

* Mark each **rest area** with a short line on the **cast base** below the tooth.
* Mark in **red** any **cusp** to be relieved for the rest.
* Draw a line on the lingual of the **upper anterior teeth**. It shows the **incisal limit of metal** and the gingivo-occlusal limits of rests and indirect retainers.

**2. Type of tooth replacement**

TPR marks it on the **labial side of the ridge**; TP2 writes it on the **base of the cast**.

| Replacement | Symbol |
| :--- | :--- |
| Denture tooth | **None** |
| Tube tooth | **T** |
| Facing | **F** |
| Metal pontic | **M** |
| Reinforced acrylic pontic | **RAP** |

**3. Final tilt**

Start with a **horizontal tilt**. Tilt for **retentive undercuts, interferences, aesthetics and guiding planes**. Lock the cast. Mark areas to modify in red.

**4. Tripod the cast**

TP2: each mark is a cross of two **4 to 5 mm** lines inside a circle.

**5. Survey lines and soft tissue undercuts**

Use the **carbon marker**. Soft tissue undercuts are needed for **bar clasps**."""
            },
            {
                "title": "7. Design Procedure, Steps 6 to 11",
                "content": """*(TPR p1439-1445; TP2 p417-418)*

**6. Areas to prepare in the mouth.** Rests and indirect retainers in **red**. Areas to recontour as evenly spaced **red diagonal lines**.

**7. Denture base.** Outline its exact extent in **blue**. TP2: **brown** if the base is metal.

**8. Major and minor connectors.** Draw in **brown**, to join the rests, indirect retainers, base and replacement teeth.

**9. Retentive terminal.** Measure with the undercut gauge. Mark it as a **2 mm red line**.

| Alloy | Gauge *(TP2 p417-418)* |
| :--- | :--- |
| **Cobalt chrome** | **0.010 inch** |
| **Gold** | **0.015 inch** |
| **Wrought wire** | **0.020 inch** |

* The **bead and shank** touch the tooth **together** *(TP2)*.
* The mark is where the **gingival edge of the clasp tip** will lie *(TP2)*.
* Place it at the **line angle**, not at the centre of the facial or lingual surface *(TP2)*.

**10. Clasp arms.** Draw in **brown**, in true size, shape and position. Write **WW** for a wrought wire clasp: on the cast base *(TPR)*, or on the soft tissue area below the tooth *(TP2)*.

**11. Designed diagnostic cast.** TP2: parts are drawn separately and then joined. This joining is called **unification**.

**TPR summary** *(p1444)*: biomechanics guides the design. Choose parts that reduce the forces. **Broad stress distribution** is the philosophy of choice."""
            },
            {
                "title": "8. Errors & Results",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Design made after mouth preparation | Preparation does not match the framework | Design on the diagnostic cast first |
| Design not tripoded | The tilt cannot be repeated | Tripod before drawing |
| Functional impression omitted in Class I | Base sinks; abutment is overloaded | Selective pressure technique |
| Clasp tip drawn at the middle of the tooth | Wrong retention | Place it at the line angle |
| Casts not occluded | No room for the rest | Mark rests on occluded casts |
| Labial bone lost in Class IV | More tilting leverage | Preserve the labial alveolar process |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Clasps:** 2, 3, 4, 4 for Class I, II, III, IV.
* **Red** action, **black** survey, **blue** acrylic, **brown** metal.
* **T, F, M, RAP;** nothing for a denture tooth.
* **WW:** wrought wire.
* **0.010, 0.015, 0.020:** chrome, gold, wrought wire *(TP2)*.
* **Tip mark:** 2 mm red line.
* **Unification:** joining the outlines."""
            },
            {
                "title": "10. Must-Draw Diagram: Colour-Coded Design",
                "content": """Draw a Class II arch and mark the design in four colours: red rest seats, black survey line, blue base, brown framework. Add a key. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Essentials of Design by Kennedy Class (TPR p1429-1433; TP2 p415-416)",
                "headers": ["Point", "Class I", "Class II", "Class III", "Class IV"],
                "rows": [
                    ["Clasps", "Two", "Three", "Four", "Four"],
                    ["Configuration", "Bilateral", "Tripod", "Quadrilateral", "Quadrilateral"],
                    ["Indirect retainer", "Two, anterior", "One, dentulous side", "Not required", "Posterior to the line"],
                    ["Impression", "Selective pressure", "Selective pressure", "Functional not required", "Functional if extensive"],
                    ["Main problem", "Two free ends", "One free end", "Few", "Tilting leverage"]
                ]
            },
            {
                "title": "Colour Code: TPR vs TP2 (TPR p1433-1434; TP2 p416)",
                "headers": ["Item", "TPR", "TP2"],
                "rows": [
                    ["Rest seats", "Solid red", "Solid red"],
                    ["Recontouring", "Red diagonal lines", "Red outline"],
                    ["Tripod marks", "Red", "Black"],
                    ["Survey lines", "Black", "Black"],
                    ["Acrylic", "Blue", "Blue"],
                    ["Metal", "Brown", "Brown or green"]
                ]
            }
        ],
        "must_draw": "Class II arch with the design in four colours (red rests, black survey line and undercut, blue base, brown framework) and a colour key.",
        "viva_questions": [
            "How many clasps in Class I? (Answer: Two assemblies, one on each terminal abutment [TPR p1429].)",
            "How many retentive arms in Class II? (Answer: Three [TPR p1429].)",
            "What do you use on the dentulous side in Class II without modification? (Answer: One anterior and one posterior embrasure clasp [TPR p1430].)",
            "Which impression for Class I and II? (Answer: Selective pressure technique, ridge in functional form [TPR p1431].)",
            "Is the undercut position critical in Class III? (Answer: No [TPR p1431].)",
            "Is a functional impression needed in Class III? (Answer: No [TPR p1432].)",
            "When does Class III need indirect retention? (Answer: When the posterior tooth is not clasped [TP2 p416].)",
            "What is special about Class IV? (Answer: Teeth may be placed anterior to the ridge crest, which creates tilting leverage [TPR p1432].)",
            "How do you reduce it? (Answer: Preserve the labial alveolar process, keep an intermediate or overdenture abutment, and keep the span short [TPR p1432].)",
            "Is there a universal colour code? (Answer: No [TPR p1433].)",
            "What does red mean? (Answer: Required action, such as rest seats and recontouring [TPR p1433].)",
            "What does blue mean? (Answer: Parts made of acrylic [TPR p1433-1434].)",
            "What does brown mean? (Answer: Metallic portions [TPR p1434].)",
            "Colour of tripod marks? (Answer: Red in TPR [p1433], black in TP2 [p416].)",
            "What is the symbol for a reinforced acrylic pontic? (Answer: RAP [TPR p1437].)",
            "What is the symbol for a denture tooth? (Answer: No symbol [TPR p1437].)",
            "How is the retentive terminal marked? (Answer: As a red line of 2 mm [TPR p1442].)",
            "What does WW mean? (Answer: Wrought wire clasp [TPR p1443].)",
            "Undercut gauges for chrome, gold and wrought wire? (Answer: 0.010, 0.015 and 0.020 inch [TP2 p417-418].)",
            "Which articulator suits design work? (Answer: A plasterless one, such as the Galetti-Luongo type [TPR p1433; TP2 p416].)",
            "What is unification? (Answer: Joining the separately drawn outlines to complete the design [TP2 p418].)"
        ]
    }
]
