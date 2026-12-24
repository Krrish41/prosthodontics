# -*- coding: utf-8 -*-
"""
Prosthodontics Pro -- Section 3: Fixed Partial Dentures
Chapter 39: Shade Selection and Lab Communication
Sources merged:

- TPR Reference (Textbook of Prosthodontics, 2nd edn), Ch 39, PDF pages 2266-2297
- TP2 Reference (Textbook of Prosthodontics, Second Source): no matching chapter;
  only its glossary wording is used (PDF pages 780, 804, 816, 847)

Batch F5 Scope, Chapter 39 (3 Essay Topics):

1. Colour Science: Light, Mixing, Munsell & CIELAB (TPR p2268-2279)
2. Colour Perception, Metamerism & Shade Guides (TPR p2279-2288)
3. Shade Selection Guidelines, Distribution Chart & Lab Communication (TPR p2288-2297)
"""

CHAPTERS = [
    {
        "id": "fpd_ch39_colour_science",
        "title": "Shade Selection I: Colour, Light, Munsell & CIELAB Systems",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Shade Selection and Lab Communication",
        "reading_time": "7 min read",
        "key_points": [
            "Visible light: 400-700 nm (TPR p2269).",
            "Additive system mixes light: red, green, blue are primary. Subtractive system mixes pigment: yellow, cyan, magenta are primary (TPR p2269-2270).",
            "Dental ceramics use both systems (TPR p2270).",
            "Complementary colours lie opposite each other on the wheel; mixed, they give an achromatic result (TPR p2276).",
            "Munsell (1915): hue, chroma, value. More descriptive (TPR p2272).",
            "CIELAB (1976): L∗, a∗, b∗. More quantitative; colour difference is Delta E (TPR p2272, p2277-2278).",
            "Value is the most important dimension for shade matching (TPR p2277).",
            "Natural teeth: hue 6 YR to 9.3 Y, value 4-8, chroma 0-6 (TPR p2279)."
        ],
        "clinical_pearl": "If no tab matches perfectly, take the lighter one. A light crown can be stained darker later. A crown that is too dark cannot easily be made lighter (the second reason is extra; TPR p2277 gives only the staining).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3168; not a past university paper): the bank has no question on colour science alone. Its short notes on shade guides, shade selection guidelines and metamerism are in the next two topics, and this topic is their base.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the dimensions of colour. Discuss the systems used to describe colour and their importance in shade selection.
* **Short Notes (5 Marks each):** Munsell colour order system; CIELAB system; Additive and subtractive colour mixing.
* **Brief Answers (2 Marks each):** (1) Define hue; (2) Define chroma; (3) Define value; (4) What are complementary colours? (5) What does 5R 4/6 mean?"""
            },
            {
                "title": "2. Definitions",
                "content": """TPR gives no quoted GPT definitions in this chapter. Its own wording:

> **Colour:** "Colour is the visual perception of light that permits the differentiation of otherwise similar objects." *(TPR Reference, p2297)*

> **Hue:** "It is the particular variety of a colour." *(TPR Reference, p2273)*

> **Chroma:** "It is the intensity or saturation of the colour." *(TPR Reference, p2276)*

> **Value:** "It is the brightness or the relative amount of darkness or lightness in the hue." *(TPR Reference, p2276)*

**Glossary wording in TP2:**

> **Hue:** "often referred to as the basic color, hue is the quality of sensation according to which an observer is aware of the varying wave lengths of radiant energy." *(TP2 Reference, p804)*

> **Chroma:** "the purity of a color, or its departure from white or gray"; "the intensity of a distinctive hue; saturation of a hue." *(TP2 Reference, p780)*

> **Value:** "the quality by which a light color is distinguished from a dark color, the dimension of a color that denotes relative blackness or whiteness (grayness, brightness). Value is the only dimension of color that may exist alone." *(TP2 Reference, p847)*"""
            },
            {
                "title": "3. Colour and Light",
                "content": """* The colour of an object depends on the light that **enters the eye from that object** *(TPR p2269)*.
* **Light** is visible energy, part of the radiant energy spectrum. Wavelength is measured in **nanometres (nm)**.

| Part of the spectrum *(TPR p2269)* | Examples |
| :--- | :--- |
| **Shorter** than visible | Ultraviolet, X-rays, gamma rays, cosmic rays |
| **Visible: 400-700 nm** | What the eye sees |
| **Longer** than visible | Infrared, microwaves, television, radio, electrical waves |"""
            },
            {
                "title": "4. Colour Mixing",
                "content": """| Point | Additive (light mixture) *(TPR p2269)* | Subtractive (pigment mixture) *(TPR p2270)* |
| :--- | :--- | :--- |
| **Primary colours** | Red, green, blue | Yellow, cyan, magenta |
| **Mix 1** | Red + green = **yellow** | Yellow + cyan = **green** |
| **Mix 2** | Green + blue = **cyan** | Cyan + magenta = **blue** |
| **Mix 3** | Red + blue = **magenta** | Magenta + yellow = **red** |
| **All three** *(Figs 39.1, 39.2)* | **White** | **Black** |
| **Applies to** | Lights and illuminants only | Painting and printing |

* The **secondary** colours of one system are the **primary** colours of the other.
* **Dental ceramics** use both concepts *(TPR p2270)*."""
            },
            {
                "title": "5. Colour Wheel",
                "content": """* Primary and secondary colours arranged in a circle, made by **bending the spectrum** *(TPR p2271)*.
* **Complementary colours** are directly **opposite** each other, for example **yellow and blue** *(TPR p2276)*.
* A colour mixed with its complementary gives an **achromatic** (colourless) result. So does a mixture of the **three primaries** *(TPR p2276)*."""
            },
            {
                "title": "6. Munsell Colour Order System",
                "content": """Developed by **Albert Henry Munsell in 1915**. Colour has **three dimensions**: hue, chroma and value *(TPR p2272-2277)*.

| Dimension | Meaning | Scale |
| :--- | :--- | :--- |
| **Hue** | The basic colour; separates one colour family from another; fixed by **wavelength** | **10 families**, each divided into **10 segments**. The middle of red is **5R** |
| **Chroma** | Intensity or saturation | Starts at **0** (achromatic) and rises. Colours are **weak, moderate or strong** |
| **Value** | Lightness or darkness; an **achromatic** distinction | **Black 0, white 10.** Low value is dark, high value is light |

**The ten hue families** *(TPR p2276)*: red (R), yellow-red (YR), yellow (Y), green-yellow (GY), green (G), blue-green (BG), blue (B), purple-blue (PB), purple (P), red-purple (RP).

**Notation HV/C** *(TPR p2277)*: **5R 4/6** = hue medium red, value 4, chroma 6."""
            },
            {
                "title": "7. Why Value Matters Most",
                "content": """For shade matching, **value is the most important** characteristic *(TPR p2277)*:

1. Value differences are seen easily, **even by people untrained** in colour.
2. They are seen **even from a distance**.
3. If a perfect match is not possible, choose the **lighter shade**, which can be modified later by **staining**."""
            },
            {
                "title": "8. CIELAB System & Colour of Human Teeth",
                "content": """Introduced in **1976** by the International Commission on Illumination (**CIE**). For the first time colour could be written in **numbers**, and the difference between two colours calculated with a **formula** *(TPR p2277)*. The method used in dentistry is the uniform colour space **CIE L∗a∗b∗**.

| Coordinate *(TPR p2278)* | Positive | Negative | Range |
| :--- | :--- | :--- | :--- |
| **L∗** (lightness) | 100 = absolute white | 0 = absolute black | 0 to 100 |
| **a∗** | Red | Green | -90 to 70 |
| **b∗** | Yellow | Blue | -80 to 100 |

**Delta E** is the **colour difference**; equal values stand for equally perceived shade steps.

### Colour of human teeth *(TPR p2279, spectrophotometer studies)*

| Dimension | Range | What it tells you |
| :--- | :--- | :--- |
| **Hue** | **6 YR to 9.3 Y** | Teeth lie between yellow-red and yellow |
| **Value** | **4 to 8** | Lighter part of the scale; very dark teeth are uncommon |
| **Chroma** | **0 to 6** | Lower part of the scale; no strong colours |"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **400-700 nm.** RGB is light; YCM is pigment.
* **Opposites cancel:** yellow and blue give no colour.
* **Munsell 1915; CIE 1976.**
* **HV/C:** 5R 4/6 is hue, value, chroma, in that order.
* **a is red-green; b is yellow-blue; L is light-dark.**
* **Teeth:** 6 YR to 9.3 Y, value 4-8, chroma 0-6."""
            },
            {
                "title": "10. Must-Draw Diagram: Munsell Solid & Colour Mixing",
                "content": """Draw a vertical value axis from black 0 to white 10, a ring round it for hue, and an arrow outward for chroma. Beside it, draw the two sets of three overlapping circles for additive and subtractive mixing. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Munsell vs CIELAB (TPR p2272-2278)",
                "headers": ["Point", "Munsell", "CIELAB"],
                "rows": [
                    ["Year", "1915", "1976"],
                    ["By", "Albert Henry Munsell", "International Commission on Illumination"],
                    ["Nature", "Visually descriptive", "Quantitative"],
                    ["Terms", "Hue, chroma, value", "L∗, a∗, b∗"],
                    ["Lightness scale", "0 to 10", "0 to 100"],
                    ["Colour difference", "Judged by eye", "Calculated: Delta E"]
                ]
            },
            {
                "title": "Hue vs Chroma vs Value (TPR p2273-2277)",
                "headers": ["Point", "Hue", "Chroma", "Value"],
                "rows": [
                    ["Meaning", "Basic colour", "Saturation", "Lightness"],
                    ["Scale", "10 families", "0 upwards", "0 black to 10 white"],
                    ["In teeth", "6 YR to 9.3 Y", "0 to 6", "4 to 8"],
                    ["Can exist alone", "No", "No", "Yes (TP2 p847)"]
                ]
            }
        ],
        "must_draw": "Munsell solid with value axis, hue ring and chroma arrow; additive and subtractive circles with their secondary colours.",
        "viva_questions": [
            "What is the range of visible light? (Answer: 400 to 700 nm [TPR p2269].)",
            "Name the primary colours of the additive system. (Answer: Red, green and blue [TPR p2269].)",
            "Name the primary colours of the subtractive system. (Answer: Yellow, cyan and magenta [TPR p2270].)",
            "Red and green light give which colour? (Answer: Yellow [TPR p2269].)",
            "Which mixing system applies to dental ceramics? (Answer: Both additive and subtractive [TPR p2270].)",
            "What are complementary colours? (Answer: Colours directly opposite each other on the colour wheel, such as yellow and blue [TPR p2276].)",
            "What happens when complementary colours are mixed? (Answer: The result is achromatic [TPR p2276].)",
            "Name the two systems for describing colour. (Answer: Munsell colour order system and CIELAB colour system [TPR p2272].)",
            "Who developed the Munsell system and when? (Answer: Albert Henry Munsell, 1915 [TPR p2272].)",
            "Name the three dimensions of colour. (Answer: Hue, chroma and value [TPR p2272].)",
            "How many hue families are there? (Answer: Ten, each divided into ten segments [TPR p2276].)",
            "What does 5R 4/6 mean? (Answer: Hue medium red, value 4 and chroma 6 [TPR p2277].)",
            "Which dimension matters most in shade matching, and why? (Answer: Value; its differences are noticed even by untrained people and from a distance [TPR p2277].)",
            "If no tab matches perfectly, which shade is chosen? (Answer: The lighter one, because it can be modified by staining later [TPR p2277].)",
            "What do L∗, a∗ and b∗ stand for? (Answer: L∗ is lightness, a∗ is red to green, b∗ is yellow to blue [TPR p2278].)",
            "What is Delta E? (Answer: The colour difference between two objects in CIELAB [TPR p2278].)",
            "Give the hue, value and chroma ranges of natural teeth. (Answer: Hue 6 YR to 9.3 Y, value 4 to 8, chroma 0 to 6 [TPR p2279].)"
        ]
    },
    {
        "id": "fpd_ch39_perception_shade_guides",
        "title": "Shade Selection II: Colour Perception, Metamerism, Shade Guides & Electronic Devices",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Shade Selection and Lab Communication",
        "reading_time": "7 min read",
        "key_points": [
            "Colour perception needs three things: observer, object, light source (TPR p2279).",
            "Metamerism: an object seems to have different colours under different light sources (TPR p2281).",
            "Ideal light: spectrally balanced, close to 5500 K (TPR p2281).",
            "Vita Lumin: 1956, 16 tabs, 4 hue groups A-D, chroma 1-4 (TPR p2283).",
            "Chromascop: 20 tabs, 5 hue groups, chroma 10-40 (TPR p2284).",
            "Vita 3D-Master: 26 tabs, 5 value groups; value is chosen first (TPR p2285).",
            "Colourimeter example: Shade Eye. Spectrophotometer example: Easyshade (TPR p2286-2287).",
            "The shade guide should match the porcelain the technician uses (TPR p2282, p2290)."
        ],
        "clinical_pearl": "Choose the shade under a colour corrected light, then check it under another source. A match that holds under both is less likely to surprise the patient outdoors.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3168; not a past university paper):

* **Short notes:** Shade guides; Metamerism.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Discuss the factors that affect colour perception. Describe the shade guides used in fixed prosthodontics.
* **Short Notes (5 Marks each):** Light sources for shade selection; Vita 3D-Master; Electronic shade taking devices.
* **Brief Answers (2 Marks each):** (1) Define metamerism; (2) Ideal colour temperature; (3) Parts of a shade tab; (4) Order of selection in Vita Lumin; (5) Two electronic devices."""
            },
            {
                "title": "2. Metamerism: Definition",
                "content": """> **Metamerism:** "An object appears to be having different colours when viewed under different light sources." *(TPR Reference, p2281)*

> **Metamerism (glossary wording):** "pairs of objects that have different spectral curves but appear to match when viewed in a given hue exhibit metamerism." *(TP2 Reference, p816)*

**The two differ.** TPR speaks of **one object** that changes colour. The TP2 glossary speaks of a **pair** that matches only under one condition, and warns that metamerism should not be confused with **flair or colour constancy**, where a single colour changes with the light.

**Significance:** a crown can match the teeth in the operatory and mismatch in daylight.

**To minimize it** *(TPR p2280)*: select first with a **colour corrected light**, then **check with other sources**."""
            },
            {
                "title": "3. Factors in Colour Perception",
                "content": """| Factor | What affects it *(TPR p2279-2280)* | What to do |
| :--- | :--- | :--- |
| **Observer** | Perception is **subjective**: age, length of exposure of the eye, fatigue, illness, **colour blindness** | Know your own deficiency; rely on a **trained assistant or technician** |
| **Object** | Light is **absorbed, reflected, transmitted or refracted**. Parts of one object transmit light differently. Light scattered from walls and furniture adds colour | Keep the operatory in **neutral colours** |
| **Light source** | Each source has its own colour distribution | Use a **colour corrected light** near **5500 K** |"""
            },
            {
                "title": "4. Light Sources",
                "content": """**Common sources** *(TPR p2280)*: natural daylight, incandescent light (dental chair), fluorescent light (operatory). **LED** lights are also used now.

* **Daylight varies:** its hue differs in the morning, at noon, in the afternoon and on cloudy days.
* **Colour corrected lights** give a more uniform distribution. Examples: **Demetron Shade Light, Vita-Lite**.
* **Ideal:** spectrally balanced, colour temperature close to **5500 K** *(TPR p2281)*.

| Source *(Table 39.1, TPR p2281)* | Colour temperature (K) |
| :--- | :--- |
| White LED light | 2700 |
| Incandescent bulb | 2900 |
| Warm fluorescent bulb | 3000 |
| Cool white fluorescent bulb | 4200 |
| **Ideal for shade selection** | **About 5500** |
| Overcast sky | 6500 |"""
            },
            {
                "title": "5. The Shade Tab",
                "content": """**Parts** *(TPR p2282-2283, Fig. 39.8)*: **opaque backing, neck, body, incisal**.

**How a tab differs from a real crown** *(TPR p2282)*:

* Made of **high fusing porcelain**, with **no metal backing**.
* Its porcelain is **much thicker** than on the restoration.

**For metal-ceramic restorations**, a shade with a **lower value** may be beneficial *(TPR p2282)*. This does not agree with the general rule on p2277, which prefers the **lighter** shade when no tab matches. Give the general rule first, and this as the metal-ceramic exception.

The porcelain manufacturer should supply **powders in the same shades** as the guide."""
            },
            {
                "title": "6. The Three Common Shade Guides",
                "content": """| Point | Vita Lumin Vacuum *(TPR p2283)* | Ivoclar Vivadent Chromascop *(TPR p2284)* | Vita 3D-Master *(TPR p2285)* |
| :--- | :--- | :--- | :--- |
| **Tabs** | **16** | **20** | **26** |
| **Main groups** | **4 by hue: A-D** | **5 by hue**: 1 white, 2 light yellow, 3 dark yellow, 4 grey, 5 brown | **5 by value: 1-5** |
| **Within a group** | Chroma **1-4** | Chroma **10-40** | Hue **L** (yellow), **M** (middle), **R** (red); then chroma |
| **Order of choice** | Hue, chroma, value | Hue, chroma, value | **Value, hue, chroma** |
| **Note** | **First** shade guide, Vita Zahnfabrik, **1956** | | Claimed the most scientific; tabs **evenly spread** in the colour space |"""
            },
            {
                "title": "7. Electronic Shade Taking Devices",
                "content": """They record the colour of the tooth electronically and improve the understanding of colour perception. They are **more expensive** *(TPR p2286)*.

| Point | Colourimeter *(TPR p2286-2287)* | Spectrophotometer *(TPR p2287-2288)* |
| :--- | :--- | :--- |
| **Measures** | **Absorbance** of different wavelengths; filters select the wavelength absorbed the most | **Reflection or transmission** of a material as a function of wavelength |
| **Example** | **Shade Eye** (Shofu) | **Easyshade** (Vita) |

TPR describes the colourimeter as measuring absorbance "in a solution"; that is the laboratory instrument from which the dental device takes its name (last point extra)."""
            },
            {
                "title": "8. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| One light source only | Metamerism | Check under a second source |
| Coloured walls, furniture | False hue | Neutral operatory |
| Dentist with colour deficiency | Wrong hue | Trained assistant or technician |
| Guide of another porcelain system | Crown does not match the tab | Use the guide of the technician's porcelain |
| Long staring | Tired eye | Short looks, rest on grey |

*(compiled from TPR p2279-2282, p2290)*"""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **Three Os and L:** observer, object, light.
* **5500 K** is ideal; overcast sky 6500; LED 2700.
* **16, 20, 26** tabs: Lumin, Chromascop, 3D-Master.
* **3D-Master starts with value.** The other two start with hue.
* **First guide:** Vita, 1956.
* **Shade Eye** is a colourimeter; **Easyshade** is a spectrophotometer."""
            },
            {
                "title": "10. Must-Draw Diagram: Shade Tab & Three Factors",
                "content": """Draw a shade tab on its handle and label incisal, body, neck and opaque backing. Beside it, draw a triangle of light source, object and observer. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hue-Based vs Value-Based Shade Guides (TPR p2283-2285)",
                "headers": ["Point", "Vita Lumin, Chromascop", "Vita 3D-Master"],
                "rows": [
                    ["Chosen first", "Hue", "Value"],
                    ["Then", "Chroma, value", "Hue, chroma"],
                    ["Tabs", "16; 20", "26"],
                    ["Spread in the colour space", "Uneven", "Even"]
                ]
            },
            {
                "title": "Visual vs Electronic Shade Matching (TPR p2282, p2286)",
                "headers": ["Point", "Visual", "Electronic"],
                "rows": [
                    ["Tool", "Shade guide", "Colourimeter, spectrophotometer"],
                    ["Depends on", "Observer and light", "Instrument"],
                    ["Cost", "Low", "High"],
                    ["Result", "Tab number", "Measured shade"]
                ]
            }
        ],
        "must_draw": "Shade tab with incisal, body, neck and opaque backing; triangle of light source, object and observer; row of light sources by colour temperature.",
        "viva_questions": [
            "Name the three factors in colour perception. (Answer: The observer, the object and the light source [TPR p2279].)",
            "Define metamerism. (Answer: An object appears to have different colours when viewed under different light sources [TPR p2281].)",
            "How does the TP2 glossary define metamerism? (Answer: As pairs of objects with different spectral curves that appear to match when viewed in a given hue [TP2 p816].)",
            "How is metamerism minimized? (Answer: Select the shade under colour corrected light, then check it under other sources [TPR p2280].)",
            "What is the ideal colour temperature for shade selection? (Answer: Close to 5500 K [TPR p2281].)",
            "Give two colour corrected lights. (Answer: Demetron Shade Light and Vita-Lite [TPR p2280].)",
            "What is the colour temperature of an incandescent bulb and of an overcast sky? (Answer: 2900 K and 6500 K [TPR p2281].)",
            "Why should the operatory be neutral in colour? (Answer: Light scattered from walls and furniture changes the colour of the object [TPR p2279-2280].)",
            "Name the parts of a shade tab. (Answer: Opaque backing, neck, body and incisal [TPR p2282-2283].)",
            "How does a shade tab differ from a metal-ceramic crown? (Answer: It has no metal backing and its porcelain is much thicker [TPR p2282].)",
            "Which was the first shade guide? (Answer: Vita, introduced by Vita Zahnfabrik in 1956 [TPR p2283].)",
            "How is Vita Lumin arranged? (Answer: 16 tabs in four hue groups A to D, with chroma 1 to 4 [TPR p2283].)",
            "How is Chromascop arranged? (Answer: 20 tabs in five hue groups, with chroma 10 to 40 [TPR p2284].)",
            "How is Vita 3D-Master arranged? (Answer: 26 tabs in five value groups; hues L, M and R; then chroma [TPR p2285].)",
            "In which guide is value chosen first? (Answer: Vita 3D-Master [TPR p2285].)",
            "Name the two types of electronic shade device with examples. (Answer: Colourimeter, Shade Eye; spectrophotometer, Easyshade [TPR p2286-2287].)",
            "What does a spectrophotometer measure? (Answer: Reflection or transmission of a material as a function of wavelength [TPR p2287].)"
        ]
    },
    {
        "id": "fpd_ch39_selection_lab_communication",
        "title": "Shade Selection III: Guidelines, Shade Distribution Chart & Lab Communication",
        "badge": "15-Mark Essay Model",
        "category": "Fixed Partial Dentures: Shade Selection and Lab Communication",
        "reading_time": "7 min read",
        "key_points": [
            "Match the shade at the start of the appointment, before teeth dehydrate and eyes tire (TPR p2290).",
            "Patient upright, teeth at the operator's eye level, viewing distance 10 inches (TPR p2290).",
            "Scan the whole guide quickly and discard the worst matches first (TPR p2290).",
            "Look for 5 seconds at a time; rest the eyes on neutral grey (TPR p2290).",
            "Squint to judge value (TPR p2290).",
            "Shade distribution chart: match incisal, middle and cervical thirds separately (TPR p2288).",
            "As translucency increases, value decreases (TPR p2288).",
            "Written work authorization prevents most try-in problems (TPR p2295)."
        ],
        "clinical_pearl": "Shade first, preparation after. A dry tooth looks different from a moist one, so a shade taken at the end of a long visit is unreliable.",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """**From the textbook's question bank** (TPR p3168; not a past university paper):

* **Short notes:** Shade selection guidelines for FPDs.

**Predicted** (no past university papers in workspace):

* **Long Essay (15 Marks):** Describe the procedure of shade selection for a metal-ceramic fixed partial denture and how the shade is communicated to the laboratory.
* **Short Notes (5 Marks each):** Shade distribution chart; Laboratory prescription form; Changes in tooth colour and surface with age.
* **Brief Answers (2 Marks each):** (1) When is the shade selected? (2) Viewing distance; (3) Why rest the eyes on grey? (4) Why squint? (5) Two things noted as characterization."""
            },
            {
                "title": "2. Prepare the Room, the Patient & the Teeth",
                "content": """| Step | What to do *(TPR p2290)* | Why |
| :--- | :--- | :--- |
| **Room** | Walls and cabinets **grey or pastel**; colour corrected light | No false colour |
| **Time** | At the **beginning** of the appointment, or at the **diagnostic appointment** | Teeth **dehydrate** and the eye **tires** during work |
| **Patient** | Remove **makeup and heavy jewellery**; cover **bright clothing** | No distraction |
| **Teeth** | Free of **plaque and stains**; kept **moist** | True tooth colour |
| **Position** | Patient **upright**, teeth at the operator's **eye level**; operator **between the patient and the light source**; distance **10 inches** | Standard view |
| **Guide** | The one for the **porcelain the technician uses** | Tab and crown agree |"""
            },
            {
                "title": "3. Step-by-Step Selection",
                "content": """1. **Scan** the whole guide quickly beside the teeth. **Eliminate the worst** matches.
2. Hold the likely tabs next to the tooth. Look for **5 seconds** at a time.
3. Between looks, **rest the eyes** on a neutral **grey** surface.
4. Match **hue, chroma and value** in the order that the guide needs. Judge **value** by **squinting**.
5. **Two close shades:** hold one tab on **each side** of the tooth.
6. **No tab matches:** match the **gingival** portion, then the **incisal** portion, separately.
7. Select first under **corrected light**, then **repeat** under another source.
8. Look for **characterizations**: hypocalcification, craze lines, internal stains. Measure their position with a **periodontal probe** and note it on the chart.
9. **Disinfect** the shade guide.

*(TPR p2290-2291)*"""
            },
            {
                "title": "4. Shade Distribution Chart",
                "content": """**What:** a drawing of the tooth divided into **incisal, middle and cervical** portions. The colour of **each region is matched independently** *(TPR p2288)*. The printed example *(Fig. 39.15)* also divides the tooth lengthwise into three, giving a grid.

**Marked on it:** the shade of each area, **translucent** areas, **hypocalcified** spots, **stains**, craze lines.

**Why:** a single tab number cannot describe a tooth that changes from neck to edge."""
            },
            {
                "title": "5. Translucency, Surface & Age",
                "content": """| Feature | Young tooth | Older tooth |
| :--- | :--- | :--- |
| **Incisal enamel** | Thick, very **translucent** | Lost with function |
| **Buccal enamel** | Thicker | Thinner; **dentine dominates** the shade |
| **Surface** | **Stippling, developmental lobes, ridges, striations** | **Smooth, highly polished** by wear |

*(TPR p2288-2289)*

* As **translucency increases, value decreases** *(TPR p2288)*.
* The surface decides **how much light is reflected**, so it changes the perceived colour.
* Surface character is very hard to describe in words. Some authors advise **custom shade guides or extracted teeth** *(TPR p2289)*."""
            },
            {
                "title": "6. Laboratory Communication",
                "content": """Poor communication between clinician and technician is the usual reason why a restoration must be modified at **try-in**. Prevention: a **written work authorization** *(TPR p2295)*.

### Sample laboratory prescription form *(TPR p2296)*

| Part | Entries |
| :--- | :--- |
| **Names and date** | Patient, doctor, date |
| **Patient details** | Name, age, sex |
| **Type of prosthesis** | All ceramic; PFM with full coverage; PFM with facing; all metal; metal with acrylic |
| **Units** | Number of units; teeth involved, marked on a **tooth chart** |
| **Type of occlusion** | Canine guided; group function; other |
| **Connector** | Nonrigid; rigid |
| **Pontic** | Sanitary; conical; modified ridge-lap; ovate |

The printed form shows no space for the shade, so attach the **shade distribution chart** (last point extra)."""
            },
            {
                "title": "7. Errors & Prevention",
                "content": """| Error | Result | Prevention |
| :--- | :--- | :--- |
| Shade taken after preparation | Dehydrated tooth, tired eye | Select first |
| Long staring at one tab | Eye fatigue | 5 second looks, grey card |
| Lipstick, bright clothes | False colour | Remove or cover |
| One shade for the whole tooth | Flat, artificial crown | Distribution chart |
| Verbal instructions | Changes at try-in | Written prescription |
| Guide not disinfected | Cross-infection | Disinfect after use |"""
            },
            {
                "title": "8. Three Things to Send the Laboratory",
                "content": """1. **Basic shade:** the tab number and the name of the guide.
2. **Shade distribution chart:** regions, translucency, characterization, surface texture and lustre.
3. **Prescription form:** prosthesis, units, occlusion, connector, pontic.

*(compiled from TPR p2282-2297)*. The summary on p2297 says the basic shade is only the **first step**: **translucency, surface texture and lustre** make the restoration look natural."""
            },
            {
                "title": "9. High-Yield Viva Pearls & Rapid Review",
                "content": """* **First step of the visit**, not the last.
* **10 inches, 5 seconds, grey rest.**
* **Squint** for value.
* **Two tabs, two sides.**
* **Neck, then edge**, if nothing matches.
* **More translucent = lower value.**
* **Form:** prosthesis, units, occlusion, connector, pontic."""
            },
            {
                "title": "10. Must-Draw Diagram: Shade Distribution Chart",
                "content": """Draw a labial view of an incisor divided into cervical, middle and incisal thirds and three vertical strips. Write a shade in each area. Mark one hypocalcified spot, one stain and the translucent corners. View the vector version in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Young vs Older Tooth in Shade Selection (TPR p2288-2289)",
                "headers": ["Point", "Young", "Older"],
                "rows": [
                    ["Incisal edge", "Thick, translucent enamel", "Enamel lost"],
                    ["Shade set by", "Enamel and dentine", "Mostly dentine"],
                    ["Surface", "Stippled, lobes, ridges", "Smooth, polished"],
                    ["Instruction to the laboratory", "Texture and translucent edge", "Smooth glaze, little translucency (extra)"]
                ]
            },
            {
                "title": "Shade Tab vs Shade Distribution Chart (TPR p2282, p2288)",
                "headers": ["Point", "Shade tab", "Distribution chart"],
                "rows": [
                    ["Gives", "Basic shade", "Shade of each region"],
                    ["Shows characterization", "No", "Yes"],
                    ["Form", "Porcelain sample", "Drawing"]
                ]
            }
        ],
        "must_draw": "Labial view of an incisor divided into thirds with a shade in each region, a hypocalcified spot, a stain and translucent corners; operator, patient and light in position at 10 inches.",
        "viva_questions": [
            "When should the shade be selected? (Answer: At the beginning of the appointment, or at the diagnostic appointment [TPR p2290].)",
            "Why not at the end? (Answer: The teeth are dehydrated and the operator's eye is fatigued [TPR p2290].)",
            "How is the patient positioned? (Answer: Upright, with the teeth at the operator's eye level [TPR p2290].)",
            "Where does the operator stand? (Answer: Between the patient and the light source [TPR p2290].)",
            "What is the viewing distance? (Answer: 10 inches [TPR p2290].)",
            "How long is each observation? (Answer: About 5 seconds [TPR p2290].)",
            "How is eye fatigue avoided? (Answer: By quick looks and by resting the eyes on a neutral grey surface [TPR p2290].)",
            "How is value judged better? (Answer: By squinting the eyes [TPR p2290].)",
            "How do you choose between two close shades? (Answer: Hold one tab on each side of the tooth [TPR p2290].)",
            "What if no tab matches? (Answer: Match the gingival portion and then the incisal portion separately [TPR p2290-2291].)",
            "What should the state of the teeth be? (Answer: Clean, free of stains, and moist [TPR p2290].)",
            "Which shade guide should be used? (Answer: The one that corresponds to the technician's porcelain [TPR p2290].)",
            "What is a shade distribution chart? (Answer: A drawing in which the incisal, middle and cervical portions are matched independently [TPR p2288].)",
            "What happens to value as translucency increases? (Answer: It decreases [TPR p2288].)",
            "Why do older teeth show more dentine colour? (Answer: The enamel becomes thinner, so dentine dominates the shade [TPR p2288].)",
            "Name three characterizations. (Answer: Hypocalcification, craze lines and internal stains [TPR p2291].)",
            "With what is their position measured? (Answer: A periodontal probe [TPR p2291].)",
            "How are most laboratory misunderstandings prevented? (Answer: By a written work authorization [TPR p2295].)",
            "Name four headings on the laboratory prescription. (Answer: Type of prosthesis, type of occlusion, connector design and type of pontic [TPR p2296].)"
        ]
    }
]
