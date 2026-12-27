# -*- coding: utf-8 -*-
"""
Prosthodontics: Section 3: Fixed Partial Dentures
Chapter 33: Diagnosis and Treatment Planning
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 33, PDF pages 1781-1874
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 24, PDF pages 512-517;
  Ch 26, PDF pages 540-546; Ch 28, PDF pages 570-574 (implant abutments, p580 onwards, belong to Ch 49)

Batch F2 Scope, Chapter 33 (7 Essay Topics):

1. History, Examination, Radiographs & Diagnostic Casts (TPR p1784-1791; TP2 p512-513)
2. Facebow Transfer, Interocclusal Records & Mounting (TPR p1791-1833)
3. Treatment Planning: Prosthesis, Material, Ridge & Mouth Preparation (TPR p1834-1835, p1863, p1873-1874; TP2 p513-517, p540-541)
4. Abutment Evaluation & Selection, Ante's Law (TPR p1835-1849; TP2 p540, p542-544, p570)
5. Biomechanical Design, Double Abutments & Canine Replacement (TPR p1857-1863, p1872; TP2 p541-542, p545)
6. Pier Abutments & Cantilever FPDs (TPR p1864-1871; TP2 p545-546, p570-572)
7. Tilted & Extensively Damaged Abutments (TPR p1850-1857; TP2 p545, p572-574)
"""

