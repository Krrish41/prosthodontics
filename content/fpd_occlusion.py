# -*- coding: utf-8 -*-
"""
Prosthodontics: Section 3: Fixed Partial Dentures
Chapter 34: Occlusion
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 34, PDF pages 1875-1915
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 27, PDF pages 548-568

Batch F2 Scope, Chapter 34 (6 Essay Topics):

1. Mandibular Movements & Occlusal Contacts (TPR p1878-1897; TP2 p548, p550)
2. TMJ, Determinants & Occlusal Morphology (TPR p1879, p1897-1902; TP2 p548-551, p554)
3. Concepts of Occlusion (TPR p1903-1907; TP2 p551-553)
4. Interferences & Pathogenic Occlusion (TPR p1908-1915; TP2 p553-554)
5. Kinematic Facebow, Pantograph & Full Mouth Rehabilitation (TP2 p554-561)
6. Remounting & Selective Grinding Against an FPD (TP2 p561-568)
"""

CHAPTERS = [
    {
        "id": "fpd_ch34_mandibular_movements_contacts",
        "title": "FPD Occlusion I: Mandibular Movements & Occlusal Contacts in Natural Dentition",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Occlusion",
        "reading_time": "15 min read",
        "key_points": [
            "Occlusion is static contact; articulation is static and dynamic contact during function (TPR p1878).",
            "In natural teeth, maximal intercuspation need not coincide with centric relation (TPR p1880).",
            "Two basic movements: rotation and translation (TPR p1882; TP2 p550).",
            "Pure rotation lasts up to 12 mm of incisor opening in TPR (p1882), and about 20-22 mm in TP2 (p550).",
            "Protrusion: only the anterior teeth should touch (TPR p1885-1886).",
            "Working side: laterotrusive contacts. Nonworking side: normally no contact (TPR p1887-1888).",
            "Canine-guided: canine alone. Group function: several posterior teeth on the working side (TPR p1888-1889).",
            "Envelope of motion was described by Posselt; the teeth guide only its upper part (TPR p1891-1893).",
            "Commonest parafunctions are bruxism and clenching (TPR p1896)."
        ],
        "clinical_pearl": "Name each contact by the way the lower jaw travels: protrusive forwards, laterotrusive outwards on the working side, mediotrusive inwards on the nonworking side. The last one should not exist.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3163; not a past university paper):

* **Essay:** Discuss in detail mandibular movements and occlusal contact in natural dentition.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Envelope of motion; Laterotrusive contacts; Bruxism; Protrusive contacts.
* **Brief Answers (2 Marks each):** (1) Define centric occlusion; (2) Occlusion versus articulation; (3) What is mandibular side shift? (4) Mediotrusive contact; (5) Bruxism versus clenching."""
            },
            {
                "title": "2. Definitions",
                "content": """> **Occlusion:** "The static relationship between the incising or masticating surfaces of the maxillary or mandibular teeth or tooth analogues (GPT8)." *(TPR Reference, p1878)*

> **Articulation:** "The static and dynamic contact relationship between the occlusal surfaces of the teeth during function (GPT8)." *(TPR Reference, p1878)*

> **Centric relation (CR):** "The maxillomandibular relationship in which the condyles articulate with the thinnest avascular portion of their respective discs with the complex in the anterior-superior position against the slopes of the articular eminences. This position is independent of tooth contact. This position is clinically discernible when the mandible is directed superior and anteriorly. It is restricted to a purely rotary movement about the transverse horizontal axis (GPT8)." *(TPR Reference, p1880)*

> **Maximal intercuspal position (MI):** "The complete intercuspation of the opposing teeth independent of condylar position, sometimes referred to as the best fit of the teeth regardless of the condylar position" - called also maximal intercuspation (GPT8). *(TPR Reference, p1880)*

> **Centric occlusion (CO):** "The occlusion of opposing teeth when the mandible is in centric relation. This may or may not coincide with the maximal intercuspal position (GPT8)." *(TPR Reference, p1880)*

> **Components of occlusion:** "The various elements that are involved in occlusion, such as the TM joints, the associated neuromusculature, the teeth, their contacting surfaces and investing tissues and or the denture supporting structures." *(TP2 Reference, p548)*

> **Eccentric occlusion:** "An occlusion other than centric occlusion." *(TP2 Reference, p548)*

> **Occlusion plane:** "The average plane established by the incisal and occlusal surfaces of the teeth." *(TP2 Reference, p548)*

TP2 *(p548)* gives occlusion, centric occlusion and maximum intercuspation in almost the same words. It adds that articulation takes place both in the **empty mouth** and during **chewing**."""
            },
            {
                "title": "3. Which Position for the Restoration?",
                "content": """| Situation | Position used *(TPR p1880-1881)* |
| :--- | :--- |
| **Enough natural teeth** to guide the occlusion | Existing **maximal intercuspation** |
| **Too few occlusal contacts** | MI is made to **coincide with CR** |
| **Complete denture** | MI is given **at CR** |

**Normal occlusion (Angle Class I)** *(TP2 p548)*: the mesiobuccal cusp of the maxillary first molar lies in the mesiobuccal groove of the mandibular first molar. With 32 teeth there is an optimum of **138 occlusal contacts**. TP2 lists the related elements: functional and nonfunctional cusps, incisal and condylar guidance, imaginary planes and curves, interference in Bennett movement, and overjet, overbite and tripodization.

**A good occlusion** must not injure the supporting tissues, and spreads the load evenly over the arch *(TPR p1878)*. It serves **mastication, aesthetics, speech and support** of the orofacial structures, and prevents **TMJ dysfunction**. Study the existing scheme from the **intraoral examination, radiographs and mounted casts** *(TPR p1915)*."""
            },
            {
                "title": "4. Basic Movements & Planes",
                "content": """> **Rotation:** "The action or process of rotating on or as if on an axis or centre (GPT8)." *(TPR Reference, p1882)*

> **Translation:** "The motion of a body at any instant when all points within the body are moving at the same velocity and in the same direction." *(TPR Reference, p1882)*

| Plane *(TP2 p550)* | Axis | Movement |
| :--- | :--- | :--- |
| **Sagittal** | Horizontal **terminal hinge axis**, through both condyles | Opening: rotation, then translation |
| **Horizontal** | **Vertical** | Lateral movement: rotation about the working condyle; traced by the **Gothic arch** |
| **Frontal** | **Sagittal** | Lateral movement: working condyle rotates; the other moves **down and medially** |

**Factors affecting movement** *(TP2 p550-551)*: TMJ, teeth, neuromuscular coordination, hinge axis, and attached muscles and ligaments."""
            },
            {
                "title": "5. Opening, Protrusion & Retrusion with Contacts",
                "content": """### Opening *(TPR p1882-1884)*

* First only **rotation**, up to **12 mm** between the incisors; TP2 *(p550)* gives **20-22 mm**.
* Then **forward translation** to maximal opening.

### Protrusion *(TPR p1884-1886)*

The mandible slides **down and forward** until the anterior teeth meet edge to edge.

| Teeth | Contact |
| :--- | :--- |
| **Anterior** (normal) | Incisal and labial edges of the lower incisors against the **lingual fossae and incisal edges** of the upper incisors. These are the **guiding inclines** |
| **Posterior** | Distal inclines of the **maxillary lingual cusps** against mesial inclines of the opposing fossae and marginal ridges; or mesial inclines of the **mandibular buccal cusps** against distal inclines of the opposing fossae |

Posterior contacts are **pathological** if the anterior teeth are in a normal Class I relation *(TPR p1886)*.

### Retrusion *(TPR p1886)*

* Backward from the intercuspal position. Very **small**, because ligaments limit it.
* Contacts lie on the **reverse inclines** of the protrusive contacts. Of little clinical importance."""
            },
            {
                "title": "6. Lateral Excursion with Contacts",
                "content": """| Side | Condyle *(TPR p1886-1887)* | Tooth contact *(TPR p1887-1888)* |
| :--- | :--- | :--- |
| **Working** (side to which the mandible moves) | Rotates about the vertical and sagittal axes, with slight **lateral and backward** shift: **Bennett movement or mandibular side shift** | **Laterotrusive** (working) contact |
| **Nonworking** (balancing) | Moves **down, forward and medially** | **Mediotrusive** contact: normally **none**. If present, an **interference** |

**Laterotrusive contacts** occur on two areas *(TPR p1887)*:

1. **Inner** inclines of the **maxillary buccal** cusps with **outer** inclines of the **mandibular buccal** cusps.
2. **Outer** inclines of the **maxillary lingual** cusps with **inner** inclines of the **mandibular lingual** cusps.

**Mediotrusive contacts**, if they occur *(TPR p1888)*: **inner** inclines of the **mandibular buccal** cusps with the buccal inclines of the **maxillary palatal** cusps.

**Canines** *(TPR p1888)*: labial surface and incisal edge of the lower canine against the lingual fossa and incisal edge of the upper canine.

| Scheme *(TPR p1888-1889)* | Contact in lateral movement |
| :--- | :--- |
| **Canine-guided** | Only the **palatal slope of the canine**; all other teeth separate |
| **Group function** | **Several posterior teeth** on the working side; nonworking side separate. Follows **wear of the canines**, so it is common in older people |"""
            },
            {
                "title": "7. Border & Functional Movements",
                "content": """> **Envelope of motion:** "The three-dimensional space circumscribed by mandibular border movements within which all unstrained mandibular movement occurs (GPT8)." *(TPR Reference, p1891)*

* **Border movements** are the extremes, limited by **anatomic structures and teeth**. **Posselt** described them *(both)*.
* **Sagittal tracing at the lower incisor** *(TPR p1891)*: contact in CR, then maximal protrusion, then maximal opening, then back to CR.
* The lateral borders are best seen in the **horizontal plane** *(TPR p1893)*.
* The **teeth guide only the upper part**. The **TMJ and muscles** guide the rest *(TPR p1893)*.
* **Significance:** a faulty contact, natural or from a restoration, **deflects** the mandible, disturbs smooth condylar function and may cause **TMJ dysfunction** *(TPR p1893)*.

**Functional movements** *(TPR p1893-1896)*: chewing, swallowing, speaking and yawning, all **within the borders**. The chewing cycle is **tear-drop** shaped. The **occlusal plane, occlusal guidance and tooth form** influence it. An interference makes it irregular. Dental occlusion must also not disturb **speech**.

The tracings are detailed in the Chapter 6 topic on border movements."""
            },
            {
                "title": "8. Parafunctional Movements",
                "content": """> **Parafunctional movements:** "These are sustained movements of the mandible that occur other than normal, manifested by long periods of increased muscle activity. They are almost impossible for the patient to control." *(TPR p1896)*

> **Bruxism:** "An oral habit consisting of involuntary rhythmic or spasmodic nonfunctional gnashing, grinding, or clenching of teeth, in other than chewing movements of the mandible, which may lead to occlusal trauma" - called also tooth grinding, occlusal neurosis (GPT8). *(TPR Reference, p1896)*

> **Clenching:** "The pressing and clamping of the jaws and teeth together frequently associated with acute nervous tension or physical effort (GPT8)." *(TPR Reference, p1897)*

| Point *(TPR p1897)* | Bruxism | Clenching |
| :--- | :--- | :--- |
| **Cause** | **Emotional stress and occlusal interference**; day, night or both | Nervous tension or effort; occlusal disorder **may not** be a cause |
| **Teeth** | **Extensive wear**: anterior first, then posterior | Little damage except **abfractions** |
| **Muscles** | Pain in the joint and muscles | Muscle pain is common |
| **Periodontium** | **Widened ligament space**, mobile posterior teeth | Damage to the periodontium |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Static** = occlusion. **Function** = articulation.
* **12 mm** TPR, **20-22 mm** TP2.
* **Working:** laterotrusive. **Nonworking:** mediotrusive, an interference.
* **Young canine:** canine guidance. **Worn canine:** group function.
* **Posselt:** envelope. **Bennett:** side shift.
* **138** contacts in 32 teeth."""
            },
            {
                "title": "10. Must-Draw Diagram: Lateral Contacts",
                "content": """Draw opposing molars on the working and nonworking sides in frontal section, and mark the laterotrusive and mediotrusive contact areas. Add a sagittal envelope of motion with the chewing cycle inside. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Centric Relation vs Centric Occlusion vs Maximal Intercuspation (TPR p1880)",
                "headers": ["Point", "Centric relation", "Centric occlusion", "Maximal intercuspation"],
                "rows": [
                    ["Relation between", "Condyle, disc and eminence", "Teeth, with the mandible in CR", "Teeth, in their best fit"],
                    ["Tooth contact", "Not needed", "Needed", "Needed"],
                    ["Condylar position", "Defines it", "CR", "Any"]
                ]
            },
            {
                "title": "Laterotrusive vs Mediotrusive Contact (TPR p1887-1888)",
                "headers": ["Point", "Laterotrusive", "Mediotrusive"],
                "rows": [
                    ["Side", "Working", "Nonworking"],
                    ["Normal?", "Yes", "No, it is an interference"],
                    ["Cusps", "Buccal with buccal; lingual with lingual", "Maxillary palatal with mandibular buccal"]
                ]
            }
        ],
        "must_draw": "Working and nonworking side molars in frontal section with contact areas, and Posselt's sagittal envelope with the tear-drop chewing cycle.",
        "viva_questions": [
            "Define occlusion. (Answer: The static relationship between the incising or masticating surfaces of the maxillary or mandibular teeth or tooth analogues, GPT8 [TPR p1878].)",
            "How does articulation differ? (Answer: It is the static and dynamic contact relationship during function [TPR p1878].)",
            "Define centric occlusion. (Answer: The occlusion of opposing teeth when the mandible is in centric relation [TPR p1880].)",
            "Must maximal intercuspation coincide with centric relation in natural teeth? (Answer: No [TPR p1880].)",
            "When is it made to coincide for an FPD? (Answer: When there are too few occlusal contacts to guide the occlusion [TPR p1880].)",
            "What are the two basic mandibular movements? (Answer: Rotation and translation [TPR p1882].)",
            "Up to what opening is there only rotation? (Answer: 12 mm [TPR p1882]; about 20-22 mm in TP2 [p550].)",
            "Which teeth touch in normal protrusion? (Answer: The anterior teeth only [TPR p1885].)",
            "What is Bennett movement? (Answer: Slight translation with rotation on the working side, or mandibular side shift [TPR p1886].)",
            "How does the nonworking condyle move? (Answer: Downward, forward and medially [TPR p1887].)",
            "What is a laterotrusive contact? (Answer: Contact on the working side during lateral movement [TPR p1887].)",
            "What is a mediotrusive contact? (Answer: Nonworking side contact, which is an interference [TPR p1888].)",
            "What is canine-guided occlusion? (Answer: Only the canine touches in lateral movement and the rest separate [TPR p1888].)",
            "Why is group function seen in older people? (Answer: Wear of the canines brings posterior teeth into contact [TPR p1888-1891].)",
            "Who described the envelope of motion? (Answer: Posselt [TPR p1891; TP2 p550].)",
            "What guides the upper part of the envelope? (Answer: The teeth [TPR p1893].)",
            "Name the two commonest parafunctions. (Answer: Bruxism and clenching [TPR p1896].)",
            "Which teeth wear first in bruxism? (Answer: Anterior teeth, to avoid a posterior interference [TPR p1897].)",
            "How many contacts are ideal with 32 teeth? (Answer: 138 [TP2 p548].)"
        ]
    },
    {
        "id": "fpd_ch34_determinants_morphology",
        "title": "FPD Occlusion II: TMJ, Determinants of Movement & Occlusal Morphology",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Occlusion",
        "reading_time": "10 min read",
        "key_points": [
            "Posterior determinants are the TMJ and its structures; the dentist cannot control them (TPR p1897-1898).",
            "Anterior determinants are the teeth; the dentist can change them (TPR p1898).",
            "Steep eminence or deep vertical overlap: taller cusps (TPR p1898, p1900; TP2 p551).",
            "Large horizontal overlap, early side shift, acute curve of Spee: shorter cusps (TPR p1898-1901; TP2 p551).",
            "Vertical determinants set cusp height; horizontal determinants set ridge and groove direction (TP2 p551).",
            "Wider intercondylar distance makes a smaller angle between the two pathways (TP2 p551).",
            "Cusp-fossa: tooth to tooth, axial load. Cusp-marginal ridge: tooth to two teeth, 95% of adults (TP2 p554)."
        ],
        "clinical_pearl": "Anything that quickly separates the back teeth allows tall cusps. Anything that keeps them close together forces short cusps. Test every factor with this one rule.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """The question bank has no separate question on this part. It supports the essay on mandibular movements *(TPR p3163)*.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Discuss the determinants of mandibular movement and their effect on occlusal morphology.
* **Short Notes (5 Marks each):** Vertical determinants; Horizontal determinants; Cusp-fossa and cusp-marginal ridge; Ligaments of the TMJ.
* **Brief Answers (2 Marks each):** (1) Effect of steep condylar guidance; (2) Effect of curve of Spee; (3) Function of the lateral ligament; (4) What does the upper head of the lateral pterygoid do? (5) Main fault of cusp-marginal ridge occlusion."""
            },
            {
                "title": "2. TMJ, Ligaments & Muscles",
                "content": """The full anatomy is in the Chapter 6 topic. These points matter for the FPD.

* The joint is **ginglymoarthrodial**: hinging and gliding *(TP2 p548)*.
* The **disc** separates the condyle from the glenoid fossa. It is attached firmly to the **condylar poles** and loosely to the posterior tissues, so it follows the condyle in both hinge and translation *(TP2 p548-549)*.

| Ligament *(TP2 p549)* | Attachment | Function |
| :--- | :--- | :--- |
| **TMJ (lateral)** | **Oblique** part: articular tubercle to posterior border of the condylar neck. **Horizontal** part: articular eminence to lateral pole | Limits **rotation**; protects the **retrodiscal pad** from backward movement of the condyle |
| **Sphenomandibular** | Spine of the sphenoid to the **lingula** | Limits separation of the condyle and disc |
| **Stylomandibular** | Styloid process to the lower posterior border of the ramus, mainly the angle, and the medial pterygoid fascia | Limits **protrusion** |

| Muscle *(TP2 p549-550)* | Action |
| :--- | :--- |
| **Temporalis** | Posterior fibres **retract**; anterior and middle fibres **elevate** |
| **Masseter; medial pterygoid** | Elevation and lateral movement |
| **Lateral pterygoid, inferior head** | Depression, protrusion, lateral movement |
| **Lateral pterygoid, superior head** | Positions the **disc during closure** |
| **Suprahyoids** (digastric, mylohyoid) | Elevate the hyoid or **depress the mandible** |"""
            },
            {
                "title": "3. Posterior Determinants",
                "content": """**TMJ and associated structures. They cannot be controlled by the dentist** *(TPR p1897-1898)*.

| Factor *(TPR p1898)* | Effect |
| :--- | :--- |
| **Steeper articular eminence** | **Taller cusps, deeper fossae** |
| **Greater intercondylar distance** | Oblique ridges and grooves lie more **distal on mandibular** and more **mesial on maxillary** teeth |
| **Greater immediate side shift** | **Shorter cusps** |
| **Laterosurtrusion** (working condyle out and **up**) | Shallower grooves, shorter cusps |
| **Laterodetrusion** (out and **down**) | Deeper grooves, taller cusps |

The reverse is also true for each factor."""
            },
            {
                "title": "4. Anterior Determinants",
                "content": """**The teeth** *(TPR p1898)*. TP2 *(p551)*: overbite, overjet and the palatal surfaces of the maxillary anteriors (**incisal guidance**).

| Factor *(TPR p1900-1901)* | Effect |
| :--- | :--- |
| **Greater vertical overlap** | **Taller** cusps |
| **Greater horizontal overlap** | **Shorter** cusps |
| **Occlusal plane more parallel** to condylar guidance | **Shorter** cusps |
| **More convex curve of Spee** (smaller radius) | **Shorter** cusps |

**Nearness** *(TP2 p551)*: a cusp is influenced most by the **nearer** factor. Posterior teeth follow **condylar** more than incisal guidance."""
            },
            {
                "title": "5. Vertical & Horizontal Determinants (TP2)",
                "content": """**Vertical determinants** affect the **height of cusps and depth of fossae** *(TP2 p551)*.

| Factor | Condition | Posterior cusps |
| :--- | :--- | :--- |
| Condylar guidance | Steeper | Taller |
| Anterior guidance | More vertical overlap | Taller |
| Anterior guidance | More horizontal overlap | Shorter |
| Plane of occlusion | More parallel to condylar guidance | Shorter |
| Curve of Spee | More acute | **Most posterior** cusps shorter |
| Bennett movement: **amount** | Greater | Shorter |
| Bennett movement: **direction** | Rotating condyle moves more superiorly | Shorter |
| Bennett movement: **timing** | More immediate side shift | Shorter |

**Horizontal determinants** affect the **direction of ridges and grooves**, that is the angle between the laterotrusive and mediotrusive pathways *(TP2 p551)*.

| Factor | Angle |
| :--- | :--- |
| Greater distance from the **rotating condyle** | **Wider** |
| Greater distance from the **midsagittal plane** | **Wider** |
| Greater **lateral translation** | **Wider** |
| Greater **intercondylar distance** | **Smaller** |"""
            },
            {
                "title": "6. Occlusal Morphology: Two Arrangements",
                "content": """The scheme is built into the **wax pattern** *(TP2 p554)*. It is classified by where the functional cusp touches the opposing tooth in centric relation.

| Point *(TP2 p554)* | Cusp-fossa | Cusp-marginal ridge |
| :--- | :--- | :--- |
| **Contact** | Occlusal fossa only | Marginal ridge and fossa |
| **Relation** | **Tooth to one tooth** | **Tooth to two teeth** |
| **Advantage** | Force **parallel to the long axis** | **Most natural** (95% of adults); suits single restorations |
| **Disadvantage** | Only when several contacting teeth and their opponents are restored | Functional cusp may wedge into an embrasure: **food impaction**, displaced teeth |
| **Use** | **Full mouth reconstruction** | Most **daily cast restorations** |

**Functional cusps.** TP2 *(p554)* gives maxillary palatal cusps as functional, but prints **mandibular buccal** cusps as **nonfunctional (guiding)**. This conflicts with TPR *(p1767)*, where the functional cusps are **maxillary palatal and mandibular buccal**. **Answer: maxillary palatal and mandibular buccal**; the guiding cusps are maxillary buccal and mandibular lingual *(extra explanation)*."""
            },
            {
                "title": "7. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Tall cusps with large immediate side shift | Lateral interference *(extra explanation)* | Shorter cusps |
| Tall cusps with a flat eminence | Protrusive interference *(extra explanation)* | Shorter cusps |
| Functional cusp in an embrasure | Food impaction *(TP2 p554)* | Cusp-fossa contact |
| Grooves in the wrong direction | Cusp path is blocked *(extra explanation)* | Follow horizontal determinants |"""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Taller:** steep eminence, deep overbite, laterodetrusion.
* **Shorter:** overjet, side shift, parallel plane, acute Spee, laterosurtrusion.
* **Fixed by nature:** posterior determinants.
* **Only one makes the angle smaller:** intercondylar distance.
* **Disc in closure:** superior head of the lateral pterygoid.
* **95%** of adults: cusp-marginal ridge."""
            },
            {
                "title": "9. Must-Draw Diagram: Cusp Height",
                "content": """Draw a steep and a shallow eminence, each with a tall and a short cusp. Beside them draw cusp-fossa and cusp-marginal ridge contacts from the side. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Anterior vs Posterior Determinants (TPR p1897-1901; TP2 p551)",
                "headers": ["Point", "Anterior", "Posterior"],
                "rows": [
                    ["Structure", "Teeth", "TMJ and associated structures"],
                    ["Dentist's control", "Can be changed", "Cannot be controlled"],
                    ["Examples", "Vertical and horizontal overlap, plane, curve of Spee", "Eminence, intercondylar distance, side shift"]
                ]
            },
            {
                "title": "Vertical vs Horizontal Determinants (TP2 p551)",
                "headers": ["Point", "Vertical", "Horizontal"],
                "rows": [
                    ["Control", "Cusp height, fossa depth", "Direction of ridges and grooves"],
                    ["Examples", "Condylar and anterior guidance, curve of Spee", "Distance from condyle and midline, intercondylar distance"]
                ]
            }
        ],
        "must_draw": "Steep and shallow articular eminence with tall and short cusps; cusp-fossa and cusp-marginal ridge arrangements.",
        "viva_questions": [
            "Classify the determinants of mandibular movement. (Answer: Anterior and posterior [TPR p1897].)",
            "Which determinants cannot be controlled by the dentist? (Answer: Posterior, the TMJ and associated structures [TPR p1898].)",
            "What does a steep articular eminence allow? (Answer: Taller cusps and deeper fossae [TPR p1898].)",
            "Effect of immediate side shift on cusps? (Answer: The greater the shift, the shorter the cusps [TPR p1898].)",
            "What is laterosurtrusion? (Answer: Outward and upward movement of the working condyle; it needs shallower grooves and shorter cusps [TPR p1898].)",
            "What is laterodetrusion? (Answer: Outward and downward movement; it allows deeper grooves and taller cusps [TPR p1898].)",
            "Effect of vertical overlap? (Answer: Greater overlap allows taller cusps [TPR p1900].)",
            "Effect of horizontal overlap? (Answer: Greater overlap needs shorter cusps [TPR p1900].)",
            "Effect of a marked curve of Spee? (Answer: Shorter cusps [TPR p1901].)",
            "What do horizontal determinants control? (Answer: The direction of ridges and grooves [TP2 p551].)",
            "Which factor makes the angle between the pathways smaller? (Answer: Greater intercondylar distance [TP2 p551].)",
            "What is the function of the lateral ligament of the TMJ? (Answer: It limits rotation and protects the retrodiscal pad [TP2 p549].)",
            "Which ligament limits protrusion? (Answer: Stylomandibular [TP2 p549].)",
            "What does the superior head of the lateral pterygoid do? (Answer: It positions the disc during closure [TP2 p549].)",
            "What is the advantage of cusp-fossa occlusion? (Answer: Occlusal force is parallel to the long axis [TP2 p554].)",
            "Which arrangement is most natural? (Answer: Cusp-marginal ridge, in 95% of adults [TP2 p554].)"
        ]
    },
    {
        "id": "fpd_ch34_concepts_of_occlusion",
        "title": "FPD Occlusion III: Concepts, Group Function, Mutual Protection, Canine Guidance & Ideal Occlusion",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Occlusion",
        "reading_time": "14 min read",
        "key_points": [
            "Three recognized concepts: bilateral balanced, unilateral balanced and mutually protected (TPR p1903).",
            "Bilateral balance failed in fixed work: wear, periodontal breakdown and TMJ disturbance (TP2 p552).",
            "Unilateral balance (group function) is Schuyler's concept; all posterior teeth on the working side share the load (TPR p1903).",
            "Long centric, or freedom in centric: 0.5-1.5 mm (TPR p1903-1904).",
            "Mutual protection: anteriors protect posteriors in excursions, posteriors protect anteriors in intercuspation (TPR p1904).",
            "Not with weak anteriors, missing canines, Class II or III, or crossbite (TPR p1905).",
            "Canine suits guidance: long root, pressoreceptors and position far from the muscles (TP2 p552-553).",
            "Ideal occlusion is based on mutual protection with freedom in centric (TPR p1906)."
        ],
        "clinical_pearl": "Look at the canine first. Strong and present: mutual protection. Weak, worn or missing: group function shares the load.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3163; not a past university paper):

* **Short Notes:** Concepts of occlusion in FPDs; Mutually protected occlusion; Unilateral balanced occlusion; Canine guided occlusion; Ideal occlusion.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Discuss the concepts of occlusion in fixed prosthodontics.
* **Short Notes (5 Marks each):** Long centric; Gnathology; Biological occlusion; Pankey-Mann-Schuyler system.
* **Brief Answers (2 Marks each):** (1) Range of long centric; (2) Who proposed mutual protection? (3) Define disclusion; (4) Myocentric occlusion; (5) Conformative versus reorganized approach."""
            },
            {
                "title": "2. How the Concepts Developed (TP2)",
                "content": """| Period | Contribution *(TP2 p552)* |
| :--- | :--- |
| 1858, 1866, 1890 | **Bonwill, Balkwill, Von Spee**: early concepts |
| 1916 | **Monson**: spherical theory |
| 1918 | **Hall**: conical theory |
| 1923 | **Hanau** (printed "Hanson" in TP2; the correction is extra) |
| 1940 | **Meyer**: functionally generated path technique |
| 1950s-60s | **McCollum**: gnathology |
| Later | **Schuyler** with **Pankey and Mann**: PMS system |
| 1960s | **Stallard and Stuart**: cuspid protection theory |

* Concepts of 1800-1930 were made for **complete dentures**, so bilateral balance was thought essential.
* In **fixed** work it often failed: **occlusal wear, periodontal breakdown and TMJ disturbance**. Removing the **nonworking contacts** usually relieved this. So unilateral balance was proposed.

**Gnathology** *(TP2 p552)*: find the **hinge axis**, record border movements with a **pantograph**, and copy them on a three-dimensional articulator. It used **CR = CO**, with bilateral balance.

**PMS system** *(TP2 p552)*: kept Monson's sphere and Meyer's path; removed balancing contacts; raised the importance of **incisal guidance**; added **long centric**; used the Hanau instrument with an arbitrary facebow and the **Broadrick** occlusal plane analyser."""
            },
            {
                "title": "3. Bilateral & Unilateral Balanced Occlusion",
                "content": """**Bilateral balanced:** used for **complete dentures** *(TPR p1903)*; see the Chapter 8 topics.

### Unilateral balanced occlusion (group function) *(TPR p1903)*

Based on **Schuyler's** concept.

1. **All posterior teeth on the working side** touch in lateral movement. This **distributes the load**.
2. **No contact on the nonworking side.**
3. **No posterior contact in protrusion.**
4. Prevents excessive wear of **functional cusps**.
5. Restorations are made with the **functionally generated path technique**.

### Long centric (freedom in centric) *(TPR p1903-1904)*

* Proposed by **Schuyler**, along with unilateral balance.
* The mandible can move **forward a short distance** in the same horizontal and sagittal plane while keeping centric tooth contact.
* **Reason:** CR rarely coincides with maximal intercuspation in natural teeth.
* **Length: 0.5-1.5 mm**, at a given vertical dimension."""
            },
            {
                "title": "4. Mutually Protected Occlusion",
                "content": """Also called **organic occlusion**. Proposed by **D'Amico, Stuart, Stallard and Lucia** *(TPR p1904)*.

> **Mutually protected occlusion:** "**Anterior teeth protect the posterior** teeth in all excursive movements and **posterior teeth protect the anterior** teeth in the maximal intercuspal position (mutual protection). Frictional wear of teeth is reduced." *(TPR p1904)*

**Characteristics** *(TPR p1904; TP2 p553)*

1. Only **anterior teeth** touch in lateral and protrusive movement, in harmony with jaw movements.
2. **Stable posterior contacts** with **vertical** resultant forces in intercuspation. Anterior contact is **light or absent** *(TPR)*.
3. **Centric relation = maximal intercuspation**.
4. Anterior teeth must be **periodontally sound** *(TPR)*.
5. TP2 *(p553)*: **uniform contact of all teeth** when the condyles are in their most superior position.

Lack of contact is called **disclusion** *(TPR p1904)*.

**Rationale** *(TP2 p552-553)*

* **Class III lever:** the farther forward the contact, the less effective the muscles and the **smaller the load**.
* The **canine** has a **long root**, **pressoreceptors** in its ligament, and a **strategic position**.
* No posterior contact means **less lateral force** on posterior teeth.

| Advantages *(TPR p1905)* | Cannot be used with *(TPR p1905)* |
| :--- | :--- |
| Patient tolerance | **Periodontally weak anterior teeth** |
| Easy to construct | **Missing canines** |
| | **Class II and Class III** relations |
| | **Crossbite** |"""
            },
            {
                "title": "5. Canine-Guided Occlusion",
                "content": """> **Canine-guided/protected occlusion:** "A form of mutually protected articulation in which the vertical and horizontal overlap of the canine teeth disengage the posterior teeth in the excursive movements of the mandible (GPT8)" *(TPR Reference, p1905)*

* On the **working side only the canine** touches; all other teeth separate *(TPR p1888)*.
* It comes from the **cuspid protection theory** of Stallard and Stuart, which later became the mutually protected system *(TP2 p552)*.
* Needs a sound canine. When the canine wears, it changes to **group function** *(TPR p1888)*."""
            },
            {
                "title": "6. Ideal Occlusion",
                "content": """**Mutually protected occlusion** is the basis of ideal occlusion in natural teeth *(TPR p1906)*.

1. Stable posterior contact with **vertical** resultant forces.
2. **MIP = CR**, with **freedom in centric**.
3. **No posterior contact** in eccentric movements.
4. Anterior contact in **harmony** with functional movements.
5. **Angle's Class I**.

**Optimum occlusion** *(TP2 p553)*: load shared equally and **parallel to the long axis**; no horizontal force; **cusp to fossa**; no posterior contact in excursions; enough **cusp height** for chewing. A restoration that upsets occlusal stability may change the **timing and intensity of elevator muscle activity**.

**Why know the ideal?** *(TPR p1907)*

1. **Benchmark** for assessing records and casts.
2. To **correct TMD and interferences** before restoring.
3. For the final rehabilitation:

| Approach | Meaning *(TPR p1907)* |
| :--- | :--- |
| **Conformative** | Existing occlusion is **retained** |
| **Reorganized** | A **change** in the scheme is planned |

**Reaction of a patient to an occlusion** depends on *(TPR p1906-1907)*: tissue or restoration **resistance**, and the **magnitude, frequency, direction** and **number of contacts** of the force. Some patients tolerate gross malocclusion; others cannot tolerate a small fault."""
            },
            {
                "title": "7. Biological & Myocentric Occlusion (TP2)",
                "content": """**Biological occlusion** *(TP2 p553)*: a **flexible** concept. The aim is an occlusion that **functions to maintain health**, even with malposed, worn or missing teeth. Most of these need no therapy. TP2 also prints "CR=CO" in this list of accepted variations; it probably means CR **not equal** to CO *(extra explanation)*.

**Goals**

1. No interference between CR and CO.
2. No balancing contacts.
3. Cusp to fossa relation.
4. At least **one contact per tooth**.
5. Cuspid rise or group function.
6. No posterior contact in protrusion; no contacts on inclined planes.
7. No **fremitus** (functional mobility).
8. Mandible can be guided with little resistance, showing **relaxed muscles**.

**Myocentric occlusion** *(TP2 p553)*: **Bernard Jankelson, 1969**. A **Myo-monitor** relaxes the muscles, then causes controlled isotonic contraction. This carries the mandible from rest to a **neuromuscular occlusal position**."""
            },
            {
                "title": "8. Errors & Results",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Bilateral balance in fixed work | Wear, periodontal breakdown, TMJ disturbance *(TP2 p552)* | Remove nonworking contacts |
| Canine guidance on a weak canine | Overload *(extra explanation)* | Group function |
| No freedom in centric when CR and MI differ | Deflective contact *(extra explanation)* | Long centric |
| Changing a comfortable occlusion for one crown | Unnecessary risk *(extra explanation)* | Conformative approach |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Schuyler:** group function and long centric.
* **Organic** = mutually protected.
* **Long centric:** 0.5-1.5 mm.
* **Lever:** Class III.
* **Meyer:** functionally generated path. **McCollum:** gnathology. **Jankelson:** myocentric.
* **No canine, no canine guidance.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Three Concepts",
                "content": """Draw the arch three times for a right lateral movement and mark the touching teeth: both sides (bilateral), working posteriors (group function), canine only (canine guided). Add the Class III lever of the mandible. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Bilateral vs Unilateral vs Mutually Protected Occlusion (TPR p1903-1905; TP2 p552-553)",
                "headers": ["Point", "Bilateral balanced", "Unilateral balanced", "Mutually protected"],
                "rows": [
                    ["Working side", "Contact", "All posterior teeth", "Anterior teeth or canine only"],
                    ["Nonworking side", "Contact", "None", "None"],
                    ["Protrusion", "Anterior and posterior contact", "No posterior contact", "Anterior teeth only"],
                    ["Used in", "Complete dentures", "Weak or worn canines (extra explanation)", "Natural teeth with sound anteriors"],
                    ["Names", "Early complete denture concepts", "Schuyler", "D'Amico, Stuart, Stallard, Lucia"]
                ]
            },
            {
                "title": "Conformative vs Reorganized Approach (TPR p1907)",
                "headers": ["Point", "Conformative", "Reorganized"],
                "rows": [
                    ["Existing occlusion", "Kept", "Changed"],
                    ["Record", "Maximal intercuspation (extra explanation)", "Centric relation (extra explanation)"]
                ]
            }
        ],
        "must_draw": "Occlusal contacts in lateral movement for bilateral balance, group function and canine guidance; Class III lever of the mandible.",
        "viva_questions": [
            "Name the three concepts of occlusion. (Answer: Bilateral balanced, unilateral balanced and mutually protected [TPR p1903].)",
            "Why is bilateral balance not used for FPDs? (Answer: It led to wear, periodontal breakdown and TMJ disturbance [TP2 p552].)",
            "What is another name for unilateral balanced occlusion? (Answer: Group function occlusion [TPR p1903].)",
            "Whose concept is it? (Answer: Schuyler's [TPR p1903].)",
            "Which technique produces it? (Answer: Functionally generated path technique [TPR p1903].)",
            "What is long centric? (Answer: Freedom for the mandible to move forward a short distance in the same plane with centric contact kept [TPR p1903-1904].)",
            "What is its range? (Answer: 0.5-1.5 mm [TPR p1904].)",
            "Explain mutual protection. (Answer: Anterior teeth protect posterior teeth in excursions, and posterior teeth protect anterior teeth in maximal intercuspation [TPR p1904].)",
            "Who proposed it? (Answer: D'Amico, Stuart, Stallard and Lucia [TPR p1904].)",
            "When can it not be used? (Answer: Weak anterior teeth, missing canines, Class II or III and crossbite [TPR p1905].)",
            "Define canine-guided occlusion. (Answer: Mutually protected articulation in which the overlap of the canines disengages the posterior teeth in excursions, GPT8 [TPR p1905].)",
            "Why is the canine suited to guidance? (Answer: Long root, pressoreceptors in the ligament and strategic position [TP2 p552-553].)",
            "What is disclusion? (Answer: Lack of contact between the teeth [TPR p1904].)",
            "Give the features of ideal occlusion. (Answer: Stable vertical posterior contacts, MIP at CR with freedom, no eccentric posterior contact, harmonious anterior contact and Class I [TPR p1906].)",
            "What is the conformative approach? (Answer: The existing occlusion is retained in the rehabilitation [TPR p1907].)",
            "What is gnathology? (Answer: The concept of locating the hinge axis and reproducing border movements on a three-dimensional articulator [TP2 p552].)",
            "What is biological occlusion? (Answer: A flexible concept in which the occlusion functions to maintain health [TP2 p553].)",
            "Who described myocentric occlusion? (Answer: Bernard Jankelson, 1969 [TP2 p553].)"
        ]
    },
    {
        "id": "fpd_ch34_interferences_pathogenic",
        "title": "FPD Occlusion IV: Occlusal Interferences & Pathogenic Occlusion",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Occlusion",
        "reading_time": "9 min read",
        "key_points": [
            "Interference: undesirable contact that deviates the mandible on closure or hinders smooth movement (TPR p1908).",
            "Four types: centric, working, nonworking and protrusive (TPR p1908).",
            "Centric: maxillary mesial against mandibular distal inclines; mandible is deflected (TPR p1908-1909).",
            "Working: maxillary lingual-facing against mandibular buccal-facing inclines (TPR p1909).",
            "Nonworking: maxillary buccal-facing against mandibular lingual-facing inclines; most leverage (TPR p1910).",
            "Protrusive: maxillary distal against mandibular mesial inclines (TPR p1911).",
            "Pathogenic occlusion shows in teeth, periodontium, muscles and TMJ (TPR p1913-1914).",
            "Treatment: splint for a short time, then orthodontics, selective grinding or replacement of teeth (TPR p1914-1915)."
        ],
        "clinical_pearl": "Centric is Mesial-Upper, Distal-Lower. Protrusive is exactly the reverse. Learn one and turn it round.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3163; not a past university paper):

* **Short Notes:** Pathogenic occlusion; Interferences and correction.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Classify occlusal interferences. Describe pathogenic occlusion and its treatment.
* **Short Notes (5 Marks each):** Nonworking interference; Occlusal splints.
* **Brief Answers (2 Marks each):** (1) Define pathogenic occlusion; (2) Inclines in a centric interference; (3) Three benefits of a splint; (4) Muscle signs; (5) Why is a nonworking contact destructive?"""
            },
            {
                "title": "2. Definitions",
                "content": """> **Interferences:** "Interferences are undesirable occlusal contacts that may produce mandibular deviation during closure to maximum intercuspation or may hinder smooth passage to and from the intercuspal position." *(TPR Reference, p1908)*

> **Pathogenic occlusion:** "An occlusal relationship capable of producing pathologic changes in the stomatognathic system (GPT8)." *(TPR Reference, p1913)*

> **Pathologic occlusion:** "A pathologic occlusion is defined as one in which sufficient disharmony exists between the teeth and the temporomandibular joint to result in symptoms that require intervention." *(TP2 Reference, p553)*

**Difference:** the TPR definition needs only the **capability** to cause change. The TP2 definition needs **symptoms** that require treatment.

An interference exists when the teeth are **not in harmony** with the joints and mandibular movements *(TPR p1908)*."""
            },
            {
                "title": "3. Types of Interference",
                "content": """| Type *(TPR p1908-1912)* | When | Maxillary incline | Mandibular incline | Effect |
| :--- | :--- | :--- | :--- | :--- |
| **Centric** | First contact on closing in CR | **Mesial** | **Distal** | Mandible deflected backward, **forward** and/or sideways |
| **Working** | Lateral movement, working side | **Lingual-facing** | **Buccal-facing** | **Anterior teeth separate** |
| **Nonworking** | Lateral movement, other side | **Buccal-facing** | **Lingual-facing** | **Nonaxial** force, leverage on the mandible; **destructive** |
| **Protrusive** | Protrusion | **Distal-facing** | **Mesial-facing** | Destructive; patient **cannot incise food** |

**How to find a centric interference** *(TPR p1908)*: close in CR until the first tooth contact. If more force **deflects** the mandible, there is a premature contact.

**Why a protrusive interference is destructive** *(TPR p1912)*: teeth lie **close to the muscles**, and the force is **nonaxial**.

**Printing note:** the caption of TPR Fig 34.20 *(p1911)* says a nonworking interference is on the "working side". The text *(p1910)* correctly says **nonworking** side."""
            },
            {
                "title": "4. Correction of Interferences (question-bank short note)",
                "content": """1. **Assess on mounted diagnostic casts** before prosthetic treatment *(TPR p1912)*.
2. Remove deflective contacts by **selective grinding of the interfering inclines** *(TPR p1914)*.
3. Carry out the correction on the **casts first**, then in the mouth *(TPR p1874)*.

| Interference | Incline to correct *(read from the contact sites, TPR p1908-1912)* |
| :--- | :--- |
| Centric | Maxillary mesial, mandibular distal |
| Working | Maxillary lingual-facing, mandibular buccal-facing |
| Nonworking | Maxillary buccal-facing, mandibular lingual-facing |
| Protrusive | Maxillary distal, mandibular mesial |

**Grind inclines and keep the centric stops of the functional cusps** *(extra explanation)*. Grinding of dentures opposing an FPD is in the last topic of this chapter."""
            },
            {
                "title": "5. Pathogenic Occlusion: Signs & Symptoms",
                "content": """| Tissue | Signs *(TPR p1913-1914; TP2 p554)* |
| :--- | :--- |
| **Teeth** | **Mobility**, **open contacts**, abnormal **wear**, chipped incisal edges; cusp fracture *(TP2)* |
| **Periodontium** | Chronic disease; **widened ligament space**; tooth movement; poor crown-root ratio |
| **Muscles** | Chronic fatigue, **spasm** and pain; restricted opening or **trismus**; **myositis** |
| **TMJ** | **Pain, clicking or popping** |
| **General** *(TP2)* | **Myofascial pain dysfunction syndrome**; signs of parafunction |

**Patient adaptability** *(TP2 p554)*: a patient with a **low threshold** cannot tolerate a trivial fault. One with a **raised threshold** may adapt to a clear malocclusion without symptoms."""
            },
            {
                "title": "6. Treatment",
                "content": """### Short term: occlusal splint *(TPR p1914)*

Used only for a **short period**.

1. **Deprograms** the occlusion, so that a restoration in CR is easier.
2. **Diagnostic:** shows whether the patient will tolerate a new occlusal scheme.
3. Relieves **myofascial pain**.

### Definitive: one or more of these *(TPR p1914-1915)*

1. **Orthodontics** for malalignment.
2. **Selective grinding** of interfering inclines.
3. **Replacement of missing teeth** for better force distribution.

This is reached by **occlusal equalization** procedures or by appliances such as the splint *(TPR p1915)*."""
            },
            {
                "title": "7. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Centric:** upper mesial, lower distal. **Protrusive:** upper distal, lower mesial.
* **Working:** faces lingual above, buccal below. **Nonworking:** the reverse.
* **Most destructive:** those with nonaxial force.
* **Splint:** deprogram, diagnose, relieve.
* **Signs:** teeth, periodontium, muscle, joint."""
            },
            {
                "title": "8. Must-Draw Diagram: Four Interferences",
                "content": """Draw four pairs of molars: centric and protrusive from the side, working and nonworking from the front. Mark each contact in red. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Working vs Nonworking Interference (TPR p1909-1910)",
                "headers": ["Point", "Working", "Nonworking"],
                "rows": [
                    ["Side", "Side to which the mandible moves", "Opposite side"],
                    ["Maxillary incline", "Lingual-facing", "Buccal-facing"],
                    ["Mandibular incline", "Buccal-facing", "Lingual-facing"],
                    ["Result", "Anterior teeth disocclude", "Nonaxial force and leverage"]
                ]
            },
            {
                "title": "Centric vs Protrusive Interference (TPR p1908-1912)",
                "headers": ["Point", "Centric", "Protrusive"],
                "rows": [
                    ["Occurs in", "Closure in centric relation", "Forward movement"],
                    ["Maxillary incline", "Mesial", "Distal"],
                    ["Mandibular incline", "Distal", "Mesial"]
                ]
            }
        ],
        "must_draw": "Centric, working, nonworking and protrusive interferences with the inclines in contact marked.",
        "viva_questions": [
            "What is an occlusal interference? (Answer: An undesirable contact that deviates the mandible on closure or hinders smooth passage to and from the intercuspal position [TPR p1908].)",
            "Name the four types. (Answer: Centric, working, nonworking and protrusive [TPR p1908].)",
            "Which inclines meet in a centric interference? (Answer: Mesial inclines of maxillary and distal inclines of mandibular posterior teeth [TPR p1908].)",
            "How is a centric interference detected? (Answer: Close in centric relation to first contact; more force deflects the mandible [TPR p1908].)",
            "What does a working interference do to the anterior teeth? (Answer: It makes them disocclude [TPR p1909].)",
            "Which inclines meet in a nonworking interference? (Answer: Maxillary buccal-facing and mandibular lingual-facing [TPR p1910].)",
            "Why is a nonworking interference destructive? (Answer: The force is nonaxial and causes leverage of the mandible [TPR p1910].)",
            "Which inclines meet in a protrusive interference? (Answer: Maxillary distal-facing and mandibular mesial-facing [TPR p1911].)",
            "Define pathogenic occlusion. (Answer: An occlusal relationship capable of producing pathologic changes in the stomatognathic system, GPT8 [TPR p1913].)",
            "Name the tissues that show its signs. (Answer: Teeth, periodontium, musculature and TMJ [TPR p1913-1914].)",
            "What is the radiographic sign? (Answer: Widened periodontal ligament space [TPR p1913].)",
            "Give the uses of an occlusal splint. (Answer: Deprogramming, testing a new occlusal scheme and relief of myofascial pain [TPR p1914].)",
            "How long is it used? (Answer: Only for a short period [TPR p1914].)",
            "Give the definitive treatment. (Answer: Orthodontics, selective grinding and replacement of missing teeth [TPR p1914-1915].)",
            "What does a low threshold mean? (Answer: The patient cannot tolerate even trivial occlusal deficiencies [TP2 p554].)"
        ]
    },
    {
        "id": "fpd_ch34_kinematic_pantograph_fmr",
        "title": "FPD Occlusion V: Kinematic Facebow, Pantograph & Full Mouth Rehabilitation",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Occlusion",
        "reading_time": "12 min read",
        "key_points": [
            "Kinematic facebow locates the true hinge axis; it has metal clutches in place of a bite fork (TP2 p554-555).",
            "Needed for full mouth rehabilitation, not for complete dentures, because of the realeff effect (TP2 p555).",
            "Styli start 13 mm in front of the tragus on the canthotragal line (TP2 p557).",
            "Opening is limited to 20 mm, so the condyles only rotate (TP2 p557).",
            "On the hinge axis the stylus stops drawing an arc and only rotates; the point is tattooed (TP2 p557).",
            "Pantograph records movement in three planes and programmes a fully adjustable articulator (TP2 p557-558).",
            "Full mouth rehabilitation needs three sets of impressions (TP2 p559).",
            "Condylar guidance is the only fixed factor of optimum occlusion (TP2 p559)."
        ],
        "clinical_pearl": "Watch the stylus. An arc means you are off the axis. When it spins on one spot, you have found the hinge.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """The question bank has no question on this part. TPR refers to it only as an indication for a fully adjustable articulator *(p1812)*; the account here is from TP2.

**Predicted** (no past university papers available):

* **Long Essay (15 Marks):** Describe full mouth rehabilitation: indications and procedure.
* **Short Notes (5 Marks each):** Kinematic facebow; Pantograph; True hinge axis; Uses of a pantograph.
* **Brief Answers (2 Marks each):** (1) What is a clutch? (2) What is the realeff effect? (3) What is a pantogram? (4) Three sets of impressions; (5) Four indications of full mouth rehabilitation."""
            },
            {
                "title": "2. Hinge Axis & the Need for a Kinematic Facebow",
                "content": """* **Hinge axis:** imaginary line through the centres of the condyles when the mandible rotates in the **sagittal plane**. This rotation is within **5 to 12 degrees** *(TP2 p554-555)*.
* **True hinge axis (THA):** the one axis that coincides with **centric relation**. All others are called hinge or transverse hinge axes *(TP2 p555)*.
* **Realeff:** the ability of a displaceable tissue to **mould or adapt to the prosthesis**. In complete dentures it hides small axis errors, so an **arbitrary** facebow is enough *(TP2 p555)*.
* In **full mouth rehabilitation** the teeth do not adapt *(extra explanation)*, so the axis must be **accurate**. **Lucia, Stuart and Stallard** follow this *(TP2 p555)*."""
            },
            {
                "title": "3. Kinematic Facebow: Parts",
                "content": """| Part *(TP2 p555-556)* | Function |
| :--- | :--- |
| **Clutches** (upper and lower metal) | Replace the bite fork. **Cemented** on teeth, or **clamped** on an edentulous mandible. Two-piece for easy placement |
| **Stem or stud** | From the labial centre of the clutch, **parallel to the sagittal plane** |
| **U-shaped frame** | Joined to the **mandibular** clutch; carries the **styli** near the condyles, adjustable in two directions |
| **Horizontal bar** | Joined to the **maxillary** clutch; carries a **vertical grid** in front of each tragus |
| **Chin clamp** | For **edentulous** patients; steadies the fork on the mandibular rim of impression compound |"""
            },
            {
                "title": "4. Locating the True Hinge Axis (Dentulous Patient)",
                "content": """*(TP2 p556-557)*

1. Make accurate **impressions and stone casts** of both arches.
2. Make **two-piece cast aluminium clutches**. Fix them to the teeth with **zinc oxide eugenol paste**.
3. Join the lower clutch to the **U-frame**, and the upper clutch to the **horizontal bar**.
4. Place the **grid** in front of the external acoustic meatus.
5. Patient **semi-supine**. Set the styli over the condyle, **13 mm in front of the tragus on the canthotragal line**, touching the grid.
6. The patient opens slowly, not more than **20 mm**. Beyond this the condyle translates. Train the patient.
7. The stylus first draws an **arc**. Adjust it until it **only rotates at one point**: this is the hinge axis.
8. Remove the grid, touch the stylus to the skin and **tattoo** the point.

**Compare:** TPR limits pure rotation to **12 mm** *(p1882)*."""
            },
            {
                "title": "5. Pantographic Tracing",
                "content": """**Pantograph:** records the **jaw writings** in **three planes**, in relation to a plane formed by the hinge axis and the anterior reference point *(TP2 p557-558)*.

**Difference from the kinematic bow** *(TP2 p558)*: each distal end of the upper bar has **two grids at right angles**, and the lower bar has **two anterior grids**. Each grid has its own stylus.

**Steps** *(TP2 p558)*

1. Orient the styli to the **tattooed hinge axis**.
2. The patient **rehearses** hinge, right and left lateral movements. A **Cohen or Hitchkok trainer** can help.
3. Coat the grids with a pressure-sensitive **pumice-ether** mix.
4. The patient makes the movements; the styli draw thin lines called **pantograms**.
5. Use them to programme a **fully adjustable articulator**.

**Result:** **no posterior contact** in any eccentric position. Contact is only between the cusp tip and the **ridges around the central fossa** *(TP2 p558)*.

**Uses** *(TP2 p558-559)*

1. Record the **envelope of motion**.
2. Design the occlusal surface in harmony with movement.
3. Produce **organic occlusion** (CR = CO).
4. Develop the **eccentric relation of cusps**.
5. Direct forces along the **long axis**."""
            },
            {
                "title": "6. Full Mouth Rehabilitation: Meaning & Indications",
                "content": """> **Full mouth rehabilitation:** "When the restoration of missing teeth involves **complete rehabilitation of the oral cavity** (functional and aesthetic) it is termed as full mouth rehabilitation." *(TP2 p559)*

It follows gnathological concepts, in which the **true hinge axis is the centre of all joint functions**. It is often called **occlusal rehabilitation**.

**It may include** *(TP2 p559)*: restoring vertical dimension, treating joint or muscle dysfunction, alveoloplasty, ridge augmentation, correcting occlusal discrepancies and modifying mandibular movements.

**Indications** *(TP2 p559)*

1. **Both anterior and posterior** teeth to be replaced.
2. **Combination** of fixed and removable prostheses.
3. Maxillary **single complete denture** against a mandibular **distal extension** base.
4. **Change in vertical dimension**.
5. Remaining teeth **supraerupted** with an altered occlusal plane.

**The operator must know** *(TP2 p559)*: TMJ function, movement around the hinge axis, relation of cusps and fossae to the axis, use of the instruments, and the **factors of optimum occlusion**: condylar guidance (**fixed**), incisal guidance, plane, compensating curves and cusp angle (**variable**)."""
            },
            {
                "title": "7. Full Mouth Rehabilitation: Procedure",
                "content": """*(TP2 p559-561)*

1. **Diagnosis** and treatment planning.
2. Diagnostic casts on an **adjustable articulator**: study movements and premature contacts.
3. **Three sets of impressions:**

| Set | Use |
| :--- | :--- |
| First | Diagnosis and permanent record |
| Second | Making the **clutches** |
| Third | **Mock preparation**: tooth reduction and occlusion in wax |

4. Mount the first casts with an **arbitrary facebow** and centric record, using the **split-cast** technique (indexed with grooves).
5. Make clutches and find the **THA** with the kinematic facebow.
6. **Reprogramme** the articulator to the THA and remount.
7. Transfer the maxilla with a **conventional facebow**. The THA gives **two** reference points; the **anterior point** is the third.
8. Mount the upper cast, then the lower with a **centric relation record**.
9. Find the centres of lateral movement by a **twin Gothic arch tracing** (needle point).
10. Record the paths with a **pantograph** and programme the articulator.
11. Study the casts and make the **final plan**.

**Key rule** *(TP2 p560)*: the casts must have the **same relation to the articulator's opening axis** as the arches have to the TMJ."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Clutch, not fork.**
* **13 mm** in front of the tragus; **20 mm** opening; **5-12 degrees**.
* **Arc** = off axis. **Spin** = on axis.
* **Realeff:** why dentures forgive.
* **Six grids** on a pantograph: four posterior, two anterior.
* **Only condylar guidance is fixed.**"""
            },
            {
                "title": "9. Must-Draw Diagram: Stylus on the Grid",
                "content": """Draw a grid twice: the stylus drawing an arc off the axis, then rotating on one point. Beside it draw the kinematic bow with clutches, frame, bar and grid. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Arbitrary vs Kinematic Facebow (TP2 p554-556)",
                "headers": ["Point", "Arbitrary", "Kinematic"],
                "rows": [
                    ["Axis", "Approximate", "True hinge axis"],
                    ["Holds the jaw by", "Bite fork", "Metal clutches"],
                    ["Use", "Complete dentures, most work", "Full mouth rehabilitation"]
                ]
            },
            {
                "title": "Kinematic Facebow vs Pantograph (TP2 p555-558)",
                "headers": ["Point", "Kinematic facebow", "Pantograph"],
                "rows": [
                    ["Finds", "True hinge axis", "Paths of movement in three planes"],
                    ["Grids", "One on each side", "Two on each side and two in front"],
                    ["Movement", "Opening and closing", "Protrusive and lateral"]
                ]
            }
        ],
        "must_draw": "Kinematic facebow with clutches, styli and grid, and the stylus tracing off and on the hinge axis.",
        "viva_questions": [
            "What does a kinematic facebow locate? (Answer: The true hinge axis [TP2 p554].)",
            "What replaces the bite fork? (Answer: A pair of metal clutches [TP2 p555].)",
            "What is the true hinge axis? (Answer: The axis of rotation that coincides with the centric relation position of the mandible [TP2 p555].)",
            "Why is an arbitrary facebow enough for complete dentures? (Answer: The realeff effect of the tissues compensates for small errors [TP2 p555].)",
            "What is realeff? (Answer: The ability of a displaceable tissue to mould or adapt to the prosthesis [TP2 p555].)",
            "Where are the styli first placed? (Answer: 13 mm in front of the tragus on the canthotragal line [TP2 p557].)",
            "How far may the patient open? (Answer: 20 mm between the incisors [TP2 p557].)",
            "How do you know the stylus is on the axis? (Answer: It stops tracing an arc and rotates at one point [TP2 p557].)",
            "What is a pantograph? (Answer: An instrument that records mandibular movement in three planes [TP2 p557-558].)",
            "What are pantograms? (Answer: The tracings drawn on the grids by the styli [TP2 p558].)",
            "With what are the grids coated? (Answer: A pressure-sensitive pumice-ether mix [TP2 p558].)",
            "What is full mouth rehabilitation? (Answer: Complete functional and aesthetic rehabilitation of the mouth while restoring missing teeth [TP2 p559].)",
            "Give three indications. (Answer: Anterior and posterior teeth to be replaced, change in vertical dimension, and supraerupted teeth with an altered plane [TP2 p559].)",
            "Why are three sets of impressions made? (Answer: For diagnosis and record, for clutches, and for mock preparation [TP2 p559].)",
            "Which factor of occlusion is fixed? (Answer: Condylar guidance [TP2 p559].)"
        ]
    },
    {
        "id": "fpd_ch34_remount_selective_grinding",
        "title": "FPD Occlusion VI: Remounting & Selective Grinding of a Denture Opposing an FPD",
        "badge": "Short Note Model",
        "category": "Fixed Partial Dentures: Occlusion",
        "reading_time": "13 min read",
        "key_points": [
            "Selective grinding is the intentional alteration of occlusal surfaces to change their form (TP2 p561).",
            "Slide between light and tight closure means an occlusal error (TP2 p561).",
            "Laboratory remount corrects only processing errors (TP2 p562).",
            "Clinical remount uses interocclusal records and is done before the FPD is cemented (TP2 p563).",
            "Check wax: two layers of aluwax softened at 54 degrees C; teeth sink 1-1.5 mm without perforation (TP2 p563).",
            "Centric first, then eccentric. In centric grind fossae, not cusps (TP2 p565).",
            "Working side: BULL rule, until the pin touches the table all through the movement (TP2 p565-566).",
            "Carborundum paste is for nonanatomic teeth only (TP2 p568).",
            "Hanau formula: L = H/8 + 12 (TP2 p565)."
        ],
        "clinical_pearl": "Centric error: deepen the hole, never shorten the hill. Shorten a hill only on the working side, and only a BULL cusp.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3163; not a past university paper):

* **Short Notes:** Interocclusal check records; Interferences and correction. The types of record are in the Chapter 33 topic on records, and the types of interference in topic IV of this chapter. This topic gives the check record and grinding for a denture against an FPD.

**Predicted** (no past university papers available):

* **Short Notes (5 Marks each):** Clinical remounting; Selective grinding of anatomic teeth; BULL rule.
* **Brief Answers (2 Marks each):** (1) Define selective grinding; (2) Define remount procedure; (3) Why is laboratory remounting preferred? (4) Hanau formula; (5) Why no carborundum paste on anatomic teeth?"""
            },
            {
                "title": "2. Definitions & Purpose",
                "content": """> **Selective grinding:** "The intentional alteration of the occlusal surfaces of teeth to change their form" - GPT. *(TP2 Reference, p561)*

> **Remount procedure:** "Any method used to relate restorations to an articulator for the analysis and/or to assist in the development of a plan for occlusal equilibration or reshaping" - GPT. *(TP2 Reference, p561)*

**Occlusal rehabilitation** is a diagnostic step before FPDs are made, ideally for **all patients**. It matters more when the FPD opposes a **complete or removable partial denture** *(TP2 p561)*. The model here is a **maxillary complete denture against a mandibular FPD**.

**Checking for an error** *(TP2 p561)*

1. Guide the mandible to its posterior centric position.
2. The patient closes to a **feather-touch** contact, without moving forward.
3. The patient then closes **tightly**.
4. If the mandible **slides**, there is an occlusal discrepancy."""
            },
            {
                "title": "3. Laboratory Remount",
                "content": """**Corrects only processing errors**, such as mild tooth displacement. Not errors of impression or jaw relation *(TP2 p562)*.

**Preferred to clinical remounting** *(TP2 p562)*, because clinically the denture may **shift**, the mandible may close **eccentrically**, and the patient cannot hold one position for long.

1. Use the **same articulator** as for the teeth arrangement.
2. Do **not separate** the denture from its cast.
3. Reattach the casts with **sticky wax**.
4. Make the movements and mark interferences with **articulating paper**.
5. Grind in relation to the opposing teeth.
6. Remove the denture from the cast and **polish**.

New centric and eccentric records are needed if new dentures are planned *(TP2 p562)*."""
            },
            {
                "title": "4. Clinical Remount: Check Records",
                "content": """Done **before the FPD is cemented** *(TP2 p563)*.

### Centric record *(TP2 p563-564)*

1. Lubricate the maxillary denture with **petroleum jelly** and insert it.
2. Seal **two layers of aluwax** over the posterior teeth of the mandibular FPD. Soften in water at **54 degrees C**.
3. Insert the FPD and guide the mandible to centric. The upper teeth sink **1-1.5 mm**; they must **not perforate** the wax.
4. Remove, and chill the wax in cold water.
5. Check for **1 mm** imprints without perforation.
6. Reinsert and repeat with **complete closure**, with no tilting force.

**Mounting** *(TP2 p564)*: lock the condyles against the **centric stops**. Mount the upper denture with a **remount cast or jig**, then the lower with the record.

### Eccentric record *(TP2 p564-565)*

* Usually **protrusive**. Verify centric first. It does not remount the dentures; it **programmes the articulator**.
* Place it on the lower teeth and rock the condylar guidance until the upper teeth **seat fully**.

| Sign *(TP2 p564, Fig 27.31)* | Condylar inclination |
| :--- | :--- |
| **Anterior** teeth lift out of the record | Too **shallow** |
| **Posterior** teeth lift out | Too **steep** |
| Fully seated | Correct |

* **Lateral records:** the **left** record sets the **right** condyle, and the reverse.
* Lateral guidance can be calculated: **L = H/8 + 12** *(TP2 p565)*. Write the values on the mounting plaster."""
            },
            {
                "title": "5. Grinding Anatomic Teeth in Centric",
                "content": """1. Place the **thinnest** articulating paper between the teeth and close in centric *(TP2 p565)*.
2. Open without sliding.
3. Grind the marked contacts with **Chayes stones No. 16, 11 and 5**.
4. Grind the **fossa only**, never the cusps.

| Error *(TP2 p566)* | Correction |
| :--- | :--- |
| Teeth **too long** | Deepen the **fossae**, not the cusps |
| Teeth **end to end** | Grind inclines: **lingual inclines of maxillary, buccal inclines of mandibular**. Do not shorten cusps |
| **Too much horizontal overlap** | Make the **maxillary lingual and mandibular buccal** cusps **narrow, not short** |

**Printing note:** the text says never grind cusps or inclines *(p565)*, but the table *(p566)* grinds inclines for the second error. The common rule is that **cusp height is never reduced** in centric."""
            },
            {
                "title": "6. Grinding in Eccentric Relations",
                "content": """**Working side** *(TP2 p565-566)*: if the **incisal pin rises** from the table in lateral movement, grind by the **BULL rule**: **B**uccal cusps of **U**pper, **L**ingual cusps of **L**ower. Continue until the pin touches the table **all along** the movement.

| Working side error *(TP2 p566)* | Correction |
| :--- | :--- |
| Upper buccal and lower lingual cusps too long | Shorten them |
| Only **buccal** cusps touch | Shorten the buccal cusps, from central fossa to cusp tip |
| Only **lingual** cusps touch | Correct the **buccal incline of the mandibular lingual** cusp |
| Upper cusps **mesial** to intercuspation | **Mesial** inclines of upper buccal, **distal** inclines of lower buccal |
| Upper cusps **distal** to intercuspation | **Distal** inclines of upper buccal, **mesial** inclines of lower buccal |
| No contact, because of excess balancing contact | Alter the **mandibular buccal** cusp inclines on the **balancing side** |

**Balancing side** *(TP2 p566)*: reduce the **lingual slope of the buccal cusps**. If there is **no contact on the balancing side**, grind the **working side**.

**Protrusive** interferences are corrected last, in the same way.

**Source problem:** TP2 names the balancing contacts as maxillary buccal with mandibular lingual cusps *(p565)*, then as maxillary palatal with mandibular lingual cusps *(p566)*. TPR *(p1888)* gives **maxillary palatal with mandibular buccal** cusps. The correction in TP2 (mandibular buccal inclines) fits the TPR version, so use that."""
            },
            {
                "title": "7. Nonanatomic Teeth",
                "content": """*(TP2 p568)*

1. Mark deflective contacts and grind the teeth that look **tipped or elongated** by processing.
2. In eccentric movements, do **not** grind the **distobuccal part of the mandibular second molar**.
3. Balancing side: correct the **lingual part of the maxillary second molar**.
4. Mill with **carborundum paste** during eccentric movements.
5. **Spot grind** small centric discrepancies after milling.

**Never use the paste on anatomic teeth:** it may reduce the **vertical dimension**."""
            },
            {
                "title": "8. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Slide** = error.
* **Laboratory:** processing errors only.
* **54 degrees**, two layers, 1-1.5 mm, no holes.
* **Centric before eccentric; protrusive last.**
* **Pin rises:** grind the working side.
* **BULL**; fossa for centric; paste for flat teeth."""
            },
            {
                "title": "9. Must-Draw Diagram: Where to Grind",
                "content": """Draw opposing molars in frontal section three times: centric (fossa shaded), working side (BULL cusps shaded), balancing side (inner incline of the mandibular buccal cusp shaded). View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Laboratory vs Clinical Remount (TP2 p562-565)",
                "headers": ["Point", "Laboratory", "Clinical"],
                "rows": [
                    ["Relates by", "Original casts and mounting", "Interocclusal records"],
                    ["Corrects", "Processing errors only", "Errors seen in the mouth (extra explanation)"],
                    ["Drawback", "Cannot correct jaw relation errors", "Denture shift, eccentric closure, patient tires"]
                ]
            },
            {
                "title": "Anatomic vs Nonanatomic Teeth in Grinding (TP2 p565-568)",
                "headers": ["Point", "Anatomic", "Nonanatomic"],
                "rows": [
                    ["Centric", "Deepen fossae", "Grind tipped or elongated teeth"],
                    ["Eccentric", "BULL rule", "Mill with carborundum paste"],
                    ["Carborundum paste", "Never", "Used"]
                ]
            }
        ],
        "must_draw": "Frontal sections showing the sites ground in centric (fossa), on the working side (BULL) and on the balancing side.",
        "viva_questions": [
            "Define selective grinding. (Answer: The intentional alteration of the occlusal surfaces of teeth to change their form, GPT [TP2 p561].)",
            "How is an occlusal error detected in the mouth? (Answer: The mandible slides between feather-touch and tight closure [TP2 p561].)",
            "What does a laboratory remount correct? (Answer: Only processing errors [TP2 p562].)",
            "Why is it preferred to a clinical remount? (Answer: It avoids denture shift, eccentric closure and patient fatigue [TP2 p562].)",
            "When is clinical remounting done for an FPD? (Answer: Before the FPD is cemented [TP2 p563].)",
            "At what temperature is the check wax softened? (Answer: 54 degrees C [TP2 p563].)",
            "How deep should the teeth sink into the wax? (Answer: About 1-1.5 mm without perforation [TP2 p563].)",
            "What if the anterior teeth lift out of a protrusive record? (Answer: The condylar inclination is too shallow [TP2 p564].)",
            "Which condyle does the left lateral record set? (Answer: The right [TP2 p564].)",
            "State the Hanau formula. (Answer: L = H/8 + 12 [TP2 p565].)",
            "Where do you grind in centric? (Answer: The fossae, not the cusps [TP2 p565].)",
            "What is the BULL rule? (Answer: Grind buccal cusps of upper and lingual cusps of lower teeth on the working side [TP2 p565-566].)",
            "How do you know working side grinding is complete? (Answer: The incisal pin touches the table all along the lateral movement [TP2 p566].)",
            "What is done for too much horizontal overlap? (Answer: Narrow, but do not shorten, the maxillary lingual and mandibular buccal cusps [TP2 p566].)",
            "Why is carborundum paste not used on anatomic teeth? (Answer: It may reduce the vertical dimension [TP2 p568].)",
            "Which part of the mandibular second molar is not ground? (Answer: The distobuccal part, in eccentric movements of nonanatomic teeth [TP2 p568].)"
        ]
    }
]
