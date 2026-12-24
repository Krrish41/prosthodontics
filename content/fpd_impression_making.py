# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 3: Fixed Partial Dentures
Chapter 37: Impression Making
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 37, PDF pages 2149-2211
- TP2 Reference (Textbook of Prosthodontics, Second Source), Ch 31, PDF pages 652-657

Batch F4 Scope, Chapter 37 (5 Essay Topics):

1. Objectives, Ideal Requirements & Agar (TPR p2152-2157; TP2 p652)
2. Elastomeric Impression Materials (TPR p2157-2165)
3. Trays, Adhesives & the Triple Tray Technique (TPR p2166-2169, p2188-2196; TP2 p652-655)
4. Single & Double Impression Techniques (TPR p2170-2188; TP2 p652-654)
5. Special Techniques, Disinfection & Evaluation (TPR p2196-2211; TP2 p655-657)
"""

CHAPTERS = [
    {
        "id": "fpd_ch37_objectives_agar",
        "title": "FPD Impressions I: Objectives, Ideal Requirements & Reversible Hydrocolloid",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Impression Making",
        "reading_time": "8 min read",
        "key_points": [
            "An impression is an imprint or negative likeness of the teeth and adjacent structures (GPT8, TPR p2152).",
            "It must copy the prepared tooth and enough uncut tooth beyond the finish line (TPR p2152).",
            "No bubbles at the finish line or on the occlusal surfaces of other teeth (TPR p2152).",
            "Three Ms: material, mould (tray), method (TPR p2211).",
            "Only elastic materials are used, because they record undercuts without permanent deformation (TPR p2154).",
            "Alginate is not accurate enough for fixed prostheses (TPR p2155).",
            "Agar: gel to sol at 99 degrees C; sol until about 50 degrees C (TPR p2155).",
            "Agar baths: boiling, storage at 63-66 degrees C, tempering at 44-46 degrees C (TPR p2155).",
            "Pour agar immediately: it loses water (syneresis) or absorbs it (imbibition) (TPR p2156)."
        ],
        "clinical_pearl": "Agar sets from the cooled tray towards the tooth, so shrinkage is made up at the tooth surface. It is accurate at first and unstable later, so pour it at once.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3167; not a past university paper):

* **Essay:** What are the objectives of impression and classify and discuss the technique of recording impression of fixed partial denture.
* **Short notes:** Agar agar.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Ideal requirements of an FPD impression material; Water cooled trays; Why alginate is not used for FPD impressions.
* **Brief Answers (2 Marks each):** (1) Define impression; (2) Three baths of agar; (3) Syneresis and imbibition; (4) Three requirements of an impression for a cast restoration; (5) Direction of gelation in agar.

For the essay, add the techniques from the fourth and fifth topics of this chapter."""
            },
            {
                "title": "2. Definition",
                "content": """> **Impression:** "An imprint or negative likeness of the teeth and adjacent structures for use in dentistry (GPT8)." *(TPR Reference, p2152)*

It is the first step of an **indirect restoration**, because the prosthesis cannot be made directly in the mouth. An elastic material in a tray sets in the mouth. A **cast**, the positive likeness, is poured from it *(TPR p2152)*. TP2 *(p642)* calls FPD impression making technique sensitive, because the **finish line** must be reproduced accurately."""
            },
            {
                "title": "3. Objectives: What a Good Impression Must Show",
                "content": """**Requirements of an impression for a cast restoration** *(TPR p2152)*:

1. **Exact duplication** of the prepared tooth, with the whole preparation **and enough uncut tooth beyond it** to show the form of the finish line.
2. **Adjacent teeth and soft tissues** reproduced accurately, so that the cast can be articulated and the restoration contoured.
3. **No bubbles**, above all at the finish line and on the occlusal surfaces of other teeth in the arch.

**Three things to know** *(TPR p2152, p2211)*: **M**aterial, **M**ould or tray, **M**ethod."""
            },
            {
                "title": "4. Ideal Requirements of the Material",
                "content": """### Properties for accuracy *(TPR p2153)*

| Property | Significance |
| :--- | :--- |
| **Complete plasticity** before cure | Lets the impression seat |
| **Sufficient fluidity** | Records fine detail such as finish lines |
| **Wets the oral tissues** | Records gingival areas |
| **Dimensional accuracy** | No change during setting |
| **Dimensional stability** | Survives transport to the laboratory |
| **Complete elasticity** after cure | Comes out of undercuts |
| **Optimal stiffness** | Does not bend under the weight of the die material |

### Other requirements *(TPR p2154)*

* Infinite **shelf life**; no armamentarium; inexpensive.
* **Nontoxic**, nonirritating; acceptable odour, taste and colour.
* Suitable **working and setting times**; easy to see the beginning and end of cure.
* **Tear strength**.
* **Compatible** with model and die materials; permits **several die pours**.
* Easy to dispense, proportion, mix and clean up.
* Lets the **finish line be seen** clearly.

### Critical requirements in TP2 *(p652)*

* **Dimensional stability and accuracy**: accurate dies are essential. New generation elastomers suit best.
* **Elasticity after cure**: several dies can be poured without damage.
* **Flow** for the finish line; **wettability** for the sulcus.
* **Versatility**: compatible with model and die materials, and can be **electroplated**."""
            },
            {
                "title": "5. Classification of Elastic Materials",
                "content": """In order of development *(TPR p2154-2155)*:

1. **Reversible hydrocolloid** (agar)
2. **Elastomers**
    * Polysulphide
    * Condensation silicone
    * Polyether
    * Addition silicone

**Irreversible hydrocolloid (alginate)** is not accurate enough and **should not be used** for the FPD impression *(TPR p2155)*. It is still used for diagnostic casts and provisional restorations (see Chapter 38)."""
            },
            {
                "title": "6. Reversible Hydrocolloid (Agar)",
                "content": """**Synonyms:** agar hydrocolloid, agar agar *(TPR p2155)*. A **polysaccharide from seaweed**, supplied as a gel and liquefied before use.

**Gel to sol** on heating, **sol to gel** on cooling: hence "reversible".

| Step *(TPR p2155)* | Temperature |
| :--- | :--- |
| Gel becomes sol | **99 degrees C** |
| Remains a sol down to | About **50 degrees C** |
| Forms a gel | Slightly above room temperature |
| **Bath 1:** liquefying | Boiling water |
| **Bath 2:** storage | **63-66 degrees C** |
| **Bath 3:** tempering | **44-46 degrees C** |

* **Water cooled trays** have internal channels. Cooling water speeds **gelation** *(TPR p2155)*.
* Gelation runs **from the tray towards the tissue**, so shrinkage is compensated. **Accuracy is excellent** *(TPR p2156)*.
* **Stability is poor:** water is lost (**syneresis**) or absorbed (**imbibition**). **Pour immediately** *(TPR p2156)*.
* **Forms** *(TPR p2156)*: tubes of heavy bodied tray material, and less viscous wash, regular and syringe material.

| Advantages *(TPR p2162)* | Disadvantages *(TPR p2156, p2162)* |
| :--- | :--- |
| Dimensionally accurate | **Low tear resistance** |
| **Hydrophilic** | **Low dimensional stability** |
| Long working time | **Expensive, complex equipment** |
| **No custom tray**, no mixing | Difficult to disinfect |
| Material costs less | |

The equipment and these faults limit routine use in FPD. It suits **gingettage** (Chapter 36, *TPR p2138*)."""
            },
            {
                "title": "7. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Impression ends at the finish line | Margin cannot be identified | Displace the gingiva; record uncut tooth |
| Bubble at the finish line | Defective die margin | Dry field; careful syringing |
| Agar impression left standing | Syneresis or imbibition; distortion | Pour at once |
| Alginate for the master impression | Inaccurate casting | Use an elastomer or agar |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Negative likeness:** impression. **Positive likeness:** cast.
* **Three Ms:** material, mould, method.
* **Agar:** seaweed. **99, 63-66, 44-46 degrees C.**
* **Syneresis:** water out. **Imbibition:** water in.
* **Alginate:** never for the FPD master impression.
* **Electroplating:** a TP2 requirement."""
            },
            {
                "title": "10. Must-Draw Diagram: Agar Conditioning & Impression Requirements",
                "content": """Draw the three agar baths in a row with their temperatures and an arrow to a water cooled tray. Beside it, draw a prepared tooth in an impression with the material passing beyond the finish line. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Agar vs Alginate in FPD (TPR p2155-2156)",
                "headers": ["Point", "Agar", "Alginate"],
                "rows": [
                    ["Type", "Reversible hydrocolloid", "Irreversible hydrocolloid"],
                    ["Accuracy for FPD", "Sufficient", "Not sufficient"],
                    ["Equipment", "Three baths, water cooled trays", "Simple (extra)"],
                    ["Use in FPD", "Master impression, now rarely", "Diagnostic and provisional steps"]
                ]
            }
        ],
        "must_draw": "Three agar baths with temperatures and a water cooled tray; impression material extending beyond the finish line.",
        "viva_questions": [
            "Define an impression. (Answer: An imprint or negative likeness of the teeth and adjacent structures for use in dentistry, GPT8 [TPR p2152].)",
            "Why must some uncut tooth be recorded? (Answer: To be certain of the form of the finish line [TPR p2152].)",
            "Where are bubbles least acceptable? (Answer: At the finish line and on the occlusal surfaces of the other teeth [TPR p2152].)",
            "What are the three Ms of impression making? (Answer: Material, mould or tray, and method [TPR p2211].)",
            "Why are only elastic materials used? (Answer: They record undercuts without permanent deformation [TPR p2154].)",
            "List the elastic materials in order of development. (Answer: Agar, polysulphide, condensation silicone, polyether, addition silicone [TPR p2154-2155].)",
            "Can alginate be used for the FPD impression? (Answer: No, it is not accurate enough [TPR p2155].)",
            "What is agar? (Answer: A polysaccharide derived from seaweed [TPR p2155].)",
            "At what temperature does agar liquefy? (Answer: 99 degrees C [TPR p2155].)",
            "Give the temperature of the storage bath. (Answer: 63-66 degrees C [TPR p2155].)",
            "Give the temperature of the tempering bath. (Answer: 44-46 degrees C [TPR p2155].)",
            "Which tray is used with agar? (Answer: A water cooled tray [TPR p2155].)",
            "In which direction does agar set, and why does it matter? (Answer: From the tray towards the tissue, so shrinkage is compensated [TPR p2156].)",
            "What are syneresis and imbibition? (Answer: Loss of water and absorption of water by the gel [TPR p2156].)",
            "When is an agar impression poured? (Answer: Immediately [TPR p2156].)",
            "Why is agar not used routinely? (Answer: Complex, expensive equipment, low tear strength and poor stability [TPR p2156, p2162].)",
            "Which material property lets several dies be poured? (Answer: Elasticity after cure [TP2 p652].)"
        ]
    },
    {
        "id": "fpd_ch37_elastomers",
        "title": "FPD Impressions II: Elastomeric (Rubber Base) Impression Materials",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Impression Making",
        "reading_time": "9 min read",
        "key_points": [
            "Four elastomers: polysulphide, condensation silicone, polyether, addition silicone (TPR p2157).",
            "Polysulphide: lead dioxide catalyst, brown stain, bad odour, 10 min set; pour within 1 hour (TPR p2158).",
            "Condensation silicone gives off ethyl alcohol, so stability is low; it is hydrophobic (TPR p2159).",
            "Polyether: Germany, 1960s; no volatile by-product; 5 min set; very stiff (TPR p2161).",
            "Addition silicone: 1970s; best accuracy and stability; may release hydrogen (TPR p2161).",
            "Latex gloves inhibit addition silicone because of dithiocarbamates (TPR p2161).",
            "Consistencies: putty, heavy, medium or regular (monophase), light (TPR p2162).",
            "Light body records detail but shrinks most, so keep it thin (TPR p2163).",
            "Automixing gives fewer voids; it is not available for polysulphide (TPR p2164-2165)."
        ],
        "clinical_pearl": "By-products explain stability. Water leaves polysulphide and alcohol leaves condensation silicone, so both shrink. Polyether and addition silicone lose no volatile product, so they stay stable.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3167; not a past university paper):

* **Short notes:** Rubber base impression materials.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Classify elastomeric impression materials. Compare their properties, advantages and disadvantages in fixed prosthodontics.
* **Short Notes (5 Marks each):** Addition silicone; Polyether; Consistencies of elastomers; Automixing.
* **Brief Answers (2 Marks each):** (1) By-product of condensation silicone; (2) Why latex gloves are avoided; (3) Role of palladium; (4) Synonyms of polysulphide; (5) What is a monophase material?

"Rubber base" is strictly a synonym of **polysulphide** *(TPR p2157)*. In the short note, define it so and then cover the whole elastomer family."""
            },
            {
                "title": "2. Polysulphide",
                "content": """**Synonyms:** rubber base, mercaptan, thiokol rubber *(TPR p2157)*. Introduced in the **1950s**.

* **Reaction** *(TPR p2158)*: polysulphide base with **lead dioxide** catalyst and sulphur. A **condensation** reaction; by-products are **water and lead sulphides**.
* **Colour:** lead oxide gives **brown** and stains clothes for good. **Copper hydroxide** gives a cleaner green material.
* **Advantages** *(TPR p2158, p2162)*: high **tear strength**, easier to pour, lower cost, high flexibility, accurate. Better stability and tear strength than alginate.
* **Disadvantages** *(TPR p2158, p2162)*: messy; unpleasant **sulphide odour**; long setting time, almost **10 min**; only fair stability.
* **Pour within 1 hour**, after elastic recovery, because water is lost.
* **Humidity over 60%** and **temperature over 25 degrees C** shorten the working time greatly.
* Supplied as base and catalyst pastes. **No obvious advantage** over the other elastomers, so not used routinely."""
            },
            {
                "title": "3. Condensation Silicone",
                "content": """**Synonyms:** silicone, polysiloxane *(TPR p2159)*. It overcame the faults of polysulphide.

* **Advantages** *(TPR p2159, p2162)*: odourless, any shade, pleasant, good elastic properties, accurate. Sets in **6-8 min**. Less affected by temperature and humidity.
* **By-product: ethyl alcohol**, which is volatile. So **stability is lower than polysulphide** *(TPR p2159)*.
* **Main disadvantage:** poor **wettability**; it is **hydrophobic**. Teeth and gingiva must be completely dry, or air bubbles are trapped. A **surfactant** may be needed to pour a bubble-free cast *(TPR p2159)*."""
            },
            {
                "title": "4. Polyether",
                "content": """**Synonym:** epimine *(TPR p2160)*. Introduced in **Germany in the 1960s**.

* **No volatile by-product:** excellent stability; the cast can be poured **even after a day** *(TPR p2161)*.
* Sets in **5 min** with the **least polymerization shrinkage**: high accuracy *(TPR p2161)*.
* **Very rigid** after setting: stone casts are hard to separate, and it is a problem with **periodontally weak teeth**. Newer polyethers are less stiff *(TPR p2161)*.
* The **catalyst can sensitize**: patients who react must avoid further contact *(TPR p2161)*.
* Other disadvantages *(TPR p2162)*: **short working time**, **imbibition**, **most expensive**. Can be automixed."""
            },
            {
                "title": "5. Addition Silicone",
                "content": """**Synonym:** polyvinyl siloxane *(TPR p2161)*. Introduced in the **1970s**.

* **Excellent accuracy and long-term stability**; less rigid than polyether *(TPR p2161)*.
* Pleasant, short setting time, can be automixed *(TPR p2162)*.
* **Hydrophobic**: hard to wet, so hard to pour without bubbles. Hydrophilic types wet better but **imbibe water** *(TPR p2161-2162)*.
* **Hydrogen gas** release delays pouring. Newer materials contain **palladium** as a hydrogen absorber and can be poured **immediately** *(TPR p2161)*.
* **Setting is inhibited** by some **latex gloves**, because of **dithiocarbamates** used in making them *(TPR p2161)*, and by **rubber dam** *(TPR p2106)*."""
            },
            {
                "title": "6. Consistency",
                "content": """Depends on **viscosity and amount of filler** *(TPR p2162)*.

| Consistency *(TPR p2162-2163)* | Role | Note |
| :--- | :--- | :--- |
| **Putty** | Tray material | No fine detail |
| **Heavy body** | Tray material | No fine detail |
| **Medium or regular body (monophase)** | Tray **and** syringe | **Thixotropic**; needs a **custom tray** for even thickness |
| **Light body** (wash, syringe) | Records detail | Best flow; **most polymerization shrinkage** |

**Rule:** light body is never used alone. The **thicker** the light body layer, the **more shrinkage** and the less accuracy *(TPR p2163)*."""
            },
            {
                "title": "7. Manipulation",
                "content": """* **Manual:** base and catalyst mixed by hand *(TPR p2163)*.
* **Automixing:** a cartridge of base and catalyst fits a gun like a caulking gun. The material is mixed as it passes through a **spiral tip**, straight into the tray or the mouth *(TPR p2163)*.

**Parts of the gun** *(TPR Fig. 37.6, p2164)*: spiral mixing tip, cartridge, plunger, trigger, intraoral tip.

**Advantages of automixing** *(TPR p2164-2165)*:

* More **homogeneous**, fewer voids, better mechanical properties.
* Less waste; no clean-up.
* Less chairside time.

Not available for **polysulphide**, which is too sticky *(TPR p2165)*."""
            },
            {
                "title": "8. Comparison of the Four Elastomers",
                "content": """| Point | Polysulphide | Condensation silicone | Polyether | Addition silicone |
| :--- | :--- | :--- | :--- | :--- |
| **Introduced** | 1950s | After polysulphide | 1960s, Germany | 1970s |
| **By-product** | Water, lead sulphides | Ethyl alcohol | None volatile | Hydrogen, in some |
| **Setting time** | Almost 10 min | 6-8 min | 5 min | Short |
| **Stability** | Fair | Low | Excellent | Excellent |
| **Pour** | Within 1 hour | Early (extra) | Even after a day | At once if it has palladium |
| **Wetting** | Easier to pour | Hydrophobic | Imbibes water | Hydrophobic |
| **Stiffness** | Highly flexible | Good elasticity | Very stiff | Less than polyether |
| **Main fault** | Odour, stain | Shrinkage, poor wetting | Stiff, costly | Latex inhibition |

*(TPR p2157-2162)*. In Table 37.1 *(p2162)* the book also lists agar; it is covered in the first topic of this chapter."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Brown:** polysulphide, lead dioxide. **Green:** copper hydroxide.
* **Alcohol:** condensation. **Hydrogen:** addition.
* **Palladium** absorbs hydrogen.
* **10, 6-8, 5 min:** polysulphide, condensation silicone, polyether.
* **Stiffest:** polyether. **Best tear strength listed:** polysulphide.
* **Dithiocarbamates:** latex gloves.
* **Monophase:** thixotropic, one mix."""
            },
            {
                "title": "10. Must-Draw Diagram: Consistencies & Automix Gun",
                "content": """Draw a scale from putty to light body, with detail rising and filler falling. Beside it, draw an automix gun and label the spiral tip, cartridge, plunger, trigger and intraoral tip. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Condensation vs Addition Silicone (TPR p2159-2162)",
                "headers": ["Point", "Condensation silicone", "Addition silicone"],
                "rows": [
                    ["Synonym", "Polysiloxane", "Polyvinyl siloxane"],
                    ["By-product", "Ethyl alcohol", "Hydrogen in some"],
                    ["Stability", "Low", "Excellent, long term"],
                    ["Inhibited by latex", "Not stated", "Yes"]
                ]
            },
            {
                "title": "Polyether vs Addition Silicone (TPR p2161-2162)",
                "headers": ["Point", "Polyether", "Addition silicone"],
                "rows": [
                    ["Stiffness", "Very stiff", "Less rigid"],
                    ["Water", "Imbibes", "Hydrophobic; hydrophilic types imbibe"],
                    ["Safety", "Catalyst may sensitize", "None named"],
                    ["Weak teeth", "Avoid", "Better suited"]
                ]
            }
        ],
        "must_draw": "Scale of consistencies from putty to light body; automix gun with five labelled parts.",
        "viva_questions": [
            "Name the four elastomers. (Answer: Polysulphide, condensation silicone, polyether and addition silicone [TPR p2157].)",
            "Which material is properly called rubber base? (Answer: Polysulphide; also mercaptan or thiokol rubber [TPR p2157].)",
            "What is the usual catalyst of polysulphide? (Answer: Lead dioxide [TPR p2158].)",
            "What are the by-products of polysulphide? (Answer: Water and lead sulphides [TPR p2158].)",
            "When must polysulphide be poured? (Answer: Within an hour, after elastic recovery [TPR p2158].)",
            "What shortens its working time? (Answer: Humidity above 60% and temperature above 25 degrees C [TPR p2158].)",
            "What is the by-product of condensation silicone? (Answer: Ethyl alcohol [TPR p2159].)",
            "Why must the field be dry with silicone? (Answer: It is hydrophobic and traps air bubbles if there is moisture [TPR p2159].)",
            "What is the synonym of polyether? (Answer: Epimine [TPR p2160].)",
            "Why is polyether avoided with periodontally weak teeth? (Answer: It is very rigid after setting [TPR p2161].)",
            "How long can pouring of polyether be delayed? (Answer: Even a day [TPR p2161].)",
            "What is the synonym of addition silicone? (Answer: Polyvinyl siloxane [TPR p2161].)",
            "Why is palladium added to addition silicone? (Answer: To absorb hydrogen, so that the cast can be poured immediately [TPR p2161].)",
            "Why are latex gloves avoided with addition silicone? (Answer: Dithiocarbamates in the gloves inhibit setting [TPR p2161].)",
            "Give the four consistencies. (Answer: Putty, heavy, medium or regular, and light body [TPR p2162].)",
            "Why is light body kept thin? (Answer: It undergoes the most polymerization shrinkage [TPR p2163].)",
            "What is a monophase material? (Answer: A medium body, thixotropic material used both in the tray and in the syringe [TPR p2163].)",
            "Which elastomer cannot be automixed? (Answer: Polysulphide, because it is too sticky [TPR p2165].)",
            "Give two advantages of automixing. (Answer: A homogeneous mix with fewer voids, and less waste and chairside time [TPR p2164-2165].)",
            "Which elastomer is the most expensive? (Answer: Polyether [TPR p2162].)"
        ]
    },
    {
        "id": "fpd_ch37_trays_triple_tray",
        "title": "FPD Impressions III: Trays, Adhesives & the Triple Tray (Closed-Mouth) Technique",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Impression Making",
        "reading_time": "8 min read",
        "key_points": [
            "Three trays: stock, custom and triple (TPR p2166-2168).",
            "Metal stock trays are preferred: rigid and not distorted (TPR p2166; TP2 p653).",
            "Custom trays give a uniform thickness, so there is less distortion (TPR p2167; TP2 p654).",
            "A triple tray records the prepared teeth, the opposing teeth and the bite at once (TPR p2168).",
            "It is meant for a single, less extensive unit; not more than one casting per quadrant (TPR p2168; TP2 p655).",
            "It needs stable interdigitation that gives a vertical stop (TP2 p654-655).",
            "The crossbar must lie distal to the last tooth (TP2 p655).",
            "Press on the unprepared side (TPR p2188), or on both sides equally (TP2 p655), to remove it.",
            "Tray adhesive: silicone adhesive, alcohol and a colourant (TPR p2169)."
        ],
        "clinical_pearl": "Rehearse the closure before mixing. The whole result depends on the patient biting in maximum intercuspation, and the opposite side shows whether they have.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3167; not a past university paper):

* **Short notes:** Triple trays; Impression techniques for FPD.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Custom tray versus stock tray; Tray adhesives; Closed-mouth impression; Making a cast from a triple tray impression.
* **Brief Answers (2 Marks each):** (1) Why the name triple tray? (2) Two disadvantages of a triple tray; (3) Composition of tray adhesive; (4) Retention features of a stock tray; (5) Position of the crossbar."""
            },
            {
                "title": "2. Stock & Custom Trays",
                "content": """**Time, expense and accuracy** decide the choice, along with the material and technique *(TPR p2166)*.

| Point | Stock tray | Custom tray |
| :--- | :--- | :--- |
| **What** | Prefabricated, metal or plastic | Made for each patient |
| **Advantages** | No fabrication time or cost; reusable *(TPR p2167)*; readily available; metal is **rigid** *(TP2 p653)* | **Less material; uniform thickness**, so less distortion *(both)*; more **hygienic**, single patient *(TP2 p654)* |
| **Disadvantages** | Approximate fit, **uneven thickness**, more distortion *(TPR p2167)*; more material *(both)*; must be **sterilized** *(TP2 p653)* | More **time** *(both)*; more expensive *(TPR p2167)*; not for patients **sensitive to acrylic** *(TP2 p654)* |

**Retention in a stock tray** *(TPR p2166)*: perforations, rim locks and tray adhesive."""
            },
            {
                "title": "3. Tray Adhesive",
                "content": """* **Purpose** *(TPR p2169)*: holds the impression in the tray during removal from the mouth. Elastomers do **not** stick to acrylic *(TP2 p654)*.
* **Composition** *(TPR p2169)*: **silicone adhesive, alcohol and a colourant**.
* **Storage:** dark bottle, closed at once after use, away from sunlight.
* Use the adhesive made **for that material**."""
            },
            {
                "title": "4. Triple Tray: Principle & Case Selection",
                "content": """**Other names** *(TP2 p654)*: closed bite double arch, dual quad tray, double arch, Accu-bite, closed mouth impression.

**Why "triple"?** *(TPR p2168)* It records three things: the **prepared and adjacent teeth**, the **opposing teeth**, and the **maximum intercuspal bite**.

**The tray** *(TP2 p655)*: a plastic frame with a plastic sieve and a handle. The **crossbar** must lie **distal to the last tooth**.

### Indications

* A **single unit**, less extensive restorations in each arch *(TPR p2168)*.
* Enough **interdigitation** of natural teeth to give a vertical stop and keep the vertical dimension *(TP2 p654-655)*.
* Enough **space distal** to the last tooth *(TP2 p655)*.

### Advantages

* No need for an **articulator** *(TPR p2168)*. TP2 *(p655)* still mounts the casts on a hinge articulator.
* **Less material** *(both)* and **less time**, as both arches are recorded together *(TP2 p655)*.
* Less **deformation of the mandible** from opening *(TPR p2168)*.
* **Maximum intercuspation** is recorded more accurately *(TP2 p655)*.

### Disadvantages

* Distorted if the patient does not close properly *(TPR p2169)*; the tray is **not rigid** *(TP2 p655)*.
* **Uneven distribution** of material *(both)*.
* **Eccentric occlusion** must be checked and adjusted at delivery *(TPR p2169)*.
* Not for more than **one casting per quadrant** *(TP2 p655)*."""
            },
            {
                "title": "5. Triple Tray: Clinical Steps",
                "content": """**Single impression, double mix (putty and light body), with an automixer** *(TPR p2188)*:

1. Select the tray. Check that it does not interfere with **maximum intercuspation**. Let the patient **practise closing**.
2. Remove the retraction cord. Inject **light body** round the abutment and on the opposing teeth.
3. At the same time, the assistant loads **both sides** of the tray with putty. Machine mixers: **Pentamix, Sympress**.
4. Seat the tray and have the patient close. Check the bite on the **opposite side**.
5. After setting, remove it with pressure on the **unprepared side** while helping the patient to open *(TPR)*. TP2 *(p655)*: the patient opens **slowly**, the tray stays on one arch, and **bilateral pressure** removes it with least distortion.

All earlier techniques in the chapter are **open-mouth**. This one is **closed-mouth** *(TPR p2188)*."""
            },
            {
                "title": "6. Making the Cast from a Triple Tray",
                "content": """**TPR method: a plaster index acts as the articulator** *(p2193-2196)*

1. Pour the **preparation side in die stone** and the **opposing side in dental stone**. Add retention tags. Let them set.
2. Make a **plaster base** and place the mandibular side on it. Extend the base **posteriorly** and cut a **T-shaped index**. Let it set.
3. Apply **separating medium**. Pour plaster on the base and over the upper part of the impression. Let it set.
4. Separate the impression. The upper part fits into the index, which works as a **hinge articulator**.

**Eccentric occlusion cannot be checked** *(TPR p2193)*.

**TP2 method** *(p655)*: pour die stone in the preparation, box and pour both arches, and mount on a **hinge articulator with an incisal pin** to keep the vertical dimension."""
            },
            {
                "title": "7. Errors & Corrections",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Patient bites in a wrong position *(TPR p2169)* | Wrong occlusion, distortion | Practise; check the opposite side |
| Crossbar on a tooth *(TP2 p655)* | Patient cannot close fully | Place it distal to the last tooth |
| One-sided pull on removal *(TP2 p655)* | Distortion | Bilateral pressure |
| Used for several castings *(TP2 p655)* | Poor fit | Full arch impression |
| Adhesive of another brand *(TPR p2169)* | Material separates from the tray | Use the maker's own adhesive |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Triple:** preparation, opposing teeth, bite.
* **Crossbar:** distal to the last tooth.
* **One casting** per quadrant.
* **Index:** T-shaped, posterior.
* **Mandible flexes on opening;** a closed mouth avoids this.
* **Adhesive:** silicone adhesive, alcohol, colourant."""
            },
            {
                "title": "10. Must-Draw Diagram: Triple Tray",
                "content": """Draw upper and lower teeth closed on a thin mesh, with putty on both sides, light body round the preparation and the crossbar behind the last tooth. Add the plaster base with its T-shaped index. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Stock vs Custom vs Triple Tray (TPR p2166-2169; TP2 p653-655)",
                "headers": ["Point", "Stock", "Custom", "Triple"],
                "rows": [
                    ["Made", "Ready-made", "For each patient", "Ready-made mesh frame"],
                    ["Material used", "More", "Less", "Less"],
                    ["Thickness", "Uneven", "Uniform", "Uneven"],
                    ["Mouth", "Open", "Open", "Closed"],
                    ["Best for", "Putty-wash", "Heavy with light body; single mix", "One unit"]
                ]
            }
        ],
        "must_draw": "Triple tray in section between closed teeth, with putty on both sides, light body on the preparation and crossbar distal; plaster base with T index.",
        "viva_questions": [
            "Name the trays used for FPD impressions. (Answer: Stock, custom and triple trays [TPR p2166-2168].)",
            "Why are metal stock trays preferred? (Answer: They are rigid and do not distort [TPR p2166; TP2 p653].)",
            "How is material retained in a stock tray? (Answer: Perforations, rim locks and tray adhesive [TPR p2166].)",
            "What is the main advantage of a custom tray? (Answer: Uniform thickness, so less distortion from polymerization shrinkage [TPR p2167; TP2 p654].)",
            "In whom is an acrylic custom tray avoided? (Answer: Patients sensitive to acrylic [TP2 p654].)",
            "What does tray adhesive contain? (Answer: Silicone adhesive, alcohol and a colourant [TPR p2169].)",
            "Why is it called a triple tray? (Answer: It records the prepared teeth, the opposing teeth and the maximum intercuspal bite [TPR p2168].)",
            "Give two other names of the triple tray technique. (Answer: Closed bite double arch method and Accu-bite; also dual quad tray [TP2 p654].)",
            "What is the main indication of a triple tray? (Answer: A single unit, less extensive restoration [TPR p2168].)",
            "How many castings per quadrant are allowed? (Answer: Not more than one [TP2 p655].)",
            "Where should the crossbar lie? (Answer: Distal to the last tooth of the arch [TP2 p655].)",
            "How does a closed mouth help accuracy? (Answer: It reduces the deformation of the mandible that occurs on opening [TPR p2168].)",
            "How is the closure verified? (Answer: By checking the occlusion on the opposite side [TPR p2188].)",
            "How is the set triple tray removed? (Answer: Pressure on the unprepared side [TPR p2188]; bilateral pressure in TP2 [p655].)",
            "What cannot be checked on a cast made with a plaster index? (Answer: Eccentric occlusion [TPR p2193].)",
            "What shape is the plaster index? (Answer: T-shaped [TPR p2194].)",
            "Which stone goes in the preparation side? (Answer: Die stone; dental stone on the opposing side [TPR p2193].)"
        ]
    },
    {
        "id": "fpd_ch37_single_double_techniques",
        "title": "FPD Impressions IV: Single & Double Impression Techniques, Putty-Wash & Custom Tray",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Impression Making",
        "reading_time": "10 min read",
        "key_points": [
            "Single impression: the tray enters the mouth once. It may be single mix or double mix (TPR p2170).",
            "Double impression: high viscosity first, space created, then low viscosity wash (TPR p2170).",
            "Single mix (monophase) needs a custom tray (TPR p2170).",
            "Custom tray spacer: two sheets of baseplate wax, 3 mm, with four stops; keep the tray 24 h (TPR p2170-2171).",
            "TP2 uses a tinfoil spacer, two sheets (p654).",
            "Putty-wash space is made with a polyethylene sheet or by scraping (TPR p2176, p2185).",
            "Putty stays in the mouth about 2 min; the cord 8-10 min (TPR p2176).",
            "Seat every tray from posterior to anterior, so that excess escapes forwards (TPR p2171, p2177)."
        ],
        "clinical_pearl": "Say whether you are counting trips or mixes. Single or double impression counts how often the tray enters the mouth. Single or double mix counts the viscosities.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3167; not a past university paper):

* **Essay:** What are the objectives of impression and classify and discuss the technique of recording impression of fixed partial denture.
* **Short notes:** Impression techniques for FPD; Double mix double impression technique in crown and bridge.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Putty-wash technique; Custom tray for FPD impressions; Single mix technique.
* **Brief Answers (2 Marks each):** (1) Single impression versus double impression; (2) Purpose of the polyethylene sheet; (3) Why seat the tray from the back? (4) Storage time of a resin tray; (5) Duration of putty in the mouth."""
            },
            {
                "title": "2. Classification",
                "content": """### TPR *(p2170)*: by tray insertions and viscosities

1. **Single impression** (tray inserted once)
    * **Single mix:** one viscosity
    * **Double mix:** two viscosities
2. **Double impression:** high viscosity impression, **space created**, second impression with low viscosity

Both can be made with stock, custom or triple trays. **Single impression with single mix needs a custom tray**, because thickness must be uniform.

### TP2 *(p652)*: by tray

* **Stock tray, putty-wash:** double mix; single mix
* **Custom tray:** single mix
* **Closed bite double arch** (triple tray)
* **Copper tube**
* **Post space**

### The same technique, two names

| Technique | TPR name | TP2 name |
| :--- | :--- | :--- |
| Putty first, wash later | **Double impression** | **Double mix putty-wash** |
| Putty and light body together | **Single impression, double mix** | **Single mix putty-wash** |
| Heavy or medium with light body in a custom tray | **Single impression, double mix** | **Single mix** |

TP2 "single mix" means that both viscosities are used **simultaneously**. State which book's name you are using."""
            },
            {
                "title": "3. Single Impression, Double Mix: Custom Tray & Automixer",
                "content": """### The tray *(TPR p2170-2171)*

* **Autopolymerizing resin** over **two sheets of baseplate wax (3 mm)**. TP2 *(p654)*: two sheets of **tinfoil** as spacer.
* **Four** widely placed **tissue stops** on nonfunctional tooth surfaces, to orient the tray.
* Extend **3-5 mm from the gingival margin** and **3 mm beyond the distal tooth**. The palate need not be covered.
* Remove the wax after the final set. Keep the tray at room temperature for about **24 h** to reduce distortion.

### Steps *(TPR p2171)*

1. Try in the tray and correct its extension.
2. Place the **retraction cord**.
3. Paint **adhesive** inside and over the **borders**.
4. Fit the light body cartridge with its spiral and intraoral tip.
5. Remove the cord and dry gently.
6. Inject **light body** at the margin. Start at the **distal embrasure** and follow the material. Then cover the edentulous spaces and posterior occlusal surfaces.
7. At the same time, the assistant fills the tray with **heavy body**.
8. Seat from **posterior to anterior** and hold still until set.
9. Check the set. Remove with a **snap**.
10. Rinse with water at room temperature and dry with short bursts of air.

TP2 *(p654)* is the same in principle: adhesive, **medium** body in the tray, light body syringed round the tooth."""
            },
            {
                "title": "4. Single Impression, Single Mix (Monophase)",
                "content": """The steps are as above, but **one regular body or monophase material** fills **both the tray and the syringe** *(TPR p2175)*. It works because the material is **thixotropic** *(TPR p2163)*. A **custom tray is compulsory** *(TPR p2170)*."""
            },
            {
                "title": "5. Double Impression, Method 1: Putty-Wash with Spacer",
                "content": """One of the most commonly used methods in fixed prosthodontics *(TPR p2175)*. Hand mixing of addition silicone putty **without latex gloves**.

### First impression *(TPR p2175-2176; TP2 p653)*

1. Select a **stock tray** and coat it with adhesive.
2. Mix the putty, roll it into a **cylinder** and load the tray.
3. Cover it with a **polyethylene sheet**. It gives **space** for the wash, and blocks undercuts so that the tray goes back easily.
4. Seat with a **rocking motion**. Hold for about **2 min** and remove *(TPR)*.
5. Peel off the sheet. Trim excess with a sharp knife *(TPR)*. TP2 also **scrapes** the area of the preparation.

### Second impression *(TPR p2176-2177)*

1. Isolate, dry and place the **cord for 8-10 min**.
2. Dispense **equal lengths** of light body base and catalyst on a large pad (**6 x 8 inches**) or a glass slab.
3. Mix first in a **circular** motion, then a **figure of eight**, flattening the mix to remove voids.
4. Load **half into the syringe** and the rest over the putty, without overfilling.
5. Remove the cord. **Syringe** the abutments and other areas.
6. Seat from **posterior to anterior** with **vertical force** until it goes no further.
7. Remove after setting."""
            },
            {
                "title": "6. Double Impression, Method 2: Scraping",
                "content": """No sheet is used *(TPR p2185)*. After the putty sets, cut it away:

* **around the prepared tooth**
* in the **interdental spaces**
* over the **palatal surface**, as escape ways for excess light body

Use a **putty cutter** or a surgical blade. Then make the wash as in Method 1."""
            },
            {
                "title": "7. Single Mix Putty-Wash with a Stock Tray (TP2)",
                "content": """Putty and light body are used **together** *(TP2 p653-654)*.

1. Load putty into the stock tray.
2. Syringe light body around the preparation.
3. Make the full mouth impression with the loaded tray.

TPR describes the same idea with a **triple tray** *(p2188)*."""
            },
            {
                "title": "8. Errors & Corrections",
                "content": """| Error | Result | Correction |
| :--- | :--- | :--- |
| Thick light body | More shrinkage *(TPR p2163)* | Close-fitting space |
| Latex gloves with addition silicone putty | Slow or failed set *(TPR p2176)* | Avoid latex |
| Tray used soon after making | Resin distortion *(TPR p2171)* | Wait 24 h |
| No space for the wash | Wash is displaced; pressure on the putty (extra) | Sheet or scraping |
| Mix not flattened | Voids *(TPR p2176)* | Figure-of-eight motion |
| Monophase in a stock tray | Uneven shrinkage *(TPR p2170)* | Custom tray |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Trips:** single or double impression. **Viscosities:** single or double mix.
* **Wax 3 mm, 4 stops, 24 h.**
* **Tray:** 3-5 mm from the gingiva, 3 mm behind the last tooth.
* **Putty 2 min. Cord 8-10 min.**
* **Pad 6 x 8 inches.** Circle, then figure of eight.
* **Seat:** back to front. **Remove:** snap.
* **Most used:** putty with light body *(TPR p2211)*."""
            },
            {
                "title": "10. Must-Draw Diagram: Putty-Wash Technique",
                "content": """Draw three sections of a tray over a prepared tooth: putty with the sheet; putty with a space; space filled with light body. Beside them, draw a custom tray with its wax spacer and stops. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Single vs Double Impression Technique (TPR p2170-2188)",
                "headers": ["Point", "Single impression", "Double impression"],
                "rows": [
                    ["Tray enters the mouth", "Once", "Twice"],
                    ["Material", "One or two viscosities, together", "High viscosity, then low"],
                    ["Space for the wash", "Not made separately", "Sheet or scraping"],
                    ["Usual tray", "Custom or triple", "Stock"]
                ]
            },
            {
                "title": "Spacer vs Scraping in Putty-Wash (TPR p2176, p2185)",
                "headers": ["Point", "Method 1", "Method 2"],
                "rows": [
                    ["Space from", "Polyethylene sheet", "Putty cutter or blade"],
                    ["When", "While the putty is soft", "After the putty has set"],
                    ["Undercuts", "Blocked by the sheet", "Cut away"]
                ]
            }
        ],
        "must_draw": "Three stages of putty-wash in section (sheet, space, wash); custom tray with 3 mm spacer and stops.",
        "viva_questions": [
            "What is a single impression technique? (Answer: The tray is inserted into the mouth only once [TPR p2170].)",
            "What is a double impression technique? (Answer: A high viscosity impression, then space, then a second impression with low viscosity material [TPR p2170].)",
            "Which technique needs a custom tray? (Answer: Single impression with single mix [TPR p2170].)",
            "What does TP2 mean by single mix? (Answer: Both viscosities are used simultaneously [TP2 p653].)",
            "What spacer is used for the custom tray? (Answer: Two sheets of baseplate wax, 3 mm [TPR p2170]; two sheets of tinfoil in TP2 [p654].)",
            "How many tissue stops are made? (Answer: Four, on nonfunctional tooth surfaces [TPR p2170].)",
            "How far does the custom tray extend? (Answer: 3-5 mm from the gingival margin and 3 mm beyond the distal tooth [TPR p2170].)",
            "Why is the tray stored for 24 h? (Answer: To minimize distortion of the resin [TPR p2171].)",
            "Where does syringing of light body begin? (Answer: At the distal embrasure of the abutment [TPR p2171].)",
            "Why is a tray seated from posterior to anterior? (Answer: Excess material flows out anteriorly [TPR p2171, p2177].)",
            "How is the set impression removed? (Answer: With a snap [TPR p2171].)",
            "What are the two jobs of the polyethylene sheet? (Answer: It makes space for the wash and blocks undercuts so that the tray reseats easily [TPR p2176].)",
            "How long is the putty kept in the mouth? (Answer: About 2 min [TPR p2176].)",
            "How long is the cord left in this technique? (Answer: 8-10 min [TPR p2176].)",
            "How is light body mixed by hand? (Answer: Circular motion, then figure of eight, flattening the mix [TPR p2176].)",
            "How is the light body divided? (Answer: Half in the syringe and the rest on the putty [TPR p2176].)",
            "Where is the putty scraped in method 2? (Answer: Around the prepared tooth, interdentally and over the palatal surface [TPR p2185].)",
            "Why does monophase work in both tray and syringe? (Answer: It is thixotropic [TPR p2163].)",
            "Which technique is used most? (Answer: Single or double impression with putty and light body [TPR p2211].)"
        ]
    },
    {
        "id": "fpd_ch37_special_techniques_disinfection",
        "title": "FPD Impressions V: Copper Band, H & H, Matrix & Pin Impressions; Disinfection & Evaluation",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Impression Making",
        "reading_time": "11 min read",
        "key_points": [
            "Copper band repeats only the abutment whose margin is unclear (TPR p2196; TP2 p656).",
            "The band is annealed, extends 1 mm beyond the finish line and carries compound in one-third (TPR p2196).",
            "H and H technique, by Dr Jeff Hoos: closing the mouth forces light body into the sulcus without cord (TPR p2199-2200).",
            "Matrix impression system: Livaditis, 1998 (TPR p2200).",
            "Four forces in displacement: retraction, displacement, collapsing, relapsing (TPR p2200).",
            "Pinholes are filled with a slow lentulo spiral, clockwise, or a plastic bristle (TPR p2207-2209).",
            "2% glutaraldehyde for 10 min for silicones and polysulphide (TPR p2210; TP2 p656).",
            "Hydrocolloids, polyethers and hydrophilic silicones are sprayed with 1:10 hypochlorite, never immersed (TPR p2210)."
        ],
        "clinical_pearl": "Decide disinfection by one question: does this material absorb water? If it does, spray it and bag it. If it does not, soak it.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3167; not a past university paper):

* **Short notes:** Disinfection of impressions; Impression techniques for FPD.

**Predicted** (no past university papers in workspace):

* **Short Notes (5 Marks each):** Copper band impression; Matrix impression system; Hydraulic and hydrophobic technique; Impressions for pin retained restorations.
* **Brief Answers (2 Marks each):** (1) Who developed the H and H technique? (2) Who described the matrix system? (3) Disinfectant for polyether; (4) Use of a lentulo spiral; (5) Five points checked in a set impression."""
            },
            {
                "title": "2. Copper Band Impression",
                "content": """**Indication:** the margins of one or two of several abutments are not clear, so only those are repeated *(both)*. Also a **single** prepared tooth *(TP2 p655)*.

### Preparing the band

* Select it. **Anneal**: heat in a flame and quench in **alcohol** *(TPR p2196)*.
* It should extend **1 mm beyond the finish line** with minimal **blanching** *(TPR p2196)*. TP2 *(p656)*: adapt it well, trim and round the margin area, and make an **orientation hole on the facial surface**.

### Procedure

1. Coat the fingers with **petroleum jelly**. Soften **green stick compound** *(both)*.
2. Fill **one-third** of the tube and place it on the tooth, leaving space for the impression material *(TPR p2196-2197)*. Do not push deep; record only part of the occlusal surface *(TP2 p656)*.
3. Remove the band with a **Backhaus towel clamp**. Cut **holes** for retention and coat the inside with **adhesive** *(TPR p2197)*.
4. Clean and isolate. **TPR** *(p2197)*: fill the band with **medium** body and seat it. **TP2** *(p656)*: syringe **light** body over the tooth and seat the band.
5. Remove, box and pour in **die stone**. Trim it to a long tapered base for easy handling *(TPR p2197)*.

| Advantages *(TP2 p656)* | Disadvantages |
| :--- | :--- |
| Whole impression need not be repeated | Extra impression *(TP2)* |
| Accurate finish line | The die is **difficult to orient** to the others *(both)* |"""
            },
            {
                "title": "3. Hydraulic & Hydrophobic (H and H) Technique",
                "content": """Developed by **Dr Jeff Hoos** *(TPR p2199)*.

**Claim:** an easy, predictable method for crowns with **subgingival finish lines**, with **no tissue retraction, haemostasis or isolation**, and less pain *(TPR p2199)*.

1. Make a **double arch** impression in a quadrant tray with a **thixotropic addition silicone bite registration** material. It records the tooth down to the gingiva *(TPR p2200)*.
2. After the initial set, hold it on the **opposing arch** and ask the patient to **open**.
3. Wash and dry the prepared tooth. Put a little **low viscosity** addition silicone in the **cervical area** of the impression.
4. The patient **closes**. The **hydraulic force** drives the material into the sulcus and pushes out **saliva and blood**.

**Disadvantages:** all those of closed-mouth impressions and dual arch trays *(TPR p2200)*.

The name fits the mechanism: hydraulic pressure, and a hydrophobic material that displaces fluid (the second part is **extra**)."""
            },
            {
                "title": "4. Matrix Impression System",
                "content": """Described by **Livaditis in 1998** *(TPR p2200)*. A **custom matrix** controls the sulcus and carries material to the subgingival areas.

**Four forces in gingival displacement during impressions:** **retraction, displacement, collapsing, relapsing** *(TPR p2200)*.

| Layer *(TPR p2200-2202)* | Material | Job |
| :--- | :--- | :--- |
| **Matrix** | Occlusal or bite registration elastomer; one piece or several | Fits each preparation |
| **Inside the matrix** | **Medium** body | Records detail; pushes out air and fluid |
| **Over the matrix** | Putty or **heavy** body in a **stock tray** | Picks up the matrix; records the other teeth |

1. Make the matrix over the preparations. Remove it after setting.
2. Trim it **interproximally and internally** to set dimensions. Apply adhesive.
3. Remove the cord. Fill the matrix with medium body and syringe the same material on the teeth.
4. Seat the matrix.
5. Seat the loaded stock tray over it for the whole arch.

**Advantages:** sulcus is cleaned as material is delivered; complex impressions are simpler; good **sulcular flange**; **tearing almost eliminated**; no voids *(TPR p2200-2201)*."""
            },
            {
                "title": "5. Pin & Post Space Impressions",
                "content": """### Lentulo spiral

* Use it at **slow speed, clockwise**, to carry light body into the pinhole *(both)*. It prevents air bubbles *(TPR p2208)*.
* **Increase the speed while withdrawing**, so the material is not pulled out *(TPR p2207-2208)*.
* An **orthodontic wire** coated with adhesive stabilizes the material *(both)*.
* Then cover the tooth with light body and seat the tray, as in the **double impression** technique *(TPR p2208)*.

### Prefabricated plastic pin or bristle *(TPR p2208-2209)*

1. Choose a bristle matching the **final drill** of the kit. Cut it to fit the tray.
2. Place one in each pinhole. Inject material all round its head.
3. The bristles come out **with the impression**. Apply **separating medium** on them and pour the cast.
4. The bristle stays in the cast. The wax pattern is made on it, and it burns out. The casting then carries the pin.

### Post space or pinhole with irreversible hydrocolloid *(TP2 p656-657)*

1. Apply a **separating medium**.
2. Inject **light bodied** material and carry it in with a lentulo spiral.
3. Stabilize with **orthodontic wire** (preferred) or an elastomeric bristle, coated with **methyl cellulose** adhesive.
4. **Before it gels**, seat the tray with medium or heavy bodied irreversible hydrocolloid, so that both gel as one.
5. Remove carefully.

TPR *(p2155)* does not accept alginate for the final FPD impression, so state that this method is from TP2. The dowel core belongs to Chapter 45."""
            },
            {
                "title": "6. Disinfection of Impressions",
                "content": """**Why** *(TPR p2210)*: prevents **cross-infection** and protects auxiliary and laboratory staff. Done properly, it does not affect accuracy or surface detail.

**First** rinse under tap water and dry with an air syringe.

**Five chemical groups:** glutaraldehydes, chlorine compounds, phenolic compounds, iodophors, phenolic glutaraldehydes.

| Material *(TPR p2210)* | Disinfectant | Method |
| :--- | :--- | :--- |
| **Silicones, polysulphide** | **2% glutaraldehyde** | **Soak 10 min** |
| **Hydrocolloids, hydrophilic addition silicones, polyethers** | **Sodium hypochlorite 1:10** | **Spray**, store in a plastic bag; **never immerse**, as they absorb moisture |

TP2 *(p656)* disinfects **all** impressions in 2% glutaraldehyde before pouring and makes no exception. Prefer the TPR table for materials that absorb water."""
            },
            {
                "title": "7. Evaluation of the Impression",
                "content": """Inspect after disinfection and before pouring *(TPR p2211)*:

| Check | What a fault means |
| :--- | :--- |
| **Retention** of material to the tray | Any separation distorts the cast (effect is extra) |
| **Streaks** of base or catalyst | Not mixed properly |
| **Tray showing** through | Is it in a critical area? |
| **Voids, folds, creases** | Judge how critical they are |
| **Extension** beyond the margins | Must be adequate all round |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Hoos:** H and H. **Livaditis, 1998:** matrix.
* **Copper band:** anneal, quench in alcohol, 1 mm beyond, one-third compound, Backhaus clamp.
* **Lentulo:** slow, clockwise; faster on the way out.
* **Glutaraldehyde 2%, 10 min.** **Hypochlorite 1:10**, spray.
* **Polyether:** never soak.
* **Streaks:** poor mixing."""
            },
            {
                "title": "10. Must-Draw Diagram: Copper Band & Matrix System",
                "content": """Draw a copper band on a prepared tooth with compound above and elastomer below, and the band 1 mm beyond the finish line. Beside it, draw the three layers of the matrix system with arrows into the sulcus. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "H and H Technique vs Matrix System (TPR p2199-2202)",
                "headers": ["Point", "H and H", "Matrix"],
                "rows": [
                    ["Name", "Dr Jeff Hoos", "Livaditis, 1998"],
                    ["Mouth", "Closed", "Open"],
                    ["Retraction cord", "Not needed", "Used, then removed"],
                    ["First material", "Bite registration in a quadrant tray", "Bite registration matrix"],
                    ["Second material", "Low viscosity", "Medium body"]
                ]
            },
            {
                "title": "Soak vs Spray Disinfection (TPR p2210)",
                "headers": ["Point", "Soak", "Spray"],
                "rows": [
                    ["Materials", "Silicones, polysulphide", "Hydrocolloids, polyethers, hydrophilic addition silicones"],
                    ["Agent", "2% glutaraldehyde", "Sodium hypochlorite 1:10"],
                    ["Then", "10 min", "Store in a plastic bag"]
                ]
            }
        ],
        "must_draw": "Copper band impression in section (band, compound, elastomer); matrix system in three layers with flow into the sulcus.",
        "viva_questions": [
            "When is a copper band impression used? (Answer: When the margins of one or two of several abutments were not recorded clearly [TPR p2196; TP2 p656].)",
            "How is a copper band annealed? (Answer: Heated in a flame and quenched in alcohol [TPR p2196].)",
            "How far does the band extend? (Answer: 1 mm beyond the finish line with minimal blanching [TPR p2196].)",
            "How much of the band is filled with compound? (Answer: One-third [TPR p2196; TP2 p656].)",
            "Which clamp removes the band? (Answer: Backhaus towel clamp [TPR p2197].)",
            "What is the main drawback of the copper band? (Answer: The die is difficult to orient to the other dies [TPR p2196; TP2 p656].)",
            "Who developed the H and H technique? (Answer: Dr Jeff Hoos [TPR p2199].)",
            "What does H and H stand for? (Answer: Hydraulic and hydrophobic [TPR p2199].)",
            "What makes the hydraulic force? (Answer: The patient closing the mouth, which compresses the low viscosity material into the sulcus [TPR p2200].)",
            "Who described the matrix impression system? (Answer: Livaditis, in 1998 [TPR p2200].)",
            "Name the four forces of displacement during impressions. (Answer: Retraction, displacement, collapsing and relapsing [TPR p2200].)",
            "Which material goes inside the matrix? (Answer: Medium body elastomer [TPR p2201].)",
            "How is a lentulo spiral used? (Answer: Slow speed, clockwise; faster while withdrawing [TPR p2207-2208].)",
            "What stabilizes the material in a pinhole? (Answer: An orthodontic wire coated with adhesive [TPR p2208; TP2 p657].)",
            "How is a plastic bristle chosen? (Answer: To match the final drill used for the pinhole [TPR p2208].)",
            "Which adhesive does TP2 use on the wire? (Answer: Methyl cellulose [TP2 p657].)",
            "Name five disinfectant groups. (Answer: Glutaraldehydes, chlorine compounds, phenolic compounds, iodophors and phenolic glutaraldehydes [TPR p2210].)",
            "How is a silicone impression disinfected? (Answer: Soaked in 2% glutaraldehyde for 10 min [TPR p2210].)",
            "How is a polyether impression disinfected? (Answer: Sprayed with 1:10 sodium hypochlorite and stored in a plastic bag [TPR p2210].)",
            "Why is polyether not immersed? (Answer: It absorbs moisture [TPR p2210].)",
            "What do streaks in the impression show? (Answer: Base and catalyst were not mixed properly [TPR p2211].)"
        ]
    }
]