CHAPTERS = [
    {
        "id": "fpd_ch33_history_examination_casts",
        "title": "FPD Diagnosis & Planning I: History, Examination, Radiographs & Diagnostic Casts",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Diagnosis and Treatment Planning",
        "reading_time": "10 min read",
        "key_points": [
            "Record the chief complaint in the patient's own words: comfort, function, social or appearance (TPR p1785).",
            "Pacemaker: avoid electrosurgery. Hypertension or heart disease: avoid adrenaline in anaesthetic and retraction cord (TPR p1786; TP2 p512).",
            "Uncontrolled diabetes raises periodontal risk; xerostomia raises caries risk (TPR p1786; TP2 p512).",
            "Nickel and impression materials are the commonest causes of sensitivity to dental materials (TPR p1786).",
            "Radiographs show caries, bone level, crown-root ratio, root form, root canal fillings and hidden roots (TPR p1789; TP2 p513).",
            "Mounted diagnostic casts show the occlusion from all sides, including lingual, without neuromuscular interference (TPR p1791).",
            "Diagnostic waxing on the casts shows the final outcome before treatment (TPR p1791)."
        ],
        "clinical_pearl": "Two things you can see only on mounted casts: the occlusion from the lingual side, and the teeth moving without the patient's muscles guiding them.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3162; not a past university paper):

* **Short Notes:** Importance of radiographs in FPD; Diagnostic cast and its importance in FPDs.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Describe the diagnosis of a patient for a fixed partial denture.
* **Short Notes (5 Marks each):** Medical history in fixed prosthodontics; Chief complaint; Intraoral examination for an FPD.
* **Brief Answers (2 Marks each):** (1) Four categories of chief complaint; (2) Why avoid electrosurgery with a pacemaker? (3) Two causes of dry mouth; (4) Define diagnosis; (5) What is diagnostic waxing?"""
            },
            {
                "title": "2. Meaning & Objectives",
                "content": """* **Diagnosis** aims at determining the **nature of a disease process** *(TPR p1784)*.
* **Treatment** is any measure designed for the **remedy of a disease** *(TPR p1784)*.

**Objectives of any oral rehabilitation** *(TPR p1784)*

1. Increase **masticatory efficiency**.
2. **Retain the remaining teeth** and preserve their supporting tissues.
3. Achieve the best possible **aesthetic** result.

**Sources of data** *(TPR p1784)*: history, examination, mounted diagnostic casts, and evaluation of the abutment teeth.

**Why it matters** *(TP2 p512)*: the success of an FPD depends on the **health of the abutment teeth**. Caries and periodontal disease of the abutment can lead to **total failure**."""
            },
            {
                "title": "3. History",
                "content": """### Chief complaint *(TPR p1785)*

Write it in the **patient's own words**. The patient sees it as the major problem, so the treatment plan must give it special attention.

| Category | Examples |
| :--- | :--- |
| **Comfort** | Pain, sensitivity, swelling |
| **Function** | Difficulty in mastication or speech |
| **Social** | Bad odour and taste |
| **Appearance** | Fractured or unattractive teeth, restorations, discolouration |

### Personal details *(TPR p1785)*

Name, age, sex, occupation, marital status and financial status. They help to build **rapport**, and show the patient's **expectations and economic status**.

### Mental attitude *(TP2 p512)*

Assess it with **House's classification** (see the Chapter 2 topic).

### Medical history

| Condition | Effect on FPD treatment |
| :--- | :--- |
| **Cardiovascular disease** | **Short appointments**; may need **prophylactic medication** before or during treatment. **No electrosurgery with a pacemaker** *(both)* |
| **Hypertension** | Avoid **adrenaline** in local anaesthetic and during retraction *(TPR p1786)*. TP2 *(p512)* gives the same advice for cardiovascular patients: the **retraction cord** must be free of adrenaline |
| **Diabetes mellitus** | If uncontrolled, **periodontal breakdown**, so poorer prognosis; the **stress** of the visit can also affect them *(TPR p1786)*. A fixed prosthesis raises the risk of **abutment failure**; warn the patient and control the disease first *(TP2 p512)* |
| **Xerostomia** | **Caries** at the restoration margins, so poorer prognosis. Common causes: **drugs and radiation** *(TPR p1786)*. TP2 *(p512)* adds vitamin A deficiency and salivary gland disease; debris collects and **buffering falls**. Control or replace **anticholinergics, anorectics and antihypertensives** |
| **Medications** | Ask about **drug allergy** and adverse reactions. **Anticoagulants** may need to be discontinued if surgery is planned *(TPR p1786)* |
| **Infectious disease** | Prevent **cross-infection** of clinic and laboratory staff *(both)* |
| **Material sensitivity** | **Impression materials and nickel** are the commonest causes; may change the plan *(TPR p1786)* |

**Note (extra explanation):** an anticoagulant is stopped or changed only by, or with, the patient's physician.

### Dental history *(TPR p1786-1787)*

* **Genetic predisposition** to periodontal disease, malocclusion and facial deformities.
* **Cause of tooth loss**.
* **Complications** after earlier dental procedures.
* **Attitude** to oral hygiene."""
            },
            {
                "title": "4. Clinical Examination",
                "content": """| Stage | What to examine |
| :--- | :--- |
| **General** | Appearance, gait, weight. **Vital signs:** temperature, pulse, blood pressure, respiratory rate. Signs of **anaemia or jaundice** *(TPR p1788)* |
| **Extraoral** | Head and neck: size, shape, symmetry, facial profile, palpable **lymph nodes**. **TMJ and muscles of mastication** *(TPR p1788)* |
| **Intraoral** | See the list below |

**A healthy joint and musculature is a prerequisite** for fixed prosthodontic treatment *(TPR p1788)*. If there are signs of TMJ disease, examine and treat further *(TP2 p512)*.

**Intraoral checklist**

1. **Soft tissue pathology:** tongue, lips, floor of mouth, vestibule, cheeks, hard and soft palate *(TPR p1788)*.
2. **Oral hygiene and periodontal status** *(both)*. Look at the oral hygiene **first** *(TP2 p512)*.
3. Presence of **attached gingiva** *(TP2 p512)*.
4. **Restorative status:** caries, abrasion, wear, erosion, old restorations *(TPR p1788)*.
5. **Edentulous spaces** and ridge resorption *(both)*.
6. **Bruxism** or other parafunctional habits *(TPR p1788)*; **wear facets** *(TP2 p512)*.
7. **Type of occlusion** *(both)* and any occlusal disharmony *(TP2 p512)*."""
            },
            {
                "title": "5. Radiographic Examination (question-bank short note)",
                "content": """**Which radiographs?** Panoramic **and** intraoral *(TPR p1789)*. TP2 *(p513)* asks for a **full mouth** radiographic examination.

| What it shows | Significance for the FPD |
| :--- | :--- |
| **Infection** and other pathology *(TPR p1789)* | Treat before the prosthesis *(extra explanation)* |
| **Root fragments, foreign objects, bone spicules, irregular ridge** *(TPR)*; root stumps in the space *(TP2)* | Remove or correct before treatment *(extra explanation)* |
| **Caries:** presence and extent *(TPR)*; number, size, location, and caries **under old restorations** *(TP2 p513)* | Decides the retainer *(extra explanation)* |
| **Old restorations:** marginal leakage, overhanging margins *(TPR)* | Replace *(extra explanation)* |
| **Root canal fillings:** quality *(both)* | Repeat if poor *(extra explanation)* |
| **Alveolar bone level** and periodontal support *(both)* | Abutment support |
| **Crown-root ratio** *(TP2)*; **length and morphology of roots** *(both)* | Abutment selection |
| **Periodontal ligament space** *(TP2 p513)* | **Widened** in trauma from occlusion |
| **Soft tissue thickness** over the edentulous area *(TP2 p513)* | Helps to plan the pontic and ridge *(extra explanation)* |"""
            },
            {
                "title": "6. Diagnostic Casts & Their Importance (question-bank short note)",
                "content": """Casts of **both arches** are prepared **before treatment** and mounted on a **semi-adjustable articulator** with a **facebow transfer** and **interocclusal records** *(TP2 p512-513)*.

**Mounted diagnostic casts show** *(TPR p1791)*

1. **Static and dynamic relationship** of the teeth **without neuromuscular interference**.
2. **Occlusion from all sides**, including lingual.
3. **Centric relation and maximum intercuspation**.
4. **Dimensions** of the edentulous space *(both)*.
5. **Alignment and angulation** of the abutments. TP2 *(p513)*: height, rotation and inclination.
6. **Occlusal plane**.
7. **Final outcome** of the treatment through **diagnostic waxing**.

**TP2 adds** *(p513)*

8. Number, size and position of **wear facets**.
9. **Morphology of the opposing teeth**, and so the **occlusal load** to expect from them.

**Making them:** the impression and cast are made as for a removable partial denture (see the Chapter 22 topic on diagnostic casts) *(TPR p1791)*. Mounting is described in the next topic."""
            },
            {
                "title": "7. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Chief complaint ignored | Dissatisfied patient *(extra explanation)* | Record it in the patient's words and address it |
| Adrenaline cord in a hypertensive patient | Rise in blood pressure *(extra explanation)* | Adrenaline-free cord |
| Nickel alloy in a sensitive patient | Allergic reaction *(extra explanation)* | Ask in the history |
| Dry mouth not noticed | Caries at the margins | Control the drug or cause. TP2 advises **fluoride** *(p513)* |
| Unmounted casts | Interferences are missed *(extra explanation)* | Facebow and interocclusal record |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Complaint:** comfort, function, social, appearance.
* **Pacemaker:** no electrosurgery.
* **Adrenaline:** not in the injection, not in the cord.
* **Diabetes:** periodontium. **Dry mouth:** caries.
* **Allergy:** nickel, impression materials.
* **Widened ligament space:** trauma from occlusion.
* **Casts:** all sides, no muscles, wax-up."""
            },
            {
                "title": "9. Must-Draw Diagram: Path from History to Plan",
                "content": """Draw a flow chart: history, examination, radiographs, mounted casts, abutment evaluation, treatment plan. Beside it draw a tooth in its socket and label six things the radiograph shows. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Radiograph vs Mounted Diagnostic Cast (TPR p1789-1791; TP2 p513)",
                "headers": ["Point", "Radiograph", "Mounted diagnostic cast"],
                "rows": [
                    ["Shows", "Bone, roots, pulp canal, hidden caries", "Crowns, spaces, angulation, occlusion"],
                    ["Edentulous space", "Root stumps, spicules, soft tissue thickness", "Length and height of the space"],
                    ["Occlusion", "Widened ligament space in trauma", "Facets, contacts, plane, movements"],
                    ["Planning use", "Crown-root ratio and support", "Diagnostic waxing, path of insertion"]
                ]
            }
        ],
        "must_draw": "Flow chart from history to treatment plan, and an abutment tooth in bone labelled with the features seen on a radiograph.",
        "viva_questions": [
            "What is the aim of diagnosis? (Answer: To determine the nature of a disease process [TPR p1784].)",
            "How is the chief complaint recorded? (Answer: In the patient's own words [TPR p1785].)",
            "Name the four categories of complaint. (Answer: Comfort, function, social and appearance [TPR p1785].)",
            "Why is electrosurgery avoided in some patients? (Answer: It is contraindicated in patients with a pacemaker [TPR p1786; TP2 p512].)",
            "Where must adrenaline be avoided in a hypertensive patient? (Answer: In the local anaesthetic and during gingival retraction [TPR p1786].)",
            "How does diabetes affect an FPD? (Answer: If uncontrolled, it predisposes to periodontal breakdown and abutment failure [TPR p1786; TP2 p512].)",
            "Why is xerostomia a problem? (Answer: It causes caries that affects the restoration margins [TPR p1786].)",
            "Name common causes of dry mouth. (Answer: Drugs and radiation [TPR p1786]; TP2 adds vitamin A deficiency and salivary gland disease [p512].)",
            "Which dental materials commonly cause sensitivity? (Answer: Impression materials and nickel [TPR p1786].)",
            "What is a prerequisite for fixed prosthodontic treatment? (Answer: A healthy joint and supporting musculature [TPR p1788].)",
            "Which radiographs are taken? (Answer: Panoramic and intraoral [TPR p1789]; a full mouth survey in TP2 [p513].)",
            "When is the periodontal ligament space widened? (Answer: In trauma from occlusion [TP2 p513].)",
            "Give six findings on radiographs that matter for an FPD. (Answer: Infection, root fragments, caries, leakage under restorations, root canal fillings, and bone support with root form [TPR p1789].)",
            "Why mount the diagnostic casts? (Answer: To study static and dynamic relations without neuromuscular interference and from all sides [TPR p1791].)",
            "What is diagnostic waxing? (Answer: Waxing the proposed restoration on the diagnostic cast to see the final outcome [TPR p1791].)",
            "On which articulator are the casts mounted? (Answer: A semi-adjustable articulator with a facebow transfer and interocclusal records [TP2 p512-513].)"
        ]
    },
    {
        "id": "fpd_ch33_facebow_records_mounting",
        "title": "FPD Diagnosis & Planning II: Facebow Transfer, Interocclusal Records & Mounting",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Diagnosis and Treatment Planning",
        "reading_time": "15 min read",
        "key_points": [
            "Hanau spring-bow is an earpiece type of arbitrary facebow (TPR p1791).",
            "Its anterior reference point is the infraorbital notch, shown by the orbital pointer (TPR p1793).",
            "Three records: centric relation, maximum intercuspation and eccentric (TPR p1804).",
            "Centric relation record: diagnosis, no posterior stops, or a change in occlusion or vertical dimension (TPR p1806-1807, p1812).",
            "Maximum intercuspation record: single crowns and small FPDs in a normal occlusion (TPR p1810-1812).",
            "Hand articulation needs three contacts: two posterior and one anterior (TPR p1811).",
            "Anterior jig is 2 mm thick, trimmed until 1 mm of space is left between the posterior teeth (TPR p1808).",
            "Zero the articulator first: condylar inclination 30 degrees, Bennett angle 30 degrees, incisal table 0 degrees (TPR p1813).",
            "Raise the incisal pin 1-2 mm when mounting the lower cast, for the thickness of the record (TPR p1826)."
        ],
        "clinical_pearl": "Small job in a good occlusion: copy the bite (maximum intercuspation). Big job, no stops or a new height: go back to the joint (centric relation).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3163, listed under Chapter 34; not a past university paper):

* **Short Note:** Interocclusal check records.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Describe the mounting of diagnostic casts for a fixed partial denture.
* **Short Notes (5 Marks each):** Materials for interocclusal records; Anterior deprogramming jig; Custom anterior guidance; Selection of an articulator for FPD.
* **Brief Answers (2 Marks each):** (1) Name the parts of the Hanau spring-bow; (2) What are check bites? (3) How is an articulator zeroed? (4) Which articulator for full mouth rehabilitation? (5) Why is the incisal pin raised when mounting the lower cast?"""
            },
            {
                "title": "2. Facebow Transfer with the Hanau Spring-Bow",
                "content": """It is an **earpiece type** of **arbitrary** facebow *(TPR p1791)*. The facia type and the definitions are in the Chapter 6 topic on orientation relation.

**Parts** *(TPR p1792)*

| Part | Function |
| :--- | :--- |
| **U-shaped frame** | Main bow; made of **spring steel** |
| **Earpiece** | Sits in the external auditory meatus (posterior reference) |
| **Locknuts (thumbscrews)** | Fix the parts together |
| **Bite fork with shaft** | Carries the maxillary tooth record |
| **Orbital pointer** | Marks the anterior reference point |

**Steps on the patient** *(TPR p1793)*

1. Coat the bite fork with **tray adhesive** and adapt **putty** over it. **Softened baseplate wax** is the alternative.
2. Seat it on the maxillary teeth: **midline coincides**, shaft on the **patient's left**. The patient closes.
3. Remove the record when set.
4. Insert the **vertical rod** of the thumbscrew assembly into the frame, flat side facing the operator.
5. Replace the fork on the upper teeth. Pass its shaft into the assembly, on the **operator's right**. Tighten while the patient **grips the fork with the teeth**.
6. Pull the arms outward and swing the bow down, so that the **earpieces enter the external auditory meatus**.
7. Find and mark the **infraorbital notch**: this is the **anterior reference point**.
8. Bring the **orbital pointer** to the plane of this point.
9. Tighten the three thumbscrews **from left to right**.
10. The patient opens slowly. Remove the whole assembly with a **firm hold**, because the spring steel can **snap back**."""
            },
            {
                "title": "3. Interocclusal Records: Purpose & Materials",
                "content": """The maxillary cast is mounted with the **facebow**; the mandibular cast is related to it with an **interocclusal record** *(TPR p1803)*.

**Purpose** *(TPR p1803-1804)*

* Copy the **relationship of the two arches** on the articulator.
* On diagnostic casts: show tooth relationships, **deflective contacts** and other occlusal discrepancies.
* Used again when making the **final restorations**.

**Ideal requirements of the material** *(TPR p1804)*

1. Easy to manipulate.
2. **Limited resistance before setting**; rigid or resilient after setting.
3. Accurate.
4. No reaction with the tissues.
5. Minimal dimensional change after setting.
6. Verifiable.

| Material *(TPR p1804-1806)* | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Impression plaster** | Accurate, rigid, does not distort | Difficult to handle, **brittle** |
| **Waxes** (hard baseplate, aluwax) | Easy to use | **Inaccurate, unstable**; interfere with mandibular movement |
| **Zinc oxide eugenol paste** | Accurate, rigid, **fluid before setting** so little interference with closure; adheres to the carrier | **Long setting time**, brittle |
| **Elastomers** (silicone, polyether) | Accurate, fluid, stable after setting; **no carrier needed** | Plaster casts are hard to seat because the material **resists compression** |
| **Autopolymerizing acrylic resin** (single-stop registration) | Accurate and rigid after setting | **Dimensional instability**; rigidity can **damage plaster casts** |

**A shared problem:** zinc oxide eugenol and elastomers copy **more detail than the cast**. This can stop the cast from seating accurately *(TPR p1805-1806)*."""
            },
            {
                "title": "4. Three Types of Record & Their Indications (Table 33.1)",
                "content": """| Record | Use *(TPR p1806-1812)* |
| :--- | :--- |
| **Centric relation** | **Diagnosis and treatment planning**; when **posterior stops are absent**; when a significant part of the occlusion is restored or reorganized; when the **vertical dimension** will change |
| **Maximum intercuspation** | **Single crowns and FPDs** restoring a small part of the occlusion, with a normal occlusal position. Mounting these in centric could give a restoration with **built-in interference** |
| **Eccentric (check bites)** | Set the **condylar guides** of a semi-adjustable articulator. **Protrusive** and **lateral** |

### Maximum intercuspation record *(TPR p1810-1811)*

* **Hand articulation** is usually accurate enough. It needs at least **three contacts**: two posterior, one on either side, and one anterior.
* If the **distal molar** is to be prepared, make a record. It can be made on the **prepared side only**.
* Place the material and ask the patient to close in maximum intercuspation. Remove it when set.

### Eccentric records *(TPR p1809-1810)*

| Record | Mandible is moved until | Adjusts |
| :--- | :--- | :--- |
| **Protrusive** | Anterior teeth are **edge to edge** | **Horizontal** condylar inclination |
| **Lateral** (each side) | Lower canine is **edge to edge** with the upper canine | **Lateral** condylar inclination |"""
            },
            {
                "title": "5. Centric Relation Record: Two Techniques",
                "content": """The mandible is first retruded by the methods given in the Chapter 6 topic on centric relation *(TPR p1807)*.

### Bite wafer technique *(TPR p1807)*

1. Make a wafer of **hard baseplate wax** and warm it.
2. Guide the mandible and record centric relation. Verify.
3. Flow **zinc oxide eugenol, impression plaster or light-bodied elastomer** on the indentations and repeat the record.

* Zinc oxide eugenol or a bite registration elastomer can also be used **alone**, with or without a carrier.
* If too few teeth remain for bilateral stability, use **stabilized bases with occlusal rims**, as for a removable partial denture.

### Anterior stop technique *(TPR p1807-1808)*

**Principle:** an **anterior jig (deprogramming appliance)** touches only the lower anterior teeth. The posterior teeth cannot guide the closure, so the **condyles take their optimum position**.

1. **Material:** autopolymerizing resin (indirect, on the cast) or **green stick compound** (directly in the mouth).
2. Adapt it **2 mm thick** in a **J shape** over the maxillary central incisors, extending over the palatal surface.
3. The patient closes in centric. Trim the jig until **1 mm of space** is left between the posterior teeth. It must also allow **smooth protrusive and lateral movements**.
4. With the jig in place, put wax, elastomer, zinc oxide eugenol, or wax with one of these in the posterior space. The patient closes in centric again.
5. Remove when set, trim, place the casts in the record and mount.

**Result:** a centric relation record **without the influence of the teeth**."""
            },
            {
                "title": "6. Selection of the Articulator (Table 33.2)",
                "content": """Choice depends on the **complexity of the restoration** *(TPR p1812)*.

| Articulator | Indications |
| :--- | :--- |
| **Nonadjustable** (Classes I and II) | **Single-tooth** restorations |
| **Semi-adjustable** (Class III) | **Diagnostic assessment**; **most FPD patients** |
| **Fully adjustable** (Class IV) | No **anterior guidance**; **full mouth rehabilitation**; extensive occlusal pathology |"""
            },
            {
                "title": "7. Mounting the Casts (Hanau Wide-Vue)",
                "content": """### Zeroing the articulator *(TPR p1813)*

1. **Horizontal condylar inclination: 30 degrees** on each side.
2. **Bennett angle: 30 degrees.**
3. Align the **incisal pin** with the midline mark of the upper member. It is the **forward control** and holds the vertical stop.
4. **Incisal guide table: 0 degrees.** The chisel end of the pin lies on the zero line at the centre.
5. Attach the **mounting plates**.

### Transferring the facebow *(TPR p1816)*

1. Fit the **earpiece** on the **auditory pin** on each side. The pin is **behind the condylar centre**, to compensate for the earpiece being in the ear.
2. Attach the facebow.
3. Align the **orbital pointer** with the **orbital indicator**, or the bottom of the mounting plate.
4. Support the bite fork with the **cast support** accessory.

### Maxillary cast *(TPR p1821-1822)*

1. Detach the frame from the bite fork assembly.
2. Place the vertical rod in the hole at the front of the **mounting guide**, and seat the cast in the record.
3. Open the upper member, put plaster on the base of the cast, and close at once until the **incisal pin rests** on the guide or table.
4. When set, remove the fork and the guide. Attach the lower mounting plate.

### Mandibular cast *(TPR p1826-1827)*

1. **Raise the incisal pin 1-2 mm** to allow for the thickness of the record.
2. **Invert** the articulator. Place the record on the maxillary cast, and the mandibular cast into the record.
3. Put plaster on the base and hinge the lower member into it until the **pin rests firmly**.
4. Let it set and trim."""
            },
            {
                "title": "8. Condylar & Anterior Guidance",
                "content": """**Condylar guidance** *(TPR p1829)*: a **protrusive record** sets the horizontal condylar inclination, and **lateral records** set the lateral inclination. One record may be enough, because the other is calculated with the **Hanau formula**.

### Custom anterior guidance *(TPR p1830-1831)*

**Purpose:** incisors and canines guide the mandible in excursions. Their guidance is copied in **acrylic resin on the incisal table**.

1. Remove **nonworking interferences** on the casts, so that the anterior teeth stay in contact.
2. Raise the pin at least **1.0 mm** clear of the plastic table in all excursions.
3. Place tray resin on the table, about **6.0 mm** thick.
4. Close into full occlusion, so that the pin sinks into the soft resin.
5. Move through **all excursions** with the anterior teeth in contact.
6. Trim after polymerization.

### Mechanical anterior guidance *(TPR p1831-1832)*

1. Remove interferences on the casts. The pin touches the table. Loosen the lock nut.
2. Move the casts to **protrusion** (end to end). The pin lifts. **Raise the table** to touch it and lock.
3. Move to **right lateral** and raise the **left wing** to the pin. Repeat for the left lateral."""
            },
            {
                "title": "9. Errors & Corrections",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Maximum intercuspation used when stops are absent | Unreliable relation *(extra explanation)* | Centric relation record |
| Centric mounting for one crown | Built-in interference *(TPR p1812)* | Maximum intercuspation |
| Record copies more detail than the cast | Cast does not seat *(TPR p1805)* | Trim the record *(extra explanation)* |
| Pin not raised for the record | Vertical dimension is altered *(extra explanation)* | Raise 1-2 mm |
| Weight of the cast on the bite fork | Fork moves *(TPR p1821)* | Cast support |
| Bow removed carelessly | Snaps back *(TPR p1793)* | Hold it firmly |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **30, 30, 0:** condyle, Bennett, incisal table.
* **Jig:** 2 mm thick, J shape, 1 mm posterior space.
* **Three contacts** for hand articulation.
* **Raise 1-2 mm** for the lower cast; **1.0 mm** and **6.0 mm resin** for custom guidance.
* **Check bites** are eccentric records.
* **Best without carrier:** elastomer. **Least accurate:** wax."""
            },
            {
                "title": "11. Must-Draw Diagram: Jig & Records",
                "content": """Draw the anterior jig on the upper incisor in section with the 1 mm posterior space. Add a tree of the three records with their uses, and the articulator set at zero. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Centric Relation vs Maximum Intercuspation Record (TPR p1806-1812)",
                "headers": ["Point", "Centric relation", "Maximum intercuspation"],
                "rows": [
                    ["Guided by", "Condyles", "Teeth"],
                    ["Use", "Diagnosis; no posterior stops; new vertical dimension", "Single crowns, small FPDs"],
                    ["Method", "Bite wafer or anterior stop", "Hand articulation, or a record on the prepared side"],
                    ["Mistake if misused", "Built-in interference in a small restoration", "Unreliable when stops are absent"]
                ]
            },
            {
                "title": "Custom vs Mechanical Anterior Guidance (TPR p1830-1832)",
                "headers": ["Point", "Custom", "Mechanical"],
                "rows": [
                    ["Made in", "Acrylic resin on the table", "Metal table with adjustable wings"],
                    ["Pin", "Raised at least 1.0 mm, moves through 6.0 mm of resin", "Lifts in excursion; table is raised to meet it"],
                    ["Copies", "The exact path of the anterior teeth", "Only the angle of protrusion and of each lateral movement (extra explanation)"]
                ]
            }
        ],
        "must_draw": "Anterior jig in section with 1 mm posterior clearance, the three interocclusal records with uses, and the zeroed articulator.",
        "viva_questions": [
            "What type of facebow is the Hanau spring-bow? (Answer: An earpiece type of arbitrary facebow [TPR p1791].)",
            "Name its components. (Answer: U-shaped frame, earpiece, locknuts, bite fork with shaft and orbital pointer [TPR p1792].)",
            "What is the anterior reference point? (Answer: The infraorbital notch [TPR p1793].)",
            "Why must the bow be held firmly on removal? (Answer: It is made of spring steel and can snap back [TPR p1793].)",
            "Classify interocclusal records. (Answer: Centric relation, maximum intercuspation and eccentric records [TPR p1804].)",
            "Give the requirements of a registration material. (Answer: Easy to use, low resistance before setting, accurate, no tissue reaction, minimal change and verifiable [TPR p1804].)",
            "Which material needs no carrier? (Answer: Elastomers [TPR p1806].)",
            "Why may a very accurate record not seat on the cast? (Answer: It reproduces more detail than the cast [TPR p1805-1806].)",
            "When is a centric relation record used? (Answer: For diagnosis, when posterior stops are absent, and when the occlusion or vertical dimension will be changed [TPR p1806-1807, p1812].)",
            "When is maximum intercuspation used? (Answer: For single crowns and FPDs restoring a small part of a normal occlusion [TPR p1810-1812].)",
            "How many contacts are needed for hand articulation? (Answer: At least three: two posterior, one on either side, and one anterior [TPR p1811].)",
            "What is the function of an anterior jig? (Answer: It deprograms the influence of the posterior teeth so the condyles take their optimum position [TPR p1807].)",
            "How much posterior space is left with the jig? (Answer: 1 mm [TPR p1808].)",
            "What are check bites? (Answer: Eccentric records, protrusive and lateral [TPR p1809].)",
            "What does a protrusive record adjust? (Answer: The horizontal condylar inclination [TPR p1809].)",
            "Which articulator is used for most FPD patients? (Answer: Semi-adjustable, Class III [TPR p1812].)",
            "When is a fully adjustable articulator indicated? (Answer: No anterior guidance, full mouth rehabilitation or extensive occlusal pathology [TPR p1812].)",
            "How is the articulator zeroed? (Answer: Condylar inclination 30 degrees, Bennett angle 30 degrees, incisal table 0 degrees, pin on the midline [TPR p1813].)",
            "Why is the auditory pin behind the condylar centre? (Answer: To compensate for the earpiece being in the external auditory meatus [TPR p1816].)",
            "How thick is the resin for custom anterior guidance? (Answer: About 6.0 mm [TPR p1830].)"
        ]
    },
    {
        "id": "fpd_ch33_treatment_planning",
        "title": "FPD Diagnosis & Planning III: Choice of Prosthesis, Material, Ridge & Mouth Preparation",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Diagnosis and Treatment Planning",
        "reading_time": "13 min read",
        "key_points": [
            "Four options for a space: removable denture, tooth-supported FPD, implant-supported FPD, or no treatment (TPR p1834-1835).",
            "Implant FPD: weak or few abutments, distal extension, long span, single tooth, pier abutment, dry mouth (TPR p1834).",
            "No treatment suits a long-standing space with no drifting, no complaint and no wish for a prosthesis (TPR p1835).",
            "Resin-bonded FPD: one missing tooth, sound abutments, tilt under 15 degrees, no deep overlap (TP2 p513-514).",
            "Material depends on age, load, remaining tooth, hygiene, saliva and opposing teeth (TP2 p514, p540).",
            "Siebert Class I ridge: augmentation. Class II: onlay graft, a thick free gingival graft (TP2 p515-516).",
            "Order of mouth preparation: emergency, surgery, caries, endodontics, periodontics, orthodontics, occlusion, then the FPD (TPR p1873).",
            "Occlusal correction makes maximal intercuspation coincide with centric relation (TPR p1874)."
        ],
        "clinical_pearl": "Always say 'no treatment' as one of the options. An old, stable space that does not trouble the patient may be best left alone, and examiners like to hear it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """The question bank has no separate question on this part. It supports the essay on indications and contraindications of an FPD *(TPR p3162)*.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Discuss treatment planning for a fixed partial denture.
* **Short Notes (5 Marks each):** Indications of implant-supported FPD; Selection of material for FPD; Treatment of ridge defects; Sequence of mouth preparation; Occlusal correction before FPD.
* **Brief Answers (2 Marks each):** (1) When is no treatment the right plan? (2) What is a Class N ridge? (3) Healing time between ridge surgeries; (4) Two reasons for occlusal correction; (5) Two drawbacks of cast gold inlays."""
            },
            {
                "title": "2. What the Plan Must Include",
                "content": """**TP2 list** *(p513)*

1. Intraoral examination and **type of prosthesis**.
2. **Abutment** evaluation.
3. **Biomechanics** and design.
4. **Patient's needs**.
5. **Material** or technique.
6. **Residual ridge** and treatment of defects.
7. **Occlusion** with the opposing teeth.

**Patient's needs** *(TP2 p514, p540)* does not mean the patient's desire. It means the **purpose** of the prosthesis: to restore a decayed tooth, prevent more caries, protect a weak or malformed tooth, restore aesthetics, or support an FPD. The design must best serve this **primary requirement**."""
            },
            {
                "title": "3. Selection of the Type of Prosthesis",
                "content": """| Option | Indications |
| :--- | :--- |
| **1. Removable partial denture** | See the Chapter 18 topic |
| **2. Conventional tooth-supported FPD** | See the Chapter 31 topic. TP2 *(p513)*: periodontally **sound teeth**; **short, straight span**; no uncorrectable **soft tissue defect**; proper **salivation** (fluoride for a dry mouth) |
| **3. Resin-bonded FPD** *(TP2 p513-514)* | **Defect-free abutments** on both sides; **one** missing anterior tooth or premolar, sometimes a molar with little load; young patient with **low caries risk** and **large pulps**; tilt **under 15 degrees**; no **deep vertical overlap** |
| **4. Implant-supported FPD** | See below |
| **5. No treatment** | See below |

### Implant-supported FPD

| TPR *(p1834)* | TP2 *(p514)* |
| :--- | :--- |
| Too few or too weak abutments | Too few abutments for a long span |
| **Distal extension** | No distal abutment, but **good bone density** |
| **Excessive span** | **Broad flat ridge** |
| **Single tooth**, to avoid cutting the neighbours | Single tooth |
| **Pier abutment** | High caries risk |
| Better in **dry mouth** | Young adults |
| Natural abutment needs extensive treatment | |

### No treatment *(TPR p1835)*

Better than forcing a prosthesis when **all** of these are present:

* Long-standing space with **no drifting or migration**.
* **No complaint** about aesthetics or function.
* Patient **does not want** a prosthesis."""
            },
            {
                "title": "4. Selection of Material",
                "content": """**Available materials** *(TPR p1863)*: all metal, all ceramic, porcelain fused to metal, resin veneered to metal, and fibre-reinforced composite. Their use in retainers and pontics is in the Chapter 32 topics.

**Factors** *(TP2 p514, p540)*

| Factor | Choice |
| :--- | :--- |
| **Age** | Younger patients need **stronger** materials, such as metal crowns |
| **Occlusal load** | **Full veneer crown** in high stress |
| **Remaining tooth** | **Partial veneer** when destruction is small |
| **Oral hygiene** | **Fluoride-releasing** material for a high caries index |
| **Saliva** | Viscosity is considered |
| **Opposing teeth** | **Stronger** material against natural teeth |

**Properties that affect design** *(TP2 p514-515, p541)*

| Material | For | Against |
| :--- | :--- | :--- |
| **Plastic (resins)** | Least tooth preparation | Poor strength; **temporary** crowns only |
| **Cast metal** | Strong, very good fit and finish; excellent success rate, so most used | See the two rows below |
| Intracoronal: **gold** (base metal also) | Excellent fit and finish | **Extensive preparation** even for a small lesion |
| Extracoronal | Extensive caries | Extensive preparation; margin near the **gingiva** may harm the periodontium |
| **Metal-ceramic** | The facial surface can be made only of ceramic for aesthetics *(p541)* | Extensive reduction; **unaesthetic junction** hidden subgingivally, which harms the periodontium |
| **Resin veneer** | Bis-GMA improves strength and wear resistance | **Long-term temporization** only |
| **Fibre-reinforced resin** | Good fit and finish, very aesthetic | Long-term results still under study |
| **Complete ceramic** | **Best aesthetics** | **Worst marginal finish**; brittle (low elastic strain); most reduction, needs bulk. **Alumina and zirconia** improve strength |"""
            },
            {
                "title": "5. Residual Ridge & Treatment of Its Defects",
                "content": """The ridge decides the **pontic**, and some ridges need surgery *(TP2 p515)*. Siebert's classes are in the Chapter 32 topic on pontic design.

| Class *(TP2 p515)* | Loss | Treatment |
| :--- | :--- | :--- |
| **I** | Width; **32.4%** of edentulous ridges | **Ridge augmentation** |
| **II** | Height | **Siebert's onlay graft** |
| **III** | Both | Not stated separately; some cases need **several surgeries** |
| **N** | None (normal). Added later | None |

### Ridge augmentation: Langer, Kaldahl, Calanga *(TP2 p515)*

1. Reflect a **trapezoidal split-thickness flap**, with its margin **1 mm below** the free gingival margin.
2. Place **donor tissue**, usually from the **molar region of the palate**, over the connective tissue.
3. Suture the flap to enclose it. Results are excellent.

### Siebert's onlay graft (thick free gingival graft) *(TP2 p515-516)*

1. Scrape the recipient site to **remove the epithelium**.
2. **Striate** it with a Bard-Parker blade to cause **bleeding**.
3. Place a **full-thickness graft** from the palate near the tuberosity or premolars. **Fatty grafts shrink** in proportion to their fat.

**Between surgeries** allow at least **8 weeks** for healing *(TP2 p516)*.

### Without surgery *(TP2 p516)*

* **Andrews bridge:** two fixed retainers, a rectangular bar along the ridge, and a removable flange with teeth. The flange tends to collect **calculus**. See the Chapter 31 topic.
* **Tissue-coloured porcelain** at the pontic base imitates the papillae. Good for **mandibular** teeth."""
            },
            {
                "title": "6. Occlusion with the Opposing Teeth",
                "content": """*(TP2 p517, p546)*

* FPD opposite an **edentulous space or a prosthesis**: light load, so a strong material is **not essential**.
* **Traumatic occlusion:** use **high-strength alloys**.
* Arrange the teeth so that the **load on the pontic is minimal**.

The occlusal scheme itself is in the Chapter 34 topics."""
            },
            {
                "title": "7. Mouth Preparation: Sequence",
                "content": """**Aim:** prepare the mouth for the FPD with **long-term prognosis** and preservation of oral health in mind *(TPR p1873)*.

1. **Preliminary assessment**
2. **Emergency treatment** of symptoms
3. **Oral surgery**
4. **Caries control** and replacement of old restorations
5. **Endodontic** treatment
6. **Periodontal** therapy
7. **Orthodontic** treatment
8. **Definitive occlusal treatment**
9. **Fixed** prosthodontics
10. **Removable** prosthodontics
11. **Follow-up** care

Individual procedures are described in the Chapter 25 topics.

**Memory aid (extra):** **A**ll **E**mergencies **S**top, **C**aries, **E**ndo, **P**erio, **O**rtho, **O**cclusion, **F**ixed, **R**emovable, **F**ollow-up."""
            },
            {
                "title": "8. Occlusal Correction",
                "content": """**What it is:** removing occlusal interferences so that **maximal intercuspal position coincides with centric relation** *(TPR p1874)*.

**Two reasons** *(TPR p1874)*

1. **Therapeutic:** to relieve symptoms of occlusal dysfunction.
2. **Diagnostic:** before extensive restorative treatment.

**When and how:** before the definitive prosthesis. It is done **first on mounted diagnostic casts**, then **transferred to the patient** *(TPR p1874)*. The interferences are in the Chapter 34 topics.

**Note:** Chapter 34 of the same book says that maximal intercuspation need **not** coincide with centric relation if enough natural teeth guide the occlusion *(TPR p1880)*. So this correction is for a patient with dysfunction, or before extensive work, not for every single FPD *(extra explanation)*."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Dry mouth or pier abutment:** think implant.
* **Resin-bonded:** single, sound, shallow bite, under 15 degrees.
* **Siebert I** is augmented; **II** gets an onlay graft; wait **8 weeks**.
* **Surgery before caries**, periodontics before orthodontics.
* **Occlusal correction:** casts first, mouth second.
* **Plan includes** prevention of future disease *(TPR p1874)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Choosing the Prosthesis",
                "content": """Draw a decision tree from the edentulous space to the five options, and the eleven steps of mouth preparation as a ladder. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Conventional vs Resin-Bonded vs Implant FPD (TPR p1834; TP2 p513-514)",
                "headers": ["Point", "Conventional", "Resin-bonded", "Implant-supported"],
                "rows": [
                    ["Abutment", "Periodontally sound teeth", "Defect-free, tilt under 15 degrees", "Few, weak or absent"],
                    ["Span", "Short and straight", "One tooth", "Long, distal extension or one tooth"],
                    ["Patient", "Good salivation", "Young, large pulp, low caries", "High caries risk, dry mouth"],
                    ["Avoid when", "Severe tissue defect", "Deep vertical overlap", "Poor bone density (extra explanation)"]
                ]
            },
            {
                "title": "Ridge Augmentation vs Onlay Graft (TP2 p515-516)",
                "headers": ["Point", "Ridge augmentation", "Siebert's onlay graft"],
                "rows": [
                    ["Ridge", "Class I, width lost", "Class II, height lost"],
                    ["Recipient site", "Split-thickness flap raised", "Epithelium scraped, site striated to bleed"],
                    ["Graft lies", "Enclosed under the flap", "On the surface"],
                    ["Donor", "Molar region of the palate", "Palate near tuberosity or premolars"]
                ]
            }
        ],
        "must_draw": "Decision tree for an edentulous space (RPD, conventional, resin-bonded, implant, no treatment) and the sequence of mouth preparation.",
        "viva_questions": [
            "What are the options for a partially edentulous space? (Answer: Removable denture, tooth-supported FPD, implant-supported FPD, or no treatment [TPR p1834-1835].)",
            "When is no treatment best? (Answer: Long-standing space, no drifting, no complaint, and the patient does not want a prosthesis [TPR p1835].)",
            "Give four indications for an implant-supported FPD. (Answer: Weak or few abutments, distal extension, excessive span, single tooth, pier abutment or dry mouth [TPR p1834].)",
            "Indications for a resin-bonded FPD? (Answer: Single missing tooth with sound abutments, low caries risk, tilt under 15 degrees and no deep overlap [TP2 p513-514].)",
            "What is meant by the patient's needs? (Answer: The purpose of the prosthesis, not the patient's desire [TP2 p514].)",
            "List the factors in choosing a material. (Answer: Age, load, remaining tooth structure, oral hygiene, saliva and opposing teeth [TP2 p514].)",
            "Which material has the best aesthetics but the worst marginal finish? (Answer: Complete ceramic [TP2 p515].)",
            "Why is a gold inlay not conservative? (Answer: It needs extensive preparation even for a small lesion [TP2 p514].)",
            "How common is a Class I ridge defect? (Answer: 32.4% of edentulous ridges [TP2 p515].)",
            "What is a Class N ridge? (Answer: A normal ridge, added later to Siebert's classification [TP2 p515].)",
            "How is a Class I ridge treated? (Answer: Ridge augmentation with palatal donor tissue under a trapezoidal split-thickness flap [TP2 p515].)",
            "Which graft is used for a Class II ridge? (Answer: Siebert's onlay graft, a thick free gingival graft [TP2 p515].)",
            "Why is the recipient site striated? (Answer: To induce bleeding [TP2 p516].)",
            "How long between ridge surgeries? (Answer: At least 8 weeks [TP2 p516].)",
            "Give the sequence of mouth preparation. (Answer: Assessment, emergency, surgery, caries control, endodontics, periodontics, orthodontics, occlusion, fixed, removable, follow-up [TPR p1873].)",
            "What is occlusal correction? (Answer: Eliminating interferences so that maximal intercuspation coincides with centric relation [TPR p1874].)",
            "Where is it done first? (Answer: On mounted diagnostic casts [TPR p1874].)"
        ]
    },
    {
        "id": "fpd_ch33_abutment_selection",
        "title": "FPD Diagnosis & Planning IV: Abutment Evaluation & Selection, Ante's Law",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Diagnosis and Treatment Planning",
        "reading_time": "15 min read",
        "key_points": [
            "Ideal abutment: an unrestored vital tooth in its normal position with good crown, root and bone (TP2 p570).",
            "Johnston listed 19 factors in FPD design; most are used for abutment selection (TP2 p540).",
            "Best root: long, broad labiolingually, multirooted and diverging, with an irregular apical curve (TPR p1839-1842; TP2 p543).",
            "Crown-root ratio: ideal 2:3; 1:1 is the acceptable limit (TPR p1843; TP2 p543).",
            "Miller mobility 1 is acceptable, 2 needs thought, 3 is not suitable (TPR p1844).",
            "Ante's law: abutment pericemental area must equal or exceed that of the teeth replaced (TPR p1845).",
            "One missing tooth with two abutments: safe. Two: the limit. Three: unacceptable (TPR p1845).",
            "FPDs can succeed with as little as a quarter of the support Ante advocated, if the periodontium is healthy (TPR p1846).",
            "Endodontically treated abutments need full coverage and never carry a cantilever (TPR p1848)."
        ],
        "clinical_pearl": "Examine an abutment from top to bottom: crown, pulp, neck, root, bone. Then add up the roots for Ante's law. You will not miss a heading.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3162-3163; not a past university paper):

* **Essay:** Define abutment. Discuss selection of an abutment teeth for fixed partial denture.
* **Essay:** What are the requirements of ideal abutment for fixed partial denture.
* **Essay:** Define fixed partial denture. Enumerate the indications and contraindications for its use and give an account of the factors affecting the selection of abutment teeth.
* **Short Notes:** Criteria for good abutment selection; Ideal abutment; Evaluation of abutment teeth; Ante's law and its significance.

The definition, indications and contraindications of an FPD are in the Chapter 31 topic *(TPR p1704, p1710-1712)*.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Crown-root ratio; Mobility of an abutment; Johnston's factors.
* **Brief Answers (2 Marks each):** (1) Ideal crown-root ratio; (2) Who gave root surface area values? (3) Why not a pulp-capped tooth? (4) Best root form; (5) Tylman's statement."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Abutment:** "A tooth, a portion of a tooth or that portion of an implant used for the support of a fixed or removable prosthesis." - GPT. *(TP2 Reference, p542)*

> **Ante's law:** "the combined pericemental area of the abutment teeth should be equal to or greater than the pericemental area of the tooth or teeth to be replaced". *(TPR Reference, p1845)*

> **Ante's law:** "The sum of the pericemental areas of abutment teeth should be equal to or surpass that of the teeth being replaced". *(TP2 Reference, p544)*

> **Ante's law (glossary):** "In fixed partial denture prosthodontics for the observation that the combined pericemental area of all the abutment teeth supporting a fixed partial denture should be equal to or greater in pericemental area than the tooth or teeth being replaced; as formulated for removable partial prosthodontics, the combined pericemental area of the abutment teeth plus the mucos area of the denture base should be equal to or greater than the pericemental area of the missing teeth" - GPT. *(TP2 Reference, p544; "mucos" is printed so, for mucosa)*"""
            },
            {
                "title": "3. The Ideal Abutment & What to Prefer",
                "content": """**Ideal abutment** *(TP2 p570)*: an **unrestored vital tooth in its normal anatomic position**, with enough tooth structure for retention and resistance.

**Characteristics** *(TP2 p570)*

1. Ideal **crown-root ratio**.
2. Adequate thickness of **enamel and dentin**.
3. Adequate **bone support**.
4. No **periodontal disease**.
5. Proper **gingival contour**.

**Preferred teeth: location, position and condition** *(TP2 p543)*

* **Next to the edentulous space.**
* A grossly decayed crown can be used if a **full veneer crown** can restore it and the **periodontal support is sound**. A **dowel core** or pin-retained amalgam may be needed first.
* **Vital** teeth are preferred; endodontically treated teeth can also be used.
* **Pulp-capped teeth should not be used.** They are always at risk of needing root canal treatment.

### Johnston's 19 factors *(TP2 p540)*

| Tooth | Support | Design | Patient |
| :--- | :--- | :--- | :--- |
| Crown length | Root length and form | Span length | Age |
| Crown form | Crown-root ratio | Axial alignment | Phonetics |
| Degree of mutilation | Ante's law | Arch form | Aesthetics |
| Pulpal health | Periodontal health | Occlusion | Psychological factors |
| | Mobility | Alveolar ridge form | |
| | Long-term abutment prognosis | | |

The four groups are only a memory aid (extra); the book gives one list."""
            },
            {
                "title": "4. Crown",
                "content": """| Feature | What to look for *(TPR p1835-1839)* |
| :--- | :--- |
| **Length** | Adequate **occlusocervical** length for retention. Short crown: **full coverage** and **crown lengthening** |
| **Form** | **Tapered** crowns interfere with parallel preparation, so give full coverage. Examples: **peg laterals**; anterior teeth with poor cingula and short proximal walls; **lower premolars** with poor lingual cusps; **thin incisors** |
| **Mutilation** | Size, number and location of caries and restorations decide the **retainer**. Severe mutilation: **extract**, and the design changes |

**Caries** *(TPR p1847-1848)*

* Check enamel, dentin and **root surfaces**. If deep, test **vitality**.
* Some authors remove old fillings to see the damage beneath.
* When in doubt, do an **intentional root canal treatment** for predictable results.
* Look also for **wear facets, abrasion and hypoplasia**.
* Large lesions are scooped out, and the cavity can give **extra retention** *(TP2 p544)*."""
            },
            {
                "title": "5. Root",
                "content": """**Function:** the root transfers the occlusal load to the bone. Its **length is directly proportional** to the stability and strength of the prosthesis *(TPR p1839)*.

| Preferred | Less suitable |
| :--- | :--- |
| **Long** | Short |
| **Parallel sides** with developmental grooves | Smooth, **conical**. TP2 *(p543)* allows conical roots for **short spans** |
| **Broad labiolingually** | Round in cross-section |
| **Multirooted** | Single rooted |
| **Diverging** roots | Converging roots |
| **Irregular or curved apical third** | Perfect taper |

*(TPR p1839-1842; TP2 p543)*

**Why broad roots?** They **resist rotation** *(TP2 p543, Fig 26.4)*.

**Root proximity** *(TPR p1842)*

* There must be enough **clearance between the roots** for physiologic embrasures in the prosthesis.
* Common problem sites: **malposed anterior teeth** and the **mesiobuccal roots of maxillary molars**.
* Solution: **selective extraction or root resection** may be the only way."""
            },
            {
                "title": "6. Crown-Root Ratio",
                "content": """> **Crown-root ratio:** "This ratio is the measure of the length of tooth **occlusal to the alveolar crest** of the bone, to the length of the root **embedded in the bone**." *(TPR p1842)*

It is **not** the clinical or anatomic crown *(TP2 p543)*. So bone loss makes the "crown" longer.

| Ratio | Verdict |
| :--- | :--- |
| **2:3** (0.66) | **Ideal** *(both)* |
| **1:1** (1.0) | Acceptable limit |
| **More than 1** | **Unacceptable** *(TP2 p543)* |

**When is 1:1 acceptable?** *(TPR p1843)*: when the opposing occlusion is a **removable prosthesis**, or the opposing teeth are **periodontally weak**. In both cases the force is less. TP2 *(p543)* accepts ratios up to 1:1 without these conditions.

**Why it matters:** with a high ratio the tooth is less able to take extra load, and the problem is worse with **nonaxial (faciolingual)** forces *(TPR p1843)*."""
            },
            {
                "title": "7. Periodontium, Bone & Mobility",
                "content": """* **Eliminate periodontal disease** before giving any prosthesis. Plan retainers and pontics for **easy cleaning** *(TPR p1844)*.
* **Bone** should have good **trabecular architecture**, with no defects or loss. Check it on intraoral radiographs *(TP2 p543)*.
* **Teeth with periodontal disease are unsuitable.** The loss of periodontal support is **almost half as important** as the loss of bone support *(TP2 p544)*.

| Miller mobility *(TPR p1844)* | Use as abutment |
| :--- | :--- |
| **1** | Generally **acceptable** |
| **2** | Depends on the **cause** |
| **3** | **Not suitable** |

**Grade 2 mobility** *(TPR p1844)*

* Cause is a **deflective contact** and the span is short: correct the occlusion, then use it.
* Cause is **periodontal**: **splint** it to the next tooth, then use it. Not for a **long span**."""
            },
            {
                "title": "8. Ante's Law & Its Significance (question-bank short note)",
                "content": """**Basis** *(TP2 p544)*: the **periodontal ligament area** measures the potency of an abutment. It depends on the **size and length of the root**. **Tylman** stated that two abutments could support two pontics. **Johnston and others** developed this into Ante's law.

| Missing teeth | With two abutments *(TPR p1845-1847)* |
| :--- | :--- |
| **One** (first molar) | Successful |
| **Two** (second premolar and first molar) | Possible, but the **limit is being reached** |
| **Three** (both premolars and first molar) | **Unacceptable** |

**If the area is not enough**, add a **secondary abutment** *(TP2 p544-545, Fig 26.10)*.

### Root surface area: Jepson, 1963 (Table 33.3) *(TPR p1845, p1847)*

| Tooth | Maxillary (sq mm) | Mandibular (sq mm) |
| :--- | :--- | :--- |
| Central incisor | 204 | 154 |
| Lateral incisor | 179 | 168 |
| Canine | 273 | 268 |
| First premolar | 234 | 180 |
| Second premolar | 220 | 207 |
| First molar | **433** | **431** |
| Second molar | 431 | 426 |

**Worked example (extra, from the table):** missing lower first molar = 431. Abutments: second premolar 207 + second molar 426 = **633**. This is greater than 431, so the law is satisfied.

**Second example (extra):** missing lower second premolar and first molar = 207 + 431 = **638**. Abutments: first premolar 180 + second molar 426 = **606**. This falls just short, which is why two missing teeth is called the limit.

### Limitations *(TPR p1846)*

* It is **not just a simple calculation**. FPDs can succeed with as little as **one quarter** of the support Ante advocated, provided that:
    * periodontal disease is **treated**,
    * periodontal health is **maintained**, and
    * occlusal forces are **evenly distributed**.
* So it is a **safe and useful guideline**, to be used together with the other factors."""
            },
            {
                "title": "9. Pulp & Endodontic Status",
                "content": """| Finding | Decision |
| :--- | :--- |
| **Poor pulpal health** | Endodontic treatment **before** tooth preparation *(TPR p1848)* |
| **Endodontically treated** | Can work well. **Full coverage is mandatory** to reduce fracture. Post and core if needed *(TPR p1848)* |
| Cantilever planned | Endodontically treated tooth is **contraindicated** *(TPR p1848)* |
| **Supraerupted or malaligned** tooth | **Elective** endodontic treatment, to improve the arch relationship *(TPR p1848)* |
| **Very short root** or canal that cannot be negotiated | **Poor prognosis** *(TPR p1848)* |
| **Periapical lesion** | TP2 *(p544)*: root canal treatment is **not advised** for such an abutment |

**Tilt** and **occlusal forces** are also evaluated. They are in the topics on tilted abutments and on biomechanical design."""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **2:3** ideal, **1:1** limit.
* **Mobility:** 1 yes, 2 maybe, 3 no.
* **Largest root area:** upper first molar, 433. **Smallest:** lower central, 154.
* **Ante** is a guide, not a law of nature: a quarter can be enough.
* **Pulp-capped:** never. **Root filled:** full coverage, no cantilever.
* **Peg lateral:** taper gives poor retention."""
            },
            {
                "title": "11. Must-Draw Diagram: Crown-Root Ratio & Ante's Law",
                "content": """Draw two teeth in bone with ratios 2:3 and 1:1. Below them draw three spans, with one, two and three pontics on two abutments, marked safe, limit and unacceptable. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Good vs Poor Abutment (TPR p1835-1849; TP2 p543-544, p570)",
                "headers": ["Point", "Good", "Poor"],
                "rows": [
                    ["Crown", "Long, parallel walls, little damage", "Short, peg-shaped, mutilated"],
                    ["Root", "Long, broad labiolingually, diverging", "Short, round, conical, converging"],
                    ["Crown-root ratio", "2:3", "More than 1:1"],
                    ["Mobility", "Miller 1 or less", "Miller 3"],
                    ["Pulp", "Vital, or well treated with full coverage", "Pulp-capped; short root with a blocked canal"],
                    ["Bone", "Good trabecular pattern", "Defects or loss"]
                ]
            },
            {
                "title": "Tylman vs Ante (TPR p1845; TP2 p544)",
                "headers": ["Point", "Tylman", "Ante's law"],
                "rows": [
                    ["Counts", "Number of teeth", "Pericemental (root surface) area"],
                    ["Statement", "Two abutments could support two pontics", "Area of abutments equals or exceeds that of the missing teeth"],
                    ["Use", "Early rule", "Guideline with other factors"]
                ]
            }
        ],
        "must_draw": "Crown-root ratios 2:3 and 1:1 in bone, and Ante's law with one, two and three missing teeth on two abutments.",
        "viva_questions": [
            "Define abutment. (Answer: A tooth, a portion of a tooth or that portion of an implant used for the support of a fixed or removable prosthesis [TP2 p542].)",
            "What is an ideal abutment? (Answer: An unrestored vital tooth in its normal anatomic position [TP2 p570].)",
            "Give the requirements of an ideal abutment. (Answer: Ideal crown-root ratio, adequate enamel and dentin, adequate bone support, no periodontal disease and proper gingival contour [TP2 p570].)",
            "State Ante's law. (Answer: The combined pericemental area of the abutment teeth should be equal to or greater than the pericemental area of the tooth or teeth to be replaced [TPR p1845].)",
            "What is the significance of Ante's law? (Answer: It is a safe guideline for the number of abutments, used with other factors [TPR p1846].)",
            "Can an FPD succeed with less support than Ante advises? (Answer: Yes, with as little as one quarter if the periodontium is healthy and forces are evenly distributed [TPR p1846].)",
            "Who gave the average root surface areas? (Answer: Jepson, 1963 [TPR p1845].)",
            "Which tooth has the largest root surface area? (Answer: Maxillary first molar, 433 sq mm [TPR p1847].)",
            "Ideal crown-root ratio? (Answer: 2:3 [TPR p1843; TP2 p543].)",
            "When is a 1:1 ratio acceptable? (Answer: When the opposing side is a removable prosthesis or periodontally weak teeth [TPR p1843].)",
            "What does crown mean in this ratio? (Answer: The length of tooth above the alveolar crest, not the clinical or anatomic crown [TP2 p543].)",
            "Which root form is best? (Answer: Long, broad labiolingually, multirooted and diverging [TPR p1839-1842].)",
            "Can a tooth with grade 2 mobility be used? (Answer: Yes, after occlusal correction in a short span, or splinted if the cause is periodontal [TPR p1844].)",
            "Why not use a pulp-capped tooth? (Answer: It is always at risk of needing root canal treatment [TP2 p543].)",
            "What coverage does an endodontically treated abutment need? (Answer: Full coverage, to reduce the risk of fracture [TPR p1848].)",
            "Give two teeth with a poor crown form. (Answer: Peg laterals and lower premolars with poor lingual cusps [TPR p1836].)",
            "Where is root proximity common? (Answer: Malposed anterior teeth and the mesiobuccal roots of maxillary molars [TPR p1842].)",
            "How many factors did Johnston list? (Answer: 19 [TP2 p540].)",
            "What did Tylman state? (Answer: Two abutment teeth could support two pontics [TP2 p544].)"
        ]
    },
    {
        "id": "fpd_ch33_biomechanics_double_abutments",
        "title": "FPD Diagnosis & Planning V: Biomechanical Design, Double Abutments & Canine Replacement",
        "badge": "Short Note Model",
        "category": "Fixed Partial Dentures: Diagnosis and Treatment Planning",
        "reading_time": "10 min read",
        "key_points": [
            "Flexure varies with the cube of the span and inversely with the cube of pontic thickness (TPR p1858; TP2 p541).",
            "Two pontics flex 8 times and three pontics 27 times as much as one (TP2 p541; TPR p1858).",
            "Halving the pontic thickness makes flexure 8 times greater (TPR p1858).",
            "Reduce flexure with a taller pontic, a rigid alloy such as nickel-chromium, and double abutments (TPR p1858).",
            "Pontics facial to the fulcrum line create a lever arm; it is longer in a tapered arch (TPR p1861).",
            "Dislodging forces act mesiodistally in an FPD, buccolingually in a single crown (TPR p1861-1862).",
            "So grooves are placed buccally and lingually for an FPD, proximally for a single crown (TPR p1862).",
            "Force against an FPD: 26 pounds from a removable, 54 from a fixed prosthesis, 150 from natural teeth (TPR p1858).",
            "A canine FPD should replace no more than one additional tooth (TPR p1872)."
        ],
        "clinical_pearl": "Remember the cubes: 1, 8, 27. One pontic flexes once, two flex eight times, three flex twenty-seven times.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3163; not a past university paper):

* **Short Note:** Double abutments.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Discuss the biomechanical considerations in the design of an FPD.
* **Short Notes (5 Marks each):** Span length and flexure; Canine replacement FPD; Arch form in FPD; Secondary abutment.
* **Brief Answers (2 Marks each):** (1) Formula for flexure; (2) Direction of dislodging forces in an FPD; (3) Where are grooves placed? (4) Force exerted by natural teeth; (5) Why is canine replacement complex?"""
            },
            {
                "title": "2. Span Length & Pontic Thickness",
                "content": """A long span puts **more load on the abutments** and **flexes more** *(both)*.

**Flexure = (length of the FPD) cubed, divided by (occlusogingival height of the pontic) cubed** *(TP2 p541; TPR p1858)*

| Change | Flexure |
| :--- | :--- |
| One pontic | 1 |
| **Two pontics** | **8 times** *(TP2 p541)* |
| **Three pontics** | **27 times** *(TPR p1858)* |
| Pontic thickness **halved** | **8 times** *(TPR p1858)* |

**How to reduce it** *(TPR p1858; TP2 p541-542)*

1. Pontic with greater **occlusogingival height**.
2. A rigid, high-strength alloy: **nickel-chromium**.
3. **Double abutments** to share the load."""
            },
            {
                "title": "3. Arch Form",
                "content": """* Draw a straight line between the two teeth next to the space. This is the **fulcrum line** or **interabutment axis**.
* Because the arch is curved, the pontics often lie **facial** to this line. They act as a **lever arm** and put **torque** on the abutments *(TPR p1861; TP2 p542)*.
* The lever arm is **longer in a tapered arch** than in a square arch *(TPR p1861)*.
* Commonest when **all four anterior teeth** are replaced. **Double abutments** must be used *(TPR p1861)*.
* TP2 example *(p542)*: replacing the four maxillary anteriors, add a **premolar as secondary abutment** to the canine."""
            },
            {
                "title": "4. Dislodging Forces & Grooves",
                "content": """Every FPD flexes when the pontic is loaded, and the flexure tends to **dislodge the retainers** *(TPR p1861)*.

| Point | Single crown | FPD |
| :--- | :--- | :--- |
| **Direction of force** | **Buccolingual** | **Mesiodistal** |
| **Grooves placed** | **Proximal** surfaces | **Buccal and lingual** surfaces |

*(TPR p1861-1862; TP2 p542)*

The grooves improve the **resistance and structural durability** of the retainer *(TP2 p542)*."""
            },
            {
                "title": "5. Occlusal Forces",
                "content": """Forces depend on the **opposing dentition**, the patient's **muscular activity** and **parafunctional habits** *(TPR p1857)*.

| Opposing arch | Average force on the FPD *(TPR p1858)* |
| :--- | :--- |
| Removable prosthesis | **26 pounds** |
| Fixed prosthesis | **54 pounds** |
| Sound natural teeth | **150 pounds** |

**Significance:** the force decides the **type of retainer**, the **material** and the **number of abutments** *(TPR p1858)*."""
            },
            {
                "title": "6. Double Abutments (question-bank short note)",
                "content": """> **Double abutments:** "This refers to the use of **two adjacent teeth** at one or both ends of the FPD as abutments." *(TPR p1862)*

* **Primary abutment:** next to the edentulous space.
* **Secondary abutment:** the tooth beside it.

**Indications** *(TPR p1862-1863)*

1. Increase the **retention** of the restoration.
2. Increase the area of supporting **periodontal ligament and bone**.
3. **Unfavourable crown-root ratio** *(both)*.
4. **Long span** *(both)*.
5. **Splint and stabilize** periodontally compromised teeth.

**Requirements of the secondary abutment** *(TPR p1863)*

| Requirement | Reason |
| :--- | :--- |
| **Root surface area** and crown-root ratio as good as the primary | Must really add support *(extra explanation)* |
| **Retention** similar to the primary | Otherwise its retainer loosens *(extra explanation)* |
| Enough **crown length** and **space** between the two teeth | Connector must not **impinge on the gingiva** |"""
            },
            {
                "title": "7. Canine Replacement FPD",
                "content": """**Why it is difficult**

* The canine lies **outside the interabutment axis**, so the abutments get more stress *(both)*. TP2 *(p545)* calls it a **complex FPD**.
* The neighbours are weak: the **lateral incisor** is the weakest tooth in the arch, and the **first premolar** is the weakest posterior tooth *(TPR p1872)*.

| Arch | Direction of force *(TPR p1872)* | Stress |
| :--- | :--- | :--- |
| **Maxillary** | **Outward, labially** | Greater |
| **Mandibular** | **Lingually** | Less |

**Rules**

* An FPD replacing a canine should replace **not more than one additional tooth** *(TPR p1872)*.
* If a **cantilever** is planned, take support from **both the central and the lateral incisor** *(TP2 p545)*."""
            },
            {
                "title": "8. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Pontic made thin to reduce leverage | More flexure *(TPR p1860)* | Keep the height |
| Four incisors on the canines alone in a tapered arch | Torque on the canines | Add the premolars |
| Proximal grooves on an FPD abutment | Wrong direction of resistance *(extra explanation)* | Buccal and lingual grooves |
| Weak secondary abutment | No gain in support *(extra explanation)* | As good as the primary |
| Canine and two more teeth replaced | Overload | One additional tooth at most |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Cubes:** 1, 8, 27.
* **Force:** 26, 54, 150 pounds.
* **FPD forces run mesiodistally.** Grooves go buccal and lingual.
* **Tapered arch:** longer lever.
* **Primary** is next to the space; **secondary** is behind it.
* **Canine:** outside the axis, weak neighbours."""
            },
            {
                "title": "10. Must-Draw Diagram: Flexure & Lever Arm",
                "content": """Draw one, two and three pontic beams with increasing bend, marked 1, 8 and 27. Beside them draw an anterior arch with the fulcrum line and the lever arm, and the grooves on a crown and an FPD abutment. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Primary vs Secondary Abutment (TPR p1862-1863)",
                "headers": ["Point", "Primary", "Secondary"],
                "rows": [
                    ["Position", "Next to the edentulous space", "Next to the primary abutment"],
                    ["Role", "Main support", "Adds retention and support; splints"],
                    ["Must have", "All the qualities of a good abutment", "Root area, crown-root ratio and retention as good as the primary; space for the connector"]
                ]
            },
            {
                "title": "Maxillary vs Mandibular Canine Replacement (TPR p1872)",
                "headers": ["Point", "Maxillary", "Mandibular"],
                "rows": [
                    ["Force", "Outward, labially", "Lingually"],
                    ["Stress", "Greater", "Less"]
                ]
            }
        ],
        "must_draw": "Flexure of one, two and three pontics (1, 8, 27), the fulcrum line with facially placed pontics, and groove positions in a crown and an FPD.",
        "viva_questions": [
            "How does flexure vary with span? (Answer: Directly with the cube of the length [TPR p1858; TP2 p541].)",
            "How does it vary with pontic thickness? (Answer: Inversely with the cube of the occlusogingival thickness [TPR p1858].)",
            "How much more do three pontics flex than one? (Answer: 27 times [TPR p1858].)",
            "And two pontics? (Answer: Eight times [TP2 p541].)",
            "Name three ways to reduce flexure. (Answer: Greater occlusogingival height, a rigid alloy such as nickel-chromium, and double abutments [TPR p1858].)",
            "What is the fulcrum line? (Answer: A straight line between the teeth immediately adjacent to the edentulous span [TPR p1861].)",
            "Which arch form gives a longer lever arm? (Answer: Tapered [TPR p1861].)",
            "In which direction do dislodging forces act on an FPD? (Answer: Mesiodistally [TPR p1861-1862; TP2 p542].)",
            "Where are retentive grooves placed in an FPD abutment? (Answer: Buccally and lingually [TPR p1862].)",
            "What force do natural teeth exert on a fixed prosthesis? (Answer: 150 pounds [TPR p1858].)",
            "What are double abutments? (Answer: Two adjacent teeth used as abutments at one or both ends of the FPD [TPR p1862].)",
            "What is a secondary abutment? (Answer: The abutment next to the primary abutment, away from the space [TPR p1862].)",
            "Give the indications for double abutments. (Answer: More retention, more support, unfavourable crown-root ratio, long span and splinting [TPR p1862-1863].)",
            "What must be checked between the two adjacent abutments? (Answer: Crown length and space, so the connector does not impinge on the gingiva [TPR p1863].)",
            "Why is replacing a canine difficult? (Answer: It lies outside the interabutment axis and its neighbours are weak [TPR p1872].)",
            "How many more teeth can a canine FPD replace? (Answer: Not more than one [TPR p1872].)",
            "Which canine is under greater stress? (Answer: The maxillary, because the forces act labially [TPR p1872].)"
        ]
    },
    {
        "id": "fpd_ch33_pier_cantilever",
        "title": "FPD Diagnosis & Planning VI: Pier Abutments & Cantilever FPDs",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Diagnosis and Treatment Planning",
        "reading_time": "11 min read",
        "key_points": [
            "Pier abutment: a natural tooth between terminal abutments; also called an intermediate abutment (TPR p1864).",
            "In a rigid five-unit FPD the pier acts as a fulcrum and the weaker, anterior retainer loosens (TPR p1864).",
            "A loose casting leads to marginal leakage and secondary caries (TPR p1864).",
            "Use a nonrigid connector: keyway in the distal of the pier, key on the mesial of the distal pontic (TPR p1864-1865; TP2 p571).",
            "Mesial tipping of the molars then seats the key more firmly (TPR p1865).",
            "Mobile pier: use a rigid connector instead (TP2 p571).",
            "No nonrigid connector if the posterior abutment opposes a space or a removable denture: supraeruption unseats the key (TP2 p571).",
            "Cantilever: replace only one tooth, with long roots, long crowns and a healthy periodontium (TPR p1867-1868).",
            "Best cantilever case: maxillary lateral incisor from the canine, with no occlusal contact on the pontic (TPR p1868)."
        ],
        "clinical_pearl": "Keyway on the pier, on its distal side. The back teeth always want to lean forward, so every bite pushes the key deeper into its slot.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3162-3163; not a past university paper):

* **Short Notes:** Pier abutment and its significance; Cantilever bridge.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Discuss the special abutment problems in FPD and their management.
* **Short Notes (5 Marks each):** Nonrigid connector in a pier abutment; Requirements of a cantilever abutment.
* **Brief Answers (2 Marks each):** (1) Define pier abutment; (2) Where is the keyway placed? (3) When is a rigid connector used on a pier? (4) Three uses of a cantilever FPD; (5) Contact on a cantilever lateral incisor pontic."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Pier abutment:** "A natural tooth located between terminal abutments that serve to support a fixed or a removable prosthesis (GPT8)." *(TPR Reference, p1864)*

> **Pier abutment:** "A Pier abutment is a single tooth with two adjacent edentulous spaces on either side." *(TP2 Reference, p570)*

> **Cantilever fixed partial denture:** "A fixed dental prosthesis in which the pontic is cantilevered, i.e. is retained and supported only on one end by one or more abutments (GPT8)." *(TPR Reference, p1867)*

A pier is also called an **intermediate abutment** *(TPR p1864)*."""
            },
            {
                "title": "3. Pier Abutment: The Problem",
                "content": """**Typical case:** first premolar and first molar missing; canine, second premolar (pier) and second molar present *(extra example)*. A **five-unit rigid FPD** would join all three teeth.

| Theory of failure *(TPR p1864)* | Explanation |
| :--- | :--- |
| **Fulcrum theory** | The pier acts as a **fulcrum**. Load at one end lifts the other end, so the **weaker (anterior) retainer** loosens |
| **Tension theory** | Tension between the terminal retainers and their abutments **intrudes the weaker abutment**, and its retainer loosens |

**Sequence:** loose casting, then **marginal leakage**, then **secondary caries** *(TPR p1864)*. The unbalanced force also causes **trauma to the periodontium**, and shortens the life of the retainer *(TP2 p571)*.

**Factors against a rigid design** *(TPR p1864)*

1. **Physiologic tooth movement**.
2. **Arch position** of the abutments.
3. **Difference in retention** between the retainers."""
            },
            {
                "title": "4. Pier Abutment: Nonrigid Connector",
                "content": """**What it is:** a **broken-stress mechanical union** of retainer and pontic. It moves enough to stop stress passing from the loaded segment to the rest of the FPD *(TPR p1864)*.

| Part | Shape *(TPR p1864)* | Position |
| :--- | :--- | :--- |
| **Keyway** (female) | **Dovetail** slot within the retainer | **Distal** contour of the **pier** *(both)* |
| **Key** (male) | **T-shaped** | **Mesial** side of the **distal pontic** *(both)* |

### Why there?

* **On the pier, not on a terminal abutment:** at the end, the pontic would act as a **lever arm** *(TPR p1864)*.
* **On the distal side:** posterior teeth lean mesially, so forces act mesially and **seat the key more solidly** *(TPR p1865)*.

### When not to use it *(TP2 p571)*

| Situation | Reason | Instead |
| :--- | :--- | :--- |
| **Pier is mobile** | Not stated | **Rigid** connector |
| Posterior abutment opposes an **edentulous space or removable partial denture** | It **supraerupts** and unseats the key | Avoid a nonrigid connector |

### Simple alternative *(TPR p1865)*

**Cantilever the premolar pontic**, if the periodontal support of the abutments is adequate. A pier abutment is also an indication for an **implant** *(TPR p1834)*."""
            },
            {
                "title": "5. Cantilever FPD: Biomechanics",
                "content": """| Point | Conventional FPD | Cantilever FPD |
| :--- | :--- | :--- |
| **Force on the pontic** | Shared **evenly** by both abutments | **Depresses and tips** the pontic |
| **Effect** | Safe | **Potentially destructive** lever arm |

*(TPR p1867)*

**Requirements of the abutment**

| TPR *(p1867-1868)* | TP2 *(p570)* |
| :--- | :--- |
| **Long roots** of favourable form | Teeth with **short roots** are contraindicated |
| **Long clinical crowns** | Enough tooth structure, since the retainer must be **more retentive** |
| Good **crown-root ratio** | **More than average bone support** |
| **Healthy periodontium** | Position that favours an **ideal occlusal scheme** |
| Replace **only one tooth** | **Endodontically treated** teeth not preferred; contraindicated if badly damaged |"""
            },
            {
                "title": "6. Cantilever FPD: Indications",
                "content": """| Missing tooth | Abutment | Conditions |
| :--- | :--- | :--- |
| **Maxillary lateral incisor** *(both)* | **Canine** | **No occlusal contact** on the pontic in centric or eccentric. A **distal rest on the central incisor** supports a mesial extension of the pontic and prevents **rotation** *(TPR p1868)* |
| **First premolar** *(both)* | **Second premolar and first molar** | Not stated |
| **First molar**, no distal abutment *(both)* | **Both premolars** | Pontic the **size of a premolar**; only **light** contact, none in eccentric; **maximum occlusogingival height** *(TPR p1868)* |
| **Canine** *(TP2 p545)* | **Central and lateral incisors** | Complex FPD |

**Other indications** *(TPR p1868-1869)*

* **Periodontally compromised teeth**, as they have extremely **long clinical crowns**.
* **Pier abutment** situations.

**Notice:** TPR lists periodontally compromised teeth as an indication, and also asks for a **healthy periodontium**. So the disease must be treated first, and the long crown is then an advantage for retention *(extra explanation)*.

**If no strong abutment lies next to the space**, a **spring cantilever** can be used *(TP2 p570)*. See the Chapter 31 topic."""
            },
            {
                "title": "7. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Rigid five-unit FPD on a pier | Anterior retainer loosens, caries | Nonrigid connector |
| Keyway on the mesial of the pier | Key unseats *(extra explanation)* | Distal side |
| Nonrigid connector opposite a space | Molar erupts, key unseats | Avoid it |
| Heavy contact on a cantilever pontic | Pontic tips, abutment is torqued | Light or no contact |
| Molar-sized cantilever pontic | Longer lever *(extra explanation)* | Premolar size |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Pier** = fulcrum. The **front** retainer fails.
* **Keyway: distal of pier. Key: mesial of distal pontic.**
* **Mobile pier:** rigid connector.
* **Cantilever:** one tooth only.
* **Lateral incisor from canine:** no contact, rest on the central.
* **First molar cantilever:** premolar size, carried by both premolars."""
            },
            {
                "title": "9. Must-Draw Diagram: Pier Abutment",
                "content": """Draw a five-unit FPD twice: first rigid, with the pier as fulcrum and the anterior retainer lifting; then with the keyway in the distal of the pier and an arrow for the mesial force. Add the lateral incisor cantilever. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Rigid vs Nonrigid Connector on a Pier Abutment (TPR p1864-1865; TP2 p571)",
                "headers": ["Point", "Rigid", "Nonrigid"],
                "rows": [
                    ["Pier acts as", "Fulcrum", "Point where stress is broken"],
                    ["Result", "Weaker retainer loosens", "Stress stays in the loaded segment"],
                    ["Use when", "Pier is mobile", "Pier is firm"],
                    ["Avoid when", "Firm pier with weak anterior retainer", "Posterior abutment opposes a space or removable denture"]
                ]
            },
            {
                "title": "Conventional vs Cantilever FPD (TPR p1867)",
                "headers": ["Point", "Conventional", "Cantilever"],
                "rows": [
                    ["Support", "Both ends", "One end only"],
                    ["Force", "Shared evenly", "Depresses and tips the pontic"],
                    ["Number of teeth replaced", "One or more", "Only one"]
                ]
            }
        ],
        "must_draw": "Five-unit FPD with a pier abutment, rigid and with a nonrigid connector, and a lateral incisor cantilever with a rest on the central incisor.",
        "viva_questions": [
            "Define pier abutment. (Answer: A natural tooth located between terminal abutments that serve to support a fixed or a removable prosthesis, GPT8 [TPR p1864].)",
            "What is its other name? (Answer: Intermediate abutment [TPR p1864].)",
            "What happens to a rigid five-unit FPD on a pier? (Answer: The pier acts as a fulcrum and the weaker anterior retainer loosens [TPR p1864].)",
            "What follows loosening? (Answer: Marginal leakage and secondary caries [TPR p1864].)",
            "What is a nonrigid connector? (Answer: A broken-stress mechanical union of retainer and pontic [TPR p1864].)",
            "Where is the keyway placed? (Answer: Within the distal contour of the pier abutment [TPR p1864-1865; TP2 p571].)",
            "Where is the key? (Answer: On the mesial side of the distal pontic [TPR p1864-1865].)",
            "Why is the key placed there? (Answer: Mesially directed forces seat it more solidly in the keyway [TPR p1865].)",
            "What connector is used if the pier is mobile? (Answer: Rigid [TP2 p571].)",
            "When is a nonrigid connector avoided? (Answer: When the posterior abutment opposes an edentulous space or a removable partial denture, as it supraerupts and unseats the key [TP2 p571].)",
            "Define a cantilever FPD. (Answer: A fixed dental prosthesis in which the pontic is retained and supported only on one end by one or more abutments, GPT8 [TPR p1867].)",
            "How many teeth should a cantilever replace? (Answer: Only one [TPR p1868].)",
            "Give the requirements of a cantilever abutment. (Answer: Long roots, long clinical crown, good crown-root ratio and healthy periodontium [TPR p1868].)",
            "How is a missing lateral incisor replaced by a cantilever? (Answer: From the canine, with no occlusal contact and a rest on the distal of the central incisor [TPR p1868].)",
            "How is a missing first molar replaced when there is no distal abutment? (Answer: Cantilever from both premolars, with a premolar-sized pontic in light contact [TPR p1868].)",
            "Can an endodontically treated tooth carry a cantilever? (Answer: It is contraindicated [TPR p1848]; TP2 says not preferred, and contraindicated if badly damaged [p570].)"
        ]
    },
    {
        "id": "fpd_ch33_tilted_damaged_abutments",
        "title": "FPD Diagnosis & Planning VII: Tilted Molars, Telescopic Crowns & Extensively Damaged Abutments",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Diagnosis and Treatment Planning",
        "reading_time": "12 min read",
        "key_points": [
            "Commonest tilted abutment in TPR: lower second molar leaning into the first molar space (TPR p1850).",
            "Problem: no common path of insertion, and a drifted third molar blocks seating (TPR p1850).",
            "Treatment of choice: orthodontic uprighting; it also removes the mesial bony defect (TPR p1852).",
            "Slight encroachment: proximal stripping of the third molar, with facial and lingual grooves on the second (TPR p1851).",
            "Without orthodontics, up to 25-30 degrees of convergence: proximal half crown, telescopic crown or nonrigid connector (TPR p1853).",
            "Telescopic crown: heavy full veneer preparation along the tilted axis, with a coping that gives the new path (TPR p1854).",
            "Central core: the pulp with 1 mm of dentin around it; never reduce beyond it (TP2 p573).",
            "Groove: at least 1 mm wide and not more than 1.5 mm below the cervical line (TP2 p574).",
            "Pins go in sound dentin at the four corners of the tooth (TP2 p574)."
        ],
        "clinical_pearl": "For a tilted molar say 'upright it first'. Give the crown designs only as the answer to the next question: what if orthodontics is not possible?",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3163; not a past university paper):

