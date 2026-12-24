# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 1: Complete Dentures
Chapter 7: Articulation
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 7, PDF pages 517-564
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 10, PDF pages 173-189

Batch D Scope, Chapter 7 (2 Essay Topics):

1. Articulators: Definitions, Functions, Requirements, Advantages, Limitations & Classification (TPR p518-541; TP2 p173-178)
2. Articulation: Mean Value and Semi-adjustable Articulators, Mounting & Programming (TPR p541-564; TP2 p178-189)
"""

CHAPTERS = [
    {
        "id": "cd_ch07_articulators_classification",
        "title": "Articulators: Definitions, Functions, Requirements, Limitations & Classification",
        "badge": "15-Mark Essay Model",
        "category": "Complete Dentures: Articulation",
        "reading_time": "14 min read",
        "key_points": [
            "Articulator (GPT8): a mechanical device which represents the temporomandibular joints and the jaw members to which maxillary and mandibular casts may be attached to simulate jaw movements (TPR p520).",
            "Articulation is a dynamic relationship of the teeth; occlusion is a static relation (TPR p519).",
            "The choice of articulator for complete dentures depends on the type of occlusion planned: mean value for centric balance only, semi-adjustable for eccentric balance (TPR p519, p562-563).",
            "Most widely used classification: International Prosthodontic Workshop, University of Michigan, 1972: Classes I, II (A, B, C), III (A, B) and IV (A, B), based on instrument capability, intent, registration procedure and registration acceptance (TPR p524; TP2 p176).",
            "Class I and II are nonadjustable, Class III is semi-adjustable, Class IV is fully adjustable (TPR p523).",
            "Arcon: condylar element on the lower member and guides on the upper member, as in nature; term coined by Bergstrom (1950) from ARticulator and CONdyle. Nonarcon is the reverse (TPR p523-524).",
            "Theories of occlusion used in articulator design: Bonwill (4 inch equilateral triangle), Monson (spherical, 8 inch diameter, centre at the glabella) and Hall (conical, 45 deg, 1915) (TPR p528-535; TP2 p174-175).",
            "No articulator can exactly duplicate an individual's condylar movements, and none compensates for errors in the jaw relation records (TPR p522)."
        ],
        "clinical_pearl": "An articulator only repeats what it is told. An error in the jaw relation record is faithfully built into the denture occlusion, and the instrument gives no warning. Choose the articulator by the occlusion you plan: if only centric contacts are needed, a mean value instrument is enough; if you want balance in eccentric positions, you need one that accepts a facebow and eccentric records.",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """**From the textbook's question bank** (TPR p3144-3145; not a past university paper):

* **Long Essay:** Define and classify articulators. Add a note on the uses of an articulator.
* **Short Notes:** Articulators and its uses; Arcon articulators; Requirements of articulators; Spherical theory; Bonwill theory; Conical theory.

### Likely Questions (Predicted -- No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Define an articulator. Give its functions, requirements, advantages and limitations, and classify articulators in detail with examples.
* **Short Notes (5 Marks each):** (a) Arcon and nonarcon articulators; (b) Requirements of an articulator; (c) Theories of occlusion used in articulator design; (d) Fully adjustable articulators.
* **Brief Answers (2 Marks each):** (1) Define articulation; (2) What is the Bonwill triangle? (3) Who coined the term arcon? (4) Give two limitations of articulators; (5) What is a stereographic record?

### Formal Verbatim Definitions
> **Articulator (TPR):** "A mechanical device which represents the temporomandibular joints and the jaw members to which maxillary and mandibular casts may be attached to simulate jaw movements (GPT8)." *(TPR Reference, p520)*

> **Articulator (TP2):** "A mechanical device which represents the temporomandibular joints and the jaw members to which maxillary and mandibular casts may be attached to simulate jaw movements" - GPT. *(TP2 Reference, p173)*

> **Articulation:** "The static and dynamic contact relationship between the occlusal surfaces of the teeth during function (GPT8)." *(TPR p520)*

> **Occlusion:** "The static relationship between the incising or masticating surfaces of the maxillary or mandibular teeth or tooth analogues (GPT8)." *(TPR p520)*

> **Nonadjustable articulator:** "An articulator that does not allow adjustment to replicate mandibular movements (GPT8)." *(TPR p523)*

> **Semi-adjustable articulator:** "An articulator that allows adjustment to replicate average mandibular movements – also called class III articulator (GPT8)." *(TPR p523)*

> **Fully adjustable articulator:** "An articulator that allows replication of three-dimensional movement of recorded mandibular motion – also called class IV articulator (GPT8)." *(TPR p523)*

> **Arcon:** "An articulator that applies the arcon design; this instrument maintains anatomic guidelines by the use of condylar analogues in the mandibular element and fossae assemblies within the maxillary element (GPT8)." *(TPR p523)*

> **Nonarcon:** "Any articulator design in which the condylar element (analogue) is not part of the lower member of the articulator and may be used to simulate the three-dimensional motions of the left and right condylar compartments (GPT8)." *(TPR p523)*

> **Stereograph:** "An instrument that records mandibular movement in three planes. Engraving, milling or burnishing the recording medium by means of styli, teeth, abrasive rims or rotary instruments thus obtains the registrations (GPT8)." *(TPR p538)*

> **Pantograph:** "An instrument used to graphically record in, one or more planes, paths of mandibular movement and to provide information for the programming of an articulator (GPT8)." *(TPR p538)*

TP2 adds a working description: articulators are mechanical analogues of the TMJs and of both dental arches, to which casts are attached so that the functional and parafunctional contacts of one arch against the other can be simulated *(TP2 p173)*.

