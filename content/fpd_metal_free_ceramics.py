# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 3: Fixed Partial Dentures
Chapter 43: Metal-Free Ceramic Restorations
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 43, PDF pages 2546-2593
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 30 all-ceramic FPDs, PDF page 627

Batch F6 Scope, Chapter 43 (4 Essay Topics):

1. History, Advantages, Contraindications & Classification (TPR p2549-2551, p2558-2563 | TP2 p627)
2. Strengthening Mechanisms & Reinforcing Materials, Zirconia (TPR p2552-2557)
3. Methods of Fabrication: Slurry, Castable, Slip-cast, Pressed, CAD-CAM (TPR p2564-2583)
4. All-Ceramic FPDs, Clinical Procedures & Adhesive Cementation (TPR p2584-2593 | TP2 p627)
"""

CHAPTERS = [
    {
        "id": "fpd_ch43_history_classification",
        "title": "Metal-Free Ceramics I: Need, History, Advantages, Contraindications & Classification",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Metal-Free Ceramic Restorations",
        "reading_time": "5 min read",
        "key_points": [
            "Metal-ceramics are strong but opaque, and their margins must be hidden below the gingiva (TPR p2549-2550).",
            "First all-ceramic crown: C.H. Land, 1887, platinum foil technique (TPR p2551).",
            "Aluminous porcelain: McLean and Hughes, 1965, 40-50% alumina (TPR p2551).",
            "Dicor castable ceramic: Adair and Grossman, 1984 (TPR p2551).",
            "CEREC, the first CAD-CAM milling unit: 1987 (TPR p2551).",
            "Contraindicated if occlusal clearance is under 0.8 mm, in thin teeth, deep bite with wear facets, and bruxism (TPR p2561).",
            "Classified by firing temperature, processing technique and glass content (TPR p2562-2563).",
            "Strength is still not equal to metal-ceramic (TPR p2559)."
        ],
        "clinical_pearl": "More glass means more light and less strength; more crystal means more strength and less light. Almost every choice in this chapter follows from that one line.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3171; not a past university paper):

* **Short notes:** Metal free ceramic; Indications for all ceramic crown. (Indications by material are in the next topic.)

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Define metal-free ceramics. Trace their development and classify them. Add a note on advantages and contraindications.
* **Short Notes (5 Marks each):** Classification of dental ceramics; Advantages of all-ceramic over metal-ceramic restorations.
* **Brief Answers (2 Marks each):** (1) Who made the first all-ceramic crown? (2) What is Dicor? (3) Firing range of low fusing porcelain; (4) Minimum occlusal clearance; (5) Contribution of Buonocore."""
            },
            {
                "title": "2. What They Are & Why They Came",
                "content": """The chapter gives no quoted definition. **Metal-free ceramics**, or **all-ceramic systems**, are **high strength ceramics** used **without a metal coping**. Their attraction is **excellent aesthetics** and design by **CAD-CAM** *(TPR p2549)*.

* Conventional ceramic is **brittle** with poor **flexural strength**, so it was fired on a metal coping: **metal-ceramic**.
* Metal is **opaque**, light does not pass, and margins must go **subgingival** to hide the metal.
* The search ever since: a ceramic that matches the **strength** of metal-ceramic.

| Metal-ceramic: advantages *(TPR p2549)* | Metal-ceramic: disadvantages *(TPR p2550)* |
| :--- | :--- |
| Predictable, long record | **No translucency** |
| Excellent compressive and tensile strength | Metal margin seen as a **black reflection** |
| Good fit | **Subgingival** margin needed |
| Versatile | |
| Less knowledge needed to choose a system | |"""
            },
            {
                "title": "3. History",
                "content": """| Year | Person or company | Contribution *(TPR p2551)* |
| :--- | :--- | :--- |
| **1887** | **C.H. Land** | First all-ceramic crowns, **platinum foil** technique |
| **1965** | **McLean and Hughes** | **Aluminous porcelain**, 40-50% alumina |
| Early 1980s | **Cerec**; Coors Biomedical | Direct **intraoral scanning**; **Cerestore**, a transfer moulded, shrink-free ceramic reinforced with **spinel** |
| **1984** | **Peter Adair, David Grossman** | Castable ceramic **Dicor**: **tetrasilicic fluormica** crystals grown in glass by **ceramming** |
| **1987** | **Mormann** and colleagues | **CEREC**, first **CAD-CAM** milling unit (Siemens) |
| **1988** | **Sadoun** | **In-Ceram** spinel, alumina, zirconia: infiltrated, by **slip-casting** |
| **1990** | **Ivoclar Vivadent** | **IPS Empress**, leucite, **heat pressed**. Lithium disilicate followed in the late 1990s |
| **1990** | **Anderson and Oden** | **Procera** alumina, dry pressed and sintered with CAD-CAM |

**Discoveries that helped**

* **Enamel etching:** Buonocore, **1955**
* **Bis-GMA resins:** Bowen, 1960s
* **CAD-CAM in dentistry:** Duret, **1972**
* **Ceramic surface treatment and bonding:** Rochette, **1973**"""
            },
            {
                "title": "4. Advantages & Disadvantages",
                "content": """| Advantages *(TPR p2558)* | Disadvantages *(TPR p2559)* |
| :--- | :--- |
| **Translucency**, light transmission | **Strength** still below metal-ceramic |
| **Excellent tissue response**: less plaque and fewer adherence molecules | **No long-term data** for FPDs |
| No ceramic **opaque** layer | **Tooth preparation** is critical |
| No **subgingival** margin needed | More **knowledge** needed to choose the material |
| Less risk of **overcontouring** | |
| Low **thermal conductivity** | |
| **No allergy** | |
| Better than metal for **corrosion, galvanism, biocompatibility** | |

**TP2 adds** *(TP2 p627)*

* Advantage: the **colour of the luting agent** can modify the appearance. TP2 also lists "slightly more preparation of the facial surface" under advantages.
* Disadvantages: hard to get a **well-finished margin**, since ceramic edges chip; **not for extensively damaged teeth**; **wear** of opposing natural teeth; FPDs need **large connectors**."""
            },
            {
                "title": "5. Contraindications",
                "content": """1. Occlusal clearance after preparation **less than 0.8 mm**
2. Teeth **thin labiolingually**
3. **Deep bite** with lingual wear facets
4. **Bruxism** and parafunction

*(TPR p2561)*

**Indications** depend on the **material**: a translucent ceramic suits different teeth than an opaque one *(TPR p2560)*. See the next topic."""
            },
            {
                "title": "6. Classification by Firing Temperature",
                "content": """| Class *(TPR p2562)* | Range |
| :--- | :--- |
| **High fusing** | Above **1300 degrees C** |
| **Medium fusing** | **1101-1300 degrees C** |
| **Low fusing** | **850-1101 degrees C** |
| **Ultra low fusing** | Below **850 degrees C** |"""
            },
            {
                "title": "7. Classification by Processing & Glass Content",
                "content": """**By processing technique** *(TPR p2562)*: powder slurry; castable; slip-casting; heat-pressed; CAD-CAM.

**By glass content** *(TPR p2562-2563)*

| Class | Examples |
| :--- | :--- |
| **1. Predominantly glass** | Veneering porcelains, such as **feldspathic** |
| **2. Particle filled glass** (glass ceramics), **high** glass | **Leucite** reinforced |
| Particle filled glass, **low** glass | **Lithium disilicate** reinforced; **infiltrated** (In-Ceram) |
| **3. Polycrystalline** | **Alumina, zirconia** |"""
            },
            {
                "title": "8. How a Restoration Is Built",
                "content": """Two designs *(TPR p2552)*:

1. **Core and veneer:** a strong ceramic **core** takes the place of the metal coping. **Feldspathic porcelain** is built over it.
2. **Single material:** the whole restoration in one **moderately strong** ceramic.

**Rule:** the **stronger** the ceramic, the **more opaque** it is. So the strongest materials are cores, covered by weaker, more translucent porcelain.

**Choosing a system:** there are very many. Only the **reinforcing material** and the **method of fabrication** decide strength and aesthetics, **not the brand** *(TPR p2592-2593)*."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Land 1887, McLean 1965, Dicor 1984, CEREC 1987, In-Ceram 1988, Empress and Procera 1990.**
* **0.8 mm:** below this clearance, no all-ceramic.
* **1300, 1100, 850:** borders of high, medium, low, ultra low.
* **Glass looks good; crystal holds good.**
* **Polycrystalline = no glass = alumina and zirconia.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Glass Content Ladder",
                "content": """Draw a ladder from feldspathic porcelain at the top to zirconia at the bottom. Put an arrow for translucency upward and an arrow for strength downward. Beside it, draw the timeline from 1887 to 1990. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Metal-Ceramic vs Metal-Free Ceramic (TPR p2549-2559)",
                "headers": ["Point", "Metal-ceramic", "Metal-free ceramic"],
                "rows": [
                    ["Strength", "Excellent", "Lower"],
                    ["Light", "Opaque", "Translucent"],
                    ["Margin", "Subgingival to hide metal", "Subgingival placement avoided"],
                    ["Allergy, corrosion", "Possible", "None"],
                    ["Long-term record", "Long", "No FPD data yet"],
                    ["Preparation", "More forgiving (extra)", "Critical"]
                ]
            },
            {
                "title": "Glass-Rich vs Polycrystalline Ceramic (TPR p2552, p2562-2563)",
                "headers": ["Point", "Glass-rich", "Polycrystalline"],
                "rows": [
                    ["Examples", "Feldspathic, leucite", "Alumina, zirconia"],
                    ["Translucency", "High", "Low"],
                    ["Strength", "Low to moderate", "High"],
                    ["Role", "Veneer or whole restoration", "Core only"]
                ]
            }
        ],
        "must_draw": "Glass content ladder with translucency and strength arrows; timeline of all-ceramic development.",
        "viva_questions": [
            "Why were metal-free ceramics developed? (Answer: Metal-ceramics are opaque and need subgingival margins to hide the metal [TPR p2549].)",
            "Who made the first all-ceramic crowns, and how? (Answer: C.H. Land in 1887 by the platinum foil technique [TPR p2551].)",
            "Who developed aluminous porcelain? (Answer: McLean and Hughes in 1965, with 40 to 50% alumina [TPR p2551].)",
            "What is Dicor? (Answer: A castable ceramic by Adair and Grossman, 1984, strengthened by tetrasilicic fluormica crystals [TPR p2551].)",
            "What is ceramming? (Answer: The heat process that introduces crystals into the cast glass to increase its strength [TPR p2551].)",
            "Which was the first CAD-CAM milling unit? (Answer: CEREC, introduced in 1987 [TPR p2551].)",
            "Who introduced In-Ceram? (Answer: Sadoun, in 1988 [TPR p2551].)",
            "What did Buonocore contribute? (Answer: Etching of enamel, 1955 [TPR p2551].)",
            "Who introduced CAD-CAM to dentistry? (Answer: Duret, 1972 [TPR p2551].)",
            "Give four advantages of metal-free ceramics. (Answer: Translucency, excellent tissue response, no subgingival margin and no allergic potential [TPR p2558].)",
            "Give three disadvantages. (Answer: Less strength than metal-ceramic, no long-term data for FPDs and critical tooth preparation [TPR p2559].)",
            "Name the contraindications. (Answer: Occlusal clearance under 0.8 mm, thin teeth, deep bite with lingual wear facets, and bruxism [TPR p2561].)",
            "Give the firing range of high fusing ceramic. (Answer: Above 1300 degrees C [TPR p2562].)",
            "Give the range of ultra low fusing ceramic. (Answer: Below 850 degrees C [TPR p2562].)",
            "How are ceramics classified by glass content? (Answer: Predominantly glass, particle filled glass and polycrystalline [TPR p2562-2563].)",
            "Which ceramics are polycrystalline? (Answer: Alumina and zirconia [TPR p2563].)",
            "How are strength and opacity related? (Answer: The stronger the ceramic, the more opaque it is [TPR p2552].)",
            "What luting agent property can change the look of an all-ceramic restoration? (Answer: Its colour [TP2 p627].)"
        ]
    },
    {
        "id": "fpd_ch43_strengthening_materials",
        "title": "Metal-Free Ceramics II: Mechanisms of Strengthening, Leucite to Zirconia",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Metal-Free Ceramic Restorations",
        "reading_time": "5 min read",
        "key_points": [
            "Ceramics fail from fabrication defects and surface flaws that start cracks (TPR p2552).",
            "Three mechanisms: crack tip interaction, crack tip shielding, crack bridging (TPR p2552-2554).",
            "Transformation toughening is crack tip shielding in zirconia: tetragonal to monoclinic, with a volume increase (TPR p2553).",
            "Flexural strength: leucite 150, spinel 350, lithium disilicate 400, alumina up to 600, zirconia 900-1200 MPa (TPR p2554-2557).",
            "Alumina, zirconia and spinel are core materials only (TPR p2555-2557).",
            "Leucite and lithium disilicate must be cemented adhesively with resin (TPR p2555).",
            "Lithium disilicate: anterior three-unit FPDs; zirconia: crowns and bridges front and back (TPR p2555, p2557).",
            "Zirconia is stabilized with yttrium oxide: Y-TZP (TPR p2557)."
        ],
        "clinical_pearl": "Transformation toughening in one breath: a crack arrives, stress turns tetragonal grains into bigger monoclinic grains, and the swelling squeezes the crack shut.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3171; not a past university paper):

* **Short notes:** Mechanisms of strengthening ceramics; Zirconia; Indications for all ceramic crown; Metal free ceramic.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Discuss the mechanisms of strengthening dental ceramics and describe the materials used.
* **Short Notes (5 Marks each):** Transformation toughening; Lithium disilicate; Alumina-based ceramics.
* **Brief Answers (2 Marks each):** (1) What is Y-TZP? (2) Strength of lithium disilicate; (3) Three core-only materials; (4) Role of leucite; (5) A commercial example of zirconia."""
            },
            {
                "title": "2. Why Ceramics Need Strengthening",
                "content": """Ceramics contain **fabrication defects and surface flaws**. These start **cracks**, and the ceramic fractures *(TPR p2552)*. Each mechanism below stops the crack in its own way."""
            },
            {
                "title": "3. Mechanisms",
                "content": """| Mechanism | How it works | Where it is used |
| :--- | :--- | :--- |
| **1. Crack tip interaction** | **Crystals** in the microstructure are obstacles. They **reorient and deflect** the plane of fracture | **Alumina, leucite, zirconia, magnesium-aluminium oxide spinel** |
| **2. Crack tip shielding** | **Grain volume increases** near the crack tip: **transformation toughening** | **Zirconia** |
| **3. Crack bridging** | A **second crystalline phase** stops the crack | **Ceramming** of glass, as in **castable** glass ceramics |

*(TPR p2552-2554)*"""
            },
            {
                "title": "4. Transformation Toughening",
                "content": """1. Zirconia is **monoclinic at room** temperature and **tetragonal at high** temperature.
2. Adding an oxide such as **yttrium** keeps the **tetragonal** form at room temperature.
3. **Stress** at a crack turns it into the **monoclinic** form.
4. The **volume increases** (about **3%**, Fig. 43.2) and the crack is closed.

*(TPR p2553-2554)*"""
            },
            {
                "title": "5. Reinforcing Materials: Master Table",
                "content": """| Material | Strength (MPa) | Look | Made by | Role | Cementation | Example |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Leucite** (potassium aluminium tectosilicate) | **150** | **Highly translucent** | Heat press, CAD-CAM | Core **or** single | **Must** be adhesive | IPS **Empress** |
| **Lithium disilicate** | **400** | Good translucency | Heat press, CAD-CAM | Core **or** single | **Must** be adhesive | IPS **e.max** |
| **Spinel** (MgAl2O4) | **350** | Good translucency | Slip-cast, CAD-CAM | **Core only** | Not critical | In-Ceram spinel |
| **Alumina** | **120-600** by content | More opaque | Slurry, slip-cast, CAD-CAM | **Core only** | Not critical | In-Ceram alumina, Procera alumina |
| **Zirconia** (Y-TZP) | **900-1200** | **Very opaque** | Slip-cast, CAD-CAM | **Core only** | Not critical | Lava, Cercon, Procera zirconia |

*(TPR p2554-2557)*"""
            },
            {
                "title": "6. Alumina: Strength by Content",
                "content": """| Alumina *(TPR p2556)* | Flexural strength | Example |
| :--- | :--- | :--- |
| **50%** | **120-180 MPa** | Hi-Ceram |
| **70%** | **500 MPa** | In-Ceram |
| **99%** | **600 MPa** | Procera |"""
            },
            {
                "title": "7. Indications by Material",
                "content": """| Restoration | Leucite | Lithium disilicate | Spinel | Alumina | Zirconia |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Inlay, onlay, veneer** | Yes | Yes | | | |
| **Anterior crown** | Yes | Yes | Yes | Yes | Yes |
| **Posterior crown** | | Yes | | Yes | Yes |
| **Anterior three-unit FPD** | | Yes | | Yes | Yes |
| **Posterior FPD** | | | | | **Yes** |

*(TPR p2554-2557, p2584)*

**General indication for an all-ceramic crown:** high aesthetic need in a tooth with enough structure and a favourable load. TP2's chart of indications is in **Tooth Preparation VIII: All-Ceramic (Jacket) Crown on a Maxillary Central Incisor**."""
            },
            {
                "title": "8. Zirconia: Short Note",
                "content": """* **What:** ceramic reinforced with **yttrium oxide partially stabilized zirconia (Y-TZP)**. Polycrystalline.
* **Mechanism:** transformation toughening; also crack tip interaction.
* **Strength:** **900-1200 MPa**, the highest here.
* **Look:** very opaque, so **core only**, veneered with porcelain.
* **Made by:** slip-casting, CAD-CAM.
* **Use:** anterior and posterior **crowns and bridges**; the material **most used now for all-ceramic FPDs**. Connector at least **3 mm**.
* **Bonding:** cannot be **etched**; **sandblast** or **silicoat**. Adhesive cementation is not critical but reduces microleakage.
* **Examples:** Lava, Cercon, Procera zirconia.

*(TPR p2553, p2556-2557, p2584-2586)*

**Extra:** newer, more translucent zirconias are also used as full-contour crowns. This is not in TPR, which allows zirconia as a core only."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Deflect, shield, bridge.**
* **Tetragonal to monoclinic, 3% bigger.**
* **150, 350, 400, 600, 1200:** leucite, spinel, disilicate, alumina, zirconia.
* **Two "L" materials** (leucite, lithium disilicate): etch, bond, can stand alone.
* **Spinel, alumina, zirconia:** core only, bonding not critical.
* **Posterior bridge = zirconia.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Three Mechanisms",
                "content": """Draw a crack meeting crystals and bending round them; a crack tip surrounded by swollen monoclinic grains; and a crack held by a second crystal phase across it. Below, draw a bar chart of flexural strength. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Leucite vs Lithium Disilicate (TPR p2554-2555)",
                "headers": ["Point", "Leucite", "Lithium disilicate"],
                "rows": [
                    ["Flexural strength", "150 MPa", "400 MPa"],
                    ["Translucency", "High", "Good"],
                    ["Glass content", "High", "Low"],
                    ["Posterior crown", "No", "Yes"],
                    ["Anterior three-unit FPD", "No", "Yes"],
                    ["Example", "IPS Empress", "IPS e.max"]
                ]
            },
            {
                "title": "Alumina vs Zirconia (TPR p2556-2557)",
                "headers": ["Point", "Alumina", "Zirconia"],
                "rows": [
                    ["Flexural strength", "120-600 MPa", "900-1200 MPa"],
                    ["Mechanism", "Crack tip interaction", "Transformation toughening too"],
                    ["Opacity", "More opaque", "Very opaque"],
                    ["FPD", "Anterior three-unit", "Anterior and posterior"],
                    ["Examples", "In-Ceram, Procera alumina", "Lava, Cercon"]
                ]
            }
        ],
        "must_draw": "Crack deflection, transformation toughening and crack bridging; bar chart of flexural strength of five reinforcing materials.",
        "viva_questions": [
            "Why do ceramics fracture easily? (Answer: Fabrication defects and surface flaws initiate cracks [TPR p2552].)",
            "Name the mechanisms of strengthening ceramics. (Answer: Crack tip interactions, crack tip shielding and crack bridging [TPR p2552-2554].)",
            "How does crack tip interaction work? (Answer: Crystals reorient and deflect the plane of fracture [TPR p2552].)",
            "What is transformation toughening? (Answer: Stress changes tetragonal zirconia to the monoclinic form, and the volume increase near the crack tip stops the crack [TPR p2553].)",
            "What keeps zirconia tetragonal at room temperature? (Answer: Oxides such as yttrium [TPR p2553].)",
            "What is the form of zirconia at room temperature? (Answer: Monoclinic; tetragonal at high temperature [TPR p2553].)",
            "Give an example of crack bridging. (Answer: Ceramming of castable glass ceramics [TPR p2554].)",
            "What is leucite chemically? (Answer: Potassium aluminium tectosilicate [TPR p2554].)",
            "Give the flexural strengths of leucite and lithium disilicate. (Answer: 150 MPa and 400 MPa [TPR p2554-2555].)",
            "What is the strength of spinel, and its formula? (Answer: 350 MPa; MgAl2O4 [TPR p2555].)",
            "How does alumina content change strength? (Answer: 50% gives 120 to 180, 70% gives 500 and 99% gives 600 MPa [TPR p2556].)",
            "What is Y-TZP? (Answer: Yttrium oxide partially stabilized zirconia [TPR p2557].)",
            "What is the flexural strength of zirconia? (Answer: 900 to 1200 MPa [TPR p2557].)",
            "Which materials can only be cores? (Answer: Spinel, alumina and zirconia [TPR p2555-2557].)",
            "Which materials must be cemented adhesively? (Answer: Leucite and lithium disilicate ceramics [TPR p2555].)",
            "Which material suits a posterior all-ceramic FPD? (Answer: Zirconia [TPR p2584].)",
            "Name three commercial zirconia systems. (Answer: Lava, Cercon and Procera Zirconia [TPR p2557].)",
            "Which ceramic is used for veneers and inlays? (Answer: Leucite or lithium disilicate reinforced ceramic [TPR p2555].)"
        ]
    },
    {
        "id": "fpd_ch43_fabrication_cadcam",
        "title": "Metal-Free Ceramics III: Methods of Fabrication - Slurry, Castable, Slip-Cast, Heat-Pressed & CAD-CAM",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Metal-Free Ceramic Restorations",
        "reading_time": "5 min read",
        "key_points": [
            "Five methods: powder slurry, castable, slip-casting, heat-pressed, CAD-CAM (TPR p2564-2577).",
            "Powder slurry (Hi-Ceram, Duceram) and castable (Dicor, Cerapearl) are no longer used (TPR p2564-2567).",
            "Slip-casting: porous core sintered, then glass infiltrated; In-Ceram by Vita (TPR p2568-2569).",
            "Heat-pressed: softened ceramic block pressed into a lost wax mould; leucite and lithium disilicate (TPR p2572).",
            "Pressed restorations: layering technique (core) or staining technique (full contour) (TPR p2573).",
            "Procera: enlarged model compensates for sintering shrinkage; 99% alumina dry pressed (TPR p2578).",
            "Direct CAD-CAM scans in the mouth; indirect scans a model (TPR p2581-2582).",
            "Copy milling: the wax pattern is scanned and copied (TPR p2583)."
        ],
        "clinical_pearl": "To place any system in a viva, ask two things: how is it shaped (cast, slip, pressed, milled) and what crystal strengthens it. Empress is pressed leucite; In-Ceram is slip-cast alumina; Lava is milled zirconia.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3171; not a past university paper):

* **Short notes:** Metal free ceramic. (Fabrication part.)

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the methods of fabrication of all-ceramic restorations.
* **Short Notes (5 Marks each):** CAD-CAM in fixed prosthodontics; Slip-casting; Pressable ceramics; Castable ceramic.
* **Brief Answers (2 Marks each):** (1) What is a slip? (2) What is copy milling? (3) Two obsolete systems; (4) Difference between layering and staining technique; (5) Two intraoral scanners."""
            },
            {
                "title": "2. Powder Slurry (Not Used Now)",
                "content": """1. Mix **core porcelain** powder with **modelling liquid**.
2. **Fire** in a ceramic furnace, as for feldspathic porcelain.
3. Build the **veneering porcelain** over the core.

Used for the **early aluminous porcelains**. Examples: **Hi-Ceram, Duceram** *(TPR p2564)*."""
            },
            {
                "title": "3. Castable (Obsolete)",
                "content": """**Lost wax process**, as for a metal coping *(TPR p2566-2567)*:

1. Wax pattern, invest, burn out.
2. Cast **molten glass** into the mould.
3. **Heat treat** the glass in the ceramic furnace to form **glass-ceramic** (ceramming).
4. **Stain** to finish.

Examples: **Dicor, Cerapearl**."""
            },
            {
                "title": "4. Slip-Casting",
                "content": """**Slip:** a mixture of the **reinforced ceramic** with an **aqueous medium** *(TPR p2568)*.

1. Apply the slip on a **gypsum die**.
2. **Sinter** it in the furnace.
3. Apply special **glass particles** and **sinter again**. The glass **infiltrates** the ceramic. This is the **core**.
4. Build up **veneering porcelain**.

Developed by **Vita Zahnfabrik** as **In-Ceram**, in three materials: **spinel, alumina, zirconia** *(TPR p2568-2569)*."""
            },
            {
                "title": "5. Heat-Pressed",
                "content": """Similar to lost wax casting, but the **ceramic block is heated and flows into the mould under hydrostatic pressure** *(TPR p2572)*.

1. **Wax up**, full contour or core. **Invest.** Burn out.
2. Place the **ingot**, then the **plunger**.
3. **Press** with heat in the ceramic furnace.
4. **Stain and finish**, or veneer.

*(TPR p2572-2577, Figs 43.12 to 43.17)*

* For **leucite and lithium disilicate**: "**pressable ceramics**".
* **Layering technique:** pressed **core**, then veneered.
* **Staining technique:** single **full contour** restoration, stained."""
            },
            {
                "title": "6. CAD-CAM: Dry Pressed & Sintered",
                "content": """**CAD** = computer-aided designing. **CAM** = computer-aided machining. **Procera** was one of the first; the process is **industrial** *(TPR p2578)*.

1. The laboratory **scans the die** and designs the **coping**.
2. The data go to a **central workstation**.
3. An **enlarged** model is made, to compensate exactly for **sintering shrinkage**.
4. **99% alumina** is **dry pressed and sintered** on it.
5. The coping comes back, and the laboratory adds the **veneering porcelain**.

Also available for **zirconia** cores."""
            },
            {
                "title": "7. CAD-CAM: Machined (Milled)",
                "content": """Milled from **blocks**: ceramic powder is mixed with a **binder**, pressed into a mould and **sintered**. This raises the **density and mechanical properties** *(TPR p2580-2581)*. **All five** materials can be milled.

| Point | Direct technique *(TPR p2581)* | Indirect technique *(TPR p2582-2583)* |
| :--- | :--- | :--- |
| **Scan of** | The **preparation in the mouth** | A **model** from a conventional impression |
| **Then** | Design on computer; data to the milling machine | Same |
| **Examples** | Scanners: Cerec Bluecam, Lava, Cadent iTero | Systems: **Lava, Cercon, Cerec inLab** |

* **Copy milling:** the **wax pattern** is scanned and the coping milled from it *(TPR p2583)*.
* Cores and full contour restorations can both be milled. **Alumina and zirconia: cores only**, then veneered."""
            },
            {
                "title": "8. Summary of Methods",
                "content": """| Method | Shaped by | Materials | Examples | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Powder slurry** | Hand build-up | 50% alumina | Hi-Ceram, Duceram | Not used |
| **Castable** | Lost wax casting | Glass, then crystals | Dicor, Cerapearl | Obsolete |
| **Slip-cast** | Slip on a die, glass infiltration | Spinel, alumina, zirconia | In-Ceram | Core |
| **Heat-pressed** | Lost wax and pressure | Leucite, lithium disilicate | Empress, e.max | Core or full contour |
| **Dry pressed** | Industrial press on an enlarged die | Alumina, zirconia | Procera | Core |
| **Machined** | Milling | All five | Lava, Cercon, Cerec inLab | Core or full contour |

*(compiled from TPR p2554-2583)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Slurry, cast, slip, press, mill:** the historical order.
* **Slip-cast has two firings of the core:** ceramic, then glass.
* **Press = pressure plus lost wax.**
* **Enlarged die** beats shrinkage.
* **Direct = mouth; indirect = model; copy = wax.**
* **Layering or staining:** with a core or without."""
            },
            {
                "title": "10. Must-Draw Diagram: Four Flow Lines",
                "content": """Draw four short flow lines: slip-cast (slip, sinter, glass, veneer), heat-pressed (wax, invest, ingot and plunger, stain), Procera (scan, enlarged die, press, veneer) and milled (scan mouth or model, design, mill). View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Castable vs Heat-Pressed Ceramic (TPR p2566-2573)",
                "headers": ["Point", "Castable", "Heat-pressed"],
                "rows": [
                    ["Enters the mould as", "Molten glass", "Heated ceramic block under pressure"],
                    ["Crystals", "Formed later by heat treatment", "Already present (extra)"],
                    ["Examples", "Dicor, Cerapearl", "IPS Empress, e.max"],
                    ["Status", "Obsolete", "In use"]
                ]
            },
            {
                "title": "Direct vs Indirect CAD-CAM (TPR p2581-2583)",
                "headers": ["Point", "Direct", "Indirect"],
                "rows": [
                    ["Scanned", "Tooth in the mouth", "Model or wax pattern"],
                    ["Impression", "Not needed", "Conventional"],
                    ["Examples", "Cerec Bluecam, Lava scanner, iTero", "Lava, Cercon, Cerec inLab"]
                ]
            }
        ],
        "must_draw": "Flow lines of slip-casting, heat pressing, Procera and milling; cross-section of a press furnace with ingot and plunger.",
        "viva_questions": [
            "Name the methods of fabricating all-ceramic restorations. (Answer: Powder slurry, castable, slip-casting, heat-pressed and CAD-CAM [TPR p2564-2577].)",
            "Give examples of the powder slurry method. (Answer: Hi-Ceram and Duceram [TPR p2564].)",
            "Give examples of castable ceramics. (Answer: Dicor and Cerapearl [TPR p2567].)",
            "What is a slip? (Answer: A mixture of the reinforced ceramic with an aqueous medium [TPR p2568].)",
            "Why is In-Ceram called an infiltrated ceramic? (Answer: Glass is sintered into the already sintered ceramic core [TPR p2568].)",
            "Which three materials are used by slip-casting? (Answer: Spinel, alumina and zirconia [TPR p2569].)",
            "What are pressable ceramics? (Answer: Leucite and lithium disilicate ceramics, heated and pressed into a mould by hydrostatic pressure [TPR p2572].)",
            "Differentiate layering and staining techniques. (Answer: Layering veneers a pressed core; staining colours a single fully contoured restoration [TPR p2573].)",
            "Expand CAD-CAM. (Answer: Computer-aided designing and computer-aided machining [TPR p2578].)",
            "Why is an enlarged die used in Procera? (Answer: To compensate exactly for the sintering shrinkage of the ceramic [TPR p2578].)",
            "How much alumina does Procera contain? (Answer: 99% [TPR p2578].)",
            "How are milling blocks made? (Answer: Ceramic powder is mixed with a binder, pressed into a mould and sintered [TPR p2581].)",
            "What is the benefit of making blocks this way? (Answer: Greater density and better mechanical properties [TPR p2581].)",
            "What is the direct technique? (Answer: The preparation is scanned in the mouth and the restoration is designed and milled [TPR p2581].)",
            "Name three intraoral scanners. (Answer: Cerec Bluecam, Lava and Cadent iTero [TPR p2581].)",
            "What is copy milling? (Answer: The wax pattern is scanned and a coping is milled from it [TPR p2583].)",
            "Name three indirect milling systems. (Answer: Lava, Cercon and Cerec inLab [TPR p2583].)"
        ]
    },
    {
        "id": "fpd_ch43_fpd_adhesive_cementation",
        "title": "Metal-Free Ceramics IV: All-Ceramic Bridges, Clinical Procedure & Adhesive Cementation",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Metal-Free Ceramic Restorations",
        "reading_time": "5 min read",
        "key_points": [
            "Fracture of an all-ceramic FPD depends on the size, shape and position of the connector (TPR p2584).",
            "Zirconia connector: at least 3 mm buccolingually and occlusogingivally; metal-ceramic can work with 2.5 mm (TPR p2584).",
            "Pontic span: not longer than one molar (TPR p2584).",
            "Anterior FPD: lithium disilicate, alumina, zirconia. Posterior: zirconia only (TPR p2584).",
            "Adhesive cementation is critical for leucite and lithium disilicate (TPR p2586).",
            "RMGIC is contraindicated: it expands by water absorption (TPR p2586).",
            "Etch the crown with 15-30% hydrofluoric acid; sandblast alumina and zirconia (TPR p2586).",
            "Dual cure: 5 s light, remove the excess, then 1 min at the margins; check occlusion after cementation (TPR p2587)."
        ],
        "clinical_pearl": "With an all-ceramic crown, do not let the patient bite hard at try-in. A glass ceramic crown is weak until it is bonded (extra), so occlusion is checked after cementation (TPR p2587).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3171; not a past university paper):

* **Essay:** Discuss various luting agents used in crown and bridge cementing. Describe the procedure and care to be taken to cement all-ceramic crown. (Agents: **Luting Agents I and II**. Procedure: here.)
* **Short notes:** Adhesive cementation; All ceramic bridges; Preparation for anterior all-ceramic crown.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Connector design in all-ceramic FPDs; Silane coupling agent; Self-etch resin cement.
* **Brief Answers (2 Marks each):** (1) Minimum zirconia connector; (2) Acid for etching ceramic; (3) Why not etch zirconia? (4) Why not RMGIC? (5) When is occlusion checked?"""
            },
            {
                "title": "2. All-Ceramic Bridges: Design",
                "content": """| Rule *(TPR p2584)* | Value |
| :--- | :--- |
| **Connector** (size, shape, position decide success) | Zirconia: at least **3 mm buccolingually and occlusogingivally**. Metal-ceramic can work with **2.5 mm** |
| **Core material** must form | Gingival and lingual surfaces of the **connector**, and the **intaglio** (tissue) surface of the pontic |
| **Pontic span** | Not longer than **one molar** |

**Problem** *(TP2 p627)*: large connectors press on the **interdental papilla** and raise the risk of **periodontal disease**. TP2 also considers all-ceramics poor retainers because they resist fracture less, except **alumina-reinforced In-Ceram**."""
            },
            {
                "title": "3. All-Ceramic Bridges: Materials & Contraindications",
                "content": """**Materials** *(TPR p2584)*

* **Anterior FPD:** lithium disilicate, alumina, zirconia
* **Posterior FPD:** **zirconia** only

**Contraindications** *(TPR p2584)*

1. **Periodontally involved** teeth
2. **Cantilevers**
3. **Deep bite**
4. **Parafunction**

**Long-term data** for posterior all-ceramic FPDs were **still not available** *(TPR p2593)*."""
            },
            {
                "title": "4. Preparation & Other Clinical Steps",
                "content": """* **Preparation:** in Chapter 35. In short, for an anterior crown: **2 mm** incisal, **1.5 mm** labial, lingual and proximal *(TPR p2024-2032)*; a **rounded (radial) shoulder** all round, or a heavy chamfer; all angles rounded. Full steps in **Tooth Preparation VIII: All-Ceramic (Jacket) Crown on a Maxillary Central Incisor**.
* **Impression, provisional restoration, shade:** as for any fixed prosthesis *(TPR p2586)*.
* **Only cementation differs** *(TPR p2586)*."""
            },
            {
                "title": "5. Which Cement",
                "content": """| Ceramic *(TPR p2586)* | Adhesive resin cementation |
| :--- | :--- |
| **Leucite, lithium disilicate** | **Critical** |
| **Alumina, zirconia** | Not critical, but **reduces microleakage** |
| **Any all-ceramic** | **Resin-modified glass ionomer is contraindicated**: it absorbs water and expands |"""
            },
            {
                "title": "6. Adhesive Cementation: Steps",
                "content": """**Crown** *(TPR p2586)*

1. Check the **fit on the cast**.
2. **Etch** the fitting surface with **15-30% hydrofluoric acid**. Rinse and dry. **Alumina and zirconia cannot be etched: sandblast**. Zirconia can also be **silicoated**.
3. Apply **ceramic primer or silane**. Let it dry for **1 minute**.
4. Apply **bonding agent**. **Avoid light curing** it: the cured layer may stop the crown from seating.

**Tooth**

5. **Etch** with **37% phosphoric acid**. Apply **bonding agent**. Again, light curing may be avoided.

**Seating** *(TPR p2587)*

6. Mix the resin cement, load the crown and seat it.
7. **Dual cure:** light for **5 s**, then remove the **excess**. Fully hardened resin is difficult to remove.
8. Light cure the margins for **1 minute**.
9. Finish the margins with **fine grit diamonds**.
10. Check and correct **occlusion only now**, after cementation."""
            },
            {
                "title": "7. Self-Etch Resin Cement",
                "content": """* A **self-etch, self-bond, single component** resin cement in a **capsule**, mixed in an **automixer**.
* The manufacturers claim a **better bond** to ceramic and tooth. **No separate etching and bonding** of tooth or restoration.
* Examples: **G-CEM** (GC), **RelyX** (3M).

*(TPR p2587)*"""
            },
            {
                "title": "8. Errors & Results",
                "content": """| Error | Result |
| :--- | :--- |
| Connector under 3 mm | Fracture of the FPD |
| RMGIC under all-ceramic | Expansion; the ceramic may crack (extra) |
| Hydrofluoric acid on zirconia | No etching, poor bond |
| Bonding agent cured before seating | Crown does not seat |
| Excess left to harden | Hard to remove; gingival irritation (extra) |
| Heavy occlusal check before cementation | Fracture of the unbonded crown (extra) |

*(compiled from TPR p2584-2587)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **3 mm zirconia, 2.5 mm metal-ceramic.**
* **One molar** is the longest pontic.
* **HF for the crown, phosphoric for the tooth.**
* **Silane 1 min; light 5 s, clean, 1 min.**
* **Zirconia:** sandblast or silicoat.
* **Occlusion last.**"""
            },
            {
                "title": "10. Must-Draw Diagram: Connector & Bonding Layers",
                "content": """Draw a three-unit all-ceramic FPD from the side and mark the connector 3 mm high and 3 mm wide. Beside it, draw the layers from crown to tooth: etched ceramic, silane, bond, resin cement, bond, etched enamel. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Cementing a Metal-Ceramic vs an All-Ceramic Crown (TPR p2483, p2586-2587)",
                "headers": ["Point", "Metal-ceramic", "All-ceramic (adhesive)"],
                "rows": [
                    ["Cement", "Conventional luting cement", "Resin"],
                    ["Crown surface", "50 micron alumina", "Hydrofluoric acid and silane"],
                    ["Tooth", "Clean, dry; varnish with zinc phosphate", "Phosphoric acid and bonding agent"],
                    ["Excess removed", "After the set", "After 5 s of light"],
                    ["Occlusion corrected", "At try-in", "After cementation"]
                ]
            },
            {
                "title": "Etchable vs Nonetchable Ceramic (TPR p2586)",
                "headers": ["Point", "Leucite, lithium disilicate", "Alumina, zirconia"],
                "rows": [
                    ["Surface treatment", "Hydrofluoric acid 15-30%", "Sandblasting; silicoating for zirconia"],
                    ["Adhesive cementation", "Critical", "Not critical"],
                    ["RMGIC", "Contraindicated", "Contraindicated"]
                ]
            }
        ],
        "must_draw": "Three-unit all-ceramic FPD with 3 mm connectors; bonding layers from ceramic to enamel.",
        "viva_questions": [
            "On what does fracture of an all-ceramic FPD depend? (Answer: The size, shape and position of the connectors [TPR p2584].)",
            "What is the minimum connector for zirconia? (Answer: 3 mm buccolingually and occlusogingivally [TPR p2584].)",
            "What connector size is enough for metal-ceramic? (Answer: 2.5 mm [TPR p2584].)",
            "How long may the pontic span be? (Answer: Not longer than one molar [TPR p2584].)",
            "Which materials are used for anterior all-ceramic FPDs? (Answer: Lithium disilicate, alumina and zirconia [TPR p2584].)",
            "Give the contraindications of all-ceramic FPDs. (Answer: Periodontally involved teeth, cantilevers, deep bite and parafunction [TPR p2584].)",
            "Why can large connectors harm the patient? (Answer: They impinge on the interdental papilla and raise the risk of periodontal disease [TP2 p627].)",
            "For which ceramics is adhesive cementation critical? (Answer: Leucite and lithium disilicate [TPR p2586].)",
            "What does adhesive cementation offer for alumina and zirconia? (Answer: Reduced microleakage [TPR p2586].)",
            "Why is RMGIC contraindicated under all-ceramic crowns? (Answer: It expands because of water absorption [TPR p2586].)",
            "Which acid etches the crown? (Answer: 15 to 30% hydrofluoric acid [TPR p2586].)",
            "How are alumina and zirconia treated? (Answer: They are sandblasted, as they cannot be etched; zirconia can also be silicoated [TPR p2586].)",
            "How long does silane dry? (Answer: 1 minute [TPR p2586].)",
            "Why is the bonding agent not light cured before seating? (Answer: The cured layer may prevent seating [TPR p2586].)",
            "Which acid etches the tooth? (Answer: 37% phosphoric acid [TPR p2586].)",
            "How is excess dual cure cement removed? (Answer: After light curing for 5 seconds; the margins are then cured for 1 minute [TPR p2587].)",
            "When is occlusion corrected? (Answer: Only after cementation [TPR p2587].)",
            "Give two self-etch resin cements. (Answer: G-CEM and RelyX [TPR p2587].)"
        ]
    }
]