* **Short Notes:** Tilted molar abutment; Telescopic crown.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Discuss the management of a tilted molar abutment.
* **Short Notes (5 Marks each):** Proximal half crown; Pin-retained restorations; Central core; Extensively damaged abutments.
* **Brief Answers (2 Marks each):** (1) Treatment of choice for a tilted molar; (2) Limit of convergence; (3) Contraindication of a proximal half crown; (4) Width of a groove; (5) Best site for pins."""
            },
            {
                "title": "2. Tilted Molar: The Problem",
                "content": """Any tooth next to an unrestored space can tilt.

| Point | TPR *(p1850)* | TP2 *(p572)* |
| :--- | :--- | :--- |
| **Commonest tooth** | Lower **second** molar, into the first molar space | Lower **third** molar |

* The abutments cannot be prepared along their own long axes **and** share a **common path of insertion** *(TPR p1850)*. Path of insertion and **stress distribution** are the two concerns *(TP2 p572)*.
* **If a third molar is present** *(TPR p1850)*: it drifts mesially with the second molar. The path is set by the smaller **premolar** abutment, so the mesial surface of the tipped third molar **blocks the path** and the FPD cannot seat.
* **Mesial bone loss** is seen beside the tilted root *(TPR p1852, Fig 33.47)*.
* Tilted abutments are **avoided** when possible. If it is the **only tooth distal** to the space, it should be included *(TP2 p572)*."""
            },
            {
                "title": "3. Methods of Management",
                "content": """| Method | When and how |