### Where Articulation Fits in the Workflow *(TPR p519)*
1. Record the maxillomandibular relations.
2. Attach the maxillary cast to the articulator with a facebow transfer.
3. Attach the mandibular cast to the maxillary cast with a centric relation record.
4. If balanced occlusion is planned, adjust the condylar elements with eccentric records.
5. Arrange the teeth so that maximal intercuspation coincides with centric relation and, for balanced occlusion, coordinates with the mandibular movements.

The restorations made on an articulator should not interfere with mastication, speech and swallowing; this is why it should perform the function of the patient's TMJs."""
            },
            {
                "title": "2. Functions, Purposes & Uses of an Articulator",
                "content": """### Functions *(TPR p521)*
1. Hold the maxillary and mandibular casts in a planned relation.
2. Simulate the patient's TMJs, maxilla, mandible and mandibular movements.
3. Open and close like the patient.
4. Mount casts for diagnosis, treatment planning and patient presentation.
5. Fabricate the occlusal surfaces of restorations.
6. Arrange artificial teeth.
7. Teach and study occlusion and mandibular movements.

### Purpose *(TP2 p173)*
* Hold the two casts in a determined fixed relationship.
* Simulate jaw movements such as opening and closing.
* Produce **border** movements (extreme lateral and protrusive) and **intraborder** movements (within the border) of the teeth similar to those in the mouth.

### Uses *(TP2 p173)*
* Diagnose the state of occlusion in both natural and artificial dentitions.
* Plan procedures from the relationship between opposing natural and artificial teeth, for example judging whether balanced occlusion is possible.
* Help fabricate restorations and prosthodontic replacements.
* Correct and modify completed restorations.
* Arrange artificial teeth."""
            },
            {
                "title": "3. Requirements, Advantages & Limitations",
                "content": """### Requirements *(TPR p522-523; TP2 p173-174)*

| Requirement | TPR Reference | TP2 Reference |
| :--- | :--- | :--- |
| Holds casts in correct horizontal and vertical relationship | Minimal | Minimal |
| Positive anterior vertical stop (incisal pin) | Minimal | Minimal |
| Opens and closes in a hinge movement | Minimal | Minimal |
| Moving parts move freely, without friction | Minimal | Minimal |
| Nonmoving parts rigid | Minimal | Minimal |
| **Allows protrusive and lateral jaw motion** | **Minimal** | **Additional** (through the condylar guides) |
| **Accepts a facebow transfer** | **Additional** | **Minimal** (using an anterior reference point) |
| Casts easily removable and reattachable | Additional: mounting plates that can be repositioned accurately | Minimal |
| Noncorrosive, rigid material that resists wear and tear | Not listed | Minimal |
| Not bulky or heavy | Not listed | Minimal |
| Adequate space between upper and lower members | Not listed | Minimal |
| Adjustable condylar guides | Additional | Additional (horizontal direction) |
| Accepts and alters the Bennett movement | Not listed | Additional |
| Terminal hinge position locking device | Additional | Not listed |
| Adjustable or customizable incisal guide table | Additional | Additional |
| Adjustable intercondylar width of the condylar elements | Additional | Not listed |

### Advantages *(TPR p521-522; TP2 p174)*
1. Better view of the occlusion, especially from the **lingual side**.
2. Refining complete denture occlusion in the mouth is extremely difficult because the **denture bases shift** and the **supporting tissues are resilient**; the articulator removes both problems.
3. Patient cooperation is not a factor once casts are mounted with appropriate records.
4. Chairside time for the dentist and appointment time for the patient are reduced.
5. Some procedures can be delegated to technicians (TPR).
6. The patient's tongue, saliva and cheeks do not get in the way.

### Limitations *(TPR p522; TP2 p174)*
1. Errors in **tooling** (manufacture) and errors from **metal fatigue** and wear. TP2 notes that articulators may be metal or plastic and that metal ones show these errors.
2. No articulator can exactly duplicate an individual's condylar movements; TP2: it may not exactly simulate intraborder and functional movements.
3. It cannot compensate for errors in jaw relation records; these are reproduced as errors in denture occlusion, and there is no provision to indicate or correct them."""
            },
            {
                "title": "4. Classification by Adjustability & by Position of the Condylar Elements",
                "content": """Popular systems *(TP2 p174; TPR p523-524)*: by theories of occlusion, by the type of interocclusal record used, by the ability to simulate jaw movements (instrument function), by adjustability, and by the position of the condylar elements.

### A. By Adjustability *(TPR p523; TP2 p177-178)*

| Type | Features | Examples |
| :--- | :--- | :--- |
| **Nonadjustable** | Opens and closes on a fixed horizontal axis; fixed condylar path; incisal pin rides on a plate of fixed inclination (TP2) | Class I and II articulators |
| **Semi-adjustable** | Adjustable horizontal and lateral condylar paths, incisal guide table and (TP2) intercondylar distance; degree and ease of adjustment vary; arcon or nonarcon | Class III articulators |
| **Fully adjustable** | Follows mandibular movement in all directions; many readings customized for each patient. TP2: no condylar guidance as such, but **receptacles in which acrylic dough is contoured** to form customized condylar and incisal guidance. Not commonly used because of complexity | Class IV; Stuart instrument gnathoscope, Simulator by E. Granger (TP2) |

### B. By Position of the Condylar Elements *(TPR p523-524; TP2 p177-178)*

| Feature | Arcon | Nonarcon |
| :--- | :--- | :--- |
| Condylar element | On the **lower** member | On the **upper** member |
| Condylar guidance | On the **upper** member, analogue of the glenoid fossa | On the **lower** member |
| Relation to nature | Resembles the TMJ | Reverse of the TMJ |
| Examples | Hanau University series, Whip-Mix, Hanau Wide Vue, Bergstrom | Hanau H series, Dentatus, Gysi |

**Points on arcon**

* Bergstrom designed a semi-adjustable articulator in **1950** called "Arcon"; the word comes from **articulator** and **condyle**.
* It was not the first articulator of this design, but Bergstrom was the first to coin the term. It was coined for semi-adjustable instruments but can be used for any articulator.
* **Advantages:** condylar movement is easier to visualize and understand (TPR); the facebow transfer, occlusal plane and relationship of the opposing casts are preserved when the articulator is opened and closed (TP2).
* TPR adds that there seems to be **no other advantage** in accuracy of movement or clinical evaluation of complete dentures compared with nonarcon instruments."""
            },
            {
                "title": "5. Classification by Theories of Occlusion & by Type of Record",
                "content": """### A. By Theories of Occlusion *(TP2 p174-175; TPR p528-535)*

| Theory | Proposed by | What it states | Articulator |
| :--- | :--- | :--- | :--- |
| **Bonwill theory** (theory of equilateral triangle) | W.G.A. Bonwill | Teeth move in relation to each other as guided by the condylar and incisal guidances. The distance between the condyles equals the distance from each condyle to the incisal point (midpoint of the mandibular incisors): an equilateral triangle of **4 inches** a side | Bonwill articulator; allows lateral movement, and movement of the joint mechanism only in the horizontal plane (TP2) |
| **Conical theory** | R.E. Hall, **1915** | Lower teeth move over the upper teeth as over the surface of a **cone**, generating an angle of **45 deg** with the central axis of the cone, which is tipped **45 deg** to the occlusal plane. The maxillary teeth conform to a segment of the inner surface of an **8 inch** cone (TPR) | Hall (automatic) articulator |
| **Spherical theory** | G.S. Monson | Each cusp and incisal edge touches or conforms to a segment of a **sphere 8 inches in diameter** (4 inch radius) with its centre in the region of the **glabella**. The surface of the sphere passes through the glenoid fossa along the articular eminences (TP2) | Maxillomandibular instrument |

**Disadvantage of theory-based articulators (TP2 p175):** they rest on theoretical concepts and make no provision for the variations found in different persons.

### B. By Type of Record Used for Adjustment *(TP2 p175-176)*
* **Interocclusal record adjustment:** most articulators. Records are made in base plate wax, plaster of Paris, zinc oxide-eugenol paste or cold-cure acrylic resin.
* **Graphic record adjustment:** records of the extreme border positions; these articulators accurately reproduce the border movements. The facebow and jaw-writing apparatus (pantograph) can be attached to transfer the records.
* **Hinge axis location for adjusting articulators:** a **transographic record** can be used to record the accurate location of the hinge axis in the articulator."""
            },
            {
                "title": "6. Classification by Instrument Function (Michigan Workshop, 1972)",
                "content": """Proposed at the International Prosthodontic Workshop on complete denture occlusion, **University of Michigan, 1972**. Based on **instrument capability, intent, registration procedure and registration acceptance**. Now the most widely followed classification and given in GPT8 *(TPR p524-541; TP2 p176-177)*.

### Class I (nonadjustable)
> **Class I:** "A simple holding instrument capable of accepting a single static registration; vertical motion is possible." *(TPR p525)*

* Only opening and closing; no eccentric motion. TP2: used where a tentative jaw relation is done.
* **Slab articulator:** the first to be conceptualized; plaster indices extended from the back of the casts and keyed to each other. A model poured from a triple tray impression is also a slab articulator.
* **Hinge articulator:** designed by **J.B. Gariot, 1805**; a simple hinge with a posterior screw against the upper member as vertical stop.
* **Barn door hinge:** hinge type with a vertical stop.

### Class II (nonadjustable)
> **Class II:** "An instrument that permits horizontal as well as vertical motion but does not orient the motion to the temporomandibular joints." *(TPR p528)*

* Protrusive and lateral motion possible but not adjustable to the patient. **Cannot accept a facebow transfer.**

| Subclass | Basis of eccentric motion | Examples |
| :--- | :--- | :--- |
| **II A** | Average values | **Grittman** (1899; condylar path 15 deg, from measurements of many patients); **Gysi simplex** (1914; condylar path 30 deg, incisal guidance fixed at 60 deg); mean value articulator |
| **II B** | Arbitrary theories of motion | Monson's maxillomandibular instrument (spherical), Bonwill (equilateral triangle), Hall (conical) |
| **II C** | Engraved records obtained from the patient | **House articulator** (M.M. House, 1927), adjusted by a CR record from the Needle-House method |

### Class III (semi-adjustable)
> **Class III:** "An instrument that simulates condylar pathways by using averages or mechanical equivalents for all or part of the motion; these instruments allow for orientation of the casts relative to the joints and may be arcon or nonarcon instruments." *(TPR p536)*

* Only part of the patient's condylar movement can be simulated. **Accept a facebow transfer.** The arcon and nonarcon division originated from this class.

| Subclass | Records accepted | Examples |
| :--- | :--- | :--- |
| **III A** | Protrusive record only; lateral inclination from the Hanau formula **L = H/8 + 12** | Hanau Model H and H2, Dentatus, Bergstrom |
| **III B** | Protrusive and some lateral records | TPR: Hanau Kinoscope, Ney, Panadent. TP2: Panadent, Trubite, Teledyne Hanau University series |

### Class IV (fully adjustable)
> **Class IV:** "An instrument that will accept three-dimensional dynamic registrations; these instruments allow for orientation of the casts to the temporomandibular joints and simulation of mandibular movements." *(TPR p536)*

* Simulate all of the patient's mandibular movements; accept a facebow. All are **arcon** with **adjustable intercondylar distance** (TPR).

| Subclass | How the condylar path is obtained | Example |
| :--- | :--- | :--- |
| **IV A** | Engraved by the patient: **stereographic recording**. TP2: this path cannot be modified | **TMJ articulator** (Kenneth Swanson, **1965**): studs engrave autopolymerizing resin intraorally, as in the Needle-House technique; the record is placed on the articulator and used to mould its condylar fossa |
| **IV B** | Three-dimensional tracings: **pantographic recording**. TP2: allows angulation and customization of the condylar path | Pantograph-programmed instruments (TPR); Stuart instrument gnathoscope (TP2) |

**Pantographic tracing (pantogram):** like a gothic arch tracing but in **all three planes**, so **six styli and tracing tables** are attached by facebows and clutches to the maxilla and mandible. The tracings are transferred to the articulator, which is adjusted until it follows them. Electronic pantographs are now available *(TPR p538-540)*."""
            },
            {
                "title": "7. Errors Linked to the Articulator: Cause, Effect & Prevention",
                "content": """Compiled from the limitations and maintenance notes *(TPR p522; TP2 p174, p189)*.

| Cause | Effect | Prevention |
| :--- | :--- | :--- |
| Tooling error, metal fatigue, wear | Discrepancies in occlusion | Maintain the instrument; lubricate moving parts periodically without leaving excess oil |
| Wrong jaw relation record | Built into the denture occlusion; the articulator gives no warning | Verify the records before mounting |
| Theory-based instrument (Class II B) | Patient's variation from the theory is ignored | Use an instrument that accepts patient records |
| Class I or II instrument used for balanced occlusion | No facebow, no adjustment to the patient's eccentric movements | Use a semi-adjustable articulator |
| Corrosion | Rust, sticking parts | Wipe dry; do not store in a closed chamber for at least an hour after articulation |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Articulation vs occlusion:** dynamic versus static.
* **Michigan 1972:** I simple holder; II no facebow (A average, B theory, C engraving); III facebow, part of motion (A protrusive only, B protrusive and lateral); IV full 3D (A stereographic, B pantographic).
* **Dates:** Gariot hinge 1805; Grittman 1899; Gysi simplex 1914; Hall 1915; House 1927; Bergstrom Arcon 1950; Swanson TMJ 1965; Michigan workshop 1972.
* **Angles:** Grittman 15 deg; Gysi simplex 30 deg condylar and 60 deg incisal; Hall 45 deg.
* **Inches:** Bonwill triangle 4; Monson sphere diameter 8 (radius 4); Hall cone 8.
* **Arcon:** condyle on the lower member, as in the patient.
* **Dentatus** is nonarcon, Class III A; **Hanau Wide Vue** is arcon."""
            },
            {
                "title": "9. Must-Draw Diagram: Arcon vs Nonarcon & Bonwill Triangle",
                "content": """Draw two side views of an articulator: in the arcon, the condylar ball sits on the lower member and the slot is in the upper member; in the nonarcon the ball is on the upper member and the slot on the lower. Label upper member, lower member, incisal pin, incisal table, condylar element and condylar guidance. Beside them draw the Bonwill equilateral triangle, 4 inches a side, joining both condyles and the incisal point. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Arcon vs Nonarcon",
                "headers": ["Feature", "Arcon", "Nonarcon"],
                "rows": [
                    ["Condylar element", "Lower member", "Upper member"],
                    ["Condylar guidance", "Upper member", "Lower member"],
                    ["Resembles TMJ", "Yes", "Reverse"],
                    ["Examples", "Hanau Wide Vue, Whip-Mix, Bergstrom", "Hanau H, Dentatus, Gysi"]
                ]
            },
            {
                "title": "Nonadjustable vs Semi-adjustable vs Fully Adjustable",
                "headers": ["Feature", "Nonadjustable", "Semi-adjustable", "Fully adjustable"],
                "rows": [
                    ["Michigan class", "I and II", "III", "IV"],
                    ["Facebow", "Not accepted", "Accepted", "Accepted"],
                    ["Records", "Single static record", "Protrusive, some lateral", "3D dynamic: stereographic, pantographic"],
                    ["Condylar path", "None or average", "Partly from patient", "Fully from patient"]
                ]
            }
        ],
        "must_draw": "Side views of an arcon articulator (condylar element on the lower member, guidance on the upper) and a nonarcon articulator (reverse), with incisal pin and table labelled, plus the Bonwill equilateral triangle of 4 inches a side.",
        "viva_questions": [
            "Define an articulator (GPT8). (Answer: A mechanical device which represents the temporomandibular joints and the jaw members to which maxillary and mandibular casts may be attached to simulate jaw movements [TPR p520].)",
            "Differentiate articulation and occlusion. (Answer: Articulation is a dynamic relationship of the teeth; occlusion is a static one [TPR p519].)",
            "What decides the choice of articulator in complete dentures? (Answer: The type of occlusion planned [TPR p519].)",
            "Name the minimal requirement that acts as the anterior vertical stop. (Answer: The incisal pin [TPR p522].)",
            "What is the main advantage of an articulator in refining occlusion? (Answer: It removes the effect of shifting denture bases and resilient supporting tissues [TPR p521].)",
            "Can an articulator correct a wrong jaw relation record? (Answer: No, the error is reproduced in the denture occlusion [TPR p522; TP2 p174].)",
            "What does the word arcon mean and who coined it? (Answer: Articulator plus condyle; Bergstrom, 1950 [TPR p524].)",
            "Where is the condylar element in an arcon articulator? (Answer: On the lower member, with the guidance on the upper member [TPR p524; TP2 p177].)",
            "Name two nonarcon articulators. (Answer: Hanau H series and Dentatus; also Gysi [TP2 p178].)",
            "What is the Bonwill triangle? (Answer: An equilateral triangle of 4 inches a side between the two condyles and the incisal point [TPR p529].)",
            "State Monson's spherical theory. (Answer: Cusps and incisal edges conform to a segment of a sphere 8 inches in diameter with its centre in the region of the glabella [TPR p529].)",
            "State Hall's conical theory. (Answer: Lower teeth move over the upper as over a cone, at 45 deg to its central axis, which is tipped 45 deg to the occlusal plane; 1915 [TPR p533].)",
            "On which four criteria is the Michigan classification based? (Answer: Instrument capability, intent, registration procedure and registration acceptance [TPR p524].)",
            "Which class permits eccentric motion but does not accept a facebow? (Answer: Class II [TPR p528].)",
            "Differentiate Class IIIA and IIIB. (Answer: IIIA accepts only a protrusive record, lateral inclination from L = H/8 + 12; IIIB accepts protrusive and some lateral records [TPR p536].)",
            "Differentiate Class IVA and IVB. (Answer: IVA uses stereographic engraving, for example the TMJ articulator; IVB uses pantographic tracings [TPR p537-538].)",
            "How many styli does a pantograph use? (Answer: Six styli and tracing tables, for three planes [TPR p538].)",
            "Who designed the hinge articulator and when? (Answer: J.B. Gariot, 1805 [TPR p526].)"
        ]
    },
    {
        "id": "cd_ch07_mounting_programming",
        "title": "Articulation: Mean Value & Semi-adjustable Articulators, Mounting of Casts & Programming",
        "badge": "15-Mark Essay Model",
        "category": "Complete Dentures: Articulation",
        "reading_time": "14 min read",
        "key_points": [
            "Articulation as a procedure: attaching the maxillary and mandibular casts to the articulator in their recorded jaw relation (TP2 p186).",
            "Mean value articulator: Class II, nonadjustable, also called the three-point articulator; condylar shafts 110 mm apart, condylar slots at 30 deg, incisal table 5 deg on all sides (TPR p541-542).",
            "On the mean value articulator the maxillary and mandibular casts are mounted with a tentative centric record, using the occlusal plane (thread line) as the guide (TPR p545, p563).",
            "Dentatus: Class IIIA nonarcon semi-adjustable articulator with a fixed intercondylar distance of 110 mm (TPR p549-551). Hanau Wide Vue: semi-adjustable arcon articulator (TP2 p181).",
            "Zeroing: TPR HCI 40 deg and LCI 20 deg (Dentatus); TP2 condylar track 30 deg and Bennett angle 30 deg (Hanau Wide Vue); incisal table at zero (TPR p554; TP2 p186).",
            "Order on a semi-adjustable articulator: facebow mounting of the maxillary cast, tentative centric mounting of the mandibular cast, tracers, centric record and rearticulation, protrusive record for HCI, lateral records or Hanau formula for LCI (TPR p563-564).",
            "The right lateral record sets the left condylar guidance and vice versa (TPR p562).",
            "Incisal guidance is set only after the anterior try-in (TP2 p184)."
        ],
        "clinical_pearl": "When the protrusive record is first placed between the rims it will not seat, and that is expected: the articulator is still set at its zero angles. Loosen the condylar locknuts and swing the upper member until the rims seat fully, the incisal pin touches the table and the stylus meets its protrusive point. The angle you then read is the patient's horizontal condylar guidance.",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Terminology",
                "content": """**From the textbook's question bank** (TPR p3144; not a past university paper):

* **Long Essay:** List the steps in the procedure for mounting upper and lower casts on mean value articulator.
* **Short Notes:** Semi-adjustable articulators; Average movement articulators; Three point articulator.

### Likely Questions (Predicted -- No Past University Papers in Workspace)
* **Long Essay (15 Marks):** Describe the parts of a semi-adjustable articulator and the procedure of mounting casts and setting the condylar guidances on it.
* **Short Notes (5 Marks each):** (a) Mean value articulator; (b) Zeroing of the articulator; (c) Setting the horizontal condylar guidance; (d) Incisal guide table and its programming.
* **Brief Answers (2 Marks each):** (1) What is the intercondylar distance of a mean value articulator? (2) What is the midincisal pin for? (3) Why is the incisal pin of the Dentatus curved? (4) Define incisal guide table; (5) What is a centric stop?

### Verbatim Definition
> **Incisal guide table:** "That part of the articulator which maintains the incisal guide angle" - GPT. *(TP2 Reference, p180)*

**Articulation (procedure):** attaching the maxillary and mandibular casts to the articulator in their recorded jaw relation. The maxillary cast is articulated first, after the orientation relation, with a facebow; the mandibular cast follows, after the vertical and centric relations are recorded *(TP2 p186)*.

### Basic Structure of Any Articulator *(TP2 p178)*
* A **trianguloid** apparatus. **Upper member** = maxilla (triangular metal plate); **lower member** = mandible (L-shaped frame). They articulate around the **condylar guidance**, which represents the glenoid fossa.
* A **vertical rod (incisal pin)** separates the members in front and rests on the **incisal guide table** of the lower member."""
            },
            {
                "title": "2. Mean Value Articulator: Parts, Dimensions & Significance",
                "content": """Class II nonadjustable; also called the **three-point articulator**. Used when occlusal contacts are to be oriented in **centric occlusion only**. Opens and closes on a fixed horizontal axis, with a fixed incisal table and condylar path. Built from the average distance between the incisal and condylar guidance of the population *(TPR p541-545; TP2 p179-180)*. TP2 classes it as **nonarcon** (condylar guidance on the lower member) and says it does not accept a facebow transfer.

| Part | What it is | Significance |
| :--- | :--- | :--- |
| **Upper member** | Triangular frame, base posterior, with a hole at the apex for the vertical rod, locked by a thumbscrew | Carries the maxillary cast and the two condylar elements |
| **Lower member** | L-shaped; triangular horizontal arm and rectangular vertical arm | Carries the mandibular cast, incisal table and condylar slots |
| **Condylar shafts** | Placed **110 mm** apart | Represent the condyles |
| **Condylar slots (tracks)** | Inclined at **30 deg** with a **spring** | Represent the glenoid fossa; the spring holds the shafts in the posterior-most position, centric relation, when no movement is made |
| **Incisal pin (vertical rod)** | Pointed rod resting on the centre of the incisal table | Anterior vertical stop; keeps the members a fixed distance apart. Its flat top must be flush with the upper member (TP2) |
| **Incisal table** | TPR: uniform **5 deg** on all sides. TP2: a very short cylinder with a concave top, sloped to the average incisal guide angle | Gives a fixed, noncustomizable incisal guidance |
| **Midincisal pin** (TP2: incisal guide pin) | Thin horizontal pin at the middle of the incisal pin | Anterior reference point: orients the maxillary anterior teeth to the midline and occlusal plane; the incisal edge at the midline of the rim touches its tip |
| **Vertical supporting arms** | One on either side | Hold the members together |
| **Horizontal arms or bar** | Two additional horizontal arms on the supporting arms | One is an orientation guide and the other gives support; the plane of occlusion should coincide with the horizontal bar (TP2) |

**Note (TP2 p180):** the incisal guidance of the arranged teeth should coincide with that of the articulator to avoid interference in protrusion."""
            },
            {
                "title": "3. Articulation on a Mean Value Articulator: Step by Step",
                "content": """*(TPR p545-548)*

1. Place the occlusal rims, sealed together with the centric record, on their casts.
2. Suspend a **thread** around the articulator, running in front across the **midincisal pin** and behind to where the posterior horizontal pin meets the vertical rod. This thread line must coincide with the **occlusal plane**.
3. Stabilize **three wax blocks** on the lower member: one anterior, two posterior.
4. Place the rims with casts on the wax blocks. Add or remove wax until the occlusal plane coincides with the thread and the incisal pin meets the incisal table. The tip of the pin is oriented to the midline at the junction of the rims.
5. Swing the upper member open, place plaster on the maxillary cast and close gently until the incisal pin touches the table. Remove the excess.
6. When set, **reverse** the articulator, swing the lower member open and remove the wax blocks.
7. Fill the space between the lower cast and lower member with plaster; remove the excess and finish.
8. Clean the articulator; open it only when the plaster has set."""
            },
            {
                "title": "4. Semi-adjustable Articulator I: Dentatus (TPR Reference)",
                "content": """Used when **balanced occlusion in eccentric movement** is desired. Examples: Hanau Wide Vue, Dentatus ARH and ARL. The Dentatus is **Class III A, nonarcon** *(TPR p548-553)*.

**Seventeen labelled parts (TPR p550):** 1 support rod for the upper member; 2 lock screw for the incisal pin; 3 curved calibrated incisal pin; 4 midincisal groove; 5 detachable incisal table; 6 infraorbital plane indicator; 7 upper member; 8 locknut for HCI and 8A locknut for the condylar sphere; 9 condylar track or path; 10 condylar sphere; 11 condylar assembly; 12 calibration for horizontal condylar inclination (HCI); 13 condylar post; 14 lower member; 15 locknut for lateral condylar inclination (LCI); 16 screw for moving the condylar sphere; 17 calibration for LCI.

### Features and Why They Matter *(p551-553)*

| Feature | Significance |
| :--- | :--- |
| Fixed intercondylar distance, **110 mm** | Not adjustable to the patient |
| Adjustable HCI | Condylar assembly is moved **up and down**; set from the protrusive record |
| Adjustable LCI | Condylar assembly is moved **right and left**; set from lateral records or the Hanau formula |
| Adjustable incisal table | Can also be customized to the patient's jaw movements |
| **Curved, calibrated incisal pin** | The curve compensates the **arc of closure** in dentate individuals and helps in post-processing adjustment of complete dentures |

### Zeroing the Articulator *(p553-554)*
Sets the condylar elements and incisal table at recommended positions so that movable parts do not rotate and cause mounting errors. Positions depend on the manufacturer:

1. HCI at **40 deg**; tighten locknuts 8 and 8A.
2. LCI at **20 deg**; tighten locknut 15.
3. Incisal pin aligned to the midline calibration of the incisal table.
4. Incisal guide table at **zero**; tighten the thumb nut."""
            },
            {
                "title": "5. Semi-adjustable Articulator II: Hanau Wide Vue (TP2 Reference)",
                "content": """Semi-adjustable **arcon** articulator, one of the most commonly used. Accepts a facebow and is capable of hinge and lateral movements *(TP2 p181-185)*.

| Part | What it is | Significance |
| :--- | :--- | :--- |
| **Upper member** | T-shaped: vertical arm runs anteroposteriorly, horizontal arm transversely | Holds the incisal pin in front and the condylar guidance on the transverse arm; dowels underneath attach the mounting ring |
| **Orbital indicator** | Curved metal shaft near the dowels, locked by a thumbscrew | **Anterior reference point**; the orbital pointer of the facebow must contact it |
| **Lower member** | L-shaped; rectangular metal strap in front, with vertical arms sloping outward | The slope gives a good lingual view; a dowel takes the mounting ring and pivot |
| **Pivot (cast support)** | Stand on the lower member | Stops the upper rim being pushed down when the plaster-loaded upper member is closed |
| **Roll pin (auditory pin)** | Small fixed pin on the outer surface of the vertical arm | **Posterior reference point**; receives the facebow earpiece |
| **Condylar shaft** | Freely rotating cylinder on the inner surface, **12-13 mm anterior to the roll pin** | Carries the condylar element |
| **Condylar element** | Metal ball on the end of the shaft | Represents the mandibular condyle; being on the lower member makes the instrument arcon |
| **Condylar guidance** | Circular structure on the upper member with a central slot (condylar track) | Represents the glenoid fossa. Rotated for the horizontal inclination, and around the vertical axis for the Bennett angle |
| **Centric stop** | Posterior end of the condylar track | The condylar element must touch it during articulation |
| **Incisal guide table** | Small rectangular metal strip on a platform, with a locknut below and **two lateral wings** raised by elevating screws | Slope adjustable anteroposteriorly (protrusive guidance); the wings set lateral guidance. Flat during articulation |
| **Incisal pin** | Double ended: a chisel-like **flat end** (usual) and a **pointed end** (when more customization is needed, as in fully adjustable instruments) | The close-set markings: upper member goes at the **darkest marking**. The two wide-set markings act as the anterior reference point when there is no facebow transfer |

**Closed versus open condylar track:** closed is a complete circle; open is U-shaped and lets the upper member be removed and reattached easily *(TP2 p182-183)*.

### Zeroing *(TP2 p186)*
* Movable surfaces move freely.
* Incisal pin tight at the darkest marking and at the zero point of the table; lateral wings at zero.
* Condylar track at **30 deg** (or the value measured with a pantograph); Bennett angle also **30 deg** on this articulator."""
            },
            {
                "title": "6. Mounting the Casts on a Semi-adjustable Articulator",
                "content": """### Maxillary Cast *(TP2 p186-188; TPR p554)*
1. Zero the articulator.
2. Attach the facebow **earpiece to the roll pin**: transfers the posterior reference point.
3. Bring the **orbital pointer into contact with the orbital indicator**: transfers the anterior reference point.
4. Stabilize with a facebow support, and a pivot stand under the rim to prevent vertical displacement.
5. Open the upper member completely so it does not interfere with placing the cast.
6. Soak the cast in **slurry water for at least 5 minutes** for better adhesion to the plaster. Apply separating medium if the cast is indexed for remounting.
7. Seat the cast in the record base; place a relatively thick mix of dental plaster on it, close the upper member and contour.

**Verify (TPR p554):** incisal pin contacts the midpoint of the table; readings on both condylar rods are equal; midpoints of the wax rim and fork and the incisal pin are in a straight line.

### Mandibular Cast *(TPR p554-556; TP2 p188)*
1. First mount with the **tentative** centric record (nick and notch). Fix the gothic arch tracers to the rims, make the tracing and a plaster record of **true centric**.
2. **Disarticulate** the mandibular cast and **rearticulate** it with the true centric record.
3. Assemble casts, rims and tracers with the centric record; there must be **no gap** between the rims and the record. A rubber band may hold the assembly.
4. **Invert** the articulator so the upper member faces the table.
5. Place the assembly and the mandibular cast (soaked in slurry water, TP2); close the lower member to check there is room for plaster.
6. Apply a well-proportioned plaster mix to the base of the cast; close slowly until the **incisal pin contacts the table**. Hold with a rubber band.
7. When set, trim and finish."""
            },
            {
                "title": "7. Programming: Horizontal, Lateral & Incisal Guidance",
                "content": """### Horizontal Condylar Guidance (HCI) *(TPR p560-562)*
1. Place the **protrusive record** between the rims. It does not seat, and three things are seen:
   * notches in the rims do not match the elevations of the record;
   * the incisal pin does not touch the table;
   * the stylus of the tracer does not contact its plate.
2. Loosen the locknuts and adjust the upper member until the rims seat accurately, the pin touches the table and the stylus coincides with the protrusive point of the gothic arch tracing.
3. Read the angle on the condylar assembly: this is the horizontal condylar guidance (20 deg in the textbook example).

### Lateral Condylar Guidance (LCI) *(TPR p562; TP2 p183)*
* **Class III B:** two lateral records. The **right lateral record sets the left** assembly and vice versa.
* **Class III A:** Hanau formula **L = H/8 + 12**, where H is the horizontal guidance angle. With H = 20 deg, L = 14.5 deg (worked example added here, not in the textbook).

### Incisal Guidance on the Hanau Wide Vue *(TP2 p184-185)*
Set **only after the anterior try-in**, when overjet, overbite and aesthetics are acceptable.

1. **Protrusive:** patient moves the mandible forward until the incisors are edge to edge; anterior teeth are altered as needed for balanced occlusion. Repeat the movement on the articulator: the pin leaves the table. Rotate the incisal table until it touches the pin.
2. **Lateral:** patient moves to the right to an edge-to-edge canine relationship, up to the point of disocclusion elsewhere and not beyond. Repeat on the articulator, hold the upper member firm and raise the **lateral wing** until one edge of the pin rests on it.
3. Repeat for the other side.

Once both condylar angles are set, teeth arrangement can begin *(TPR p562)*. After articulation the anterior teeth are arranged, the aesthetic trial is completed and the incisal table is programmed from the arranged teeth according to phonetics and aesthetics *(TP2 p189)*."""
            },
            {
                "title": "8. Errors in Mounting & Care of the Articulator",
                "content": """Prevention points stated in the sources, arranged as cause and effect.

| Error | How it shows | Correction or prevention |
| :--- | :--- | :--- |
| Articulator not zeroed | Movable parts rotate during mounting | Set the recommended positions and tighten the locknuts (TPR p554) |
| Rim pushed down by the loaded upper member | Vertical displacement of the maxillary cast | Pivot or cast support (TP2 p182) |
| Gap between rim and centric record | Wrong centric mounting | Check the seating; secure with a rubber band (TPR p555) |
| Incisal pin not on the table when plaster sets | Vertical dimension altered | Close until the pin contacts the table (TPR p548, p556) |
| Dry cast | Poor adhesion to plaster | Slurry water for at least 5 minutes (TP2 p187) |
| Incisal guidance not matching the teeth | Interference in protrusion | Set the guidance after anterior try-in (TP2 p180, p184) |

### Maintenance *(TP2 p189)*
* Clean off excess plaster; lubricate moving parts periodically but leave no excess oil.
* Wipe dry after articulation to avoid rusting; do not store in a closed chamber for **at least an hour**, to prevent corrosion.
* Maintain the instrument to avoid errors that would produce occlusal discrepancies."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Mean value:** 110 mm, 30 deg condylar, 5 deg incisal table; three-point articulator; thread = occlusal plane; three wax blocks.
* **Zeroing:** TPR 40 and 20 deg; TP2 30 and 30 deg; incisal table zero.
* **Dentatus:** III A, nonarcon, curved pin, fixed 110 mm. **Hanau Wide Vue:** arcon, roll pin behind, orbital indicator in front.
* **Condylar shaft:** 12-13 mm in front of the roll pin.
* **HCI** from protrusive record; **LCI** from the opposite lateral record or L = H/8 + 12.
* **Incisal guidance** last, after anterior try-in: protrusive first, then lateral wings.
* **Mandibular cast:** mounted with the articulator inverted, twice (tentative, then true centric) when tracers are used."""
            },
            {
                "title": "10. Must-Draw Diagram: Mean Value Articulator & Mounting Flowchart",
                "content": """Draw a side view of the mean value articulator: upper member, lower member, condylar shaft in its 30 deg slot with spring, incisal pin on the 5 deg table, midincisal pin and the dotted occlusal plane (thread) line. Beside it draw the flowchart: **mean value** (both casts with the tentative centric record, occlusal plane as guide) and **semi-adjustable** (facebow, tentative centric, tracers, then centric record to rearticulate, protrusive record for HCI, lateral record for LCI). View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mean Value vs Semi-adjustable Articulator",
                "headers": ["Feature", "Mean value", "Semi-adjustable"],
                "rows": [
                    ["Michigan class", "II (A)", "III"],
                    ["Indication", "Centric balance only", "Eccentric balance"],
                    ["Facebow", "Not accepted", "Accepted"],
                    ["Condylar path", "Fixed, 30 deg", "Set from protrusive and lateral records"],
                    ["Incisal table", "Fixed, 5 deg", "Adjustable"],
                    ["Mounting guide", "Occlusal plane (thread)", "Facebow transfer"]
                ]
            },
            {
                "title": "Dentatus vs Hanau Wide Vue",
                "headers": ["Feature", "Dentatus (TPR)", "Hanau Wide Vue (TP2)"],
                "rows": [
                    ["Design", "Nonarcon, Class IIIA", "Arcon, semi-adjustable"],
                    ["Zero settings", "HCI 40, LCI 20 deg", "Track 30, Bennett 30 deg"],
                    ["Incisal pin", "Curved, calibrated", "Double ended, flat and pointed"],
                    ["Anterior reference", "Infraorbital plane indicator", "Orbital indicator"]
                ]
            }
        ],
        "must_draw": "Side view of a mean value articulator (110 mm intercondylar distance, 30 deg condylar slot with spring, 5 deg incisal table, incisal pin, midincisal pin, occlusal plane thread) with a flowchart comparing mounting on mean value and semi-adjustable articulators.",
        "viva_questions": [
            "When is a mean value articulator used? (Answer: When occlusal contacts are to be oriented in centric occlusion only [TPR p541].)",
            "What is another name for the mean value articulator? (Answer: Three-point articulator [TPR p541].)",
            "Give the fixed values of the mean value articulator. (Answer: Condylar shafts 110 mm apart, condylar slot 30 deg, incisal table 5 deg on all sides [TPR p542].)",
            "What does the spring in the condylar slot do? (Answer: Holds the condylar element in its posterior-most position, centric relation, when no movement is made [TP2 p180].)",
            "What is the function of the midincisal pin? (Answer: Orients the maxillary anterior teeth to the midline and the occlusal plane [TPR p542].)",
            "What does the thread represent during mean value articulation? (Answer: The occlusal plane [TPR p545].)",
            "What class and design is the Dentatus articulator? (Answer: Class IIIA, nonarcon, semi-adjustable [TPR p549].)",
            "Why is the incisal pin of the Dentatus curved? (Answer: To compensate the arc of closure in dentate individuals and for post-processing adjustment of complete dentures [TPR p551].)",
            "What is zeroing of the articulator? (Answer: Setting the controls at recommended positions before mounting so that parts do not rotate and cause errors; HCI 40, LCI 20 deg and incisal table zero in TPR [p554]; 30 and 30 deg in TP2 [p186].)",
            "Name the anterior and posterior reference points of the Hanau Wide Vue. (Answer: Orbital indicator in front and roll pin (auditory pin) behind [TP2 p181-182].)",
            "What three signs show that the condylar inclination is not yet set to the protrusive record? (Answer: Notches do not match the record, the incisal pin is off the table and the stylus does not touch its plate [TPR p560].)",
            "Which condylar guidance does the right lateral record set? (Answer: The left [TPR p562].)",
            "How is the lateral condylar inclination found on a Class IIIA articulator? (Answer: Hanau formula L = H/8 + 12 [TPR p562].)",
            "When is the incisal guidance set? (Answer: Only after the anterior try-in [TP2 p184].)",
            "What is the centric stop? (Answer: The posterior end of the condylar track, which the condylar element must contact during articulation [TP2 p183].)",
            "Why is the cast soaked in slurry water? (Answer: For better adhesion to the mounting plaster; at least 5 minutes [TP2 p187].)",
            "Why is the mandibular cast rearticulated? (Answer: It is first mounted with a tentative centric record; the gothic arch tracing then gives the true centric record [TPR p555].)"
        ]
    }
]