| :--- | :--- |
| **1. Orthodontic uprighting** | **Treatment of choice** *(TPR p1852)*. Better position for preparation and for occlusal force; **removes the mesial bony defect**. Then a conventional FPD |
| **2. Proximal stripping** (mesial reduction of the third molar) | **Slight** encroachment. Recontour the mesial surface of the third molar. The second molar is over-tapered, so add **facial and lingual grooves** *(TPR p1851)* |
| **3. Proximal half crown** (modified partial veneer) | Retainer on the tilted abutment; the **distal surface is not covered** *(extra explanation)* |
| **4. Telescopic crown** | See "Telescopic Crown" |
| **5. Nonrigid connector** | See "Nonrigid Connector for a Tilted Molar" |

Methods 3 to 5 are used if orthodontics cannot be done and the long axes converge by **not more than 25-30 degrees** *(TPR p1853)*."""
            },
            {
                "title": "4. Proximal Half Crown",
                "content": """* Used as the retainer on the **distal (tilted) abutment**. It avoids **excessive preparation** *(TPR p1853-1854)*.
* It removes the **mesial undercut** and gives a **vertical path** of insertion *(TP2 p572)*.
* **Contraindication** *(TPR p1853)*: **severe marginal ridge height discrepancy** between the distal of the second molar and the mesial of the third molar, caused by tipping.

The preparation is in Chapter 35."""
            },
            {
                "title": "5. Telescopic Crown (question-bank short note)",
                "content": """> **Telescopic crown:** "The proximal one half crown (any crown) which fits over the **coping** is called 'telescopic crown'." *(TPR p1854)*

The coping changes the contour, and so the **path of insertion** *(TP2 p573)*.

**Steps** *(TPR p1854)*

1. Prepare the tilted tooth for a **full veneer crown with heavy reduction**, along **its own long axis**.
2. Make a **coping** shaped like a **prepared proximal half crown**, and **cement** it. This shape is parallel to the **long axis of the other abutment**.
3. Make a **proximal half crown** as the retainer of the FPD.
4. Cement the FPD **over the coping**.

| Part | Parallel to | Function |
| :--- | :--- | :--- |
| **Preparation** | Tilted long axis | Conserves the pulp *(extra explanation)* |
| **Coping (inner thimble)** | Other abutment | Corrects the path |
| **Secondary crown** | Other abutment | Retainer of the FPD |

**TP2** *(p573)*: the crown is made with **vertical slots** to receive the second crown.

**Best case** *(TPR p1857)*: tilted molar with **extensive facial or lingual restorations**. Copings are made parallel with a milling machine (see the Chapter 32 topic on retainers)."""
            },
            {
                "title": "6. Nonrigid Connector for a Tilted Molar",
                "content": """**Steps** *(TPR p1856; TP2 p573)*

1. Prepare the molar for a **full veneer crown**, with the path **parallel to its own long axis**.
2. Cut a **box form** in the **distal surface of the premolar**, to hold a **keyway** in the premolar crown.
3. The keyway is **parallel to the tilted molar**. The FPD slides in along the molar's axis.

| Choose | When *(TPR p1856-1857)* |
| :--- | :--- |
| **Nonrigid connector** | Molar with **severe lingual and mesial** inclination, where a routine FPD would need an over-tapered preparation. Also if the premolar already has a **dowel core or distal restoration** |
| **Telescopic crown** | Tilted molar with **extensive facial or lingual restorations** |"""
            },
            {
                "title": "7. Extensively Damaged Abutments (TP2)",
                "content": """**Aim:** restore the tooth so that it gains enough **retention and resistance** *(TP2 p573)*.

**How much to restore?** It depends on the **surface area** destroyed. Many shallow lesions on all surfaces may need a **more extensive** restoration than one deep lesion *(TP2 p573)*.

> **Central core:** "the central core is a cylinder of pulp with 1mm of surrounding dentin" *(TP2 Reference, p573)*

**Precautions** *(TP2 p573-574)*

1. Never reduce the tooth **beyond the central core**.
2. For all restorations except full veneer crowns, reduce all surfaces **uniformly**.
3. Caries that enters the core: **scoop out** and fill with **glass ionomer cement**.
4. Retentive grooves: not more than **1.5 mm below the cervical line**.

| Aid | Facts *(TP2 p574)* |
| :--- | :--- |
| **Groove** | At least **1 mm wide**. Improves resistance to **oblique forces**. **Too many** can stop a full veneer crown from seating |
| **Box** | Used when a **proximal lesion** leaves no place for a groove |
| **Pin** | Needs **no vertical supragingival tooth structure**; useful when the **axial wall is short** |"""
            },
            {
                "title": "8. Pin Retention (TP2)",
                "content": """| Type *(TP2 p574)* | Method |
| :--- | :--- |
| **Parallel pinholes** | Holes in dentin; the pin is **part of the cast restoration** |
| **Non-parallel pins** | Pins **screwed into dentin** to hold an **amalgam core** |

**Rules for pinholes** *(TP2 p574)*

1. In **sound dentin**.
2. Do not **undermine enamel**.
3. Do not enter the **periodontal ligament**.
4. Do not encroach on the **pulp**.
5. Best site: the **four corners** of the tooth."""
            },
            {
                "title": "9. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Third molar not checked | FPD does not seat | Strip or upright |
| Routine full veneer on a severely tilted molar | Over-tapered, no retention | Nonrigid connector |
| Proximal half crown with uneven marginal ridges | Contraindicated *(TPR p1853)* | Another design |
| Too many grooves | Crown does not seat | Few, well-placed grooves |
| Pin near the root surface | Enters the periodontal ligament | Four corners, sound dentin |"""
            },
            {
                "title": "10. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Choice:** upright. **Limit for crowns:** 25-30 degrees.
* **Third molar** blocks the path set by the premolar.
* **Telescopic:** tooth prepared along its tilt, coping corrects the path.
* **Premolar already has a box or post:** nonrigid connector.
* **Core:** pulp plus 1 mm. **Groove:** 1 mm wide, 1.5 mm limit.
* **Pins:** four corners."""
            },
            {
                "title": "11. Must-Draw Diagram: Tilted Molar Solutions",
                "content": """Draw the tilted second and third molar with the path of insertion blocked. Then draw the three crown solutions side by side: proximal half crown, telescopic crown, nonrigid connector. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Proximal Half Crown vs Telescopic Crown vs Nonrigid Connector (TPR p1853-1857)",
                "headers": ["Point", "Proximal half crown", "Telescopic crown", "Nonrigid connector"],
                "rows": [
                    ["Preparation of the molar", "Conservative", "Heavy full veneer, along the tilt", "Full veneer, along the tilt"],
                    ["Path is corrected by", "Leaving the distal surface uncut (extra explanation)", "The coping", "Keyway in the premolar"],
                    ["Best case", "Sound molar, level marginal ridges", "Molar with large facial or lingual restorations", "Severe mesial and lingual tilt; premolar with post or distal filling"]
                ]
            },
            {
                "title": "Parallel Pinholes vs Non-Parallel Pins (TP2 p574)",
                "headers": ["Point", "Parallel pinholes", "Non-parallel pins"],
                "rows": [
                    ["Pin is", "Part of the casting", "Screwed into dentin"],
                    ["Holds", "The cast restoration", "An amalgam core"]
                ]
            }
        ],
        "must_draw": "Tilted lower second and third molars blocking the path of insertion, with proximal half crown, telescopic crown and nonrigid connector solutions.",
        "viva_questions": [
            "Which is the commonest tilted abutment? (Answer: Mandibular second molar in TPR [p1850]; mandibular third molar in TP2 [p572].)",
            "Why is a tilted molar a problem? (Answer: The abutments cannot have a common path of insertion [TPR p1850].)",
            "What does a tilted third molar do? (Answer: Its mesial surface encroaches on the path of insertion and prevents seating [TPR p1850].)",
            "What is the treatment of choice? (Answer: Orthodontic uprighting [TPR p1852].)",
            "What extra benefit does uprighting give? (Answer: It eliminates bony defects on the mesial surface of the root [TPR p1852].)",
            "When is proximal stripping enough? (Answer: When the encroachment of the third molar is minimal [TPR p1851].)",
            "Up to what convergence can crowns correct a tilt? (Answer: 25-30 degrees [TPR p1853].)",
            "When is a proximal half crown contraindicated? (Answer: Severe marginal ridge height discrepancy between second and third molars [TPR p1853].)",
            "What is a telescopic crown? (Answer: A crown that fits over a coping on the prepared tooth [TPR p1854].)",
            "Along which axis is the tooth prepared for a telescopic crown? (Answer: The long axis of the tilted abutment [TPR p1854].)",
            "What does the coping do? (Answer: It changes the contour and gives a path parallel to the other abutment [TPR p1854; TP2 p573].)",
            "Where is the keyway for a tilted molar? (Answer: In the distal of the premolar retainer, parallel to the tilted molar [TPR p1856].)",
            "Which condition of the premolar favours a nonrigid connector? (Answer: A dowel core or distal restoration [TPR p1856-1857].)",
            "What is the central core? (Answer: A cylinder of pulp with 1 mm of surrounding dentin [TP2 p573].)",
            "How wide should a groove be? (Answer: At least 1 mm [TP2 p574].)",
            "Where are pins best placed? (Answer: At the four corners of the tooth, in sound dentin [TP2 p574].)",
            "Name the two types of pin retention. (Answer: Parallel pinholes with pins in the casting, and non-parallel pins screwed into dentin [TP2 p574].)"
        ]
    }
]
