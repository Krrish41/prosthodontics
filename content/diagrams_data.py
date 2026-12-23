# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, intuitive analogies, and active-recall flashcards
for Prosthodontics Pro (Section 1, Chapter 2: Diagnosis & Treatment Planning).
Zero textbook images or Unicode emojis.
"""


def generate_svg_schematic(ch_id, title):
    """Generates clean, responsive, original inline SVG schematics for Prosthodontics Pro."""

    if "diagnosis_evaluation_history" in ch_id:
        return '''<svg viewBox="0 0 820 430" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="34" fill="#38bdf8" font-size="15" font-weight="700" text-anchor="middle">COMPLETE DENTURE DIAGNOSTIC TRIAGE &amp; HOUSE (1950) MENTAL ATTITUDE MATRIX</text>

            <!-- Top Observation Bar -->
            <rect x="40" y="54" width="740" height="62" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="8"/>
            <text x="410" y="76" fill="#7dd3fc" font-size="12" font-weight="700" text-anchor="middle">1. CHAIRSIDE OBSERVATION (WALK-IN ASSESSMENT)</text>
            <text x="410" y="98" fill="#cbd5e1" font-size="11" text-anchor="middle">Gait • Physiologic Age • Facial Expression • Complexion • Speech (Hypernasality/Hoarseness) • Breathing • Personality</text>

            <line x1="410" y1="116" x2="410" y2="140" stroke="#38bdf8" stroke-width="2"/>
            <polygon points="405,138 415,138 410,146" fill="#38bdf8"/>

            <!-- House 4 Cards -->
            <g transform="translate(40, 150)">
                <rect width="174" height="145" fill="#101a33" stroke="#10b981" stroke-width="1.5" rx="8"/>
                <rect width="174" height="30" fill="#065f46" rx="8"/>
                <text x="87" y="20" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">CLASS I: PHILOSOPHICAL</text>
                <text x="12" y="52" fill="#cbd5e1" font-size="10.5">• Rational &amp; composed</text>
                <text x="12" y="72" fill="#cbd5e1" font-size="10.5">• Accepts CD as normal</text>
                <text x="12" y="92" fill="#cbd5e1" font-size="10.5">• Adapts rapidly</text>
                <text x="87" y="128" fill="#34d399" font-size="11" font-weight="700" text-anchor="middle">BEST PROGNOSIS</text>
            </g>

            <g transform="translate(228, 150)">
                <rect width="174" height="145" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="8"/>
                <rect width="174" height="30" fill="#0369a1" rx="8"/>
                <text x="87" y="20" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">CLASS II: EXACTING</text>
                <text x="12" y="52" fill="#cbd5e1" font-size="10.5">• Methodical &amp; precise</text>
                <text x="12" y="72" fill="#cbd5e1" font-size="10.5">• Demands full details</text>
                <text x="12" y="92" fill="#cbd5e1" font-size="10.5">• Needs extra patience</text>
                <text x="87" y="128" fill="#7dd3fc" font-size="10.5" font-weight="700" text-anchor="middle">GOOD IF UNDERSTANDING</text>
            </g>

            <g transform="translate(416, 150)">
                <rect width="174" height="145" fill="#101a33" stroke="#f59e0b" stroke-width="1.5" rx="8"/>
                <rect width="174" height="30" fill="#b45309" rx="8"/>
                <text x="87" y="20" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">CLASS III: INDIFFERENT</text>
                <text x="12" y="52" fill="#cbd5e1" font-size="10.5">• Apathetic, unmotivated</text>
                <text x="12" y="72" fill="#cbd5e1" font-size="10.5">• Ignores instructions</text>
                <text x="12" y="92" fill="#cbd5e1" font-size="10.5">• Educate or refuse tx</text>
                <text x="87" y="128" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">QUESTIONABLE / POOR</text>
            </g>

            <g transform="translate(604, 150)">
                <rect width="176" height="145" fill="#101a33" stroke="#ef4444" stroke-width="1.5" rx="8"/>
                <rect width="176" height="30" fill="#b91c1c" rx="8"/>
                <text x="88" y="20" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">CLASS IV: HYSTERICAL</text>
                <text x="12" y="52" fill="#cbd5e1" font-size="10.5">• Emotionally unstable</text>
                <text x="12" y="72" fill="#cbd5e1" font-size="10.5">• Excitable, apprehensive</text>
                <text x="12" y="92" fill="#cbd5e1" font-size="10.5">• Psychiatric referral 1st</text>
                <text x="88" y="128" fill="#f87171" font-size="10.5" font-weight="700" text-anchor="middle">UNFAVOURABLE</text>
            </g>

            <!-- Bottom History & Casts Bar -->
            <rect x="40" y="318" width="740" height="86" fill="#101a33" stroke="#0ea5e9" stroke-width="1.5" rx="8"/>
            <text x="410" y="340" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">2. CASE HISTORY &amp; DIAGNOSTIC CAST VERIFICATION</text>
            <text x="410" y="362" fill="#cbd5e1" font-size="10.5" text-anchor="middle">General Info &amp; Habits • 3-5 Day Diet Log • Medical &amp; Medication Screen (Xerostomia / Diuretics / Psychotropics)</text>
            <text x="410" y="384" fill="#94a3b8" font-size="10.5" text-anchor="middle">Chief Complaint (Verbatim) • Current Denture &amp; Pre-Extraction Records • Facebow-Mounted &amp; Surveyed Diagnostic Casts</text>
        </svg>'''

    elif "cd_ch01_ageing_nutrition" in ch_id:
        return '''<svg viewBox="0 0 820 560" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="560" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">AGEING &amp; NUTRITION IN THE EDENTULOUS PATIENT (TPR p44-54)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="276" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FACE OF THE AGED EDENTULOUS PATIENT</text>
            <path d="M70 60 Q128 40 150 78 Q160 96 158 108 L182 142 Q184 152 168 154 L170 164 Q178 172 170 180 L164 184 Q174 190 168 200 L160 204 Q168 222 150 236 Q120 246 96 226 Q84 214 82 196 Q56 150 70 60 Z" fill="#fdba74" stroke="#a16207" stroke-width="2" fill-opacity="0.9"/>
            <path d="M130 104 Q140 98 150 104" fill="none" stroke="#7c2d12" stroke-width="2.5" />
            <circle cx="142" cy="112" r="3" fill="#7c2d12"/>
            <path d="M160 156 Q142 168 140 194" fill="none" stroke="#b91c1c" stroke-width="3" />
            <path d="M126 128 Q134 142 128 158" fill="none" stroke="#7c2d12" stroke-width="1.8" />
            <path d="M160 186 L150 187" fill="none" stroke="#7c2d12" stroke-width="2" />
            <path d="M210 74 L138 134 M141.0 125.5 L138 134 L146.9 132.6" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <text x="214" y="72" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Middle third sags</text>
            <path d="M210 106 L150 166 M152.2 157.3 L150 166 L158.7 163.8" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <text x="214" y="104" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Nasolabial groove deepens</text>
            <path d="M214 160 L174 162 M181.5 157.0 L174 162 L181.9 166.2" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <text x="218" y="157" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Philtrum flattens</text>
            <path d="M214 190 L176 176 M184.8 174.3 L176 176 L181.6 183.0" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <text x="218" y="194" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Upper lip droops over teeth</text>
            <text x="192" y="262" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">All are worse with lost vertical dimension</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="276" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">ORAL TISSUES</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Bone</text>
            <text x="116" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Less quantity and quality</text>
            <text x="14" y="78" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700"></text>
            <text x="116" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Osteoblasts, oestrogen, calcium down</text>
            <text x="14" y="102" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Mucosa</text>
            <text x="116" y="102" fill="#f8fafc" font-size="12" text-anchor="start">Thin, easily abraded</text>
            <text x="14" y="126" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Taste buds</text>
            <text x="116" y="126" fill="#f8fafc" font-size="12" text-anchor="start">60% lost by 75-80 years</text>
            <text x="14" y="150" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Threshold</text>
            <text x="116" y="150" fill="#f8fafc" font-size="12" text-anchor="start">Salty and bitter rise</text>
            <text x="14" y="174" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Saliva</text>
            <text x="116" y="174" fill="#f8fafc" font-size="12" text-anchor="start">Less flow; often the medicines</text>
            <text x="14" y="198" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Swallowing</text>
            <text x="116" y="198" fill="#f8fafc" font-size="12" text-anchor="start">Fewer in a 10 second period</text>
            <text x="14" y="222" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Chewing</text>
            <text x="116" y="222" fill="#f8fafc" font-size="12" text-anchor="start">Less power, less muscle bulk</text>
            <text x="14" y="246" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Opening</text>
            <text x="116" y="246" fill="#f8fafc" font-size="12" text-anchor="start">Mouth opens less wide</text>
            </g>
            <g transform="translate(20, 332)">
            <rect width="384" height="216" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SHARE OF TOTAL CALORIES</text>
            <text x="14" y="59" fill="#f8fafc" font-size="12" text-anchor="start" font-weight="700">Carbohydrate</text>
            <rect x="120" y="44" width="188" height="20" rx="5" fill="#13223e"/>
            <rect x="250" y="44" width="58" height="20" rx="4" fill="#38bdf8"/>
            <text x="322" y="59" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">45-65%</text>
            <text x="14" y="91" fill="#f8fafc" font-size="12" text-anchor="start" font-weight="700">Fat</text>
            <rect x="120" y="76" width="188" height="20" rx="5" fill="#13223e"/>
            <rect x="178" y="76" width="44" height="20" rx="4" fill="#fbbf24"/>
            <text x="322" y="91" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">20-35%</text>
            <text x="14" y="123" fill="#f8fafc" font-size="12" text-anchor="start" font-weight="700">Protein</text>
            <rect x="120" y="108" width="188" height="20" rx="5" fill="#13223e"/>
            <rect x="149" y="108" width="72" height="20" rx="4" fill="#a7f3d0"/>
            <text x="322" y="123" fill="#a7f3d0" font-size="12.5" text-anchor="start" font-weight="700">10-35%</text>
            <text x="14" y="156" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">Fluid: 30 mL/kg/day or 1 mL/kcal</text>
            <text x="14" y="180" fill="#cbd5e1" font-size="12" text-anchor="start">Energy needs fall 30%. Other nutrients do not</text>
            <text x="14" y="200" fill="#cbd5e1" font-size="12" text-anchor="start">(except carbohydrate).</text>
            </g>
            <g transform="translate(416, 332)">
            <rect width="384" height="216" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SIX FACTORS AFFECTING INTAKE</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Physiologic</text>
            <text x="130" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Less activity, thirst and taste</text>
            <text x="14" y="77" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Cognitive</text>
            <text x="130" y="77" fill="#f8fafc" font-size="12" text-anchor="start">Dementia</text>
            <text x="14" y="100" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Oral</text>
            <text x="130" y="100" fill="#f8fafc" font-size="12" text-anchor="start">Dry mouth, loss of teeth</text>
            <text x="14" y="123" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Economic</text>
            <text x="130" y="123" fill="#f8fafc" font-size="12" text-anchor="start">Variety of the diet</text>
            <text x="14" y="146" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Psychological</text>
            <text x="130" y="146" fill="#f8fafc" font-size="12" text-anchor="start">Depression, anxiety, loneliness</text>
            <text x="14" y="169" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Drugs</text>
            <text x="130" y="169" fill="#f8fafc" font-size="12" text-anchor="start">Digoxin, phenytoin, Ca blockers</text>
            <text x="192" y="200" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Counselling starts with a 3-5 day food record</text>
            </g>
            </svg>'''

    elif "cd_ch01_residual_ridge_resorption" in ch_id:
        return '''<svg viewBox="0 0 820 640" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="640" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">RESIDUAL RIDGE RESORPTION (TPR p45-50; TP2 p253-255)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="220" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">ATWOOD'S ORDERS</text>
            <path d="M31 166 L45 82 L54 136 Q65 152 76 136 L85 82 L99 166 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" stroke-linejoin="round"/>
            <path d="M65 146 L55 82 Q49 66 57 44 L73 44 Q81 66 75 82 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <text x="65" y="190" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Order 1</text>
            <text x="65" y="207" fill="#f8fafc" font-size="12" text-anchor="middle">Pre-extraction</text>
            <path d="M161 166 L175 82 L184 136 Q195 152 206 136 L215 82 L229 166 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" stroke-linejoin="round"/>
            <text x="195" y="190" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Order 2</text>
            <text x="195" y="207" fill="#f8fafc" font-size="12" text-anchor="middle">Post-extraction</text>
            <path d="M291 166 L300 108 Q307 84 325 84 Q343 84 350 108 L359 166 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" stroke-linejoin="round"/>
            <text x="325" y="190" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Order 3</text>
            <text x="325" y="207" fill="#f8fafc" font-size="12" text-anchor="middle">High, well rounded</text>
            <path d="M421 166 Q445 136 452 88 Q455 80 458 88 Q465 136 489 166 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" stroke-linejoin="round"/>
            <text x="455" y="190" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Order 4</text>
            <text x="455" y="207" fill="#f8fafc" font-size="12" text-anchor="middle">Knife-edged</text>
            <path d="M551 166 L557 142 Q565 126 585 126 Q605 126 613 142 L619 166 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" stroke-linejoin="round"/>
            <text x="585" y="190" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Order 5</text>
            <text x="585" y="207" fill="#f8fafc" font-size="12" text-anchor="middle">Low, well rounded</text>
            <path d="M681 166 L684 148 Q691 138 701 146 Q715 158 729 146 Q739 138 746 148 L749 166 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" stroke-linejoin="round"/>
            <text x="715" y="190" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Order 6</text>
            <text x="715" y="207" fill="#f8fafc" font-size="12" text-anchor="middle">Depressed</text>
            </g>
            <g transform="translate(20, 276)">
            <rect width="384" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MAXILLARY ARCH, OCCLUSAL VIEW</text>
            <path d="M70 178 L70 110 Q72 46 132 44 Q192 46 194 110 L194 178" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="6,4"/>
            <path d="M88 178 L88 114 Q90 66 132 64 Q174 66 176 114 L176 178" fill="none" stroke="#38bdf8" stroke-width="4" />
            <path d="M46 130 L80 130 M72.3 134.6 L80 130 L72.3 125.4" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <path d="M218 130 L184 130 M191.7 125.4 L184 130 L191.7 134.6" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <path d="M132 34 L132 58 M127.4 50.3 L132 58 L136.6 50.3" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <text x="230" y="76" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">Maxilla</text>
            <text x="230" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Loses buccal and</text>
            <text x="230" y="113" fill="#f8fafc" font-size="12" text-anchor="start">labial bone</text>
            <text x="230" y="138" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">CENTRIPETAL</text>
            <text x="230" y="156" fill="#f8fafc" font-size="12" text-anchor="start">Arch gets smaller</text>
            </g>
            <g transform="translate(416, 276)">
            <rect width="384" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MANDIBULAR ARCH, OCCLUSAL VIEW</text>
            <path d="M92 178 L92 110 Q94 50 142 48 Q190 50 192 110 L192 178" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="6,4"/>
            <path d="M66 178 L82 116 Q96 68 142 66 Q188 68 202 116 L218 178" fill="none" stroke="#fda4af" stroke-width="4" />
            <path d="M142 34 L142 60 M137.4 52.3 L142 60 L146.6 52.3" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <path d="M112 162 L78 162 M85.7 157.4 L78 162 L85.7 166.6" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <path d="M172 162 L206 162 M198.3 166.6 L206 162 L198.3 157.4" fill="none" stroke="#fbbf24" stroke-width="2.5" />
            <text x="236" y="66" fill="#fda4af" font-size="13" text-anchor="start" font-weight="700">Mandible</text>
            <text x="236" y="86" fill="#f8fafc" font-size="12" text-anchor="start">Loses labial bone in</text>
            <text x="236" y="103" fill="#f8fafc" font-size="12" text-anchor="start">front, lingual behind</text>
            <text x="236" y="128" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">CENTRIFUGAL</text>
            <text x="236" y="146" fill="#f8fafc" font-size="12" text-anchor="start">Wider posteriorly</text>
            </g>
            <g transform="translate(20, 482)">
            <rect width="384" height="146" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">RATE</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">First year</text>
            <text x="110" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Maxilla 2-3 mm, mandible 4-5 mm</text>
            <text x="14" y="75" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Then yearly</text>
            <text x="110" y="75" fill="#f8fafc" font-size="12" text-anchor="start">Mandible 0.1-0.2 mm</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Ratio</text>
            <text x="110" y="98" fill="#f8fafc" font-size="12" text-anchor="start">Mandible four times the maxilla</text>
            <text x="14" y="121" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Fastest</text>
            <text x="110" y="121" fill="#f8fafc" font-size="12" text-anchor="start">First 6 months (TP2)</text>
            </g>
            <g transform="translate(416, 482)">
            <rect width="384" height="146" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CAUSE AND PREVENTION</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Anatomic</text>
            <text x="110" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Mandible; short, square face</text>
            <text x="14" y="75" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Metabolic</text>
            <text x="110" y="75" fill="#f8fafc" font-size="12" text-anchor="start">Resorbing up, forming factors down</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Mechanical</text>
            <text x="110" y="98" fill="#f8fafc" font-size="12" text-anchor="start">Night wear, unstable occlusion</text>
            <text x="14" y="121" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Prevent</text>
            <text x="110" y="121" fill="#f8fafc" font-size="12" text-anchor="start">Implants best; overdentures</text>
            </g>
            </svg>'''

    elif "cd_ch01_definitions_surfaces_parts" in ch_id:
        return '''<svg viewBox="0 0 820 470" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="470" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">SURFACES &amp; COMPONENT PARTS OF A COMPLETE DENTURE (TPR p55-62; TP2 p24-27)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THREE SURFACES (CORONAL SECTION)</text>
            <path d="M60 44 L324 44 L324 70 Q318 128 292 132 Q268 128 262 92 Q192 70 122 92 Q116 128 92 132 Q66 128 60 70 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3" />
            <path d="M56 66 Q62 136 92 139 Q121 134 128 98 Q192 78 256 98 Q263 134 292 139 Q322 136 328 66 L340 68 Q338 150 306 160 L278 160 Q256 146 248 112 Q192 94 136 112 Q128 146 106 160 L78 160 Q46 150 44 68 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <path d="M56 66 Q62 136 92 139 Q121 134 128 98 Q192 78 256 98 Q263 134 292 139 Q322 136 328 66" fill="none" stroke="#38bdf8" stroke-width="4" />
            <path d="M44 68 Q46 150 78 160 M106 160 Q128 146 136 112 Q192 94 248 112 Q256 146 278 160 M306 160 Q338 150 340 68" fill="none" stroke="#a7f3d0" stroke-width="4" />
            <path d="M77 160 L107 160 L107 186 L100 194 L92 186 L84 194 L77 186 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <path d="M107 186 L100 194 L92 186 L84 194 L77 186" fill="none" stroke="#fbbf24" stroke-width="4" />
            <path d="M277 160 L307 160 L307 186 L300 194 L292 186 L284 194 L277 186 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <path d="M307 186 L300 194 L292 186 L284 194 L277 186" fill="none" stroke="#fbbf24" stroke-width="4" />
            <text x="192" y="64" fill="#0c4a6e" font-size="12.5" text-anchor="middle" font-weight="700">Impression (intaglio)</text>
            <path d="M192 68 L192 84 M187.4 76.3 L192 84 L196.6 76.3" fill="none" stroke="#0c4a6e" stroke-width="2" />
            <text x="192" y="146" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Polished (cameo)</text>
            <path d="M192 132 L192 102 M196.6 109.7 L192 102 L187.4 109.7" fill="none" stroke="#a7f3d0" stroke-width="2" />
            <text x="192" y="184" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Occlusal</text>
            <path d="M158 184 L114 192 M120.8 186.1 L114 192 L122.4 195.2" fill="none" stroke="#fbbf24" stroke-width="2" />
            <path d="M226 184 L270 192 M261.6 195.2 L270 192 L263.2 186.1" fill="none" stroke="#fbbf24" stroke-width="2" />
            <text x="192" y="222" fill="#cbd5e1" font-size="12.5" text-anchor="middle">Fish (1948): three surfaces</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FOUR PARTS (FRONT VIEW)</text>
            <path d="M56 116 Q52 74 74 60 L104 62 L112 82 L122 60 L184 52 L192 78 L200 52 L262 60 L272 82 L280 62 L310 60 Q332 74 328 116 L322 140 L62 140 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="2" stroke-linejoin="round"/>
            <rect x="66" y="132" width="29" height="27" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="98" y="132" width="29" height="27" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="129" y="132" width="29" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="161" y="132" width="29" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="192" y="132" width="29" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="224" y="132" width="29" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="256" y="132" width="29" height="27" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="287" y="132" width="29" height="27" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <text x="192" y="44" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">V-notch: labial frenum</text>
            <text x="14" y="44" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Buccal frenum</text>
            <text x="370" y="44" fill="#fbbf24" font-size="12" text-anchor="end" font-weight="700">Buccal frenum</text>
            <text x="192" y="104" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Flange</text>
            <text x="192" y="124" fill="#f8fafc" font-size="12" text-anchor="middle">Base carries the teeth</text>
            <text x="14" y="192" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Border:</text>
            <text x="64" y="192" fill="#f8fafc" font-size="12" text-anchor="start">junction of the polished and impression surfaces</text>
            <text x="14" y="212" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Four parts:</text>
            <text x="84" y="212" fill="#f8fafc" font-size="12" text-anchor="start">base, flange, border, teeth</text>
            </g>
            <g transform="translate(20, 292)">
            <rect width="384" height="166" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHAT EACH SURFACE GIVES</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Impression</text>
            <text x="110" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Retention, stability, support</text>
            <text x="14" y="78" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Occlusal</text>
            <text x="110" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Mastication, stability</text>
            <text x="14" y="102" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Polished</text>
            <text x="110" y="102" fill="#f8fafc" font-size="12" text-anchor="start">Retention, stability</text>
            <text x="14" y="126" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Must be</text>
            <text x="110" y="126" fill="#f8fafc" font-size="12" text-anchor="start">Accurate; balanced; smooth</text>
            <text x="14" y="150" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Avoid</text>
            <text x="110" y="150" fill="#f8fafc" font-size="12" text-anchor="start">Voids and nodules</text>
            </g>
            <g transform="translate(416, 292)">
            <rect width="384" height="166" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FLANGE AND BORDER</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Labial flange</text>
            <text x="120" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Lip support</text>
            <text x="14" y="78" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Buccal flange</text>
            <text x="120" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Cheek support; buccal shelf force</text>
            <text x="14" y="102" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Lingual flange</text>
            <text x="120" y="102" fill="#f8fafc" font-size="12" text-anchor="start">Seal with the floor of the mouth</text>
            <text x="14" y="126" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Border long</text>
            <text x="120" y="126" fill="#f8fafc" font-size="12" text-anchor="start">Ulcer, hyperplasia</text>
            <text x="14" y="150" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Border short</text>
            <text x="120" y="150" fill="#f8fafc" font-size="12" text-anchor="start">Peripheral seal lost</text>
            </g>
            </svg>'''

    elif "cd_ch01_denture_teeth_fabrication_steps" in ch_id:
        return '''<svg viewBox="0 0 820 660" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="660" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">STEPS IN FABRICATION &amp; DENTURE TOOTH FORMS (TPR p64-65; TP2 p27-31)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="412" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SEQUENCE OF 16 STEPS (TPR TABLE 1.1)</text>
            <text x="180" y="50" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">CLINIC</text>
            <text x="590" y="50" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">LABORATORY</text>
            <rect x="40" y="60" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">1. Diagnosis, treatment plan</text>
            <rect x="440" y="60" width="300" height="32" rx="7" fill="#4c1d95" stroke="#c4b5fd" stroke-width="1.5"/>
            <text x="590.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">2. Diagnostic casts</text>
            <path d="M324 76 L436 76 M428.3 80.6 L436 76 L428.3 71.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="40" y="103" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="123.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">3. Mouth preparation</text>
            <path d="M440 91 L324 115 M330.6 108.9 L324 115 L332.5 118.0" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="40" y="146" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="166.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">4. Primary impressions</text>
            <path d="M180 136 L180 145 M175.4 137.3 L180 145 L184.6 137.3" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="440" y="146" width="300" height="32" rx="7" fill="#4c1d95" stroke="#c4b5fd" stroke-width="1.5"/>
            <text x="590.0" y="166.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">5. Primary cast, 6. Custom trays</text>
            <path d="M324 162 L436 162 M428.3 166.6 L436 162 L428.3 157.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="40" y="189" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="209.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">7. Secondary impressions</text>
            <path d="M440 177 L324 201 M330.6 194.9 L324 201 L332.5 204.0" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="440" y="189" width="300" height="32" rx="7" fill="#4c1d95" stroke="#c4b5fd" stroke-width="1.5"/>
            <text x="590.0" y="209.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">8. Master cast, 9. Occlusal rims</text>
            <path d="M324 205 L436 205 M428.3 209.6 L436 205 L428.3 200.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="40" y="232" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="252.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">10. Jaw relations</text>
            <path d="M440 220 L324 244 M330.6 237.9 L324 244 L332.5 247.0" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="440" y="232" width="300" height="32" rx="7" fill="#4c1d95" stroke="#c4b5fd" stroke-width="1.5"/>
            <text x="590.0" y="252.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">11. Articulation, 12. Teeth arrangement</text>
            <path d="M324 248 L436 248 M428.3 252.6 L436 248 L428.3 243.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="40" y="275" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="295.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">13. Try-in</text>
            <path d="M440 263 L324 287 M330.6 280.9 L324 287 L332.5 290.0" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="440" y="275" width="300" height="32" rx="7" fill="#4c1d95" stroke="#c4b5fd" stroke-width="1.5"/>
            <text x="590.0" y="295.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">14. Processing</text>
            <path d="M324 291 L436 291 M428.3 295.6 L436 291 L428.3 286.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="40" y="318" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="338.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">15. Denture insertion</text>
            <path d="M440 306 L324 330 M330.6 323.9 L324 330 L332.5 333.0" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="40" y="361" width="280" height="32" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="180.0" y="381.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">16. Review and maintenance</text>
            <path d="M180 351 L180 360 M175.4 352.3 L180 360 L184.6 352.3" fill="none" stroke="#7dd3fc" stroke-width="2" />
            </g>
            <g transform="translate(20, 468)">
            <rect width="780" height="180" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CUSP FORMS</text>
            <path d="M86 108 L86 80 L106 54 L130 91.0 L154 54 L174 80 L174 108 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" stroke-linejoin="round"/>
            <text x="130" y="130" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Anatomic: 33 degrees</text>
            <text x="130" y="148" fill="#f8fafc" font-size="12" text-anchor="middle">Balance possible</text>
            <text x="130" y="165" fill="#cbd5e1" font-size="12" text-anchor="middle">Magnifies horizontal force</text>
            <path d="M346 108 L346 80 L366 66 L390 85.0 L414 66 L434 80 L434 108 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" stroke-linejoin="round"/>
            <text x="390" y="130" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Semi-anatomic: about 20</text>
            <text x="390" y="148" fill="#f8fafc" font-size="12" text-anchor="middle">Sears: protrusive free</text>
            <text x="390" y="165" fill="#cbd5e1" font-size="12" text-anchor="middle">Avery: lateral free</text>
            <path d="M606 108 L606 80 L694 80 L694 108 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" stroke-linejoin="round"/>
            <text x="650" y="130" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Non-anatomic: 0 degrees</text>
            <text x="650" y="148" fill="#f8fafc" font-size="12" text-anchor="middle">Bruxism, resorbed ridge</text>
            <text x="650" y="165" fill="#cbd5e1" font-size="12" text-anchor="middle">Needs ramps or curves to balance</text>
            </g>
            </svg>'''

    elif "clinical_examination" in ch_id:
        return '''<div style="display:flex; flex-direction:column; gap:16px;">
        <!-- Panel 1: Face Forms (Leon Williams) & Facial Profiles -->
        <svg viewBox="0 0 820 300" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="300" fill="#0b1329" rx="12"/>
            <text x="235" y="30" fill="#38bdf8" font-size="13.5" font-weight="700" text-anchor="middle">1. FACE FORMS (LEON WILLIAMS) — Temporal / Zygomatic / Angle</text>
            <line x1="470" y1="20" x2="470" y2="280" stroke="#1e293b" stroke-width="2"/>
            <text x="645" y="30" fill="#38bdf8" font-size="13.5" font-weight="700" text-anchor="middle">2. FACIAL PROFILES (Forehead / Nose / Chin)</text>

            <!-- Square -->
            <g transform="translate(30, 58)">
                <rect x="12" y="10" width="66" height="140" rx="12" fill="#13223e" stroke="#7dd3fc" stroke-width="2.5"/>
                <line x1="12" y1="32" x2="12" y2="128" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,3"/>
                <line x1="78" y1="32" x2="78" y2="128" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,3"/>
                <circle cx="12" cy="36" r="3" fill="#f59e0b"/><circle cx="12" cy="80" r="3" fill="#f59e0b"/><circle cx="12" cy="122" r="3" fill="#f59e0b"/>
                <text x="45" y="176" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">Square</text>
                <text x="45" y="192" fill="#94a3b8" font-size="9.5" text-anchor="middle">Parallel sides</text>
            </g>
            <!-- Square-Tapering -->
            <g transform="translate(135, 58)">
                <path d="M16 20 Q45 8 74 20 L74 88 L60 144 Q45 154 30 144 L16 88 Z" fill="#13223e" stroke="#7dd3fc" stroke-width="2.5"/>
                <line x1="16" y1="26" x2="16" y2="88" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,3"/>
                <line x1="16" y1="88" x2="30" y2="142" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,3"/>
                <text x="45" y="176" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">Sq.-Tapering</text>
                <text x="45" y="192" fill="#94a3b8" font-size="9.5" text-anchor="middle">Upper ||, lower taper</text>
            </g>
            <!-- Tapering -->
            <g transform="translate(245, 58)">
                <path d="M10 22 Q45 8 80 22 L60 144 Q45 154 30 144 Z" fill="#13223e" stroke="#7dd3fc" stroke-width="2.5"/>
                <line x1="10" y1="26" x2="30" y2="142" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,3"/>
                <line x1="80" y1="26" x2="60" y2="142" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,3"/>
                <text x="45" y="176" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">Tapering</text>
                <text x="45" y="192" fill="#94a3b8" font-size="9.5" text-anchor="middle">Converging down</text>
            </g>
            <!-- Ovoid -->
            <g transform="translate(350, 58)">
                <ellipse cx="45" cy="82" rx="34" ry="70" fill="#13223e" stroke="#7dd3fc" stroke-width="2.5"/>
                <text x="45" y="176" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">Ovoid</text>
                <text x="45" y="192" fill="#94a3b8" font-size="9.5" text-anchor="middle">Curved outline</text>
            </g>

            <!-- Facial Profiles -->
            <!-- Class I Straight -->
            <g transform="translate(495, 58)">
                <path d="M35 20 L35 65 L52 88 L35 94 L35 145" fill="none" stroke="#f8fafc" stroke-width="2.5"/>
                <line x1="35" y1="22" x2="35" y2="145" stroke="#10b981" stroke-width="2" stroke-dasharray="4,3"/>
                <circle cx="35" cy="24" r="3.5" fill="#10b981"/><circle cx="35" cy="94" r="3.5" fill="#10b981"/><circle cx="35" cy="142" r="3.5" fill="#10b981"/>
                <text x="40" y="176" fill="#34d399" font-size="11" font-weight="700" text-anchor="middle">Class I</text>
                <text x="40" y="192" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Straight</text>
            </g>
            <!-- Class II Convex -->
            <g transform="translate(600, 58)">
                <path d="M28 20 L42 65 L58 88 L42 94 L24 145" fill="none" stroke="#f8fafc" stroke-width="2.5"/>
                <polyline points="28,24 42,94 24,142" fill="none" stroke="#f59e0b" stroke-width="2" stroke-dasharray="4,3"/>
                <circle cx="28" cy="24" r="3.5" fill="#f59e0b"/><circle cx="42" cy="94" r="3.5" fill="#f59e0b"/><circle cx="24" cy="142" r="3.5" fill="#f59e0b"/>
                <text x="40" y="176" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">Class II</text>
                <text x="40" y="192" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Retrognathic</text>
            </g>
            <!-- Class III Concave -->
            <g transform="translate(705, 58)">
                <path d="M36 20 L28 65 L44 88 L28 94 L46 145" fill="none" stroke="#f8fafc" stroke-width="2.5"/>
                <polyline points="36,24 28,94 46,142" fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,3"/>
                <circle cx="36" cy="24" r="3.5" fill="#38bdf8"/><circle cx="28" cy="94" r="3.5" fill="#38bdf8"/><circle cx="46" cy="142" r="3.5" fill="#38bdf8"/>
                <text x="40" y="176" fill="#7dd3fc" font-size="11" font-weight="700" text-anchor="middle">Class III</text>
                <text x="40" y="192" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Prognathic</text>
            </g>
            <text x="410" y="280" fill="#94a3b8" font-size="10.5" text-anchor="middle">Face form guides artificial anterior tooth shape; facial profile guides anterior tooth selection and arrangement.</text>
        </svg>

        <!-- Panel 2: Arch Forms & Atwood's Residual Ridge Orders I-VI -->
        <svg viewBox="0 0 820 310" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="310" fill="#0b1329" rx="12"/>
            <text x="175" y="30" fill="#38bdf8" font-size="13.5" font-weight="700" text-anchor="middle">3. ARCH FORMS (UPPER/LOWER)</text>
            <line x1="340" y1="20" x2="340" y2="290" stroke="#1e293b" stroke-width="2"/>
            <text x="580" y="30" fill="#38bdf8" font-size="13.5" font-weight="700" text-anchor="middle">4. ATWOOD RESIDUAL RIDGE ORDERS (I - VI)</text>

            <!-- Arch Forms -->
            <g transform="translate(26, 60)">
                <path d="M12 130 L12 45 Q12 22 44 22 Q76 22 76 45 L76 130" fill="none" stroke="#7dd3fc" stroke-width="5" stroke-linecap="round"/>
                <text x="44" y="160" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">Square</text>
            </g>
            <g transform="translate(128, 60)">
                <path d="M8 130 L28 32 Q44 16 60 32 L80 130" fill="none" stroke="#38bdf8" stroke-width="5" stroke-linecap="round"/>
                <text x="44" y="160" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">Tapering</text>
            </g>
            <g transform="translate(230, 60)">
                <path d="M12 130 C8 55 24 20 44 20 C64 20 80 55 76 130" fill="none" stroke="#34d399" stroke-width="5" stroke-linecap="round"/>
                <text x="44" y="160" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">Ovoid</text>
            </g>

            <!-- Atwood Orders I-VI cross-sections -->
            <g transform="translate(362, 65)">
                <path d="M5 125 L14 45 L46 45 L55 125 Z" fill="#13223e" stroke="#7dd3fc" stroke-width="2"/>
                <rect x="20" y="12" width="20" height="35" rx="4" fill="#f8fafc" stroke="#38bdf8" stroke-width="1.5"/>
                <text x="30" y="150" fill="#f8fafc" font-size="10" font-weight="700" text-anchor="middle">Order I</text>
                <text x="30" y="165" fill="#94a3b8" font-size="9" text-anchor="middle">Pre-ext.</text>
            </g>
            <g transform="translate(436, 65)">
                <path d="M5 125 L15 48 L22 48 L24 72 L36 72 L38 48 L45 48 L55 125 Z" fill="#13223e" stroke="#7dd3fc" stroke-width="2"/>
                <text x="30" y="150" fill="#f8fafc" font-size="10" font-weight="700" text-anchor="middle">Order II</text>
                <text x="30" y="165" fill="#94a3b8" font-size="9" text-anchor="middle">Post-ext.</text>
            </g>
            <g transform="translate(510, 65)">
                <path d="M5 125 L14 55 Q30 35 46 55 L55 125 Z" fill="#13223e" stroke="#10b981" stroke-width="2.5"/>
                <text x="30" y="150" fill="#34d399" font-size="10" font-weight="700" text-anchor="middle">Order III</text>
                <text x="30" y="165" fill="#94a3b8" font-size="9" text-anchor="middle">High round</text>
            </g>
            <g transform="translate(584, 65)">
                <path d="M5 125 L26 48 L30 42 L34 48 L55 125 Z" fill="#13223e" stroke="#ef4444" stroke-width="2.5"/>
                <text x="30" y="150" fill="#f87171" font-size="10" font-weight="700" text-anchor="middle">Order IV</text>
                <text x="30" y="165" fill="#fca5a5" font-size="9" text-anchor="middle">Knife-edge</text>
            </g>
            <g transform="translate(658, 65)">
                <path d="M5 125 L12 85 Q30 72 48 85 L55 125 Z" fill="#13223e" stroke="#f59e0b" stroke-width="2"/>
                <text x="30" y="150" fill="#fbbf24" font-size="10" font-weight="700" text-anchor="middle">Order V</text>
                <text x="30" y="165" fill="#94a3b8" font-size="9" text-anchor="middle">Low round</text>
            </g>
            <g transform="translate(732, 65)">
                <path d="M5 125 L10 95 Q30 110 50 95 L55 125 Z" fill="#13223e" stroke="#f87171" stroke-width="2"/>
                <text x="30" y="150" fill="#f87171" font-size="10" font-weight="700" text-anchor="middle">Order VI</text>
                <text x="30" y="165" fill="#94a3b8" font-size="9" text-anchor="middle">Depressed</text>
            </g>
            <text x="580" y="275" fill="#94a3b8" font-size="10.5" text-anchor="middle">Ideal ridge: high, flat crest, parallel sides. Atwood Order IV (knife-edge) has poorest prognosis &amp; needs relief.</text>
        </svg>

        <!-- Panel 3: Soft Palate Classes, Neil's Lateral Throat Form & Wright's Tongue Position -->
        <svg viewBox="0 0 820 330" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="330" fill="#0b1329" rx="12"/>
            <text x="145" y="28" fill="#38bdf8" font-size="12.5" font-weight="700" text-anchor="middle">5. SOFT PALATE FLEXURE</text>
            <line x1="275" y1="20" x2="275" y2="310" stroke="#1e293b" stroke-width="2"/>
            <text x="415" y="28" fill="#38bdf8" font-size="12.5" font-weight="700" text-anchor="middle">6. LATERAL THROAT FORM (NEIL)</text>
            <line x1="555" y1="20" x2="555" y2="310" stroke="#1e293b" stroke-width="2"/>
            <text x="688" y="28" fill="#38bdf8" font-size="12.5" font-weight="700" text-anchor="middle">7. TONGUE POSITION (WRIGHT)</text>

            <!-- Soft Palate I, II, III -->
            <g transform="translate(20, 52)">
                <path d="M10 30 L120 30" stroke="#cbd5e1" stroke-width="3"/>
                <path d="M120 30 L225 44" stroke="#10b981" stroke-width="3.5"/>
                <text x="12" y="22" fill="#34d399" font-size="10.5" font-weight="700">Class I (&lt;10 deg, &gt;5 mm seal)</text>

                <path d="M10 110 L120 110" stroke="#cbd5e1" stroke-width="3"/>
                <path d="M120 110 L185 165" stroke="#f59e0b" stroke-width="3.5"/>
                <text x="12" y="102" fill="#fbbf24" font-size="10.5" font-weight="700">Class II (45 deg, 3-5 mm seal)</text>

                <path d="M10 205 L120 205" stroke="#cbd5e1" stroke-width="3"/>
                <path d="M120 205 L146 268" stroke="#ef4444" stroke-width="3.5"/>
                <text x="12" y="197" fill="#f87171" font-size="10.5" font-weight="700">Class III (70 deg, &lt;3 mm seal)</text>
            </g>

            <!-- Neil's Lateral Throat Form (lingual flange pocket depth) -->
            <g transform="translate(295, 52)">
                <text x="10" y="20" fill="#34d399" font-size="10.5" font-weight="700">Class I: Deep (Heavy pressure)</text>
                <path d="M20 32 L110 32 L110 85 Q75 95 45 70 L20 32" fill="#13223e" stroke="#10b981" stroke-width="2.5"/>

                <text x="10" y="116" fill="#fbbf24" font-size="10.5" font-weight="700">Class II: Moderate</text>
                <path d="M20 128 L110 128 L110 165 Q75 170 45 152 L20 128" fill="#13223e" stroke="#f59e0b" stroke-width="2.5"/>

                <text x="10" y="200" fill="#f87171" font-size="10.5" font-weight="700">Class III: Shallow (Minimal)</text>
                <path d="M20 212 L110 212 L110 232 Q75 236 45 224 L20 212" fill="#13223e" stroke="#ef4444" stroke-width="2.5"/>
            </g>

            <!-- Wright's Tongue Position -->
            <g transform="translate(572, 52)">
                <!-- Class I -->
                <rect x="8" y="34" width="12" height="28" rx="3" fill="#f8fafc"/>
                <path d="M24 50 Q80 28 180 42 L180 68 L30 68 Z" fill="#13223e" stroke="#10b981" stroke-width="2.5"/>
                <text x="10" y="22" fill="#34d399" font-size="10.5" font-weight="700">Class I: Forward, high floor (Best)</text>

                <!-- Class II -->
                <rect x="8" y="122" width="12" height="28" rx="3" fill="#f8fafc"/>
                <path d="M24 140 Q95 144 180 136 L180 162 L30 162 Z" fill="#13223e" stroke="#f59e0b" stroke-width="2.5"/>
                <text x="10" y="110" fill="#fbbf24" font-size="10.5" font-weight="700">Class II: Flattened &amp; broadened</text>

                <!-- Class III -->
                <rect x="8" y="210" width="12" height="28" rx="3" fill="#f8fafc"/>
                <path d="M68 232 Q115 215 180 225 L180 254 L60 254 Z" fill="#13223e" stroke="#ef4444" stroke-width="2.5"/>
                <text x="10" y="198" fill="#f87171" font-size="10.5" font-weight="700">Class III: Retracted &amp; depressed</text>
            </g>
        </svg>
        </div>'''

    elif "radiographic_treatment_planning_pdi" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="34" fill="#38bdf8" font-size="15" font-weight="700" text-anchor="middle">WICAL &amp; SWOOPE (3x) MANDIBULAR RESORPTION MEASUREMENT &amp; ACP PDI THRESHOLDS</text>

            <!-- Mandible body diagram -->
            <g transform="translate(55, 70)">
                <!-- Original crest dashed (3D) -->
                <line x1="20" y1="20" x2="360" y2="20" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="6,4"/>
                <text x="20" y="12" fill="#7dd3fc" font-size="11" font-weight="700">Original Alveolar Crest Height = 3 x D</text>

                <!-- Resorption level markers -->
                <line x1="20" y1="80" x2="360" y2="80" stroke="#10b981" stroke-width="1.5" stroke-dasharray="3,3"/>
                <text x="368" y="84" fill="#34d399" font-size="10.5" font-weight="700">Class I: Mild (&lt;= 1/3 lost)</text>

                <line x1="20" y1="140" x2="360" y2="140" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3,3"/>
                <text x="368" y="144" fill="#fbbf24" font-size="10.5" font-weight="700">Class II: Moderate (1/3 - 2/3 lost)</text>

                <!-- Mandible remaining body -->
                <path d="M20 140 L340 140 L340 200 L20 200 Z" fill="#13223e" stroke="#38bdf8" stroke-width="2.5"/>
                <line x1="20" y1="200" x2="360" y2="200" stroke="#f8fafc" stroke-width="2.5"/>
                <text x="180" y="220" fill="#cbd5e1" font-size="11" font-weight="700" text-anchor="middle">Inferior Border of Mandible</text>

                <!-- Mental Foramen -->
                <circle cx="170" cy="140" r="10" fill="#0b1329" stroke="#38bdf8" stroke-width="2.5"/>
                <text x="170" y="170" fill="#7dd3fc" font-size="10" text-anchor="middle">Mental Foramen (inf. margin)</text>

                <!-- Distance D bracket -->
                <line x1="90" y1="140" x2="90" y2="200" stroke="#f59e0b" stroke-width="2.5"/>
                <text x="72" y="175" fill="#fbbf24" font-size="12" font-weight="700" text-anchor="end">D</text>

                <!-- 3D vertical indicator -->
                <line x1="35" y1="20" x2="35" y2="200" stroke="#38bdf8" stroke-width="2.5"/>
                <text x="52" y="110" fill="#38bdf8" font-size="12" font-weight="700">3D</text>

                <text x="368" y="185" fill="#f87171" font-size="10.5" font-weight="700">Class III: Severe (&gt; 2/3 lost)</text>
            </g>

            <!-- ACP PDI Table Panel -->
            <rect x="40" y="310" width="740" height="88" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="8"/>
            <text x="410" y="332" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">ACP PROSTHODONTIC DIAGNOSTIC INDEX (LEAST MANDIBULAR VERTICAL BONE HEIGHT)</text>
            <text x="132" y="362" fill="#34d399" font-size="11.5" font-weight="700" text-anchor="middle">Class I: &gt;= 21 mm</text>
            <text x="132" y="380" fill="#cbd5e1" font-size="10" text-anchor="middle">Ideal / Minimal</text>

            <text x="317" y="362" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">Class II: 16 - 20 mm</text>
            <text x="317" y="380" fill="#cbd5e1" font-size="10" text-anchor="middle">Moderate Compromise</text>

            <text x="502" y="362" fill="#fbbf24" font-size="11.5" font-weight="700" text-anchor="middle">Class III: 11 - 15 mm</text>
            <text x="502" y="380" fill="#cbd5e1" font-size="10" text-anchor="middle">Substantial / Ltd. Space</text>

            <text x="687" y="362" fill="#f87171" font-size="11.5" font-weight="700" text-anchor="middle">Class IV: &lt;= 10 mm</text>
            <text x="687" y="380" fill="#cbd5e1" font-size="10" text-anchor="middle">Severe / Needs Surgery</text>
        </svg>'''

    elif "cd_ch03_denture_stomatitis" in ch_id:
        return '''<svg viewBox="0 0 820 584" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="584" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DENTURE STOMATITIS &amp; ANGULAR CHEILITIS (TPR p109-114, p127-128; TP2 p249-251)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="248" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">NEWTON'S CLASSIFICATION</text>
            <path d="M46 176 L46 118 Q50 46 130 44 Q210 46 214 118 L214 176 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M72 176 L72 122 Q76 74 130 72 Q184 74 188 122 L188 176" fill="none" stroke="#f9a8d4" stroke-width="2" />
            <circle cx="100" cy="104" r="3.2" fill="#dc2626"/>
            <circle cx="108" cy="112" r="3.2" fill="#dc2626"/>
            <circle cx="96" cy="116" r="3.2" fill="#dc2626"/>
            <circle cx="106" cy="98" r="3.2" fill="#dc2626"/>
            <circle cx="114" cy="104" r="3.2" fill="#dc2626"/>
            <circle cx="102" cy="124" r="3.2" fill="#dc2626"/>
            <circle cx="116" cy="118" r="3.2" fill="#dc2626"/>
            <text x="130" y="198" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Type 1</text>
            <text x="130" y="216" fill="#f8fafc" font-size="12" text-anchor="middle">Pin-point hyperaemia</text>
            <text x="130" y="234" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Trauma</text>
            <path d="M306 176 L306 118 Q310 46 390 44 Q470 46 474 118 L474 176 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M332 176 L332 122 Q336 74 390 72 Q444 74 448 122 L448 176" fill="none" stroke="#f9a8d4" stroke-width="2" />
            <path d="M314 170 L314 118 Q318 54 390 52 Q462 54 466 118 L466 170 Z" fill="#ef4444" stroke="none" stroke-width="0" fill-opacity="0.65"/>
            <text x="390" y="198" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Type 2</text>
            <text x="390" y="216" fill="#f8fafc" font-size="12" text-anchor="middle">Diffuse erythema</text>
            <text x="390" y="234" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Denture plaque</text>
            <path d="M566 176 L566 118 Q570 46 650 44 Q730 46 734 118 L734 176 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M592 176 L592 122 Q596 74 650 72 Q704 74 708 122 L708 176" fill="none" stroke="#f9a8d4" stroke-width="2" />
            <ellipse cx="650" cy="126" rx="38" ry="40" fill="#ef4444" fill-opacity="0.45"/>
            <circle cx="622" cy="96" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="636" cy="96" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="650" cy="96" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="664" cy="96" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="678" cy="96" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="629" cy="110" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="643" cy="110" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="657" cy="110" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="671" cy="110" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="622" cy="124" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="636" cy="124" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="650" cy="124" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="664" cy="124" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="678" cy="124" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="629" cy="138" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="643" cy="138" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="657" cy="138" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="671" cy="138" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="622" cy="152" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="636" cy="152" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="650" cy="152" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="664" cy="152" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <circle cx="678" cy="152" r="5.5" fill="#dc2626" stroke="#fecaca" stroke-width="1.2"/>
            <text x="650" y="198" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Type 3</text>
            <text x="650" y="216" fill="#f8fafc" font-size="12" text-anchor="middle">Granular, central palate</text>
            <text x="650" y="234" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Denture plaque</text>
            </g>
            <g transform="translate(20, 304)">
            <rect width="780" height="116" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MANAGEMENT LADDER</text>
            <rect x="14" y="44" width="172" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="100.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">1. Hygiene, no night wear</text>
            <text x="100.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">Chlorhexidine 0.2-2%</text>
            <path d="M188 71 L203 71 M195.3 75.6 L203 71 L195.3 66.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="206" y="44" width="172" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="292.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">2. Correct the denture</text>
            <text x="292.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">Trim, tissue conditioner</text>
            <path d="M380 71 L395 71 M387.3 75.6 L395 71 L387.3 66.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="398" y="44" width="172" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="484.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">3. Local antifungal</text>
            <text x="484.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">4 weeks, if indicated</text>
            <path d="M572 71 L587 71 M579.3 75.6 L587 71 L579.3 66.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="590" y="44" width="172" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="676.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">4. Cryosurgery</text>
            <text x="676.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">Type 3 crypts</text>
            </g>
            <g transform="translate(20, 430)">
            <rect width="384" height="142" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CANDIDA</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Confirm</text>
            <text x="104" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Mycelia or pseudohyphae in smear</text>
            <text x="14" y="75" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Count</text>
            <text x="104" y="75" fill="#f8fafc" font-size="12" text-anchor="start">More than 50 colonies</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Lives on</text>
            <text x="104" y="98" fill="#f8fafc" font-size="12" text-anchor="start">Fitting surface (TP2)</text>
            <text x="14" y="121" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Local drugs</text>
            <text x="104" y="121" fill="#f8fafc" font-size="12" text-anchor="start">Nystatin, amphotericin B, azoles</text>
            </g>
            <g transform="translate(416, 430)">
            <rect width="384" height="142" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">ANGULAR CHEILITIS</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Cause</text>
            <text x="104" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Lost height, deficiency, infection</text>
            <text x="14" y="75" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Germs</text>
            <text x="104" y="75" fill="#f8fafc" font-size="12" text-anchor="start">Candida, staphylococci</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Stops at</text>
            <text x="104" y="98" fill="#f8fafc" font-size="12" text-anchor="start">Mucocutaneous junction</text>
            <text x="14" y="121" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Treat</text>
            <text x="104" y="121" fill="#f8fafc" font-size="12" text-anchor="start">Cause, height, then infection</text>
            </g>
            </svg>'''

    elif "cd_ch03_hyperplasia_flabby_ulcer_cancer" in ch_id:
        return '''<svg viewBox="0 0 820 538" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="538" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">COMBINATION SYNDROME &amp; BORDER LESIONS (TPR p114-121; TP2 p251-252)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="250" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">COMBINATION SYNDROME (LATERAL VIEW)</text>
            <path d="M60 44 L470 44 L470 92 Q468 142 438 146 Q404 146 392 112 Q300 92 180 96 Q120 98 96 104 Q66 98 60 74 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" />
            <path d="M70 232 L70 196 Q84 184 122 184 L196 184 Q230 196 280 204 Q380 210 470 176 L470 232 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" />
            <path d="M88 186 L90 142 Q100 126 110 142 L112 186 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <path d="M116 186 L118 142 Q128 126 138 142 L140 186 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <path d="M144 186 L146 142 Q156 126 166 142 L168 186 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <circle cx="92" cy="74" r="11" fill="#0369a1" stroke="#7dd3fc" stroke-width="1.5"/>
            <text x="92" y="78" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">1</text>
            <circle cx="436" cy="110" r="11" fill="#0369a1" stroke="#7dd3fc" stroke-width="1.5"/>
            <text x="436" y="114" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">2</text>
            <circle cx="270" cy="72" r="11" fill="#0369a1" stroke="#7dd3fc" stroke-width="1.5"/>
            <text x="270" y="76" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">3</text>
            <circle cx="194" cy="156" r="11" fill="#0369a1" stroke="#7dd3fc" stroke-width="1.5"/>
            <text x="194" y="160" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">4</text>
            <circle cx="330" cy="188" r="11" fill="#0369a1" stroke="#7dd3fc" stroke-width="1.5"/>
            <text x="330" y="192" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">5</text>
            <circle cx="236" cy="99" r="4.5" fill="#dc2626"/>
            <circle cx="249" cy="99" r="4.5" fill="#dc2626"/>
            <circle cx="262" cy="99" r="4.5" fill="#dc2626"/>
            <circle cx="275" cy="99" r="4.5" fill="#dc2626"/>
            <circle cx="288" cy="99" r="4.5" fill="#dc2626"/>
            <circle cx="301" cy="99" r="4.5" fill="#dc2626"/>
            <text x="496" y="66" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">1. Anterior maxillary bone loss</text>
            <text x="496" y="91" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">2. Overgrown tuberosity</text>
            <text x="496" y="116" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">3. Papillary hyperplasia</text>
            <text x="496" y="141" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">4. Extruded lower anteriors</text>
            <text x="496" y="166" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">5. Bone loss, lower denture base</text>
            <text x="496" y="198" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Kelly, 1972</text>
            <text x="496" y="217" fill="#cbd5e1" font-size="12.5" text-anchor="start">Cause: inadequate posterior occlusion</text>
            </g>
            <g transform="translate(20, 306)">
            <rect width="384" height="220" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">EPULIS FISSURATUM IN THE SULCUS</text>
            <path d="M150 48 L150 120 Q156 172 196 176 Q232 170 238 122 L246 48" fill="none" stroke="none" stroke-width="0" />
            <path d="M20 60 L120 60 Q132 116 140 146 Q158 176 176 146 Q190 110 214 60 L364 60 L364 48 L20 48 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="3" />
            <path d="M146 62 L166 62 L164 126 Q158 136 152 126 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <path d="M130 104 Q148 106 146 118 Q134 122 134 112 Z M134 124 Q152 126 150 138 Q140 142 136 132 Z" fill="#ef4444" stroke="#fecaca" stroke-width="1.5" />
            <path d="M206 84 Q176 86 178 98 Q190 108 200 98 Z M198 106 Q170 108 172 120 Q184 130 192 118 Z" fill="#ef4444" stroke="#fecaca" stroke-width="1.5" />
            <text x="230" y="84" fill="#fda4af" font-size="12.5" text-anchor="start" font-weight="700">Folds with fissures</text>
            <path d="M226 88 L204 92 M210.8 86.1 L204 92 L212.4 95.2" fill="none" stroke="#fda4af" stroke-width="2" />
            <text x="230" y="116" fill="#f9a8d4" font-size="12.5" text-anchor="start" font-weight="700">Thin, long flange</text>
            <path d="M226 112 L168 104 M176.3 100.5 L168 104 L175.0 109.6" fill="none" stroke="#f9a8d4" stroke-width="2" />
            <text x="14" y="184" fill="#a7f3d0" font-size="12.5" text-anchor="start" font-weight="700">Correct the border; excise what remains</text>
            </g>
            <g transform="translate(416, 306)">
            <rect width="384" height="220" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">KNOW THE LESION</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Polyp</text>
            <text x="108" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Leaf on the palate; lifts with a probe</text>
            <text x="14" y="78" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Flabby ridge</text>
            <text x="108" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Bone replaced by fibrous tissue</text>
            <text x="14" y="102" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700"></text>
            <text x="108" y="102" fill="#f8fafc" font-size="12" text-anchor="start">Anterior maxilla; keep if atrophic</text>
            <text x="14" y="126" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Sore spot</text>
            <text x="108" y="126" fill="#f8fafc" font-size="12" text-anchor="start">1-2 days; grey membrane, red halo</text>
            <text x="14" y="150" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Heals</text>
            <text x="108" y="150" fill="#f8fafc" font-size="12" text-anchor="start">In a few days once corrected</text>
            <text x="14" y="174" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Not healing</text>
            <text x="108" y="174" fill="#f8fafc" font-size="12" text-anchor="start">Check for malignancy</text>
            <text x="14" y="198" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Recall</text>
            <text x="108" y="198" fill="#f8fafc" font-size="12" text-anchor="start">Every 6 months</text>
            </g>
            </svg>'''

    elif "cd_ch03_burning_mouth_functional_indirect" in ch_id:
        return '''<svg viewBox="0 0 820 474" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="474" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">BURNING MOUTH, GAGGING &amp; INDIRECT SEQUELAE (TPR p121-130; TP2 p252-257)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="220" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BURNING MOUTH SYNDROME: PAIN IN A DAY</text>
            <path d="M56 48 L56 166 L352 166" fill="none" stroke="#64748b" stroke-width="2" />
            <path d="M60 160.0 L63 159.0 L66 158.0 L69 157.0 L72 156.0 L75 155.1 L78 154.1 L81 153.1 L84 152.1 L87 151.1 L90 150.1 L93 149.1 L96 148.1 L99 147.1 L102 146.1 L105 145.2 L108 144.2 L111 143.2 L114 142.2 L117 141.2 L120 140.2 L123 139.3 L126 138.6 L129 138.3 L132 138.6 L135 139.9 L138 142.4 L141 145.8 L144 149.4 L147 152.0 L150 152.3 L153 150.0 L156 145.5 L159 139.9 L162 134.4 L165 130.0 L168 126.7 L171 124.4 L174 122.8 L177 121.5 L180 120.4 L183 119.4 L186 118.4 L189 117.4 L192 116.4 L195 115.5 L198 114.5 L201 113.5 L204 112.5 L207 111.5 L210 110.5 L213 109.5 L216 108.5 L219 107.6 L222 106.6 L225 105.9 L228 105.4 L231 105.5 L234 106.6 L237 109.0 L240 112.6 L243 116.7 L246 120.1 L249 121.5 L252 120.0 L255 115.8 L258 110.0 L261 104.0 L264 98.8 L267 94.9 L270 92.2 L273 90.3 L276 88.9 L279 87.8 L282 86.8 L285 85.8 L288 84.8 L291 83.8 L294 82.8 L297 81.8 L300 80.8 L303 79.8 L306 78.8 L309 77.8 L312 76.8 L315 75.9 L318 74.9 L321 73.9 L324 72.9 L327 71.9 L330 70.9 L333 69.9 L336 68.9 L339 67.9 L342 66.9" fill="none" stroke="#fb7185" stroke-width="3.5" />
            <text x="48" y="62" fill="#fbbf24" font-size="12" text-anchor="end" font-weight="700">Pain</text>
            <text x="60" y="184" fill="#cbd5e1" font-size="12" text-anchor="start">Morning</text>
            <text x="350" y="184" fill="#cbd5e1" font-size="12" text-anchor="end">Evening</text>
            <text x="150" y="112" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Meal</text>
            <text x="250" y="78" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Meal</text>
            <text x="14" y="208" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">Mucosa looks normal. Lasts at least 4-6 months</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="220" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">GAG TRIGGER AREAS (SAGITTAL)</text>
            <path d="M40 74 Q60 52 140 52 Q220 52 252 84 Q276 112 268 158 L252 156 Q254 118 232 96 Q200 74 140 74 Q80 74 60 92 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M58 96 Q82 80 140 80 Q196 80 228 102 L240 124 L232 128 Q212 98 140 90 Q90 90 68 104 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <path d="M62 104 L78 102 L74 128 L66 128 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <path d="M84 172 Q92 122 150 122 Q214 122 226 172 Z" fill="#f87171" stroke="#7f1d1d" stroke-width="1.5" />
            <circle cx="250" cy="106" r="7" fill="#fbbf24"/>
            <circle cx="214" cy="148" r="7" fill="#fbbf24"/>
            <circle cx="262" cy="148" r="7" fill="#fbbf24"/>
            <text x="280" y="100" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Soft palate</text>
            <text x="282" y="152" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Fauces</text>
            <text x="152" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Tongue</text>
            <path d="M286 178 L222 152 M230.9 150.6 L222 152 L227.4 159.2" fill="none" stroke="#fbbf24" stroke-width="2" />
            <text x="290" y="182" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Posterior</text>
            <text x="14" y="208" fill="#f8fafc" font-size="12.5" text-anchor="start" font-weight="700">Denture too long behind touches the trigger areas</text>
            </g>
            <g transform="translate(20, 276)">
            <rect width="384" height="186" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">OTHER DIRECT SEQUELAE</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">BMS worse</text>
            <text x="108" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Tension, fatigue, hot food</text>
            <text x="14" y="79" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">BMS better</text>
            <text x="108" y="79" fill="#f8fafc" font-size="12" text-anchor="start">Eating, sleep, distraction</text>
            <text x="14" y="104" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Taste</text>
            <text x="108" y="104" fill="#f8fafc" font-size="12" text-anchor="start">Palate covered; debris; less saliva</text>
            <text x="14" y="129" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Speech</text>
            <text x="108" y="129" fill="#f8fafc" font-size="12" text-anchor="start">Read aloud; if it persists, remake</text>
            <text x="14" y="154" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Galvanism</text>
            <text x="108" y="154" fill="#f8fafc" font-size="12" text-anchor="start">Mixed metals and plaque</text>
            </g>
            <g transform="translate(416, 276)">
            <rect width="384" height="186" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">INDIRECT SEQUELAE</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Chewing</text>
            <text x="108" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Seven times more strokes</text>
            <text x="14" y="79" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Atrophy</text>
            <text x="108" y="79" fill="#f8fafc" font-size="12" text-anchor="start">Masseter, medial pterygoid</text>
            <text x="14" y="104" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Prevent</text>
            <text x="108" y="104" fill="#f8fafc" font-size="12" text-anchor="start">Overdenture or implant</text>
            <text x="14" y="129" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Nutrition</text>
            <text x="108" y="129" fill="#f8fafc" font-size="12" text-anchor="start">Severe deficiency is rare</text>
            <text x="14" y="154" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Abutments</text>
            <text x="108" y="154" fill="#f8fafc" font-size="12" text-anchor="start">Gingivitis in 3 days (TP2)</text>
            </g>
            </svg>'''

    elif "cd_ch03_mouth_preparation_soft_tissue" in ch_id:
        return '''<svg viewBox="0 0 820 542" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="542" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">MOUTH PREPARATION: STEPS &amp; SOFT TISSUE SURGERY (TPR p131-135; TP2 p60-61)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="114" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FIVE STEPS OF MOUTH PREPARATION</text>
            <rect x="14" y="44" width="136" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="82.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">1. Infection</text>
            <text x="82.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">Teeth, Candida</text>
            <path d="M151 71 L166 71 M158.3 75.6 L166 71 L158.3 66.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="168" y="44" width="136" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="236.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">2. Pathology</text>
            <text x="236.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">Cysts, tumours</text>
            <path d="M305 71 L320 71 M312.3 75.6 L320 71 L312.3 66.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="322" y="44" width="136" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="390.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">3. Conditioning</text>
            <text x="390.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">48 hours of rest</text>
            <path d="M459 71 L474 71 M466.3 75.6 L474 71 L466.3 66.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="476" y="44" width="136" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="544.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">4. Nutrition</text>
            <text x="544.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">Counselling</text>
            <path d="M613 71 L628 71 M620.3 75.6 L628 71 L620.3 66.4" fill="none" stroke="#7dd3fc" stroke-width="2" />
            <rect x="630" y="44" width="136" height="54" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="698.0" y="67.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">5. Surgery</text>
            <text x="698.0" y="83.0" fill="#f8fafc" font-size="12" text-anchor="middle">Soft tissue, bone</text>
            </g>
            <g transform="translate(20, 170)">
            <rect width="384" height="178" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MAXILLARY LABIAL FRENUM</text>
            <path d="M8 48 L188 48 L188 112 Q98 128 8 112 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M76 48 Q94 62 98 78 Q102 62 120 48 Z" fill="#e11d48" stroke="#fecaca" stroke-width="1.5" />
            <text x="98" y="146" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Normal</text>
            <text x="98" y="163" fill="#f8fafc" font-size="12" text-anchor="middle">Clear of the crest</text>
            <path d="M196 48 L376 48 L376 112 Q286 128 196 112 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M264 48 Q282 62 286 104 Q290 62 308 48 Z" fill="#e11d48" stroke="#fecaca" stroke-width="1.5" />
            <text x="286" y="146" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Hypertrophic</text>
            <text x="286" y="163" fill="#f8fafc" font-size="12" text-anchor="middle">Attached near the crest</text>
            </g>
            <g transform="translate(416, 170)">
            <rect width="384" height="178" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LINGUAL FRENUM (LINGUAL VIEW)</text>
            <path d="M8 126 L8 82 Q98 60 188 82 L188 126 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M74 126 Q93 116 98 100 Q103 116 122 126 Z" fill="#e11d48" stroke="#fecaca" stroke-width="1.5" />
            <text x="98" y="146" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Normal</text>
            <text x="98" y="163" fill="#f8fafc" font-size="12" text-anchor="middle">Low attachment</text>
            <path d="M196 126 L196 82 Q286 60 376 82 L376 126 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="2.5" />
            <path d="M262 126 Q281 116 286 74 Q291 116 310 126 Z" fill="#e11d48" stroke="#fecaca" stroke-width="1.5" />
            <text x="286" y="146" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Hypertrophic</text>
            <text x="286" y="163" fill="#f8fafc" font-size="12" text-anchor="middle">Fills the lingual sulcus</text>
            </g>
            <g transform="translate(20, 358)">
            <rect width="384" height="172" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FRENUM RULES</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Labial</text>
            <text x="108" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Excise if close to the crest</text>
            <text x="14" y="78" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Deep notch</text>
            <text x="108" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Lost seal, midline fracture</text>
            <text x="14" y="102" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Lingual</text>
            <text x="108" y="102" fill="#f8fafc" font-size="12" text-anchor="start">Tongue to upper lip test</text>
            <text x="14" y="126" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Buccal</text>
            <text x="108" y="126" fill="#f8fafc" font-size="12" text-anchor="start">Flaccid: usually no surgery</text>
            <text x="14" y="150" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Timing</text>
            <text x="108" y="150" fill="#f8fafc" font-size="12" text-anchor="start">Before treatment is preferred</text>
            </g>
            <g transform="translate(416, 358)">
            <rect width="384" height="172" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHAT TO LEAVE, WHAT TO REMOVE</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Roots</text>
            <text x="112" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Remove; keep if deep and silent</text>
            <text x="14" y="78" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Mobile tissue</text>
            <text x="112" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Small: mucostatic. Large: remove</text>
            <text x="14" y="102" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Papillary</text>
            <text x="112" y="102" fill="#f8fafc" font-size="12" text-anchor="start">Small: curette. Large: excise</text>
            <text x="14" y="126" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Epulis</text>
            <text x="112" y="126" fill="#f8fafc" font-size="12" text-anchor="start">Shorten border; excise (TPR)</text>
            <text x="14" y="150" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Tuberosity</text>
            <text x="112" y="150" fill="#f8fafc" font-size="12" text-anchor="start">Judge on articulated casts</text>
            </g>
            </svg>'''

    elif "cd_ch03_bony_surgery_ridge_enlargement" in ch_id:
        return '''<svg viewBox="0 0 820 630" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="630" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">BONY SURGERY &amp; RIDGE ENLARGEMENT (TPR p135-144; TP2 p62-63)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">RIDGE UNDERCUTS (CORONAL)</text>
            <path d="M58 150 L62 100 Q64 56 98 54 Q148 56 142 88 Q118 112 132 128 L132 150 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" />
            <path d="M182 44 L154 70 M156.5 61.4 L154 70 L162.8 68.2" fill="none" stroke="#a7f3d0" stroke-width="2.5" />
            <text x="98" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">One side</text>
            <text x="98" y="189" fill="#f8fafc" font-size="12" text-anchor="middle">Change the path</text>
            <path d="M252 150 L252 128 Q266 112 242 88 Q236 56 286 54 Q336 56 330 88 Q306 112 320 128 L320 150 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4" />
            <path d="M316 56 L316 116" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="5,4"/>
            <text x="286" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Bilateral</text>
            <text x="286" y="189" fill="#f8fafc" font-size="12" text-anchor="middle">Reduce one side</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MEYER'S SHARP RIDGES</text>
            <path d="M20 146 L28 80 L40 104 L50 72 L62 102 L74 70 L84 100 L96 78 L106 146 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3.5" stroke-linejoin="round"/>
            <path d="M146 146 Q182 128 189 74 Q192 64 195 74 Q202 128 238 146 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3.5" />
            <path d="M278 146 Q282 104 292 102 L302 102 L307 68 L313 102 L328 102 L333 72 L339 102 L352 102 Q362 106 366 146 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3.5" stroke-linejoin="round"/>
            <text x="63" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Saw-tooth</text>
            <text x="192" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Razor-like</text>
            <text x="322" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Spiny</text>
            <text x="192" y="189" fill="#f8fafc" font-size="12" text-anchor="middle">Lower anterior ridge; liner if no surgery</text>
            </g>
            <g transform="translate(20, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TORI (CORONAL)</text>
            <path d="M20 146 L20 116 Q28 62 100 56 Q172 62 180 116 L180 146 L156 146 L154 118 Q146 86 124 84 Q100 104 76 84 Q54 86 46 118 L44 146 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3.5" />
            <path d="M212 146 L224 72 Q236 54 248 72 L252 92 Q276 98 254 116 L260 146 Z M364 146 L352 72 Q340 54 328 72 L324 92 Q300 98 322 116 L316 146 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3.5" />
            <text x="100" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Palatal</text>
            <text x="100" y="189" fill="#f8fafc" font-size="12" text-anchor="middle">Relieve if small</text>
            <text x="288" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Mandibular</text>
            <text x="288" y="189" fill="#f8fafc" font-size="12" text-anchor="middle">Remove all</text>
            </g>
            <g transform="translate(416, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">VESTIBULOPLASTY</text>
            <path d="M38 152 L38 76 Q48 56 76 58 Q98 60 102 74 Q112 94 124 74 L132 48 L164 48 L164 152 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="3" />
            <path d="M38 152 L44 84 Q54 68 72 70 Q88 74 90 152 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5" />
            <text x="98" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Before</text>
            <text x="98" y="189" fill="#f8fafc" font-size="12" text-anchor="middle">Shallow sulcus</text>
            <path d="M226 152 L226 76 Q236 56 264 58 Q286 60 290 122 Q300 142 312 122 L320 48 L352 48 L352 152 Z" fill="#fecdd3" stroke="#fb7185" stroke-width="3" />
            <path d="M226 152 L232 84 Q242 68 260 70 Q276 74 278 152 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5" />
            <circle cx="300" cy="132" r="4.5" fill="#0369a1" stroke="#7dd3fc" stroke-width="1.5"/>
            <text x="286" y="172" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">After</text>
            <text x="286" y="189" fill="#f8fafc" font-size="12" text-anchor="middle">Flap sutured to periosteum</text>
            </g>
            <g transform="translate(20, 474)">
            <rect width="384" height="144" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">OPERATE FOR</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Upper torus</text>
            <text x="108" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Speech, seal, fulcrum, food trap</text>
            <text x="14" y="75" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Mylohyoid</text>
            <text x="108" y="75" fill="#f8fafc" font-size="12" text-anchor="start">Repeated ulcer, pain, lost seal</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Tuberosity</text>
            <text x="108" y="98" fill="#f8fafc" font-size="12" text-anchor="start">X-ray first: maxillary sinus</text>
            <text x="14" y="121" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Knife edge</text>
            <text x="108" y="121" fill="#f8fafc" font-size="12" text-anchor="start">If pain; else liner</text>
            </g>
            <g transform="translate(416, 474)">
            <rect width="384" height="144" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">METHODS</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Advancement</text>
            <text x="116" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Maxilla; may relapse</text>
            <text x="14" y="75" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Secondary</text>
            <text x="116" y="75" fill="#f8fafc" font-size="12" text-anchor="start">50% relapse; overcorrect</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Graft</text>
            <text x="116" y="98" fill="#f8fafc" font-size="12" text-anchor="start">Primary healing; most successful</text>
            <text x="14" y="121" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Augment</text>
            <text x="116" y="121" fill="#f8fafc" font-size="12" text-anchor="start">Iliac or rib; hydroxyapatite</text>
            </g>
            </svg>'''

    elif "cd_ch04_principles_objectives_classifications" in ch_id:
        return '''<svg viewBox="0 0 820 430" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">INTERFACIAL SURFACE TENSION (STEPHAN'S LAW) &amp; IMPRESSION THEORIES</text>

            <!-- Top left: Maxillary meniscus -->
            <g transform="translate(36, 52)">
                <rect width="240" height="150" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="8"/>
                <text x="120" y="22" fill="#7dd3fc" font-size="11" font-weight="700" text-anchor="middle">MAXILLARY (Air-Saliva Interface)</text>
                <rect x="45" y="45" width="150" height="18" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="1.5" rx="2"/>
                <text x="120" y="58" fill="#f8fafc" font-size="9.5" text-anchor="middle">Denture Base</text>
                <path d="M45 63 Q56 72 45 81 L195 81 Q184 72 195 63 Z" fill="#38bdf8" opacity="0.7"/>
                <rect x="45" y="81" width="150" height="18" fill="#7f1d1d" stroke="#fca5a5" stroke-width="1.2" rx="2"/>
                <text x="120" y="94" fill="#fee2e2" font-size="9.5" text-anchor="middle">Oral Mucosa</text>
                <text x="120" y="120" fill="#34d399" font-size="10.5" font-weight="700" text-anchor="middle">Concave Meniscus = ACTIVE</text>
                <text x="120" y="138" fill="#94a3b8" font-size="9.5" text-anchor="middle">Gravity opposes | Area ~24 cm2</text>
            </g>

            <!-- Top middle: Mandibular immersed -->
            <g transform="translate(290, 52)">
                <rect width="240" height="150" fill="#101a33" stroke="#f59e0b" stroke-width="1.5" rx="8"/>
                <text x="120" y="22" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">MANDIBULAR (Immersed in Saliva)</text>
                <rect x="28" y="36" width="184" height="72" fill="#0ea5e9" opacity="0.2" rx="6"/>
                <rect x="48" y="47" width="144" height="18" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="1.5" rx="2"/>
                <text x="120" y="60" fill="#f8fafc" font-size="9.5" text-anchor="middle">Denture Base</text>
                <rect x="48" y="65" width="144" height="14" fill="#38bdf8" opacity="0.5"/>
                <rect x="48" y="79" width="144" height="18" fill="#7f1d1d" stroke="#fca5a5" stroke-width="1.2" rx="2"/>
                <text x="120" y="92" fill="#fee2e2" font-size="9.5" text-anchor="middle">Oral Mucosa</text>
                <text x="120" y="120" fill="#f87171" font-size="10.5" font-weight="700" text-anchor="middle">No Air Interface = LOST</text>
                <text x="120" y="138" fill="#94a3b8" font-size="9.5" text-anchor="middle">Gravity helps | Area ~14 cm2</text>
            </g>

            <!-- Top right: Stephan's Law -->
            <g transform="translate(544, 52)">
                <rect width="240" height="150" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="8"/>
                <text x="120" y="22" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">STEPHAN'S / STEFAN'S FORMULA</text>
                <text x="120" y="60" fill="#f8fafc" font-size="16" font-weight="700" text-anchor="middle">F = (4.7 k r^4 / h^3) x v</text>
                <text x="120" y="80" fill="#7dd3fc" font-size="9.5" text-anchor="middle">TP2: 3/2 x 3.14 = 4.71 (r = area)</text>
                <text x="120" y="102" fill="#cbd5e1" font-size="9.5" text-anchor="middle">k = viscosity | v = pull velocity</text>
                <text x="120" y="120" fill="#34d399" font-size="9.5" font-weight="700" text-anchor="middle">Smaller h^3 = MUCH stronger F</text>
                <text x="120" y="138" fill="#34d399" font-size="9.5" font-weight="700" text-anchor="middle">Larger r^4 = MUCH stronger F</text>
            </g>

            <!-- Bottom row: 3 Impression Theories -->
            <text x="410" y="232" fill="#38bdf8" font-size="12.5" font-weight="700" text-anchor="middle">THREE IMPRESSION THEORIES (CROSS-SECTION COMPARISON)</text>
            <g transform="translate(36, 246)">
                <rect width="236" height="158" fill="#101a33" stroke="#38bdf8" stroke-width="1.4" rx="8"/>
                <text x="118" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MUCOSTATIC (Passive)</text>
                <text x="118" y="40" fill="#94a3b8" font-size="9.5" text-anchor="middle">Richardson / Henry Page</text>
                <path d="M35 92 Q118 52 201 92" fill="none" stroke="#fca5a5" stroke-width="3"/>
                <path d="M25 84 Q118 38 211 84" fill="none" stroke="#38bdf8" stroke-width="2.5" stroke-dasharray="5,3"/>
                <text x="118" y="114" fill="#cbd5e1" font-size="9.8" text-anchor="middle">Oversized tray | No border mould</text>
                <text x="118" y="130" fill="#cbd5e1" font-size="9.8" text-anchor="middle">Material: Impression Plaster</text>
                <text x="118" y="146" fill="#fbbf24" font-size="9.8" font-weight="700" text-anchor="middle">Good stability | Poor retention</text>
            </g>
            <g transform="translate(292, 246)">
                <rect width="236" height="158" fill="#101a33" stroke="#ef4444" stroke-width="1.4" rx="8"/>
                <text x="118" y="24" fill="#f87171" font-size="11.5" font-weight="700" text-anchor="middle">MUCOCOMPRESSIVE</text>
                <text x="118" y="40" fill="#94a3b8" font-size="9.5" text-anchor="middle">Carole Jones (TP2)</text>
                <path d="M35 98 Q118 68 201 98" fill="none" stroke="#fca5a5" stroke-width="3"/>
                <path d="M26 94 Q118 64 210 94" fill="none" stroke="#ef4444" stroke-width="2.5"/>
                <line x1="118" y1="50" x2="118" y2="70" stroke="#ef4444" stroke-width="2"/>
                <polygon points="113,68 123,68 118,76" fill="#ef4444"/>
                <text x="118" y="114" fill="#cbd5e1" font-size="9.8" text-anchor="middle">Uniform pressure | Compound / Wax</text>
                <text x="118" y="130" fill="#cbd5e1" font-size="9.8" text-anchor="middle">Closed-mouth functional option</text>
                <text x="118" y="146" fill="#f87171" font-size="9.8" font-weight="700" text-anchor="middle">Rebound &amp; bone resorption</text>
            </g>
            <g transform="translate(548, 246)">
                <rect width="236" height="158" fill="#101a33" stroke="#10b981" stroke-width="1.6" rx="8"/>
                <text x="118" y="24" fill="#34d399" font-size="11.5" font-weight="700" text-anchor="middle">SELECTIVE PRESSURE</text>
                <text x="118" y="40" fill="#94a3b8" font-size="9.5" text-anchor="middle">Boucher (TP2) — Preferred</text>
                <path d="M35 92 Q118 52 201 92" fill="none" stroke="#fca5a5" stroke-width="3"/>
                <path d="M25 89 L68 78 Q118 44 168 78 L211 89" fill="none" stroke="#10b981" stroke-width="2.5"/>
                <text x="118" y="114" fill="#cbd5e1" font-size="9.8" text-anchor="middle">Load stress zones | Relieve weak</text>
                <text x="118" y="130" fill="#cbd5e1" font-size="9.8" text-anchor="middle">Custom tray + ZOE / elastomer</text>
                <text x="118" y="146" fill="#34d399" font-size="9.8" font-weight="700" text-anchor="middle">Optimal fit &amp; preservation</text>
            </g>
        </svg>'''

    elif "cd_ch04_maxillary_landmarks_pps" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">MAXILLARY EDENTULOUS LANDMARKS &amp; POSTERIOR PALATAL SEAL (PPS)</text>

            <!-- Left panel: Arch schematic -->
            <g transform="translate(36, 52)">
                <rect width="420" height="340" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="210" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">OCCLUSAL VIEW (SUPPORT, RELIEF &amp; PPS)</text>
                <!-- Arch outline -->
                <path d="M90 278 C62 190 92 66 210 58 C328 66 358 190 330 278 Q210 296 90 278 Z" fill="#162544" stroke="#7dd3fc" stroke-width="2.5"/>
                <!-- Primary stress slopes -->
                <ellipse cx="152" cy="195" rx="34" ry="52" fill="#10b981" opacity="0.32" stroke="#34d399" stroke-width="1.4"/>
                <ellipse cx="268" cy="195" rx="34" ry="52" fill="#10b981" opacity="0.32" stroke="#34d399" stroke-width="1.4"/>
                <!-- Rugae -->
                <path d="M168 118 Q190 112 204 122 M252 118 Q230 112 216 122 M162 134 Q188 128 204 136 M258 134 Q232 128 216 136" stroke="#fbbf24" stroke-width="2.2" fill="none"/>
                <!-- Incisive papilla -->
                <ellipse cx="210" cy="96" rx="10" ry="12" fill="#ef4444" opacity="0.8"/>
                <!-- Midpalatine raphe -->
                <line x1="210" y1="112" x2="210" y2="255" stroke="#ef4444" stroke-width="4" opacity="0.75"/>
                <!-- Butterfly PPS zone (AVL Cupid's bow + PVL) -->
                <path d="M108 262 Q158 232 210 258 Q262 232 312 262 L306 274 Q210 282 114 274 Z" fill="#38bdf8" opacity="0.48" stroke="#38bdf8" stroke-width="1.8"/>
                <!-- Fovea palatinae -->
                <circle cx="201" cy="264" r="3" fill="#f8fafc"/>
                <circle cx="219" cy="264" r="3" fill="#f8fafc"/>
                <!-- Hamular notches -->
                <circle cx="104" cy="266" r="5" fill="#fbbf24"/>
                <circle cx="316" cy="266" r="5" fill="#fbbf24"/>
                <!-- Labels -->
                <text x="210" y="50" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Labial Frenum (passive, V-notch)</text>
                <text x="210" y="80" fill="#fca5a5" font-size="9.2" font-weight="700" text-anchor="middle">Incisive Papilla (relief)</text>
                <text x="346" y="130" fill="#fbbf24" font-size="9.2">Rugae (2nd)</text>
                <text x="152" y="198" fill="#34d399" font-size="9" font-weight="700" text-anchor="middle">Primary</text>
                <text x="268" y="198" fill="#34d399" font-size="9" font-weight="700" text-anchor="middle">Stress</text>
                <text x="210" y="218" fill="#fca5a5" font-size="9" font-weight="700" text-anchor="middle">Raphe (relief)</text>
                <text x="58" y="268" fill="#fbbf24" font-size="9" text-anchor="middle">Hamular</text>
                <text x="58" y="280" fill="#fbbf24" font-size="9" text-anchor="middle">Notch</text>
                <text x="364" y="268" fill="#fbbf24" font-size="9" text-anchor="middle">Hamular</text>
                <text x="364" y="280" fill="#fbbf24" font-size="9" text-anchor="middle">Notch</text>
                <text x="210" y="308" fill="#38bdf8" font-size="9.8" font-weight="700" text-anchor="middle">Blue Butterfly: PPS (AVL Cupid's bow to PVL)</text>
                <text x="210" y="325" fill="#cbd5e1" font-size="9.2" text-anchor="middle">White dots = Fovea palatinae (extend 1-2 mm; uncover if thick ropy saliva)</text>
            </g>

            <!-- Right panel: Functional Scraping & Rules -->
            <g transform="translate(478, 52)">
                <rect width="306" height="340" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="153" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">CORONAL PPS SCRAPING PROFILE</text>
                <!-- Profile line -->
                <path d="M24 95 L72 95 Q110 138 153 114 Q196 138 234 95 L282 95" fill="none" stroke="#38bdf8" stroke-width="3"/>
                <line x1="24" y1="95" x2="282" y2="95" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4,3"/>
                <text x="153" y="82" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Unscraped cast reference</text>
                <text x="108" y="152" fill="#34d399" font-size="10" font-weight="700" text-anchor="middle">1 - 1.5 mm</text>
                <text x="198" y="152" fill="#34d399" font-size="10" font-weight="700" text-anchor="middle">1 - 1.5 mm</text>
                <text x="153" y="132" fill="#fbbf24" font-size="9.5" font-weight="700" text-anchor="middle">0.5 - 1 mm</text>
                <text x="153" y="166" fill="#94a3b8" font-size="9" text-anchor="middle">(1/3 anterior to PVL) | Midpalatine raphe shallow</text>

                <!-- Key numbers box -->
                <rect x="18" y="188" width="270" height="136" fill="#0b1329" stroke="#1e3a5f" rx="8"/>
                <text x="153" y="210" fill="#7dd3fc" font-size="10.8" font-weight="700" text-anchor="middle">PPS RECORDING PARAMETERS</text>
                <text x="30" y="232" fill="#cbd5e1" font-size="9.8">• Pterygomaxillary seal: 3-4 mm anterolateral</text>
                <text x="30" y="252" fill="#cbd5e1" font-size="9.8">• AVL: Valsalva / vigorous "ah" (Cupid's bow)</text>
                <text x="30" y="272" fill="#cbd5e1" font-size="9.8">• PVL: Normal "ah" (tensor veli palatini)</text>
                <text x="30" y="292" fill="#cbd5e1" font-size="9.8">• Fluid wax: FH 30 deg down | 4-6 min</text>
                <text x="30" y="312" fill="#cbd5e1" font-size="9.8">• Existing denture add: 20 min, 30 psi</text>
            </g>
        </svg>'''

    elif "cd_ch04_mandibular_landmarks" in ch_id:
        return '''<svg viewBox="0 0 820 400" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="400" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">MANDIBULAR LANDMARKS &amp; ALVEOLOLINGUAL SULCUS ('S'-SHAPED FLANGE)</text>

            <!-- Left: Horseshoe Mandible -->
            <g transform="translate(36, 52)">
                <rect width="420" height="320" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="210" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MANDIBULAR ARCH (14 cm2)</text>
                <!-- Outer horseshoe -->
                <path d="M84 264 C60 175 100 68 210 64 C320 68 360 175 336 264 L290 264 C306 184 278 108 210 106 C142 108 114 184 130 264 Z" fill="#162544" stroke="#7dd3fc" stroke-width="2.2"/>
                <!-- Buccal shelf zones (primary stress) -->
                <ellipse cx="98" cy="196" rx="14" ry="42" transform="rotate(-12 98 196)" fill="#10b981" opacity="0.55" stroke="#34d399" stroke-width="1.5"/>
                <ellipse cx="322" cy="196" rx="14" ry="42" transform="rotate(12 322 196)" fill="#10b981" opacity="0.55" stroke="#34d399" stroke-width="1.5"/>
                <!-- Retromolar pads -->
                <ellipse cx="107" cy="256" rx="18" ry="11" fill="#38bdf8" opacity="0.65"/>
                <ellipse cx="313" cy="256" rx="18" ry="11" fill="#38bdf8" opacity="0.65"/>
                <!-- Mental foramina -->
                <circle cx="132" cy="128" r="5" fill="#ef4444"/>
                <circle cx="288" cy="128" r="5" fill="#ef4444"/>
                <!-- Genial tubercles -->
                <circle cx="210" cy="112" r="5" fill="#fbbf24"/>
                <!-- Labels -->
                <text x="210" y="54" fill="#cbd5e1" font-size="9.2" text-anchor="middle">Active Labial Frenum</text>
                <text x="210" y="132" fill="#fbbf24" font-size="9" font-weight="700" text-anchor="middle">Genial Tubercles</text>
                <text x="210" y="144" fill="#94a3b8" font-size="8.4" text-anchor="middle">(sup: genioglossus, inf: geniohyoid)</text>
                <text x="64" y="114" fill="#fca5a5" font-size="9" text-anchor="middle">Mental</text>
                <text x="64" y="125" fill="#fca5a5" font-size="9" text-anchor="middle">Foramen</text>
                <text x="356" y="114" fill="#fca5a5" font-size="9" text-anchor="middle">Mental</text>
                <text x="356" y="125" fill="#fca5a5" font-size="9" text-anchor="middle">Foramen</text>
                <text x="48" y="198" fill="#34d399" font-size="9" font-weight="700" text-anchor="middle">Buccal</text>
                <text x="48" y="210" fill="#34d399" font-size="9" font-weight="700" text-anchor="middle">Shelf</text>
                <text x="372" y="198" fill="#34d399" font-size="9" font-weight="700" text-anchor="middle">Buccal</text>
                <text x="372" y="210" fill="#34d399" font-size="9" font-weight="700" text-anchor="middle">Shelf</text>
                <text x="107" y="286" fill="#7dd3fc" font-size="9" font-weight="700" text-anchor="middle">Retromolar Pad</text>
                <text x="313" y="286" fill="#7dd3fc" font-size="9" font-weight="700" text-anchor="middle">Cover 1/2 - 2/3</text>
                <text x="210" y="308" fill="#94a3b8" font-size="9.2" text-anchor="middle">Distobuccal: Masseteric Notch | Relief: Crest, Mylohyoid, Torus Mandibularis</text>
            </g>

            <!-- Right: S-shaped lingual flange -->
            <g transform="translate(478, 52)">
                <rect width="306" height="320" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="153" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">ALVEOLOLINGUAL SULCUS ('S' CURVE)</text>
                <!-- S curve path -->
                <path d="M90 66 C130 66 130 130 175 162 C220 194 218 242 152 268" fill="none" stroke="#38bdf8" stroke-width="7" stroke-linecap="round"/>
                <circle cx="96" cy="70" r="6" fill="#10b981"/>
                <circle cx="168" cy="158" r="6" fill="#fbbf24"/>
                <circle cx="158" cy="264" r="6" fill="#f87171"/>

                <text x="155" y="68" fill="#34d399" font-size="10" font-weight="700">1. Anterior Region</text>
                <text x="155" y="84" fill="#cbd5e1" font-size="9">Sublingual crescent / fold</text>
                <text x="155" y="98" fill="#94a3b8" font-size="8.6">Tongue tip -&gt; upper incisors</text>

                <text x="28" y="158" fill="#fbbf24" font-size="10" font-weight="700">2. Middle Region</text>
                <text x="28" y="174" fill="#cbd5e1" font-size="9">Slopes medially</text>
                <text x="28" y="188" fill="#94a3b8" font-size="8.6">Flat ridge: 4-5 mm thick</text>

                <text x="28" y="256" fill="#f87171" font-size="10" font-weight="700">3. Distolingual Region</text>
                <text x="28" y="272" fill="#cbd5e1" font-size="9">Turns laterally to ramus</text>
                <text x="28" y="286" fill="#94a3b8" font-size="8.6">Retromylohyoid fossa</text>
                <text x="153" y="308" fill="#7dd3fc" font-size="9.2" font-weight="700" text-anchor="middle">Lateral Throat Form completes 'S'</text>
            </g>
        </svg>'''

    elif "cd_ch04_preliminary_impressions_primary_cast" in ch_id:
        return '''<svg viewBox="0 0 820 380" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="380" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">TRIMMED PRIMARY CAST CROSS-SECTION &amp; CHAIRSIDE RULES</text>

            <!-- Cross section cast -->
            <g transform="translate(46, 58)">
                <rect width="450" height="288" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="225" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">STANDARD PRIMARY CAST DIMENSIONS (TPR FIG 4.23)</text>
                <!-- Cast polygon -->
                <path d="M55 235 L55 150 L92 128 L120 156 Q142 156 158 106 Q180 78 225 112 Q270 78 292 106 Q308 156 330 156 L358 128 L395 150 L395 235 Z" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="2.5"/>
                <!-- Base reference line -->
                <line x1="35" y1="235" x2="415" y2="235" stroke="#38bdf8" stroke-width="2"/>
                <!-- Crest parallel dashed -->
                <line x1="150" y1="90" x2="300" y2="90" stroke="#34d399" stroke-width="1.6" stroke-dasharray="4,3"/>
                <text x="225" y="80" fill="#34d399" font-size="9.5" font-weight="700" text-anchor="middle">Residual ridge crest PARALLEL to base</text>
                <!-- Base height arrow -->
                <line x1="418" y1="156" x2="418" y2="235" stroke="#fbbf24" stroke-width="2"/>
                <text x="412" y="198" fill="#fbbf24" font-size="9.5" font-weight="700" text-anchor="end">Base: 10-15 mm</text>
                <!-- Land area callout -->
                <line x1="55" y1="120" x2="92" y2="120" stroke="#38bdf8" stroke-width="2"/>
                <text x="74" y="112" fill="#38bdf8" font-size="9.2" font-weight="700" text-anchor="middle">Land: 2-3 mm</text>
                <text x="64" y="140" fill="#94a3b8" font-size="8.6">45 deg</text>
                <!-- Sulcus depth callout -->
                <line x1="116" y1="128" x2="116" y2="156" stroke="#f87171" stroke-width="2"/>
                <text x="112" y="176" fill="#f87171" font-size="9" font-weight="700" text-anchor="middle">Sulcus: 2 mm</text>
                <text x="225" y="256" fill="#cbd5e1" font-size="9.8" font-weight="700" text-anchor="middle">Sides PERPENDICULAR to base | Width: 5-6 mm beyond impression</text>
                <text x="225" y="274" fill="#94a3b8" font-size="9.2" text-anchor="middle">Compound separation: 65 deg C slurry water x 5 min (after 45 min TPR / 1 h TP2)</text>
            </g>

            <!-- Right panel: Positioning & Lamme -->
            <g transform="translate(518, 58)">
                <rect width="266" height="288" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="133" y="24" fill="#38bdf8" font-size="11.2" font-weight="700" text-anchor="middle">POSITIONING &amp; TRAY RULES</text>
                <rect x="16" y="42" width="234" height="68" fill="#0b1329" stroke="#34d399" rx="6"/>
                <text x="133" y="60" fill="#34d399" font-size="10.2" font-weight="700" text-anchor="middle">MAXILLARY IMPRESSION</text>
                <text x="133" y="78" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Operator: Right rear / rear</text>
                <text x="133" y="96" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Mouth at: ELBOW level</text>

                <rect x="16" y="122" width="234" height="68" fill="#0b1329" stroke="#fbbf24" rx="6"/>
                <text x="133" y="140" fill="#fbbf24" font-size="10.2" font-weight="700" text-anchor="middle">MANDIBULAR (MAKE FIRST!)</text>
                <text x="133" y="158" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Operator: Right front</text>
                <text x="133" y="176" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Mouth at: SHOULDER level</text>

                <text x="133" y="212" fill="#7dd3fc" font-size="10" font-weight="700" text-anchor="middle">Lamme's 3 Mandibular-First Reasons</text>
                <text x="24" y="232" fill="#cbd5e1" font-size="9.2">1. Less gagging anxiety before upper</text>
                <text x="24" y="250" fill="#cbd5e1" font-size="9.2">2. Cumulative reflex saliva pools below</text>
                <text x="24" y="268" fill="#cbd5e1" font-size="9.2">3. Upper fragments fall on lower ridge</text>
            </g>
        </svg>'''

    elif "cd_ch04_special_tray_prep_tp2_ch06" in ch_id:
        return '''<svg viewBox="0 0 820 380" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="380" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">SPECIAL TRAY SPACER, STOPPERS, 6 ACRYLIC STAGES &amp; HANDLE (TP2 CH 6)</text>

            <!-- Left: Cast + Spacer + Stoppers -->
            <g transform="translate(36, 54)">
                <rect width="365" height="296" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="182" y="24" fill="#7dd3fc" font-size="11.2" font-weight="700" text-anchor="middle">SPACER (2 mm) &amp; 4 TISSUE STOPPERS</text>
                <path d="M72 232 C56 155 88 64 182 58 C276 64 308 155 292 232 Q182 246 72 232 Z" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="2"/>
                <!-- Spacer overlay -->
                <path d="M84 220 C70 156 96 76 182 70 C268 76 294 156 280 220 Q182 232 84 220 Z" fill="#f59e0b" opacity="0.28" stroke="#fbbf24" stroke-width="1.6" stroke-dasharray="4,3"/>
                <!-- 4 stoppers -->
                <rect x="118" y="102" width="18" height="14" fill="#10b981" stroke="#fff" stroke-width="1"/>
                <rect x="228" y="102" width="18" height="14" fill="#10b981" stroke="#fff" stroke-width="1"/>
                <rect x="92" y="182" width="18" height="16" fill="#10b981" stroke="#fff" stroke-width="1"/>
                <rect x="254" y="182" width="18" height="16" fill="#10b981" stroke="#fff" stroke-width="1"/>
                <text x="182" y="150" fill="#fbbf24" font-size="10" font-weight="700" text-anchor="middle">2 mm Wax / Liner Spacer</text>
                <text x="182" y="168" fill="#cbd5e1" font-size="9" text-anchor="middle">(non-asbestos for shellac/vinyl)</text>
                <text x="182" y="262" fill="#34d399" font-size="9.5" font-weight="700" text-anchor="middle">Green: 4 Stoppers (2x2 or 2x4 mm)</text>
                <text x="182" y="280" fill="#94a3b8" font-size="9" text-anchor="middle">Border: 2-4 mm short of sulcus | Handle: 3-4 x 8 x 8 mm</text>
            </g>

            <!-- Right: 6 Polymerization Stages + Dresen vs Merkerly -->
            <g transform="translate(422, 54)">
                <rect width="362" height="296" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="181" y="24" fill="#38bdf8" font-size="11.2" font-weight="700" text-anchor="middle">COLD-CURE ACRYLIC 6 STAGES (P:L = 3:1 vol)</text>
                <g transform="translate(18, 44)">
                    <rect x="0" y="0" width="102" height="36" fill="#0b1329" stroke="#64748b" rx="5"/>
                    <text x="51" y="22" fill="#cbd5e1" font-size="9.5" text-anchor="middle">1. Wet Sandy</text>
                    <rect x="112" y="0" width="102" height="36" fill="#0b1329" stroke="#64748b" rx="5"/>
                    <text x="163" y="22" fill="#cbd5e1" font-size="9.5" text-anchor="middle">2. Early Stringy</text>
                    <rect x="224" y="0" width="102" height="36" fill="#064e3b" stroke="#10b981" stroke-width="1.6" rx="5"/>
                    <text x="275" y="18" fill="#34d399" font-size="9.3" font-weight="700" text-anchor="middle">3. Late Stringy</text>
                    <text x="275" y="30" fill="#a7f3d0" font-size="7.8" text-anchor="middle">(Start here)</text>

                    <rect x="0" y="48" width="102" height="36" fill="#065f46" stroke="#34d399" stroke-width="1.8" rx="5"/>
                    <text x="51" y="66" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">4. Dough Stage</text>
                    <text x="51" y="78" fill="#a7f3d0" font-size="7.8" text-anchor="middle">(Workable)</text>
                    <rect x="112" y="48" width="102" height="36" fill="#7f1d1d" stroke="#ef4444" stroke-width="1.6" rx="5"/>
                    <text x="163" y="66" fill="#fca5a5" font-size="9.5" font-weight="700" text-anchor="middle">5. Rubbery</text>
                    <text x="163" y="78" fill="#fee2e2" font-size="7.8" text-anchor="middle">(Do NOT touch!)</text>
                    <rect x="224" y="48" width="102" height="36" fill="#0b1329" stroke="#64748b" rx="5"/>
                    <text x="275" y="70" fill="#cbd5e1" font-size="9.5" text-anchor="middle">6. Stiff (Set)</text>
                </g>

                <rect x="18" y="150" width="326" height="128" fill="#0b1329" stroke="#1e3a5f" rx="8"/>
                <text x="181" y="172" fill="#7dd3fc" font-size="10.5" font-weight="700" text-anchor="middle">KEY COMPOSITION &amp; STORAGE RULES</text>
                <text x="30" y="194" fill="#cbd5e1" font-size="9.4">• Cold Mould Seal: 2% Na-alginate -&gt; Ca-alginate</text>
                <text x="30" y="213" fill="#cbd5e1" font-size="9.4">• Shellac: 90.9% resin | 4% wax | 2.8% glutin</text>
                <text x="30" y="232" fill="#cbd5e1" font-size="9.4">• Handles: Dresen (1 ant.) | Merkerly (3 total)</text>
                <text x="30" y="251" fill="#34d399" font-size="9.4" font-weight="700">• Storage: Acrylic IN WATER | Shellac DRY</text>
                <text x="30" y="268" fill="#94a3b8" font-size="8.6">• TPR Custom Trays (p257-278): see Part 2 topic</text>
            </g>
        </svg>'''

    elif "cd_ch04_custom_trays" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">CUSTOM TRAY OUTLINE, SPACER &amp; TISSUE STOPS (TPR p258-265)</text>

            <!-- Left: Maxillary cast occlusal view -->
            <g transform="translate(30, 50)">
                <rect width="370" height="340" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="185" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MAXILLARY CAST (OCCLUSAL VIEW)</text>
                <!-- vestibular reflection -->
                <path d="M70 250 C52 160 90 60 185 52 C280 60 318 160 300 250" fill="none" stroke="#f8fafc" stroke-width="2.4"/>
                <!-- tray outline 2 mm short -->
                <path d="M82 250 C66 164 100 74 185 66 C270 74 304 164 288 250 L82 250" fill="#38bdf8" fill-opacity="0.10" stroke="#38bdf8" stroke-width="2.4"/>
                <!-- spacer outline -->
                <path d="M96 222 C84 162 112 88 185 82 C258 88 286 162 274 222 Z" fill="#f59e0b" fill-opacity="0.22" stroke="#fbbf24" stroke-width="2" stroke-dasharray="5,3"/>
                <!-- frenum notch -->
                <path d="M178 66 L185 76 L192 66" fill="none" stroke="#38bdf8" stroke-width="2.4"/>
                <!-- stops -->
                <rect x="112" y="118" width="14" height="14" fill="#10b981" stroke="#fff"/>
                <rect x="244" y="118" width="14" height="14" fill="#10b981" stroke="#fff"/>
                <rect x="100" y="186" width="14" height="14" fill="#10b981" stroke="#fff"/>
                <rect x="256" y="186" width="14" height="14" fill="#10b981" stroke="#fff"/>
                <!-- fovea + hamular line -->
                <circle cx="178" cy="240" r="3" fill="#f8fafc"/>
                <circle cx="192" cy="240" r="3" fill="#f8fafc"/>
                <circle cx="80" cy="250" r="5" fill="#fbbf24"/>
                <circle cx="290" cy="250" r="5" fill="#fbbf24"/>
                <text x="185" y="160" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">Spacer 2 mm thick</text>
                <text x="185" y="176" fill="#fbbf24" font-size="10" text-anchor="middle">ends 2 mm short of tray, at AVL</text>
                <text x="185" y="270" fill="#38bdf8" font-size="10.2" font-weight="700" text-anchor="middle">Tray ends on hamular-notch line</text>
                <text x="185" y="286" fill="#38bdf8" font-size="10.2" text-anchor="middle">2 mm posterior to fovea palatine</text>
                <text x="16" y="312" fill="#f8fafc" font-size="10">White: vestibular reflection</text>
                <text x="16" y="328" fill="#38bdf8" font-size="10">Blue: tray, 2 mm short; frenum notch 1 mm</text>
                <text x="250" y="312" fill="#34d399" font-size="10">Green: 4 stops</text>
                <text x="250" y="328" fill="#34d399" font-size="10">2 mm square</text>
            </g>

            <!-- Right top: mandibular outline -->
            <g transform="translate(420, 50)">
                <rect width="370" height="170" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="185" y="22" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MANDIBULAR CAST</text>
                <path d="M60 140 C60 60 120 40 185 40 C250 40 310 60 310 140" fill="none" stroke="#38bdf8" stroke-width="16" stroke-opacity="0.25"/>
                <path d="M60 140 C60 60 120 40 185 40 C250 40 310 60 310 140" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="5,3"/>
                <ellipse cx="60" cy="146" rx="14" ry="10" fill="#ef4444" fill-opacity="0.6" stroke="#fca5a5"/>
                <ellipse cx="310" cy="146" rx="14" ry="10" fill="#ef4444" fill-opacity="0.6" stroke="#fca5a5"/>
                <text x="185" y="96" fill="#cbd5e1" font-size="10.2" text-anchor="middle">Tray: just beyond retromolar pad</text>
                <text x="185" y="112" fill="#fca5a5" font-size="10.2" text-anchor="middle">Spacer: does NOT cover the pad (red)</text>
                <text x="185" y="128" fill="#cbd5e1" font-size="10.2" text-anchor="middle">Handles: 1 anterior + 2 auxiliary molar</text>
            </g>

            <!-- Right bottom: three tray types -->
            <g transform="translate(420, 232)">
                <rect width="370" height="158" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="185" y="22" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">THREE TYPES (BY RIDGE)</text>
                <rect x="14" y="36" width="108" height="108" fill="#0b1329" stroke="#38bdf8" rx="6"/>
                <text x="68" y="58" fill="#7dd3fc" font-size="10.5" font-weight="700" text-anchor="middle">SPACER</text>
                <text x="68" y="80" fill="#cbd5e1" font-size="9.6" text-anchor="middle">Ideal ridge</text>
                <text x="68" y="98" fill="#cbd5e1" font-size="9.6" text-anchor="middle">2 mm wax + stops</text>
                <text x="68" y="116" fill="#cbd5e1" font-size="9.6" text-anchor="middle">Uniform pressure</text>
                <rect x="131" y="36" width="108" height="108" fill="#0b1329" stroke="#34d399" rx="6"/>
                <text x="185" y="58" fill="#34d399" font-size="10.5" font-weight="700" text-anchor="middle">RELIEF</text>
                <text x="185" y="80" fill="#cbd5e1" font-size="9.6" text-anchor="middle">Close fitting</text>
                <text x="185" y="98" fill="#cbd5e1" font-size="9.6" text-anchor="middle">1 wax layer on</text>
                <text x="185" y="116" fill="#cbd5e1" font-size="9.6" text-anchor="middle">papilla / raphe</text>
                <text x="185" y="132" fill="#cbd5e1" font-size="9.6" text-anchor="middle">Selective</text>
                <rect x="248" y="36" width="108" height="108" fill="#0b1329" stroke="#fbbf24" rx="6"/>
                <text x="302" y="58" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">WINDOW</text>
                <text x="302" y="80" fill="#cbd5e1" font-size="9.6" text-anchor="middle">Flabby anterior</text>
                <text x="302" y="98" fill="#cbd5e1" font-size="9.6" text-anchor="middle">area left open</text>
                <text x="302" y="116" fill="#cbd5e1" font-size="9.6" text-anchor="middle">Minimal pressure</text>
            </g>
        </svg>'''

    elif "cd_ch04_border_moulding" in ch_id:
        return '''<svg viewBox="0 0 820 430" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">BORDER MOULDING SEQUENCE (TPR p282-290; TP2 p101-109)</text>

            <!-- Maxilla -->
            <g transform="translate(30, 50)">
                <rect width="370" height="356" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="185" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MAXILLARY TRAY: 4 SECTIONS</text>
                <path d="M80 200 C64 130 100 54 185 48 C270 54 306 130 290 200" fill="none" stroke="#334155" stroke-width="14"/>
                <path d="M150 52 Q185 44 220 52" fill="none" stroke="#38bdf8" stroke-width="8"/>
                <path d="M96 100 Q110 70 150 54 M220 54 Q260 70 274 100" fill="none" stroke="#34d399" stroke-width="8"/>
                <path d="M82 190 Q80 140 96 104 M274 104 Q290 140 288 190" fill="none" stroke="#fbbf24" stroke-width="8"/>
                <path d="M84 204 Q185 222 286 204" fill="none" stroke="#f472b6" stroke-width="8"/>
                <text x="185" y="74" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">a</text>
                <text x="122" y="94" fill="#34d399" font-size="12" font-weight="700">b</text>
                <text x="104" y="160" fill="#fbbf24" font-size="12" font-weight="700">c</text>
                <text x="185" y="200" fill="#f472b6" font-size="12" font-weight="700" text-anchor="middle">d</text>
                <text x="16" y="246" fill="#38bdf8" font-size="10.2">a Labial: lip up, out-down-in; pucker, suck finger</text>
                <text x="16" y="266" fill="#34d399" font-size="10.2">b Buccal frenum: cheek back-forward; pucker, smile</text>
                <text x="16" y="286" fill="#fbbf24" font-size="10.2">c Distobuccal: open wide, close, side to side</text>
                <text x="30" y="302" fill="#fbbf24" font-size="9.6">(width + depth; coronoid process)</text>
                <text x="16" y="322" fill="#f472b6" font-size="10.2">d PPS: say 'ah' in short bursts</text>
                <text x="16" y="342" fill="#94a3b8" font-size="9.6">Passive lip/cheek pull: outwards, DOWNWARDS, inwards</text>
            </g>

            <!-- Mandible -->
            <g transform="translate(420, 50)">
                <rect width="370" height="356" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="185" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MANDIBULAR TRAY: 6 SECTIONS</text>
                <path d="M70 190 C70 100 120 56 185 56 C250 56 300 100 300 190" fill="none" stroke="#38bdf8" stroke-width="6" stroke-opacity="0.35"/>
                <path d="M160 52 Q185 46 210 52" fill="none" stroke="#38bdf8" stroke-width="8"/>
                <path d="M92 100 Q120 62 160 52 M210 52 Q250 62 278 100" fill="none" stroke="#34d399" stroke-width="8"/>
                <path d="M66 190 Q64 140 90 104 M280 104 Q306 140 304 190" fill="none" stroke="#fbbf24" stroke-width="8"/>
                <path d="M150 88 Q185 78 220 88" fill="none" stroke="#a78bfa" stroke-width="7"/>
                <path d="M112 150 Q122 112 148 92 M222 92 Q248 112 258 150" fill="none" stroke="#f472b6" stroke-width="7"/>
                <path d="M106 188 L112 154 M264 188 L258 154" fill="none" stroke="#fb923c" stroke-width="7"/>
                <text x="185" y="44" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">a</text>
                <text x="100" y="74" fill="#34d399" font-size="12" font-weight="700">b</text>
                <text x="44" y="150" fill="#fbbf24" font-size="12" font-weight="700">c</text>
                <text x="185" y="104" fill="#a78bfa" font-size="12" font-weight="700" text-anchor="middle">d</text>
                <text x="132" y="140" fill="#f472b6" font-size="12" font-weight="700">e</text>
                <text x="120" y="184" fill="#fb923c" font-size="12" font-weight="700">f</text>
                <text x="16" y="224" fill="#38bdf8" font-size="10">a Labial: lip out-UP-in</text>
                <text x="16" y="242" fill="#34d399" font-size="10">b Buccal frenum: cheek out-up-in, back-forward; pucker, smile</text>
                <text x="16" y="260" fill="#fbbf24" font-size="10">c Distobuccal + masseteric notch: close against pressure</text>
                <text x="16" y="278" fill="#a78bfa" font-size="10">d Anterior lingual: tongue out (length), on palate (width)</text>
                <text x="16" y="296" fill="#f472b6" font-size="10">e Middle lingual: tongue out, lick upper lip side to side</text>
                <text x="16" y="314" fill="#fb923c" font-size="10">f Distolingual: retromylohyoid curtain</text>
                <text x="30" y="330" fill="#fb923c" font-size="9.6">(superior constrictor + medial pterygoid, TP2)</text>
                <text x="16" y="348" fill="#94a3b8" font-size="9.6">Check: open wide (no notch); tongue over upper lip</text>
            </g>
        </svg>'''

    elif "cd_ch04_final_impressions" in ch_id:
        return '''<svg viewBox="0 0 820 400" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="400" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">TRAY PREPARATION &amp; WINDOW TRAY IMPRESSION (TPR p300-309)</text>

            <!-- Left: tray border cross-section -->
            <g transform="translate(30, 50)">
                <rect width="370" height="326" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="185" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">BORDER AFTER MOULDING (SECTION)</text>
                <path d="M60 230 L60 90 Q60 60 100 60 L300 60" fill="none" stroke="#38bdf8" stroke-width="10"/>
                <path d="M48 250 Q40 240 44 220 L50 210 Q60 205 72 210 L76 230 Q76 252 60 256 Z" fill="#16a34a" fill-opacity="0.85" stroke="#34d399"/>
                <path d="M44 220 Q40 236 48 250" fill="none" stroke="#f87171" stroke-width="2.4" stroke-dasharray="4,2"/>
                <path d="M76 230 Q76 252 60 256" fill="none" stroke="#f87171" stroke-width="2.4" stroke-dasharray="4,2"/>
                <text x="96" y="236" fill="#34d399" font-size="10.5" font-weight="700">Greenstick border</text>
                <text x="96" y="254" fill="#f87171" font-size="10.2">Cut back 0.5-1 mm: inner,</text>
                <text x="96" y="270" fill="#f87171" font-size="10.2">outer and top surfaces</text>
                <circle cx="160" cy="60" r="5" fill="#0b1329" stroke="#fbbf24" stroke-width="2"/>
                <circle cx="220" cy="60" r="5" fill="#0b1329" stroke="#fbbf24" stroke-width="2"/>
                <text x="190" y="90" fill="#fbbf24" font-size="10.2" text-anchor="middle">Escape holes (relief areas)</text>
                <rect x="280" y="66" width="40" height="14" fill="#f472b6" fill-opacity="0.8"/>
                <text x="300" y="104" fill="#f472b6" font-size="10.2" font-weight="700" text-anchor="middle">PPS material</text>
                <text x="300" y="120" fill="#f472b6" font-size="10.2" text-anchor="middle">NOT removed</text>
                <text x="16" y="296" fill="#cbd5e1" font-size="10">PPS kept: seals, guides seating, stops throat flow</text>
                <text x="16" y="314" fill="#94a3b8" font-size="9.6">TP2: flange 2.5-3 mm; lower holes 10 mm apart</text>
            </g>

            <!-- Right: window tray -->
            <g transform="translate(420, 50)">
                <rect width="370" height="326" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="185" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">WINDOW TRAY: FLABBY ANTERIOR RIDGE</text>
                <path d="M40 220 Q40 120 120 100 Q185 86 250 100 Q330 120 330 220 Z" fill="#7f1d1d" fill-opacity="0.55" stroke="#fca5a5"/>
                <path d="M150 96 Q185 70 220 96 Q205 112 185 114 Q165 112 150 96 Z" fill="#fca5a5" fill-opacity="0.8"/>
                <path d="M40 200 Q40 112 120 90 L150 86 M220 86 L250 90 Q330 112 330 200" fill="none" stroke="#38bdf8" stroke-width="7"/>
                <path d="M46 206 Q46 120 122 98 M248 98 Q324 120 324 206" fill="none" stroke="#fbbf24" stroke-width="4"/>
                <path d="M150 84 Q185 62 220 84" fill="none" stroke="#f8fafc" stroke-width="5" stroke-dasharray="3,3"/>
                <text x="185" y="56" fill="#f8fafc" font-size="10.5" font-weight="700" text-anchor="middle">Impression plaster in window</text>
                <text x="185" y="140" fill="#fee2e2" font-size="10.2" text-anchor="middle">Flabby tissue: minimal pressure</text>
                <text x="185" y="190" fill="#fbbf24" font-size="10.2" text-anchor="middle">ZOE under close-fitting tray</text>
                <text x="185" y="206" fill="#fbbf24" font-size="10.2" text-anchor="middle">= controlled pressure elsewhere</text>
                <text x="16" y="250" fill="#cbd5e1" font-size="10">1. Greenstick border moulding</text>
                <text x="16" y="268" fill="#cbd5e1" font-size="10">2. ZOE wash impression</text>
                <text x="16" y="286" fill="#cbd5e1" font-size="10">3. Reinsert, inject plaster into window</text>
                <text x="16" y="304" fill="#cbd5e1" font-size="10">4. Separating medium on plaster, pour cast</text>
            </g>
        </svg>'''

    elif "cd_ch04_definitive_cast_indexing" in ch_id:
        return '''<svg viewBox="0 0 820 410" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="410" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">BEADING, BOXING &amp; INDEXING THE MASTER CAST (TPR p321-335)</text>

            <!-- Left: beaded and boxed section -->
            <g transform="translate(30, 50)">
                <rect width="370" height="336" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="185" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">BEADED + BOXED IMPRESSION (SECTION)</text>
                <rect x="60" y="60" width="16" height="200" fill="#e2e8f0" fill-opacity="0.85"/>
                <rect x="294" y="60" width="16" height="200" fill="#e2e8f0" fill-opacity="0.85"/>
                <path d="M100 250 Q110 180 140 172 Q185 162 230 172 Q260 180 270 250 Z" fill="#334155" stroke="#94a3b8"/>
                <path d="M104 246 Q114 186 142 178 Q185 168 228 178 Q256 186 266 246" fill="none" stroke="#fbbf24" stroke-width="5"/>
                <rect x="76" y="226" width="26" height="10" fill="#3b82f6"/>
                <rect x="268" y="226" width="26" height="10" fill="#3b82f6"/>
                <line x1="40" y1="60" x2="40" y2="170" stroke="#34d399" stroke-width="1.5"/>
                <text x="36" y="120" fill="#34d399" font-size="10" text-anchor="end" transform="rotate(-90 36 120)">10-15 mm</text>
                <line x1="20" y1="270" x2="350" y2="270" stroke="#64748b" stroke-width="1.5"/>
                <text x="68" y="54" fill="#e2e8f0" font-size="10.2" font-weight="700">Boxing wax (white)</text>
                <text x="185" y="206" fill="#fbbf24" font-size="10.2" text-anchor="middle">Impression (ZOE)</text>
                <text x="185" y="240" fill="#cbd5e1" font-size="10" text-anchor="middle">Tray</text>
                <text x="16" y="292" fill="#3b82f6" font-size="10.2" font-weight="700">Beading (blue): 4 mm wide, 3-4 mm below border</text>
                <text x="16" y="310" fill="#34d399" font-size="10.2">Boxing: 10-15 mm (TPR) / at least 13 mm (TP2)</text>
                <text x="16" y="328" fill="#94a3b8" font-size="9.8">Ridges parallel to floor; plaster-pumice 1:1 alternative</text>
            </g>

            <!-- Right: indexing -->
            <g transform="translate(420, 50)">
                <rect width="370" height="336" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="185" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">CAST BASE INDEXING</text>
                <path d="M30 170 C26 100 60 50 100 46 C140 50 174 100 170 170 Z" fill="#1e3a5f" stroke="#7dd3fc"/>
                <line x1="100" y1="56" x2="100" y2="164" stroke="#fbbf24" stroke-width="5"/>
                <line x1="38" y1="114" x2="162" y2="114" stroke="#fbbf24" stroke-width="5"/>
                <text x="100" y="192" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">GROOVES</text>
                <text x="100" y="208" fill="#cbd5e1" font-size="9.8" text-anchor="middle">2 perpendicular V,</text>
                <text x="100" y="222" fill="#cbd5e1" font-size="9.8" text-anchor="middle">5 mm deep</text>
                <path d="M200 170 C196 100 230 50 270 46 C310 50 344 100 340 170 Z" fill="#1e3a5f" stroke="#7dd3fc"/>
                <path d="M262 46 L270 60 L278 47" fill="#0b1329" stroke="#f472b6" stroke-width="2"/>
                <path d="M200 156 L214 164 L201 170" fill="#0b1329" stroke="#f472b6" stroke-width="2"/>
                <path d="M340 156 L326 164 L339 170" fill="#0b1329" stroke="#f472b6" stroke-width="2"/>
                <text x="270" y="192" fill="#f472b6" font-size="10.5" font-weight="700" text-anchor="middle">NOTCHES</text>
                <text x="270" y="208" fill="#cbd5e1" font-size="9.8" text-anchor="middle">3: 1 anterior,</text>
                <text x="270" y="222" fill="#cbd5e1" font-size="9.8" text-anchor="middle">2 posterior; lost on trim</text>
                <rect x="40" y="246" width="290" height="20" fill="#475569" stroke="#cbd5e1"/>
                <rect x="40" y="266" width="290" height="16" fill="#38bdf8" fill-opacity="0.6" stroke="#7dd3fc"/>
                <text x="185" y="260" fill="#f8fafc" font-size="9.8" text-anchor="middle">Female plate (in cast)</text>
                <text x="185" y="278" fill="#0b1329" font-size="9.8" font-weight="700" text-anchor="middle">Male plate (in mounting)</text>
                <text x="185" y="304" fill="#34d399" font-size="10.2" font-weight="700" text-anchor="middle">SPLIT REMOUNTING PLATES + locking pin</text>
                <text x="185" y="322" fill="#cbd5e1" font-size="9.8" text-anchor="middle">Precise, fast remount | expensive, slower</text>
            </g>
        </svg>'''

    elif "cd_ch05_record_bases" in ch_id:
        return '''<svg viewBox="0 0 820 440" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="440" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">RECORD BASE MATERIALS &amp; WAX-CONFINED BASE (TPR p341-346)</text>

            <!-- Left: classification tree -->
            <g transform="translate(24, 50)">
                <rect width="420" height="366" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <rect x="150" y="14" width="120" height="30" fill="#0b1329" stroke="#38bdf8" rx="6"/>
                <text x="210" y="34" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">RECORD BASE</text>
                <line x1="210" y1="44" x2="210" y2="58" stroke="#7dd3fc" stroke-width="2"/>
                <line x1="100" y1="58" x2="330" y2="58" stroke="#7dd3fc" stroke-width="2"/>
                <line x1="100" y1="58" x2="100" y2="72" stroke="#7dd3fc" stroke-width="2"/>
                <line x1="330" y1="58" x2="330" y2="72" stroke="#7dd3fc" stroke-width="2"/>
                <rect x="20" y="72" width="160" height="28" fill="#0b1329" stroke="#fbbf24" rx="6"/>
                <text x="100" y="91" fill="#fbbf24" font-size="11.5" font-weight="700" text-anchor="middle">TEMPORARY</text>
                <rect x="250" y="72" width="160" height="28" fill="#0b1329" stroke="#34d399" rx="6"/>
                <text x="330" y="91" fill="#34d399" font-size="11.5" font-weight="700" text-anchor="middle">PERMANENT</text>
                <text x="20" y="124" fill="#f8fafc" font-size="10.6" font-weight="700">1. Autopolymerizing resin</text>
                <text x="32" y="142" fill="#cbd5e1" font-size="10">- Sprinkle-on</text>
                <text x="32" y="158" fill="#cbd5e1" font-size="10">- Dough: finger-adapted</text>
                <text x="32" y="174" fill="#cbd5e1" font-size="10">- Confined: stone-mould (1975)</text>
                <text x="32" y="190" fill="#cbd5e1" font-size="10">  wax-confined (1974), flask</text>
                <text x="20" y="212" fill="#f8fafc" font-size="10.6">2. Light-curing resin</text>
                <text x="20" y="232" fill="#f8fafc" font-size="10.6">3. Thermoplastic resin</text>
                <text x="20" y="252" fill="#f8fafc" font-size="10.6">4. Shellac (reinforce)</text>
                <text x="20" y="272" fill="#f8fafc" font-size="10.6">5. Baseplate wax (not advised)</text>
                <text x="20" y="292" fill="#f8fafc" font-size="10.6">6. Stabilized bases:</text>
                <text x="32" y="310" fill="#cbd5e1" font-size="10">ZOE | elastomer | resin</text>
                <text x="250" y="124" fill="#f8fafc" font-size="10.6">1. Heat-cure acrylic</text>
                <text x="262" y="142" fill="#cbd5e1" font-size="10">three-pour flasking</text>
                <text x="250" y="168" fill="#f8fafc" font-size="10.6">2. Fluid resin</text>
                <text x="262" y="186" fill="#cbd5e1" font-size="10">hydrocolloid mould</text>
                <text x="250" y="212" fill="#f8fafc" font-size="10.6">3. Metal</text>
                <text x="262" y="230" fill="#cbd5e1" font-size="10">Type IV gold, Co-Cr,</text>
                <text x="262" y="246" fill="#cbd5e1" font-size="10">titanium (+Al, TP2)</text>
                <text x="20" y="344" fill="#34d399" font-size="10.4" font-weight="700">Thickness max 2 mm | most used: autopolymerizing resin</text>
            </g>

            <!-- Right: wax-confined cross-section -->
            <g transform="translate(460, 50)">
                <rect width="336" height="366" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="168" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">WAX-CONFINED BASE (SECTION)</text>
                <path d="M30 250 L30 170 Q60 150 90 160 Q130 90 168 88 Q206 90 246 160 Q276 150 306 170 L306 250 Z" fill="#475569" stroke="#cbd5e1" stroke-width="1.5"/>
                <path d="M54 164 Q70 150 90 156 Q130 82 168 80 Q206 82 246 156 Q266 150 282 164" fill="none" stroke="#38bdf8" stroke-width="7"/>
                <path d="M62 152 Q76 140 92 146 Q130 70 168 68 Q206 70 244 146 Q260 140 274 152" fill="none" stroke="#f472b6" stroke-width="7"/>
                <circle cx="52" cy="168" r="7" fill="#38bdf8"/>
                <circle cx="284" cy="168" r="7" fill="#38bdf8"/>
                <text x="168" y="276" fill="#cbd5e1" font-size="10.4" text-anchor="middle">Grey: definitive cast (3 coats separator, 10 min)</text>
                <text x="168" y="296" fill="#38bdf8" font-size="10.4" text-anchor="middle">Blue: acrylic 2 mm on fitting surface</text>
                <text x="168" y="314" fill="#38bdf8" font-size="10.4" text-anchor="middle">+ thick rounded border in sulcus</text>
                <text x="168" y="334" fill="#f472b6" font-size="10.4" text-anchor="middle">Pink: baseplate wax outside (2 mm short)</text>
                <text x="168" y="354" fill="#94a3b8" font-size="9.8" text-anchor="middle">Accuracy inside | rim bonds to wax outside</text>
            </g>
        </svg>'''

    elif "cd_ch05_occlusal_rims" in ch_id:
        return '''<svg viewBox="0 0 820 450" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="450" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">STANDARD OCCLUSAL RIM DIMENSIONS (TPR p360-363)</text>

            <!-- Maxillary lateral -->
            <g transform="translate(24, 50)">
                <rect width="380" height="180" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="190" y="22" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MAXILLARY RIM (LATERAL)</text>
                <path d="M40 40 L340 40 L340 70 Q300 64 260 74 Q190 60 120 70 Q70 60 40 50 Z" fill="#475569" stroke="#cbd5e1"/>
                <path d="M46 56 L52 140 L310 132 L318 70 Q260 78 190 66 Q110 76 46 56 Z" fill="#f472b6" fill-opacity="0.55" stroke="#f9a8d4" stroke-width="1.5"/>
                <line x1="30" y1="40" x2="30" y2="140" stroke="#38bdf8" stroke-width="2"/>
                <text x="16" y="96" fill="#38bdf8" font-size="11" font-weight="700" transform="rotate(-90 16 96)" text-anchor="middle">22 mm</text>
                <line x1="330" y1="44" x2="330" y2="132" stroke="#38bdf8" stroke-width="2"/>
                <text x="352" y="92" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">18</text>
                <text x="352" y="106" fill="#38bdf8" font-size="10" text-anchor="middle">mm</text>
                <text x="190" y="160" fill="#cbd5e1" font-size="10.2" text-anchor="middle">Ant. 8 mm from incisive papilla (5 deg labial)</text>
                <text x="190" y="174" fill="#cbd5e1" font-size="10.2" text-anchor="middle">Ends 1 cm anterior to hamular notch</text>
            </g>

            <!-- Mandibular lateral -->
            <g transform="translate(24, 244)">
                <rect width="380" height="180" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="190" y="22" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">MANDIBULAR RIM (LATERAL)</text>
                <path d="M40 140 L340 140 L340 106 Q310 96 290 110 Q190 120 120 110 Q70 118 40 126 Z" fill="#475569" stroke="#cbd5e1"/>
                <path d="M46 122 L52 50 L286 58 Q300 70 304 104 Q190 118 120 108 Q70 116 46 122 Z" fill="#f472b6" fill-opacity="0.55" stroke="#f9a8d4" stroke-width="1.5"/>
                <ellipse cx="316" cy="100" rx="18" ry="12" fill="#ef4444" fill-opacity="0.55" stroke="#fca5a5"/>
                <line x1="30" y1="50" x2="30" y2="140" stroke="#38bdf8" stroke-width="2"/>
                <text x="16" y="96" fill="#38bdf8" font-size="11" font-weight="700" transform="rotate(-90 16 96)" text-anchor="middle">18 mm</text>
                <text x="316" y="80" fill="#fca5a5" font-size="9.8" text-anchor="middle">pad</text>
                <text x="190" y="160" fill="#cbd5e1" font-size="10.2" text-anchor="middle">Posteriorly up to retromolar pad (TP2: 2/3 height)</text>
                <text x="190" y="174" fill="#cbd5e1" font-size="10.2" text-anchor="middle">Posterior rim on ridge crest | overjet 2 mm</text>
            </g>

            <!-- Right: widths + profile -->
            <g transform="translate(420, 50)">
                <rect width="376" height="374" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="188" y="22" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">WIDTH &amp; CLINICAL GUIDES</text>
                <path d="M60 150 C50 80 110 40 188 40 C266 40 326 80 316 150" fill="none" stroke="#f472b6" stroke-width="10" stroke-opacity="0.6"/>
                <path d="M86 150 C80 96 120 70 188 66 C256 70 296 96 290 150" fill="none" stroke="#f472b6" stroke-width="18" stroke-opacity="0.6"/>
                <text x="188" y="60" fill="#f8fafc" font-size="10.4" text-anchor="middle">Anterior 4-6 mm</text>
                <text x="188" y="124" fill="#f8fafc" font-size="10.4" text-anchor="middle">Posterior 8-10 mm (TP2: 8-12)</text>
                <line x1="40" y1="190" x2="336" y2="190" stroke="#1e3a5f"/>
                <text x="20" y="214" fill="#7dd3fc" font-size="10.6" font-weight="700">Profile and plane</text>
                <text x="20" y="234" fill="#cbd5e1" font-size="10.2">Nasolabial angle 90 deg</text>
                <text x="20" y="252" fill="#cbd5e1" font-size="10.2">Under-extended: obtuse | over-extended: acute</text>
                <text x="20" y="272" fill="#cbd5e1" font-size="10.2">Upper rim 2 mm below relaxed lip (TP2: 0-2)</text>
                <text x="20" y="292" fill="#cbd5e1" font-size="10.2">Molar: 6 mm below Stensen's duct (TP2: 1/4 inch)</text>
                <text x="20" y="312" fill="#fbbf24" font-size="10.2" font-weight="700">Plane // Camper's (ala-tragal) line</text>
                <text x="20" y="330" fill="#fbbf24" font-size="10.2" font-weight="700">Plane // interpupillary line (Fox plane)</text>
                <text x="20" y="352" fill="#34d399" font-size="10.2">Lines: midline, low and high lip lines, cuspid lines</text>
            </g>
        </svg>'''

    elif "cd_ch06_tmj_mandibular_movements" in ch_id:
        return '''<svg viewBox="0 0 820 430" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">TMJ SECTION &amp; LATERAL MOVEMENT (TPR p391-413)</text>

            <g transform="translate(24, 50)">
                <rect width="380" height="356" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="190" y="24" fill="#7dd3fc" font-size="11.5" font-weight="700" text-anchor="middle">SAGITTAL SECTION OF TMJ</text>
                <path d="M30 90 Q110 60 150 120 Q190 170 260 120 Q300 92 350 96" fill="none" stroke="#cbd5e1" stroke-width="5"/>
                <path d="M118 112 Q150 150 186 150 Q220 146 240 122" fill="none" stroke="#f472b6" stroke-width="9" stroke-linecap="round"/>
                <path d="M126 250 L134 168 Q150 140 180 140 Q212 142 222 170 L226 250" fill="#475569" stroke="#cbd5e1" stroke-width="1.5"/>
                <text x="62" y="78" fill="#cbd5e1" font-size="10">Glenoid fossa</text>
                <text x="268" y="88" fill="#cbd5e1" font-size="10">Articular eminence</text>
                <text x="246" y="148" fill="#f472b6" font-size="10" font-weight="700">Disc (meniscus)</text>
                <text x="176" y="210" fill="#f8fafc" font-size="10.4" text-anchor="middle">Condyle</text>
                <text x="20" y="286" fill="#38bdf8" font-size="10.4">Upper compartment: TRANSLATION (disc-fossa)</text>
                <text x="20" y="306" fill="#fbbf24" font-size="10.4">Lower compartment: ROTATION (condyle-disc)</text>
                <text x="20" y="328" fill="#94a3b8" font-size="9.8">Ginglymoarthrodial: hinge + gliding | 12 mm pure rotation</text>
            </g>

            <g transform="translate(420, 50)">
                <rect width="376" height="356" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="188" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">RIGHT LATERAL MOVEMENT (TOP VIEW)</text>
                <line x1="188" y1="40" x2="188" y2="300" stroke="#334155" stroke-dasharray="4,4"/>
                <text x="196" y="52" fill="#94a3b8" font-size="9.6">sagittal plane</text>
                <circle cx="80" cy="110" r="16" fill="#38bdf8" fill-opacity="0.35" stroke="#38bdf8" stroke-width="2"/>
                <line x1="80" y1="110" x2="58" y2="112" stroke="#38bdf8" stroke-width="3"/>
                <text x="80" y="150" fill="#38bdf8" font-size="10.2" font-weight="700" text-anchor="middle">Working condyle</text>
                <text x="80" y="166" fill="#cbd5e1" font-size="9.6" text-anchor="middle">rotates + Bennett shift</text>
                <circle cx="296" cy="110" r="16" fill="#fbbf24" fill-opacity="0.35" stroke="#fbbf24" stroke-width="2"/>
                <line x1="296" y1="110" x2="270" y2="200" stroke="#fbbf24" stroke-width="3"/>
                <line x1="296" y1="110" x2="296" y2="210" stroke="#f8fafc" stroke-dasharray="3,3"/>
                <path d="M296 160 Q288 162 282 158" fill="none" stroke="#f472b6" stroke-width="2"/>
                <text x="306" y="168" fill="#f472b6" font-size="10.2" font-weight="700">Bennett angle</text>
                <text x="296" y="230" fill="#fbbf24" font-size="10.2" font-weight="700" text-anchor="middle">Nonworking condyle</text>
                <text x="296" y="246" fill="#cbd5e1" font-size="9.6" text-anchor="middle">forward, down, medial</text>
                <text x="20" y="286" fill="#f8fafc" font-size="10.2">L = H/8 + 12 | TPR 2-44 deg (mean 16)</text>
                <text x="20" y="306" fill="#f8fafc" font-size="10.2">TP2 7.5-12.8 deg | shift 1-4 mm</text>
                <text x="20" y="326" fill="#94a3b8" font-size="9.8">Side shift: immediate, early (precurrent), progressive</text>
            </g>
        </svg>'''

    elif "cd_ch06_border_functional_movements" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">POSSELT'S SAGITTAL ENVELOPE &amp; CHEWING TEAR DROP (TPR p413-419)</text>
            <g transform="translate(24, 50)">
                <rect width="420" height="346" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <path d="M170 50 L176 120 Q190 250 230 300 Q300 230 300 120 Q296 70 270 52 L210 46 Z" fill="#38bdf8" fill-opacity="0.08" stroke="#38bdf8" stroke-width="2.4"/>
                <line x1="170" y1="50" x2="176" y2="120" stroke="#fbbf24" stroke-width="4"/>
                <path d="M196 62 Q206 120 214 130 Q228 110 222 64 Z" fill="#f472b6" fill-opacity="0.35" stroke="#f472b6" stroke-width="2"/>
                <circle cx="170" cy="50" r="5" fill="#f8fafc"/>
                <circle cx="270" cy="52" r="5" fill="#f8fafc"/>
                <circle cx="230" cy="300" r="5" fill="#f8fafc"/>
                <text x="160" y="42" fill="#f8fafc" font-size="10.4" text-anchor="end">CR / CO</text>
                <text x="282" y="46" fill="#f8fafc" font-size="10.4">Max protrusion</text>
                <text x="240" y="318" fill="#f8fafc" font-size="10.4">Max opening</text>
                <text x="40" y="96" fill="#fbbf24" font-size="10.2" font-weight="700">Pure rotation</text>
                <text x="40" y="110" fill="#fbbf24" font-size="10">~12 mm (hinge axis)</text>
                <text x="60" y="210" fill="#38bdf8" font-size="10.2">Translation</text>
                <text x="230" y="150" fill="#f472b6" font-size="10.2" font-weight="700">Tear drop</text>
                <text x="230" y="164" fill="#f472b6" font-size="9.8">(chewing)</text>
            </g>
            <g transform="translate(460, 50)">
                <rect width="336" height="346" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="168" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">BORDER TRACINGS (TP2 NAMES)</text>
                <text x="20" y="56" fill="#f8fafc" font-size="10.6">Sagittal: BEAK tracing</text>
                <text x="20" y="76" fill="#f8fafc" font-size="10.6">Horizontal: DIAMOND / gothic arch</text>
                <text x="20" y="96" fill="#f8fafc" font-size="10.6">Coronal: SHIELD tracing</text>
                <text x="20" y="130" fill="#7dd3fc" font-size="10.6" font-weight="700">Murphy's chewing cycle</text>
                <text x="20" y="150" fill="#cbd5e1" font-size="10.2">1 Preparatory  2 Food contact</text>
                <text x="20" y="168" fill="#cbd5e1" font-size="10.2">3 Crushing  4 Tooth contact</text>
                <text x="20" y="186" fill="#cbd5e1" font-size="10.2">5 Grinding  6 Centric occlusion</text>
                <text x="20" y="206" fill="#cbd5e1" font-size="10.2">1-2 strokes per second</text>
                <text x="20" y="240" fill="#7dd3fc" font-size="10.6" font-weight="700">Parafunction</text>
                <text x="20" y="260" fill="#cbd5e1" font-size="10.2">Bruxism, clenching, habits</text>
                <text x="20" y="278" fill="#cbd5e1" font-size="10.2">~4 h/day vs 10-15 min function (TP2)</text>
                <text x="20" y="312" fill="#34d399" font-size="10.2">Envelope: Posselt (1952)</text>
            </g>
        </svg>'''

    elif "cd_ch06_orientation_facebow" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">FACIA-TYPE FACEBOW &amp; REFERENCE PLANE (TPR p427-439)</text>
            <g transform="translate(24, 50)">
                <rect width="470" height="346" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <path d="M380 40 Q420 90 410 150 L430 180 L410 196 Q414 230 400 250 Q370 300 300 310 L230 310 Q170 300 160 220 Q150 120 200 60 Q260 20 380 40 Z" fill="#1e293b" stroke="#475569"/>
                <ellipse cx="190" cy="150" rx="14" ry="22" fill="#334155" stroke="#94a3b8"/>
                <text x="190" y="190" fill="#94a3b8" font-size="9.6" text-anchor="middle">tragus</text>
                <line x1="190" y1="140" x2="360" y2="112" stroke="#94a3b8" stroke-dasharray="4,3"/>
                <text x="268" y="112" fill="#94a3b8" font-size="9.4">canthotragal line</text>
                <circle cx="212" cy="137" r="6" fill="#fbbf24"/>
                <text x="212" y="124" fill="#fbbf24" font-size="10" font-weight="700" text-anchor="middle">13 mm</text>
                <circle cx="368" cy="140" r="6" fill="#34d399"/>
                <text x="376" y="158" fill="#34d399" font-size="9.8">infraorbital notch</text>
                <path d="M212 137 L212 90 L450 90 L450 230 L400 230" fill="none" stroke="#38bdf8" stroke-width="4"/>
                <line x1="368" y1="140" x2="450" y2="140" stroke="#34d399" stroke-width="3"/>
                <line x1="400" y1="230" x2="372" y2="230" stroke="#f472b6" stroke-width="4"/>
                <rect x="352" y="224" width="22" height="12" fill="#f472b6"/>
                <text x="300" y="264" fill="#f472b6" font-size="10" font-weight="700">Bite fork in maxillary rim</text>
                <text x="452" y="84" fill="#38bdf8" font-size="10" text-anchor="end">U-frame</text>
                <text x="20" y="300" fill="#cbd5e1" font-size="10">Plane: 2 condylar points + 1 anterior point</text>
                <text x="20" y="318" fill="#cbd5e1" font-size="10">Arbitrary bow: within 5 mm of true axis</text>
            </g>
            <g transform="translate(510, 50)">
                <rect width="286" height="346" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="143" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">KEY NUMBERS</text>
                <text x="16" y="54" fill="#f8fafc" font-size="10.4">Frame 2-3 inches in front of face</text>
                <text x="16" y="76" fill="#f8fafc" font-size="10.4">Fork 3 mm above plane (TPR)</text>
                <text x="16" y="94" fill="#94a3b8" font-size="10">TP2: 3 mm below; wax+fork &lt;= 6 mm</text>
                <text x="16" y="118" fill="#f8fafc" font-size="10.4">Zero articulator:</text>
                <text x="16" y="136" fill="#fbbf24" font-size="10.4">HCI 40 deg | Bennett 20 deg</text>
                <text x="16" y="160" fill="#f8fafc" font-size="10.4">Remove: loosen condylar screws only</text>
                <text x="16" y="194" fill="#7dd3fc" font-size="10.6" font-weight="700">Arbitrary vs kinematic</text>
                <text x="16" y="214" fill="#cbd5e1" font-size="10">Arbitrary: CD, semi-adjustable</text>
                <text x="16" y="232" fill="#cbd5e1" font-size="10">Kinematic: true axis, pure rotation,</text>
                <text x="16" y="250" fill="#cbd5e1" font-size="10">opening &lt;= 12 mm, fully adjustable</text>
                <text x="16" y="284" fill="#34d399" font-size="10.2">Indications: balanced occlusion;</text>
                <text x="16" y="302" fill="#34d399" font-size="10.2">VD may change on articulator</text>
            </g>
        </svg>'''

    elif "cd_ch06_vertical_relation" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">NISWONGER'S METHOD &amp; WILLIS GUIDE (TPR p453-459)</text>
            <g transform="translate(24, 50)">
                <rect width="470" height="346" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <path d="M120 50 Q150 60 150 110 L170 130 L150 140 Q156 170 146 190 Q150 240 120 280" fill="none" stroke="#cbd5e1" stroke-width="2.4"/>
                <circle cx="168" cy="130" r="5" fill="#fbbf24"/>
                <circle cx="132" cy="276" r="5" fill="#fbbf24"/>
                <line x1="196" y1="130" x2="196" y2="276" stroke="#38bdf8" stroke-width="3"/>
                <text x="206" y="206" fill="#38bdf8" font-size="11" font-weight="700">VDR (rest)</text>
                <path d="M300 50 Q330 60 330 110 L350 130 L330 140 Q336 170 326 190 Q330 226 304 262" fill="none" stroke="#cbd5e1" stroke-width="2.4"/>
                <circle cx="348" cy="130" r="5" fill="#fbbf24"/>
                <circle cx="314" cy="258" r="5" fill="#fbbf24"/>
                <line x1="376" y1="130" x2="376" y2="258" stroke="#34d399" stroke-width="3"/>
                <text x="386" y="200" fill="#34d399" font-size="11" font-weight="700">VDO</text>
                <text x="235" y="306" fill="#f8fafc" font-size="11.4" font-weight="700" text-anchor="middle">VDO = VDR - freeway space (2-4 mm)</text>
                <text x="235" y="326" fill="#94a3b8" font-size="10" text-anchor="middle">Dentulous FWS 1-10 mm, average 2-4 mm</text>
            </g>
            <g transform="translate(510, 50)">
                <rect width="286" height="346" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="143" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">WILLIS GUIDE</text>
                <text x="16" y="52" fill="#f8fafc" font-size="10.4">Pupil to rima oris (B)</text>
                <text x="16" y="70" fill="#f8fafc" font-size="10.4">= ANS to lower border of mandible (A)</text>
                <text x="16" y="88" fill="#94a3b8" font-size="10">at physiologic rest</text>
                <text x="16" y="120" fill="#7dd3fc" font-size="10.6" font-weight="700">Other VDO guides</text>
                <text x="16" y="140" fill="#cbd5e1" font-size="10">Closest speaking space 1-2 mm ('s')</text>
                <text x="16" y="158" fill="#cbd5e1" font-size="10">Power point (Boos 1940) - 2 mm</text>
                <text x="16" y="176" fill="#cbd5e1" font-size="10">Papilla to lower incisors ~4 mm</text>
                <text x="16" y="194" fill="#cbd5e1" font-size="10">Ridge parallelism, 5 deg opening</text>
                <text x="16" y="212" fill="#cbd5e1" font-size="10">Pre-extraction records, old dentures</text>
                <text x="16" y="246" fill="#ef4444" font-size="10.4" font-weight="700">Too high: clicking, trauma, strain</text>
                <text x="16" y="266" fill="#fbbf24" font-size="10.4" font-weight="700">Too low: angular cheilitis,</text>
                <text x="16" y="284" fill="#fbbf24" font-size="10.4" font-weight="700">nose near chin, older look</text>
            </g>
        </svg>'''

    elif "cd_ch06_centric_relation_records" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">NICK AND NOTCH INDEXING &amp; DAWSON'S GRIP (TPR p474-481)</text>
            <g transform="translate(24, 50)">
                <rect width="470" height="346" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="120" y="24" fill="#7dd3fc" font-size="11.2" font-weight="700" text-anchor="middle">MAXILLARY RIM</text>
                <path d="M40 300 C30 170 70 60 120 54 C170 60 210 170 200 300" fill="none" stroke="#f472b6" stroke-width="22" stroke-opacity="0.55"/>
                <path d="M34 238 L46 246 L34 254" fill="#0b1329" stroke="#fbbf24" stroke-width="2.4"/>
                <path d="M206 238 L194 246 L206 254" fill="#0b1329" stroke="#fbbf24" stroke-width="2.4"/>
                <path d="M44 168 L52 174 L46 180" fill="#0b1329" stroke="#38bdf8" stroke-width="2.4"/>
                <path d="M196 168 L188 174 L194 180" fill="#0b1329" stroke="#38bdf8" stroke-width="2.4"/>
                <text x="120" y="250" fill="#fbbf24" font-size="10" text-anchor="middle">Notch (molar)</text>
                <text x="120" y="176" fill="#38bdf8" font-size="10" text-anchor="middle">Nick (premolar)</text>
                <text x="350" y="24" fill="#7dd3fc" font-size="11.2" font-weight="700" text-anchor="middle">MANDIBULAR RIM</text>
                <path d="M270 300 C262 180 300 70 350 64 C400 70 438 180 430 300" fill="none" stroke="#f472b6" stroke-width="22" stroke-opacity="0.55"/>
                <path d="M266 290 C262 230 268 200 274 180" fill="none" stroke="#34d399" stroke-width="8"/>
                <path d="M434 290 C438 230 432 200 426 180" fill="none" stroke="#34d399" stroke-width="8"/>
                <text x="350" y="236" fill="#34d399" font-size="10" text-anchor="middle">Trough + medium</text>
                <text x="20" y="326" fill="#cbd5e1" font-size="10">Notch stops AP movement | nick stops lateral movement</text>
            </g>
            <g transform="translate(510, 50)">
                <rect width="286" height="346" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="143" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">DAWSON'S BIMANUAL</text>
                <path d="M70 90 Q80 200 150 230 Q210 230 230 190" fill="none" stroke="#cbd5e1" stroke-width="3"/>
                <line x1="120" y1="250" x2="120" y2="214" stroke="#34d399" stroke-width="4"/>
                <polygon points="114,218 126,218 120,206" fill="#34d399"/>
                <line x1="214" y1="160" x2="214" y2="196" stroke="#fbbf24" stroke-width="4"/>
                <polygon points="208,192 220,192 214,204" fill="#fbbf24"/>
                <text x="70" y="270" fill="#34d399" font-size="10.2">Fingers: lower border UP</text>
                <text x="150" y="150" fill="#fbbf24" font-size="10.2">Thumbs: symphysis DOWN</text>
                <text x="16" y="300" fill="#cbd5e1" font-size="10">Requirements: correct relation,</text>
                <text x="16" y="318" fill="#cbd5e1" font-size="10">equal pressure, undistorted</text>
            </g>
        </svg>'''

    elif "cd_ch06_graphic_eccentric_records" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="14.5" font-weight="700" text-anchor="middle">GOTHIC ARCH (ARROW POINT) TRACING &amp; ERRORS (TPR p490-513)</text>
            <g transform="translate(24, 50)">
                <rect width="420" height="346" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <path d="M80 80 L210 280 L340 80" fill="none" stroke="#38bdf8" stroke-width="3"/>
                <line x1="210" y1="280" x2="210" y2="70" stroke="#fbbf24" stroke-width="3"/>
                <circle cx="210" cy="280" r="7" fill="#34d399"/>
                <text x="210" y="306" fill="#34d399" font-size="11" font-weight="700" text-anchor="middle">APEX = CENTRIC RELATION</text>
                <circle cx="210" cy="230" r="5" fill="#f472b6"/>
                <text x="222" y="234" fill="#f472b6" font-size="10">protrusive mark 5-6 mm</text>
                <text x="210" y="62" fill="#fbbf24" font-size="10.4" text-anchor="middle">Protrusive line</text>
                <text x="70" y="72" fill="#38bdf8" font-size="10.4">Right lateral</text>
                <text x="300" y="72" fill="#38bdf8" font-size="10.4">Left lateral</text>
                <text x="20" y="330" fill="#94a3b8" font-size="9.8">Hesse 1897, Gysi 1910 | most accurate CR record</text>
            </g>
            <g transform="translate(460, 50)">
                <rect width="336" height="346" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="168" y="24" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">ERRORS</text>
                <path d="M30 50 Q60 110 90 50" fill="none" stroke="#ef4444" stroke-width="3"/>
                <text x="110" y="70" fill="#cbd5e1" font-size="10">Round apex: weak retrusion</text>
                <path d="M30 130 L50 170 L70 130 M36 142 L56 182 L76 142" fill="none" stroke="#ef4444" stroke-width="3"/>
                <text x="110" y="160" fill="#cbd5e1" font-size="10">Double arrow: VD changed,</text>
                <text x="110" y="176" fill="#cbd5e1" font-size="10">habitual + retruded CR</text>
                <path d="M30 210 L44 238 M50 250 L58 262 L70 238 M76 226 L88 210" fill="none" stroke="#ef4444" stroke-width="3"/>
                <text x="110" y="242" fill="#cbd5e1" font-size="10">Interrupted: heel interference</text>
                <text x="16" y="292" fill="#7dd3fc" font-size="10.4" font-weight="700">Intraoral: Coble | Extraoral: Hight</text>
                <text x="16" y="312" fill="#f8fafc" font-size="10.2">Lateral records: two; L = H/8 + 12</text>
            </g>
        </svg>'''

    elif "cd_ch07_articulators_classification" in ch_id:
        return '''<svg viewBox="0 0 820 430" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" font-weight="700" text-anchor="middle">ARCON vs NONARCON &amp; THE BONWILL TRIANGLE (TPR p523-532)</text>
            <g transform="translate(20, 50)">
                <rect width="256" height="360" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="128" y="26" fill="#38bdf8" font-size="13" font-weight="700" text-anchor="middle">ARCON</text>
                <rect x="30" y="90" width="180" height="12" fill="#475569" stroke="#cbd5e1"/>
                <path d="M178 102 L222 102 L222 142 L206 142 L206 122 L178 116 Z" fill="#475569" stroke="#cbd5e1"/>
                <circle cx="194" cy="134" r="11" fill="#fbbf24" stroke="#f8fafc"/>
                <rect x="188" y="145" width="12" height="115" fill="#334155" stroke="#cbd5e1"/>
                <rect x="30" y="260" width="180" height="12" fill="#334155" stroke="#cbd5e1"/>
                <line x1="46" y1="84" x2="46" y2="252" stroke="#7dd3fc" stroke-width="4"/>
                <rect x="34" y="252" width="26" height="8" fill="#7dd3fc"/>
                <text x="116" y="82" fill="#f8fafc" font-size="11.5" text-anchor="middle">Upper member</text>
                <text x="116" y="290" fill="#f8fafc" font-size="11.5" text-anchor="middle">Lower member</text>
                <text x="56" y="180" fill="#7dd3fc" font-size="11.5">Incisal pin</text>
                <text x="56" y="246" fill="#7dd3fc" font-size="11.5">Incisal table</text>
                <text x="174" y="150" fill="#fbbf24" font-size="11.5" text-anchor="end">Condyle (ball)</text>
                <text x="170" y="120" fill="#cbd5e1" font-size="11.5" text-anchor="end">Guidance</text>
                <text x="16" y="320" fill="#fbbf24" font-size="12">Condyle on LOWER member</text>
                <text x="16" y="342" fill="#cbd5e1" font-size="11.5">Like the TMJ | Hanau Wide Vue</text>
            </g>
            <g transform="translate(284, 50)">
                <rect width="256" height="360" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="128" y="26" fill="#7dd3fc" font-size="13" font-weight="700" text-anchor="middle">NONARCON</text>
                <rect x="30" y="118" width="154" height="12" fill="#475569" stroke="#cbd5e1"/>
                <circle cx="194" cy="124" r="11" fill="#fbbf24" stroke="#f8fafc"/>
                <path d="M172 104 L216 116 L216 144 L172 134" fill="none" stroke="#cbd5e1" stroke-width="4"/>
                <rect x="188" y="144" width="12" height="116" fill="#334155" stroke="#cbd5e1"/>
                <rect x="30" y="260" width="180" height="12" fill="#334155" stroke="#cbd5e1"/>
                <line x1="46" y1="112" x2="46" y2="252" stroke="#7dd3fc" stroke-width="4"/>
                <rect x="34" y="252" width="26" height="8" fill="#7dd3fc"/>
                <text x="100" y="110" fill="#f8fafc" font-size="11.5" text-anchor="middle">Upper member</text>
                <text x="116" y="290" fill="#f8fafc" font-size="11.5" text-anchor="middle">Lower member</text>
                <text x="236" y="92" fill="#fbbf24" font-size="11.5" text-anchor="end">Condyle (ball)</text>
                <text x="178" y="166" fill="#cbd5e1" font-size="11.5" text-anchor="end">Guidance (slot)</text>
                <text x="16" y="320" fill="#fbbf24" font-size="12">Condyle on UPPER member</text>
                <text x="16" y="342" fill="#cbd5e1" font-size="11.5">Reverse of TMJ | Dentatus, Hanau H</text>
            </g>
            <g transform="translate(548, 50)">
                <rect width="252" height="360" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126" y="26" fill="#7dd3fc" font-size="13" font-weight="700" text-anchor="middle">BONWILL TRIANGLE</text>
                <polygon points="46,76 206,76 126,214" fill="#38bdf8" fill-opacity="0.12" stroke="#38bdf8" stroke-width="2.5"/>
                <circle cx="46" cy="76" r="8" fill="#fbbf24"/><circle cx="206" cy="76" r="8" fill="#fbbf24"/><circle cx="126" cy="214" r="7" fill="#f472b6"/>
                <text x="46" y="58" fill="#fbbf24" font-size="11.5" text-anchor="middle">Condyle</text>
                <text x="206" y="58" fill="#fbbf24" font-size="11.5" text-anchor="middle">Condyle</text>
                <text x="126" y="238" fill="#f472b6" font-size="11.5" text-anchor="middle">Incisal point</text>
                <text x="126" y="94" fill="#f8fafc" font-size="12" text-anchor="middle">4 inches</text>
                <text x="66" y="156" fill="#f8fafc" font-size="12" text-anchor="end">4 in</text>
                <text x="186" y="156" fill="#f8fafc" font-size="12">4 in</text>
                <text x="16" y="276" fill="#cbd5e1" font-size="11.5">Monson: 8 in sphere, glabella</text>
                <text x="16" y="298" fill="#cbd5e1" font-size="11.5">Hall: 8 in cone, 45 deg (1915)</text>
                <text x="16" y="326" fill="#38bdf8" font-size="11.5" font-weight="700">Michigan 1972: Class I to IV</text>
                <text x="16" y="346" fill="#cbd5e1" font-size="11.5">III and IV accept a facebow</text>
            </g>
        </svg>'''

    elif "cd_ch07_mounting_programming" in ch_id:
        return '''<svg viewBox="0 0 820 430" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" font-weight="700" text-anchor="middle">MEAN VALUE ARTICULATOR &amp; MOUNTING FLOWCHART (TPR p541-564)</text>
            <g transform="translate(20, 50)">
                <rect width="370" height="360" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="185" y="26" fill="#7dd3fc" font-size="13" font-weight="700" text-anchor="middle">MEAN VALUE ARTICULATOR (SIDE)</text>
                <rect x="50" y="86" width="230" height="12" fill="#475569" stroke="#cbd5e1"/>
                <line x1="270" y1="78" x2="322" y2="108" stroke="#cbd5e1" stroke-width="16" stroke-linecap="round"/>
                <line x1="272" y1="79" x2="320" y2="107" stroke="#101a33" stroke-width="9" stroke-linecap="round"/>
                <circle cx="280" cy="86" r="8" fill="#fbbf24" stroke="#f8fafc"/>
                <rect x="292" y="112" width="14" height="156" fill="#334155" stroke="#cbd5e1"/>
                <rect x="50" y="268" width="256" height="12" fill="#334155" stroke="#cbd5e1"/>
                <line x1="72" y1="70" x2="72" y2="254" stroke="#7dd3fc" stroke-width="5"/>
                <path d="M52 252 L72 256 L92 252 L92 268 L52 268 Z" fill="#7dd3fc"/>
                <line x1="72" y1="176" x2="104" y2="176" stroke="#f472b6" stroke-width="4"/>
                <line x1="104" y1="176" x2="292" y2="176" stroke="#f472b6" stroke-width="1.8" stroke-dasharray="6,4"/>
                <text x="160" y="80" fill="#f8fafc" font-size="11.5" text-anchor="middle">Upper member</text>
                <text x="186" y="262" fill="#f8fafc" font-size="11.5" text-anchor="middle">Lower member</text>
                <text x="82" y="130" fill="#7dd3fc" font-size="11.5">Incisal pin</text>
                <text x="100" y="242" fill="#7dd3fc" font-size="11.5">Incisal table 5 deg</text>
                <text x="110" y="168" fill="#f472b6" font-size="11.5">Midincisal pin</text>
                <text x="110" y="194" fill="#f472b6" font-size="11.5">Thread = occlusal plane</text>
                <text x="354" y="60" fill="#fbbf24" font-size="11.5" text-anchor="end">Condylar shaft, 30 deg slot</text>
                <text x="16" y="308" fill="#f8fafc" font-size="12">Shafts 110 mm apart; spring holds centric relation</text>
                <text x="16" y="330" fill="#cbd5e1" font-size="11.5">Class II | three-point articulator | no facebow</text>
            </g>
            <g transform="translate(404, 50)">
                <rect width="396" height="360" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <g fill="#0f2746" stroke="#38bdf8" stroke-width="1.3">
                    <rect x="14" y="16" width="130" height="30" rx="6"/><rect x="14" y="66" width="130" height="92" rx="6"/>
                    <rect x="162" y="16" width="220" height="30" rx="6"/><rect x="162" y="62" width="220" height="30" rx="6"/>
                    <rect x="162" y="108" width="220" height="30" rx="6"/><rect x="162" y="154" width="220" height="30" rx="6"/>
                    <rect x="14" y="214" width="116" height="84" rx="6"/><rect x="140" y="214" width="116" height="84" rx="6"/><rect x="266" y="214" width="116" height="84" rx="6"/>
                </g>
                <g stroke="#fbbf24" stroke-width="2" fill="none">
                    <path d="M79 46 V66 M272 46 V62 M272 92 V108 M272 138 V154 M272 184 V199 M72 214 V199 H324 V214 M198 199 V214"/>
                </g>
                <g font-size="12" text-anchor="middle" fill="#f8fafc">
                    <text x="79" y="36" font-weight="700">Mean value</text>
                    <text x="79" y="88">Both casts with</text><text x="79" y="106">tentative centric;</text><text x="79" y="124">occlusal plane</text><text x="79" y="142">as guide</text>
                    <text x="272" y="36" font-weight="700">Semi-adjustable</text>
                    <text x="272" y="82">Maxillary cast: facebow</text>
                    <text x="272" y="128">Mandibular: tentative centric</text>
                    <text x="272" y="174">Set graphic tracers</text>
                    <text x="72" y="236" fill="#38bdf8" font-weight="700">Centric</text><text x="72" y="258">Rearticulate</text><text x="72" y="276">lower cast</text>
                    <text x="198" y="236" fill="#38bdf8" font-weight="700">Protrusive</text><text x="198" y="258">Horizontal</text><text x="198" y="276">inclination</text>
                    <text x="324" y="236" fill="#38bdf8" font-weight="700">Lateral</text><text x="324" y="258">Opposite side</text><text x="324" y="276">L = H/8 + 12</text>
                </g>
                <text x="16" y="326" fill="#fbbf24" font-size="12">Zero first: HCI 40, LCI 20 (TPR) | 30, 30 (TP2)</text>
                <text x="16" y="346" fill="#cbd5e1" font-size="11.5">Incisal guidance last, after the anterior try-in</text>
            </g>
        </svg>'''

    elif "cd_ch08_denture_occlusion_requirements" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">OCCLUSAL UNITS &amp; LEVER BALANCE (TP2 p203-204; TPR p572-573)</text>
            <g transform="translate(20, 50)">
                <rect width="400" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="200.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LOWER ARCH, MANDIBLE MOVING TO ONE SIDE</text>
                <g transform="translate(32,-14)">
                <circle cx="62" cy="70" r="17" fill="#38bdf8" fill-opacity="0.3" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="64" cy="104" r="17" fill="#38bdf8" fill-opacity="0.3" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="72" cy="138" r="13" fill="#38bdf8" fill-opacity="0.3" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="84" cy="168" r="13" fill="#38bdf8" fill-opacity="0.3" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="100" cy="194" r="13" fill="#38bdf8" fill-opacity="0.3" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="124" cy="214" r="13" fill="#f472b6" fill-opacity="0.3" stroke="#f472b6" stroke-width="2"/>
                <circle cx="152" cy="224" r="13" fill="#f472b6" fill-opacity="0.3" stroke="#f472b6" stroke-width="2"/>
                <circle cx="184" cy="224" r="13" fill="#f472b6" fill-opacity="0.3" stroke="#f472b6" stroke-width="2"/>
                <circle cx="212" cy="214" r="13" fill="#f472b6" fill-opacity="0.3" stroke="#f472b6" stroke-width="2"/>
                <circle cx="236" cy="194" r="13" fill="#fbbf24" fill-opacity="0.3" stroke="#fbbf24" stroke-width="2"/>
                <circle cx="252" cy="168" r="13" fill="#fbbf24" fill-opacity="0.3" stroke="#fbbf24" stroke-width="2"/>
                <circle cx="264" cy="138" r="13" fill="#fbbf24" fill-opacity="0.3" stroke="#fbbf24" stroke-width="2"/>
                <circle cx="272" cy="104" r="17" fill="#fbbf24" fill-opacity="0.3" stroke="#fbbf24" stroke-width="2"/>
                <circle cx="274" cy="70" r="17" fill="#fbbf24" fill-opacity="0.3" stroke="#fbbf24" stroke-width="2"/>
                </g>
                <text x="200" y="134" fill="#f472b6" font-size="12" text-anchor="middle" font-weight="700">Incisal: contact only</text>
                <text x="200" y="152" fill="#f472b6" font-size="12" text-anchor="middle">in protrusion</text>
                <text x="20" y="246" fill="#38bdf8" font-size="12" text-anchor="start" font-weight="700">WORKING UNIT</text>
                <text x="20" y="264" fill="#cbd5e1" font-size="11.5" text-anchor="start">canine + posteriors</text>
                <text x="380" y="246" fill="#fbbf24" font-size="12" text-anchor="end" font-weight="700">BALANCING UNIT</text>
                <text x="380" y="264" fill="#cbd5e1" font-size="11.5" text-anchor="end">opposite side</text>
                <text x="20" y="302" fill="#f8fafc" font-size="12.5" text-anchor="start">Tripod contact: one anterior + two posterior</text>
                <text x="20" y="324" fill="#cbd5e1" font-size="12" text-anchor="start">Load centre: second premolar and first molar</text>
            </g>
            <g transform="translate(434, 50)">
                <rect width="366" height="350" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="183.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LEVER BALANCE (CORONAL SECTION)</text>
                <path d="M40 250 Q60 176 92 176 Q124 176 140 250" fill="#7c2d3a" fill-opacity="0.5" stroke="#fda4af" stroke-width="2"/>
                <path d="M226 250 Q242 176 274 176 Q306 176 326 250" fill="#7c2d3a" fill-opacity="0.5" stroke="#fda4af" stroke-width="2"/>
                <path d="M36 236 Q60 160 92 160 Q126 160 146 214 Q183 236 220 214 Q240 160 274 160 Q308 160 330 236" fill="none" stroke="#38bdf8" stroke-width="8"/>
                <rect x="80" y="122" width="32" height="34" rx="6" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <rect x="254" y="122" width="32" height="34" rx="6" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <ellipse cx="96" cy="106" rx="22" ry="12" fill="#a16207"/>
                <path d="M96 52 V90 M88 80 L96 92 L104 80" fill="none" stroke="#fbbf24" stroke-width="3"/>
                <text x="112" y="66" fill="#fbbf24" font-size="12" text-anchor="start">Force on the crest or</text>
                <text x="112" y="82" fill="#fbbf24" font-size="12" text-anchor="start">slightly lingual</text>
                <text x="126" y="110" fill="#f8fafc" font-size="12" text-anchor="start">Bolus</text>
                <text x="270" y="112" fill="#f8fafc" font-size="12" text-anchor="middle">Gap</text>
                <text x="16" y="284" fill="#f8fafc" font-size="12" text-anchor="start">Teeth close to the ridge, narrow</text>
                <text x="16" y="304" fill="#f8fafc" font-size="12" text-anchor="start">Wide base coverage</text>
                <text x="16" y="326" fill="#cbd5e1" font-size="12" text-anchor="start">Differs from bilateral balance</text>
            </g>
        </svg>'''

    elif "cd_ch08_balanced_occlusion_concepts" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">BALANCED OCCLUSION: CONTACTS &amp; CONCEPTS (TPR p570-573; TP2 p204-211)</text>
            <g transform="translate(20, 50)">
                <rect width="470" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="235.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHERE THE TEETH TOUCH (UPPER ABOVE, LOWER BELOW)</text>
                <text x="20" y="62" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Lateral excursion</text>
                <path d="M60 80 v44 q4 16 14 12 q10 -14 18 -14 q8 0 12 18 q12 4 16 -16 v-44 q-30 -14 -60 0 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M57 153 q4 -18 16 -16 q10 16 18 16 q10 0 14 -12 q10 -4 12 12 v44 q-30 14 -60 0 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="69" cy="136" r="5" fill="#ef4444"/>
                <circle cx="110" cy="137" r="5" fill="#ef4444"/>
                <g transform="translate(660,0) scale(-1,1)">
                <path d="M300 80 v44 q4 16 14 12 q10 -14 18 -14 q8 0 12 18 q12 4 16 -16 v-44 q-30 -14 -60 0 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M340 153 q4 -18 16 -16 q10 16 18 16 q10 0 14 -12 q10 -4 12 12 v44 q-30 14 -60 0 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="352" cy="137" r="5" fill="#ef4444"/>
                </g>
                <text x="90" y="236" fill="#f8fafc" font-size="12" text-anchor="middle">Working side</text>
                <text x="312" y="236" fill="#f8fafc" font-size="12" text-anchor="middle">Balancing side</text>
                <text x="132" y="128" fill="#cbd5e1" font-size="11.5" text-anchor="start">Cusp to cusp:</text>
                <text x="132" y="144" fill="#cbd5e1" font-size="11.5" text-anchor="start">even glide</text>
                <text x="372" y="128" fill="#fbbf24" font-size="11.5" text-anchor="start">Upper palatal</text>
                <text x="372" y="144" fill="#fbbf24" font-size="11.5" text-anchor="start">with lower</text>
                <text x="372" y="160" fill="#fbbf24" font-size="11.5" text-anchor="start">buccal cusp</text>
                <text x="20" y="270" fill="#f8fafc" font-size="12" text-anchor="start">Centric: all posterior teeth together, no anterior contact</text>
                <text x="20" y="292" fill="#f8fafc" font-size="12" text-anchor="start">Protrusion: one anterior + two posterior contacts (second molars)</text>
                <text x="20" y="314" fill="#f8fafc" font-size="12" text-anchor="start">Absent in natural teeth: there it is a pathologic prematurity</text>
                <text x="20" y="336" fill="#94a3b8" font-size="12" text-anchor="start">Enter bolus, exit balance (Sheppard) | 10 min vs 4 h (Brewer)</text>
            </g>
            <g transform="translate(504, 50)">
                <rect width="296" height="350" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="148.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LADDER OF CONCEPTS</text>
                <rect x="20" y="46" width="256" height="30" rx="6" fill="#0f2746" stroke="#38bdf8" stroke-width="1.4"/><text x="148.0" y="66" fill="#f8fafc" font-size="12" text-anchor="middle">Gysi 1914: 33 deg teeth</text>
                <rect x="20" y="86" width="256" height="30" rx="6" fill="#0f2746" stroke="#38bdf8" stroke-width="1.4"/><text x="148.0" y="106" fill="#f8fafc" font-size="12" text-anchor="middle">Hanau: nine laws</text>
                <rect x="20" y="126" width="256" height="30" rx="6" fill="#0f2746" stroke="#fbbf24" stroke-width="1.4"/><text x="148.0" y="146" fill="#f8fafc" font-size="12" text-anchor="middle">Hanau's quint: five</text>
                <rect x="34" y="166" width="228" height="30" rx="6" fill="#0f2746" stroke="#38bdf8" stroke-width="1.4"/><text x="148.0" y="186" fill="#f8fafc" font-size="12" text-anchor="middle">Levin's quad: no plane</text>
                <rect x="48" y="206" width="200" height="30" rx="6" fill="#0f2746" stroke="#38bdf8" stroke-width="1.4"/><text x="148.0" y="226" fill="#f8fafc" font-size="12" text-anchor="middle">Trapozzano's triad</text>
                <text x="20" y="264" fill="#cbd5e1" font-size="12" text-anchor="start">Triad drops plane and curve</text>
                <text x="20" y="286" fill="#f472b6" font-size="12" text-anchor="start">Boucher: plane exactly as in</text>
                <text x="20" y="304" fill="#f472b6" font-size="12" text-anchor="start">the natural dentition</text>
                <text x="20" y="328" fill="#cbd5e1" font-size="12" text-anchor="start">Lott: separation decides the rest</text>
            </g>
        </svg>'''

    elif "cd_ch08_factors_balanced_occlusion" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">THIELMAN'S FORMULA &amp; COMPENSATING CURVES (TPR p573-587)</text>
            <g transform="translate(20, 50)">
                <rect width="390" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="195.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THE BALANCE OF FIVE FACTORS</text>
                <text x="20" y="58" fill="#ef4444" font-size="12.5" text-anchor="start" font-weight="700">OPEN the posterior gap</text>
                <rect x="20" y="68" width="170" height="30" rx="6" fill="#0f2746" stroke="#ef4444" stroke-width="1.4"/><text x="105.0" y="88" fill="#f8fafc" font-size="12" text-anchor="middle">Condylar guidance</text>
                <rect x="200" y="68" width="170" height="30" rx="6" fill="#0f2746" stroke="#ef4444" stroke-width="1.4"/><text x="285.0" y="88" fill="#f8fafc" font-size="12" text-anchor="middle">Incisal guidance</text>
                <text x="195" y="124" fill="#94a3b8" font-size="12" text-anchor="middle">must be countered by</text>
                <text x="20" y="150" fill="#34d399" font-size="12.5" text-anchor="start" font-weight="700">CLOSE the posterior gap</text>
                <rect x="20" y="160" width="110" height="30" rx="6" fill="#0f2746" stroke="#34d399" stroke-width="1.4"/><text x="75.0" y="180" fill="#f8fafc" font-size="12" text-anchor="middle">Occlusal plane</text>
                <rect x="140" y="160" width="110" height="30" rx="6" fill="#0f2746" stroke="#34d399" stroke-width="1.4"/><text x="195.0" y="180" fill="#f8fafc" font-size="12" text-anchor="middle">Cusp angle</text>
                <rect x="260" y="160" width="110" height="30" rx="6" fill="#0f2746" stroke="#34d399" stroke-width="1.4"/><text x="315.0" y="180" fill="#f8fafc" font-size="12" text-anchor="middle">Comp. curve</text>
                <text x="195" y="224" fill="#38bdf8" font-size="12.5" text-anchor="middle" font-weight="700">THIELMAN</text>
                <text x="195" y="246" fill="#f8fafc" font-size="12.5" text-anchor="middle">Condylar guidance x Incisal guidance</text>
                <line x1="60" y1="254" x2="330" y2="254" stroke="#f8fafc" stroke-width="1.6"/>
                <text x="195" y="272" fill="#f8fafc" font-size="12.5" text-anchor="middle">Occlusal plane x Cusp angle x Curve</text>
                <text x="20" y="306" fill="#fbbf24" font-size="12" text-anchor="start">Condylar guidance: only factor from the patient</text>
                <text x="20" y="328" fill="#cbd5e1" font-size="12" text-anchor="start">Incisal guidance: flat, never above the condylar</text>
            </g>
            <g transform="translate(424, 50)">
                <rect width="376" height="350" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="188.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MEDIOLATERAL CURVES (LOWER, FRONT VIEW)</text>
                <text x="98" y="60" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Wilson (TPR)</text>
                <line x1="28" y1="100" x2="168" y2="100" stroke="#475569" stroke-dasharray="4,4"/>
                <path d="M28 86 Q98 140 168 86" fill="none" stroke="#f472b6" stroke-width="3"/>
                <rect x="37" y="105" width="26" height="26" rx="6" fill="#334155" stroke="#cbd5e1" transform="rotate(18 50 118)"/>
                <rect x="133" y="105" width="26" height="26" rx="6" fill="#334155" stroke="#cbd5e1" transform="rotate(-18 146 118)"/>
                <text x="278" y="60" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Reverse, anti-Monson</text>
                <line x1="208" y1="100" x2="348" y2="100" stroke="#475569" stroke-dasharray="4,4"/>
                <path d="M208 114 Q278 60 348 114" fill="none" stroke="#f472b6" stroke-width="3"/>
                <rect x="217" y="105" width="26" height="26" rx="6" fill="#334155" stroke="#cbd5e1" transform="rotate(-18 230 118)"/>
                <rect x="313" y="105" width="26" height="26" rx="6" fill="#334155" stroke="#cbd5e1" transform="rotate(18 326 118)"/>
                <text x="98" y="154" fill="#cbd5e1" font-size="12" text-anchor="middle">molars</text>
                <text x="278" y="154" fill="#cbd5e1" font-size="12" text-anchor="middle">first premolars</text>
                <text x="20" y="190" fill="#fbbf24" font-size="12" text-anchor="start">TP2 calls the convex-up curve Wilson's curve</text>
                <text x="20" y="218" fill="#f8fafc" font-size="12" text-anchor="start">Monson: 8 inch sphere, centre at glabella;</text>
                <text x="20" y="236" fill="#f8fafc" font-size="12" text-anchor="start">Spee + Wilson in three dimensions</text>
                <text x="20" y="264" fill="#f8fafc" font-size="12" text-anchor="start">Pleasure: premolars and first molar reverse,</text>
                <text x="20" y="282" fill="#f8fafc" font-size="12" text-anchor="start">second molar Monson; nonanatomic teeth</text>
                <text x="20" y="310" fill="#38bdf8" font-size="12" text-anchor="start">Spee (anteroposterior, 1890): protrusive balance</text>
                <text x="20" y="330" fill="#38bdf8" font-size="12" text-anchor="start">Mediolateral curves: lateral balance</text>
            </g>
        </svg>'''

    elif "cd_ch08_monoplane_lingualized" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">THREE SCHEMES IN CENTRIC, CORONAL SECTION (TPR p570-592)</text>
            <g transform="translate(20, 50)">
                <rect width="252" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BALANCED</text>
                <path d="M84 60 v44 q4 16 14 12 q10 -14 18 -14 q8 0 12 18 q12 4 16 -16 v-44 q-30 -14 -60 0 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M104 120 q4 -18 16 -16 q10 16 18 16 q10 0 14 -12 q10 -4 12 12 v44 q-30 14 -60 0 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="116" cy="103" r="5" fill="#ef4444"/>
                <circle cx="137" cy="117" r="5" fill="#ef4444"/>
                <text x="16" y="230" fill="#f8fafc" font-size="12" text-anchor="start">Usually anatomic teeth</text>
                <text x="16" y="252" fill="#f8fafc" font-size="12" text-anchor="start">Centric + eccentric contacts</text>
                <text x="16" y="274" fill="#cbd5e1" font-size="12" text-anchor="start">Semi-adjustable articulator</text>
                <text x="16" y="296" fill="#cbd5e1" font-size="12" text-anchor="start">Slightly better chewing</text>
            </g>
            <g transform="translate(284, 50)">
                <rect width="252" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MONOPLANE</text>
                <path d="M96 60 v52 h60 v-52 q-30 -14 -60 0 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M96 114 v52 q30 14 60 0 v-52 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="110" cy="113" r="5" fill="#ef4444"/>
                <circle cx="126" cy="113" r="5" fill="#ef4444"/>
                <circle cx="142" cy="113" r="5" fill="#ef4444"/>
                <text x="16" y="230" fill="#f8fafc" font-size="12" text-anchor="start">Nonanatomic teeth</text>
                <text x="16" y="252" fill="#f8fafc" font-size="12" text-anchor="start">Overjet 2 mm, no overbite</text>
                <text x="16" y="274" fill="#cbd5e1" font-size="12" text-anchor="start">For poor records, malrelated</text>
                <text x="16" y="292" fill="#cbd5e1" font-size="12" text-anchor="start">jaws, resorbed ridges</text>
                <text x="16" y="314" fill="#cbd5e1" font-size="12" text-anchor="start">Poor appearance</text>
            </g>
            <g transform="translate(548, 50)">
                <rect width="252" height="350" fill="#101a33" stroke="#0284c7" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LINGUALIZED</text>
                <path d="M96 60 v44 q4 16 14 12 q10 -14 18 -14 q8 0 12 18 q12 4 16 -16 v-44 q-30 -14 -60 0 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M116 108 q8 0 16 9 q16 12 30 -4 q6 -8 14 -8 v52 q-30 14 -60 0 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="148" cy="117" r="5" fill="#ef4444"/>
                <text x="90" y="84" fill="#94a3b8" font-size="11.5" text-anchor="end">Buccal</text>
                <text x="164" y="84" fill="#94a3b8" font-size="11.5" text-anchor="start">Palatal</text>
                <text x="16" y="212" fill="#fbbf24" font-size="12" text-anchor="start">Buccal cusps clear</text>
                <text x="16" y="234" fill="#f8fafc" font-size="12" text-anchor="start">Upper anatomic teeth</text>
                <text x="16" y="252" fill="#f8fafc" font-size="12" text-anchor="start">Lower nonanatomic teeth</text>
                <text x="16" y="274" fill="#cbd5e1" font-size="12" text-anchor="start">Payne 1941, Pound (TPR)</text>
                <text x="16" y="292" fill="#cbd5e1" font-size="12" text-anchor="start">Gysi 1927 (TP2)</text>
                <text x="16" y="314" fill="#cbd5e1" font-size="12" text-anchor="start">MLI moulds: MC and CC</text>
            </g>
        </svg>'''

    elif "cd_ch09_anterior_teeth_size" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">SIZE OF ANTERIOR TEETH: FACE AND CAST GUIDES (TPR p597-607)</text>
            <g transform="translate(20, 50)">
                <rect width="384" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FACIAL MEASUREMENTS</text>
                <path d="M130 56 C35.5 56 42.5 246 130 246 C217.5 246 224.5 56 130 56 Z" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>
                <ellipse cx="104" cy="126" rx="9" ry="5" fill="#cbd5e1"/><ellipse cx="156" cy="126" rx="9" ry="5" fill="#cbd5e1"/>
                <path d="M128 134 L119 170 Q130 178 141 170" fill="none" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M106 204 Q130 214 154 204" fill="none" stroke="#f472b6" stroke-width="3"/>
                <line x1="62" y1="146" x2="198" y2="146" stroke="#fbbf24" stroke-width="2.5"/>
                <line x1="62" y1="138" x2="62" y2="154" stroke="#fbbf24" stroke-width="2.5"/>
                <line x1="198" y1="138" x2="198" y2="154" stroke="#fbbf24" stroke-width="2.5"/>
                <line x1="224" y1="56" x2="224" y2="246" stroke="#38bdf8" stroke-width="2.5"/>
                <line x1="216" y1="56" x2="232" y2="56" stroke="#38bdf8" stroke-width="2.5"/>
                <line x1="216" y1="246" x2="232" y2="246" stroke="#38bdf8" stroke-width="2.5"/>
                <text x="240" y="72" fill="#cbd5e1" font-size="12" text-anchor="start">Hairline</text>
                <text x="240" y="246" fill="#cbd5e1" font-size="12" text-anchor="start">Chin</text>
                <text x="240" y="112" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Face length / 16</text>
                <text x="240" y="130" fill="#38bdf8" font-size="12" text-anchor="start">= incisor length</text>
                <text x="240" y="172" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Bizygomatic width</text>
                <text x="240" y="190" fill="#fbbf24" font-size="12" text-anchor="start">/ 16 = one incisor</text>
                <text x="240" y="208" fill="#fbbf24" font-size="12" text-anchor="start">/ 3.3 = six (TPR)</text>
                <text x="16" y="278" fill="#f8fafc" font-size="12" text-anchor="start">TP2: / 3.36 = six; lower six = 4/5 of upper six</text>
                <text x="16" y="300" fill="#f8fafc" font-size="12" text-anchor="start">Exposure at rest: young F 3 mm, young M 2 mm,</text>
                <text x="16" y="318" fill="#f8fafc" font-size="12" text-anchor="start">middle aged 1-1.5 mm, elderly 0-2 mm above lip</text>
            </g>
            <g transform="translate(416, 50)">
                <rect width="384" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MAXILLARY CAST (FROM BELOW)</text>
                <path d="M90 262 Q70 60 192 60 Q314 60 294 262 Z" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M118 262 Q104 98 192 96 Q280 98 266 262" fill="none" stroke="#475569" stroke-width="2"/>
                <line x1="192" y1="60" x2="192" y2="262" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5,4"/>
                <ellipse cx="192" cy="90" rx="8" ry="13" fill="#f472b6"/>
                <line x1="92" y1="104" x2="292" y2="104" stroke="#fbbf24" stroke-width="2.5"/>
                <circle cx="104" cy="104" r="8" fill="#38bdf8"/><circle cx="280" cy="104" r="8" fill="#38bdf8"/>
                <text x="204" y="86" fill="#f472b6" font-size="12" text-anchor="start">Papilla</text>
                <text x="22" y="92" fill="#38bdf8" font-size="12" text-anchor="start">Canine tip</text>
                <text x="364" y="92" fill="#38bdf8" font-size="12" text-anchor="end">Canine tip</text>
                <text x="192" y="126" fill="#fbbf24" font-size="12" text-anchor="middle">through distal border</text>
                <text x="200" y="180" fill="#cbd5e1" font-size="12" text-anchor="start">Midline</text>
                <text x="16" y="292" fill="#f8fafc" font-size="12" text-anchor="start">Also: corners of the mouth, ala of the nose,</text>
                <text x="16" y="310" fill="#f8fafc" font-size="12" text-anchor="start">canine eminence, buccal frenum</text>
                <text x="16" y="332" fill="#cbd5e1" font-size="12" text-anchor="start">Lower anteriors: smaller in Class II, larger in III</text>
            </g>
        </svg>'''

    elif "cd_ch09_anterior_teeth_form_colour" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">FACIAL FORM, SPA FACTORS &amp; SHADE POSITIONS (TPR p608-614)</text>
            <g transform="translate(20, 50)">
                <rect width="420" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="210.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TOOTH FORM FOLLOWS FACE FORM</text>
                <path d="M55.0 48 Q34.0 48 34.0 77.4 V130.6 Q34.0 160 57.099999999999994 160 H94.9 Q118.0 160 118.0 130.6 V77.4 Q118.0 48 97.0 48 Z" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>
                <ellipse cx="59" cy="92" rx="9" ry="5" fill="#cbd5e1"/><ellipse cx="93" cy="92" rx="9" ry="5" fill="#cbd5e1"/>
                <path d="M63 182 Q76 172 89 182 L91 218 H61 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <text x="76" y="242" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Square</text>
                <path d="M189.0 48 Q168.0 48 168.0 81.6 L195.3 154 Q210 164 224.7 154 L252.0 81.6 Q252.0 48 231.0 48 Z" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>
                <ellipse cx="193" cy="92" rx="9" ry="5" fill="#cbd5e1"/><ellipse cx="227" cy="92" rx="9" ry="5" fill="#cbd5e1"/>
                <path d="M203 182 Q210 172 217 182 L226 218 H194 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <text x="210" y="242" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Tapering</text>
                <path d="M344 48 C287.3 48 291.5 160 344 160 C396.5 160 400.7 48 344 48 Z" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>
                <ellipse cx="327" cy="92" rx="9" ry="5" fill="#cbd5e1"/><ellipse cx="361" cy="92" rx="9" ry="5" fill="#cbd5e1"/>
                <path d="M336 182 Q344 172 352 182 Q362 202 354 216 Q344 221 334 216 Q326 202 336 182 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <text x="344" y="242" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Ovoid</text>
                <text x="16" y="272" fill="#f8fafc" font-size="12" text-anchor="start">Sex: rounded, ovoid (F); angular, square (M)</text>
                <text x="16" y="292" fill="#f8fafc" font-size="12" text-anchor="start">Personality: vigorous square; delicate ovoid</text>
                <text x="16" y="312" fill="#f8fafc" font-size="12" text-anchor="start">Age: worn edges, flat labial surface, darker</text>
                <text x="16" y="334" fill="#fbbf24" font-size="12" text-anchor="start">SPA: Frush and Fisher, 1957</text>
            </g>
            <g transform="translate(452, 50)">
                <rect width="348" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="174.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHERE TO HOLD THE SHADE TAB</text>
                <path d="M100 52 C-1.25 52 6.25 262 100 262 C193.75 262 201.25 52 100 52 Z" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>
                <ellipse cx="74" cy="128" rx="9" ry="5" fill="#cbd5e1"/><ellipse cx="126" cy="128" rx="9" ry="5" fill="#cbd5e1"/>
                <path d="M98 140 L89 176 Q100 184 111 176" fill="none" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M68 218 Q100 204 132 218 Q100 240 68 218 Z" fill="#7f1d1d" stroke="#f472b6" stroke-width="2.5"/>
                <rect x="122" y="152" width="14" height="28" rx="3" fill="#fde68a" stroke="#fbbf24"/>
                <line x1="138" y1="166" x2="190" y2="96" stroke="#fbbf24" stroke-width="1.5"/>
                <rect x="93" y="214" width="14" height="10" rx="2" fill="#fde68a" stroke="#fbbf24"/>
                <line x1="112" y1="218" x2="190" y2="170" stroke="#fbbf24" stroke-width="1.5"/>
                <text x="194" y="84" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">1 Side of the nose:</text>
                <text x="194" y="102" fill="#f8fafc" font-size="12" text-anchor="start">hue, chroma, value</text>
                <text x="194" y="156" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">2 Incisal edge only:</text>
                <text x="194" y="174" fill="#f8fafc" font-size="12" text-anchor="start">mouth at rest</text>
                <text x="194" y="222" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">3 Only neck covered,</text>
                <text x="194" y="240" fill="#f8fafc" font-size="12" text-anchor="start">mouth open: smile</text>
                <text x="16" y="292" fill="#f8fafc" font-size="12" text-anchor="start">Munsell: hue, value, chroma</text>
                <text x="16" y="310" fill="#f8fafc" font-size="12" text-anchor="start">Fourth dimension: translucency</text>
                <text x="16" y="332" fill="#38bdf8" font-size="12" text-anchor="start">Squint test: first to fade is right</text>
            </g>
        </svg>'''

    elif "cd_ch09_posterior_teeth" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">POSTERIOR TEETH: SPACE &amp; CUSP FORM (TPR p615-624)</text>
            <g transform="translate(20, 50)">
                <rect width="420" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="210.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">USABLE MESIODISTAL LENGTH (LOWER RIDGE)</text>
                <path d="M20 250 V190 Q60 178 100 180 H270 Q316 176 344 130 L366 60 H404 V250 Z" fill="#4c1d2a" stroke="#fda4af" stroke-width="2"/>
                <ellipse cx="318" cy="158" rx="22" ry="13" fill="#ef4444" fill-opacity="0.45" stroke="#ef4444" stroke-width="2" transform="rotate(-42 318 158)"/>
                <path d="M58 178 L64 138 L80 128 L92 140 L94 178 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <rect x="100" y="142" width="30" height="36" rx="6" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <rect x="134" y="142" width="30" height="36" rx="6" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <rect x="168" y="142" width="44" height="36" rx="6" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <rect x="216" y="142" width="44" height="36" rx="6" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <line x1="97" y1="118" x2="268" y2="118" stroke="#fbbf24" stroke-width="2.5"/>
                <line x1="97" y1="110" x2="97" y2="126" stroke="#fbbf24" stroke-width="2.5"/>
                <line x1="268" y1="110" x2="268" y2="126" stroke="#fbbf24" stroke-width="2.5"/>
                <text x="182" y="106" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Usable length</text>
                <text x="76" y="204" fill="#f8fafc" font-size="12" text-anchor="middle">Canine</text>
                <text x="346" y="66" fill="#ef4444" font-size="12" text-anchor="end" font-weight="700">Slope and pad:</text>
                <text x="346" y="84" fill="#ef4444" font-size="12" text-anchor="end">no teeth here</text>
                <path d="M250 226 H170 M182 216 L170 226 L182 236" fill="none" stroke="#38bdf8" stroke-width="3"/>
                <text x="162" y="230" fill="#38bdf8" font-size="12" text-anchor="end">Slides forward</text>
                <text x="16" y="280" fill="#f8fafc" font-size="12" text-anchor="start">Tooth on the slope: lower denture slides forward</text>
                <text x="16" y="300" fill="#f8fafc" font-size="12" text-anchor="start">Tooth on the soft pad: denture tips</text>
                <text x="16" y="324" fill="#cbd5e1" font-size="12" text-anchor="start">Length too short: omit a premolar (TP2)</text>
            </g>
            <g transform="translate(452, 50)">
                <rect width="348" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="174.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CUSP ANGLE</text>
                <path d="M24 84 L38 60 L56 84 L74 60 L88 84 V116 Q56 126 24 116 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M142 82 L156 72 L174 82 L192 72 L206 82 V128 Q174 138 142 128 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M260 80 L274 80 L292 80 L310 80 L324 80 V136 Q292 146 260 136 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="56" y="164" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Anatomic</text>
                <text x="174" y="164" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Semi-anatomic</text>
                <text x="292" y="164" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Flat</text>
                <text x="56" y="184" fill="#fbbf24" font-size="13" text-anchor="middle">33 deg</text>
                <text x="174" y="184" fill="#fbbf24" font-size="13" text-anchor="middle">20 or 10 deg</text>
                <text x="292" y="184" fill="#fbbf24" font-size="13" text-anchor="middle">0 deg</text>
                <text x="16" y="220" fill="#f8fafc" font-size="12" text-anchor="start">Pilkington-Turner: 30 deg</text>
                <text x="16" y="240" fill="#f8fafc" font-size="12" text-anchor="start">10 deg: functional or anatoline teeth</text>
                <text x="16" y="268" fill="#38bdf8" font-size="12" text-anchor="start">Steep condyle: high cusps</text>
                <text x="16" y="288" fill="#38bdf8" font-size="12" text-anchor="start">Flat ridge, old age: shallow cusps</text>
                <text x="16" y="308" fill="#38bdf8" font-size="12" text-anchor="start">Cross bite, severe Class II: 0 deg</text>
                <text x="16" y="332" fill="#cbd5e1" font-size="12" text-anchor="start">Buccolingual: narrower than natural teeth</text>
            </g>
        </svg>'''

    elif "cd_ch09_tooth_materials_forms" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">TOOTH RETENTION &amp; CLASSIC TOOTH FORMS (TPR p625-638)</text>
            <g transform="translate(20, 50)">
                <rect width="420" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="210.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">HOW THE TOOTH HOLDS TO THE BASE</text>
                <rect x="16" y="120" width="388" height="70" rx="8" fill="#9d174d" fill-opacity="0.55" stroke="#f472b6"/>
                <path d="M36 150 V84 Q36 62 70 62 Q104 62 104 84 V150 Q70 162 36 150 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>
                <path d="M36 150 Q70 162 104 150" fill="none" stroke="#fbbf24" stroke-width="4"/>
                <path d="M176 146 V80 Q178 58 210 58 Q242 58 244 80 V146 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>
                <path d="M196 146 V170 M190 170 H202 M224 146 V170 M218 170 H230" fill="none" stroke="#fbbf24" stroke-width="4"/>
                <path d="M316 146 V84 Q316 62 350 62 Q384 62 384 84 V146 H362 V104 H338 V146 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>
                <rect x="339" y="105" width="22" height="44" fill="#9d174d" stroke="#f472b6"/>
                <text x="70" y="216" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Resin</text>
                <text x="70" y="234" fill="#fbbf24" font-size="12" text-anchor="middle">chemical bond</text>
                <text x="210" y="216" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Porcelain, anterior</text>
                <text x="210" y="234" fill="#fbbf24" font-size="12" text-anchor="middle">pins</text>
                <text x="346" y="216" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Porcelain, posterior</text>
                <text x="346" y="234" fill="#fbbf24" font-size="12" text-anchor="middle">diatoric channel</text>
                <text x="16" y="272" fill="#f8fafc" font-size="12" text-anchor="start">Resin: wears, stains, quiet, safe on natural teeth</text>
                <text x="16" y="292" fill="#f8fafc" font-size="12" text-anchor="start">Porcelain: abrades, clicks, chips; easy to rebase</text>
                <text x="16" y="316" fill="#cbd5e1" font-size="12" text-anchor="start">Resin materials: monolithic, cross-linked, IPN</text>
                <text x="16" y="334" fill="#cbd5e1" font-size="12" text-anchor="start">acrylic; composite</text>
            </g>
            <g transform="translate(452, 50)">
                <rect width="348" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="174.0" y="26" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SEARS CHANNEL TOOTH, 1927</text>
                <path d="M54 56 H134 V100 Q134 108 124 108 H112 L104 84 H84 L76 108 H64 Q54 108 54 100 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M74 176 V136 Q84 130 87 120 L90 92 H98 L101 120 Q104 130 114 136 V176 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <text x="146" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Upper: deep mesiodistal</text>
                <text x="146" y="96" fill="#f8fafc" font-size="12" text-anchor="start">channel</text>
                <text x="146" y="142" fill="#f8fafc" font-size="12" text-anchor="start">Lower: single ridge,</text>
                <text x="146" y="160" fill="#f8fafc" font-size="12" text-anchor="start">half the normal width</text>
                <text x="16" y="206" fill="#fbbf24" font-size="12" text-anchor="start">Trubyte 33 deg: Gysi 1914</text>
                <text x="16" y="226" fill="#f8fafc" font-size="12" text-anchor="start">Inverted cusp: Hall 1929</text>
                <text x="16" y="246" fill="#f8fafc" font-size="12" text-anchor="start">Pilkington-Turner 30 deg: 1932</text>
                <text x="16" y="266" fill="#f8fafc" font-size="12" text-anchor="start">Modified posteriors: French 1935</text>
                <text x="16" y="286" fill="#f8fafc" font-size="12" text-anchor="start">Vitallium Occlusal: Hardy 1946</text>
                <text x="16" y="306" fill="#f8fafc" font-size="12" text-anchor="start">Shear-cusp, cross-linked: 1951</text>
                <text x="16" y="326" fill="#f8fafc" font-size="12" text-anchor="start">Crossblades: Sosin 1961</text>
            </g>
        </svg>'''

    elif "cd_ch10_arrangement_guidelines" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">LANDMARKS FOR TEETH ARRANGEMENT (TPR p646-656)</text>
            <g transform="translate(20, 50)">
                <rect width="384" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MAXILLARY CAST (FROM BELOW)</text>
                <path d="M84 262 Q64 70 192 70 Q320 70 300 262 Z" fill="#1e293b" stroke="#fda4af" stroke-width="2"/>
                <path d="M172 44 H190 V66 H168 Z M194 44 H212 L216 66 H194 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <line x1="192" y1="76" x2="192" y2="262" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5,4"/>
                <ellipse cx="192" cy="122" rx="7" ry="12" fill="#f472b6"/>
                <line x1="92" y1="122" x2="292" y2="122" stroke="#fbbf24" stroke-width="2"/>
                <circle cx="92" cy="118" r="10" fill="#38bdf8"/><circle cx="292" cy="118" r="10" fill="#38bdf8"/>
                <path d="M182 146 Q164 140 146 148 M202 146 Q220 140 238 148 M182 162 Q166 158 154 166 M202 162 Q218 158 230 166" fill="none" stroke="#fda4af" stroke-width="4"/>
                <line x1="238" y1="148" x2="298" y2="124" stroke="#a7f3d0" stroke-width="2.5"/>
                <line x1="226" y1="44" x2="226" y2="122" stroke="#a7f3d0" stroke-width="2.5"/><line x1="218" y1="44" x2="234" y2="44" stroke="#a7f3d0" stroke-width="2.5"/>
                <text x="240" y="60" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">8-10 mm</text>
                <text x="262" y="164" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">10.5 mm</text>
                <text x="16" y="98" fill="#38bdf8" font-size="12" text-anchor="start">Canine tip</text>
                <text x="152" y="190" fill="#fda4af" font-size="12" text-anchor="end">Rugae</text>
                <text x="152" y="112" fill="#f472b6" font-size="12" text-anchor="middle">Papilla</text>
                <text x="200" y="232" fill="#cbd5e1" font-size="12" text-anchor="start">Midline</text>
                <text x="16" y="288" fill="#f8fafc" font-size="12" text-anchor="start">Nose base width = distance between canine tips</text>
                <text x="16" y="308" fill="#f8fafc" font-size="12" text-anchor="start">Philtrum width = central incisor width</text>
                <text x="16" y="328" fill="#f8fafc" font-size="12" text-anchor="start">First molar lies below the parotid duct orifice</text>
            </g>
            <g transform="translate(416, 50)">
                <rect width="384" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MANDIBULAR CAST (FROM ABOVE)</text>
                <path d="M70 80 Q80 240 192 246 Q304 240 314 80" fill="none" stroke="#9d4257" stroke-width="40" stroke-linecap="round"/>
                <path d="M70 92 Q82 238 192 244 Q302 238 314 92" fill="none" stroke="#fda4af" stroke-width="2" stroke-dasharray="6,4"/>
                <ellipse cx="70" cy="72" rx="16" ry="20" fill="#f9a8d4"/><ellipse cx="314" cy="72" rx="16" ry="20" fill="#f9a8d4"/>
                <circle cx="134" cy="230" r="9" fill="#38bdf8"/><circle cx="250" cy="230" r="9" fill="#38bdf8"/>
                <line x1="86" y1="74" x2="144" y2="224" stroke="#fbbf24" stroke-width="3"/><line x1="298" y1="74" x2="240" y2="224" stroke="#fbbf24" stroke-width="3"/>
                <text x="192" y="62" fill="#f9a8d4" font-size="12" text-anchor="middle">Retromolar pads</text>
                <text x="192" y="112" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Pound line</text>
                <text x="192" y="130" fill="#cbd5e1" font-size="12" text-anchor="middle">no lingual cusp</text>
                <text x="192" y="146" fill="#cbd5e1" font-size="12" text-anchor="middle">beyond this</text>
                <text x="192" y="218" fill="#38bdf8" font-size="12" text-anchor="middle">Canines</text>
                <text x="16" y="288" fill="#f8fafc" font-size="12" text-anchor="start">Pad: lingual border to mesial angle of canine</text>
                <text x="16" y="308" fill="#f8fafc" font-size="12" text-anchor="start">Lower teeth on the crest (dashed line)</text>
                <text x="16" y="328" fill="#fbbf24" font-size="12" text-anchor="start">Plane: canine tip to upper two-third of the pad</text>
            </g>
        </svg>'''

    elif "cd_ch10_individual_teeth_class1" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">MAXILLARY TEETH ON THE OCCLUSAL PLANE &amp; KEYS OF OCCLUSION (TPR p660-694)</text>
            <g transform="translate(20, 46)">
                <rect width="780" height="184" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHICH CUSP TOUCHES THE OCCLUSAL PLANE (B buccal, P palatal)</text>
                <path d="M28 44 H76 L80 130 H24 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="52" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Central</text>
                <text x="52" y="170" fill="#fbbf24" font-size="12" text-anchor="middle">edge touches</text>
                <path d="M136 44 H184 L188 121 H132 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="160" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Lateral</text>
                <text x="160" y="170" fill="#fda4af" font-size="12" text-anchor="middle">1-2 mm up</text>
                <path d="M238 44 H298 V114 L268 130 L238 114 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="268" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Canine</text>
                <text x="268" y="170" fill="#fbbf24" font-size="12" text-anchor="middle">tip touches</text>
                <path d="M346 44 H406 V108 L391 124 L376 110 L361 130 L346 114 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="361" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">B</text>
                <text x="391" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">P</text>
                <text x="376" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Premolar 1</text>
                <text x="376" y="170" fill="#fbbf24" font-size="12" text-anchor="middle">buccal only</text>
                <path d="M454 44 H514 V114 L499 130 L484 116 L469 130 L454 114 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="469" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">B</text>
                <text x="499" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">P</text>
                <text x="484" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Premolar 2</text>
                <text x="484" y="170" fill="#fbbf24" font-size="12" text-anchor="middle">both cusps</text>
                <path d="M562 44 H622 V114 L607 130 L592 111 L577 125 L562 109 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="577" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">B</text>
                <text x="607" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">P</text>
                <text x="592" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Molar 1</text>
                <text x="592" y="170" fill="#fbbf24" font-size="12" text-anchor="middle">mesiopalatal</text>
                <path d="M670 44 H730 V106 L715 122 L700 102 L685 116 L670 100 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <text x="685" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">B</text>
                <text x="715" y="78" fill="#cbd5e1" font-size="12" text-anchor="middle">P</text>
                <text x="700" y="152" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Molar 2</text>
                <text x="700" y="170" fill="#fda4af" font-size="12" text-anchor="middle">none</text>
                <line x1="12" y1="131" x2="768" y2="131" stroke="#38bdf8" stroke-width="2.5"/>
            </g>
            <g transform="translate(20, 240)">
                <rect width="400" height="166" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="200.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MOLAR KEY AND CANINE KEY</text>
                <path d="M56 36 H152 V72 L130 94 L108 72 L82 98 L56 74 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M32 108 L56 84 L82 102 L108 80 L130 98 L150 86 V128 H32 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="82" cy="100" r="5" fill="#fbbf24"/>
                <path d="M282 36 H326 V76 L304 102 L282 78 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M252 108 L276 84 L300 108 V128 H252 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <text x="160" y="62" fill="#cbd5e1" font-size="12" text-anchor="start">Upper 6</text>
                <text x="160" y="118" fill="#7dd3fc" font-size="12" text-anchor="start">Lower 6</text>
                <text x="334" y="62" fill="#cbd5e1" font-size="12" text-anchor="start">Upper 3</text>
                <text x="308" y="122" fill="#7dd3fc" font-size="12" text-anchor="start">Lower 3</text>
                <text x="92" y="146" fill="#fbbf24" font-size="12" text-anchor="middle">MB cusp in buccal groove</text>
                <text x="300" y="146" fill="#fbbf24" font-size="12" text-anchor="middle">Lower distal slope to</text>
                <text x="300" y="160" fill="#fbbf24" font-size="12" text-anchor="middle">upper mesial slope</text>
            </g>
            <g transform="translate(432, 240)">
                <rect width="368" height="166" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="184.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LOWER TEETH AND SLOPES</text>
                <text x="16" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Labial slope: central 15 deg, lateral 20 deg</text>
                <text x="16" y="70" fill="#f8fafc" font-size="12" text-anchor="start">Upper canine: vertical from front and side</text>
                <text x="16" y="90" fill="#f8fafc" font-size="12" text-anchor="start">Lower anterior teeth: 2 mm above the plane</text>
                <text x="16" y="110" fill="#fbbf24" font-size="12" text-anchor="start">Order: first molar, second premolar,</text>
                <text x="16" y="126" fill="#fbbf24" font-size="12" text-anchor="start">second molar, first premolar last</text>
                <text x="16" y="148" fill="#cbd5e1" font-size="12" text-anchor="start">Lower central fossae: on the ridge crest</text>
            </g>
        </svg>'''

    elif "cd_ch10_class2_class3_balance" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">CLASS I, II, III INCISOR RELATION &amp; LATERAL BALANCE (TPR p675-704)</text>
            <g transform="translate(20, 50)">
                <rect width="252" height="170" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS I</text>
                <path d="M96 40 Q80 60 78 100 L84 102 Q104 84 116 44 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M92 94 L98 94 Q112 130 112 146 H90 Q88 122 92 94 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <text x="152" y="64" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Overjet 1-2 mm</text>
                <text x="152" y="82" fill="#fbbf24" font-size="12" text-anchor="start">Overbite 1-2 mm</text>
                <text x="152" y="112" fill="#f8fafc" font-size="12" text-anchor="start">All premolars</text>
                <text x="152" y="130" fill="#f8fafc" font-size="12" text-anchor="start">are set</text>
            </g>
            <g transform="translate(284, 50)">
                <rect width="252" height="170" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS II</text>
                <path d="M96 40 Q80 60 78 100 L84 102 Q104 84 116 44 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M126 94 L132 94 Q146 130 146 146 H124 Q122 122 126 94 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <text x="152" y="64" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Overjet 5-6 mm</text>
                <text x="152" y="82" fill="#fbbf24" font-size="12" text-anchor="start">Overbite 2 mm</text>
                <text x="152" y="112" fill="#f8fafc" font-size="12" text-anchor="start">One lower</text>
                <text x="152" y="130" fill="#f8fafc" font-size="12" text-anchor="start">premolar out</text>
            </g>
            <g transform="translate(548, 50)">
                <rect width="252" height="170" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS III</text>
                <path d="M96 40 Q80 60 78 100 L84 102 Q104 84 116 44 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M80 105 L86 105 Q100 130 100 146 H78 Q76 122 80 105 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <text x="152" y="64" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Edge to edge</text>
                <text x="152" y="82" fill="#fbbf24" font-size="12" text-anchor="start">0-1 mm</text>
                <text x="152" y="112" fill="#f8fafc" font-size="12" text-anchor="start">One upper</text>
                <text x="152" y="130" fill="#f8fafc" font-size="12" text-anchor="start">premolar out</text>
            </g>
            <g transform="translate(20, 232)">
                <rect width="384" height="174" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WORKING SIDE</text>
                <path d="M46 44 H134 V72 L114 90 L90 74 L66 90 L46 72 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M46 134 V108 L66 92 L90 110 L114 96 L134 112 V134 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="66" cy="91" r="6" fill="#fbbf24"/>
                <text x="52" y="62" fill="#cbd5e1" font-size="12" text-anchor="start">B</text>
                <text x="112" y="62" fill="#cbd5e1" font-size="12" text-anchor="middle">P</text>
                <text x="60" y="128" fill="#7dd3fc" font-size="12" text-anchor="start">B</text>
                <text x="112" y="128" fill="#7dd3fc" font-size="12" text-anchor="middle">L</text>
                <text x="156" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Upper buccal cusp</text>
                <text x="156" y="96" fill="#fbbf24" font-size="12" text-anchor="start">meets lower buccal cusp</text>
                <text x="156" y="122" fill="#cbd5e1" font-size="12" text-anchor="start">Buccal = cheek side</text>
                <text x="16" y="160" fill="#cbd5e1" font-size="12" text-anchor="start">Mediolateral curve: tilt teeth buccolingually</text>
            </g>
            <g transform="translate(416, 232)">
                <rect width="384" height="174" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">NONWORKING SIDE</text>
                <path d="M66 44 H154 V72 L134 90 L110 74 L86 90 L66 72 Z" fill="#334155" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M18 134 V112 L38 98 L62 110 L86 92 L106 108 V134 Z" fill="#1e293b" stroke="#7dd3fc" stroke-width="2"/>
                <circle cx="86" cy="91" r="6" fill="#fbbf24"/>
                <text x="86" y="62" fill="#cbd5e1" font-size="12" text-anchor="middle">P</text>
                <text x="134" y="62" fill="#cbd5e1" font-size="12" text-anchor="middle">B</text>
                <text x="38" y="128" fill="#7dd3fc" font-size="12" text-anchor="middle">L</text>
                <text x="86" y="128" fill="#7dd3fc" font-size="12" text-anchor="middle">B</text>
                <text x="166" y="78" fill="#f8fafc" font-size="12" text-anchor="start">Upper palatal cusp</text>
                <text x="166" y="96" fill="#fbbf24" font-size="12" text-anchor="start">meets lower buccal cusp</text>
                <text x="166" y="122" fill="#cbd5e1" font-size="12" text-anchor="start">Also called balancing</text>
                <text x="16" y="160" fill="#cbd5e1" font-size="12" text-anchor="start">Protrusion: upper mesial down, lower distal up</text>
            </g>
        </svg>'''

    elif "cd_ch10_neutral_zone" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">NEUTRAL ZONE: BALANCED FORCES &amp; RECORDING SEQUENCE (TPR p704-712)</text>
            <g transform="translate(20, 50)">
                <rect width="424" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="212.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CORONAL SECTION, LOWER DENTURE</text>
                <path d="M20 60 Q150 40 166 118 Q170 180 130 214 L20 224 Z" fill="#9f1239" fill-opacity="0.75" stroke="#fda4af" stroke-width="2"/>
                <path d="M404 50 H336 Q300 110 312 170 Q318 210 344 240 H404 Z" fill="#7c2d3a" stroke="#fda4af" stroke-width="2"/>
                <path d="M170 262 Q178 206 236 200 Q294 206 302 262 Z" fill="#fde68a" fill-opacity="0.8" stroke="#a16207" stroke-width="2"/>
                <path d="M160 250 Q176 176 210 148 H262 Q296 176 312 250 L302 254 Q292 204 236 198 Q180 204 170 254 Z" fill="#db2777" fill-opacity="0.7" stroke="#f9a8d4" stroke-width="2"/>
                <path d="M210 148 V104 L222 92 L236 102 L250 90 L262 104 V148 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>
                <path d="M172 122 H204 M194 112 L205 122 L194 132 M300 122 H268 M278 112 L267 122 L278 132" fill="none" stroke="#fbbf24" stroke-width="4"/>
                <text x="84" y="130" fill="#ffffff" font-size="14" text-anchor="middle" font-weight="700">Tongue</text>
                <text x="364" y="110" fill="#ffffff" font-size="14" text-anchor="middle" font-weight="700">Cheek</text>
                <text x="364" y="128" fill="#ffffff" font-size="12" text-anchor="middle">Buccinator</text>
                <text x="236" y="244" fill="#1e293b" font-size="12.5" text-anchor="middle" font-weight="700">Ridge</text>
                <text x="236" y="66" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Neutral zone</text>
                <text x="16" y="290" fill="#f8fafc" font-size="12" text-anchor="start">Too buccal: buccinator displaces the denture</text>
                <text x="16" y="310" fill="#f8fafc" font-size="12" text-anchor="start">Too lingual: tongue displaces it</text>
                <text x="16" y="330" fill="#f8fafc" font-size="12" text-anchor="start">Lower anterior too labial: lip pushes it backwards</text>
            </g>
            <g transform="translate(456, 50)">
                <rect width="344" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="172.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">RECORDING SEQUENCE</text>
                <circle cx="28" cy="52" r="12" fill="#0369a1"/>
                <text x="28" y="56" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">1</text>
                <text x="50" y="56" fill="#f8fafc" font-size="12" text-anchor="start">Heat cured base, wax removed</text>
                <line x1="28" y1="64" x2="28" y2="76" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="28" cy="88" r="12" fill="#0369a1"/>
                <text x="28" y="92" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">2</text>
                <text x="50" y="92" fill="#f8fafc" font-size="12" text-anchor="start">Resin projections, premolar region</text>
                <line x1="28" y1="100" x2="28" y2="112" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="28" cy="124" r="12" fill="#0369a1"/>
                <text x="28" y="128" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">3</text>
                <text x="50" y="128" fill="#f8fafc" font-size="12" text-anchor="start">Upper rim in; soft compound on base</text>
                <line x1="28" y1="136" x2="28" y2="148" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="28" cy="160" r="12" fill="#0369a1"/>
                <text x="28" y="164" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">4</text>
                <text x="50" y="164" fill="#f8fafc" font-size="12" text-anchor="start">10 min: smile, pout, speak, swallow, lick</text>
                <line x1="28" y1="172" x2="28" y2="184" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="28" cy="196" r="12" fill="#0369a1"/>
                <text x="28" y="200" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">5</text>
                <text x="50" y="200" fill="#f8fafc" font-size="12" text-anchor="start">Centric record, articulate</text>
                <line x1="28" y1="208" x2="28" y2="220" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="28" cy="232" r="12" fill="#0369a1"/>
                <text x="28" y="236" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">6</text>
                <text x="50" y="236" fill="#f8fafc" font-size="12" text-anchor="start">Plaster or putty index</text>
                <line x1="28" y1="244" x2="28" y2="256" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="28" cy="268" r="12" fill="#0369a1"/>
                <text x="28" y="272" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">7</text>
                <text x="50" y="272" fill="#f8fafc" font-size="12" text-anchor="start">Wax replaces the compound</text>
                <line x1="28" y1="280" x2="28" y2="292" stroke="#38bdf8" stroke-width="2"/>
                <circle cx="28" cy="304" r="12" fill="#0369a1"/>
                <text x="28" y="308" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">8</text>
                <text x="50" y="308" fill="#f8fafc" font-size="12" text-anchor="start">Set teeth and contour to the index</text>
            </g>
        </svg>'''

    elif "cd_ch10_waxup_characterization" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">WAX-UP OF THE TRIAL DENTURE (TP2 p223-225)</text>
            <g transform="translate(20, 50)">
                <rect width="424" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="212.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LABIAL AND BUCCAL VIEW</text>
                <path d="M20 66 Q210 48 404 66 V176 H20 Z" fill="#9d2f55" stroke="#f9a8d4" stroke-width="2"/>
                <path d="M26 150 Q47.0 122 68 150 L66 206 Q47.0 212 28 206 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M26 148 Q47.0 119 68 148" fill="none" stroke="#fda4af" stroke-width="4"/>
                <path d="M72 150 Q89.0 122 106 150 L104 206 Q89.0 212 74 206 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M72 148 Q89.0 119 106 148" fill="none" stroke="#fda4af" stroke-width="4"/>
                <path d="M110 150 Q128.0 122 146 150 L144 206 Q128.0 212 112 206 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M110 148 Q128.0 119 146 148" fill="none" stroke="#fda4af" stroke-width="4"/>
                <path d="M150 150 Q168.0 122 186 150 L184 206 Q168.0 212 152 206 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M150 148 Q168.0 119 186 148" fill="none" stroke="#fda4af" stroke-width="4"/>
                <path d="M190 150 Q209.0 122 228 150 L226 206 Q209.0 212 192 206 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M190 148 Q209.0 119 228 148" fill="none" stroke="#fda4af" stroke-width="4"/>
                <path d="M232 150 Q259.0 122 286 150 L284 206 Q259.0 212 234 206 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M232 148 Q259.0 119 286 148" fill="none" stroke="#fda4af" stroke-width="4"/>
                <path d="M290 150 Q340 122 390 150 L386 204 Q340 212 294 204 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/><path d="M290 148 Q340 119 390 148" fill="none" stroke="#fda4af" stroke-width="4"/>
                <ellipse cx="340" cy="98" rx="48" ry="16" fill="#f9a8d4" fill-opacity="0.45"/>
                <path d="M70 96 Q66 116 70 136" fill="none" stroke="#4c0519" stroke-width="5" stroke-linecap="round"/>
                <path d="M108 96 Q104 116 108 136" fill="none" stroke="#4c0519" stroke-width="5" stroke-linecap="round"/>
                <path d="M148 96 Q144 116 148 136" fill="none" stroke="#4c0519" stroke-width="5" stroke-linecap="round"/>
                <path d="M188 96 Q184 116 188 136" fill="none" stroke="#4c0519" stroke-width="5" stroke-linecap="round"/>
                <path d="M230 96 Q226 116 230 136" fill="none" stroke="#4c0519" stroke-width="5" stroke-linecap="round"/>
                <text x="340" y="102" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">Molar bulge</text>
                <text x="148" y="84" fill="#ffffff" font-size="12" text-anchor="middle" font-weight="700">Festooning</text>
                <text x="16" y="240" fill="#fda4af" font-size="12" text-anchor="start">Pink line: thin wax at the neck, copies free gingiva</text>
                <text x="16" y="262" fill="#f8fafc" font-size="12" text-anchor="start">Dark grooves: interdental depressions (festooning)</text>
                <text x="16" y="284" fill="#f8fafc" font-size="12" text-anchor="start">Stippling: toothbrush, interdentally</text>
                <text x="16" y="306" fill="#f8fafc" font-size="12" text-anchor="start">Also hollow the wax between central and lateral</text>
                <text x="16" y="328" fill="#cbd5e1" font-size="12" text-anchor="start">Flange convex; many prefer concave</text>
            </g>
            <g transform="translate(456, 50)">
                <rect width="344" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="172.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CARVER ANGLE AND FINISH</text>
                <line x1="34" y1="130" x2="120" y2="130" stroke="#cbd5e1" stroke-width="2.5"/>
                <line x1="34" y1="130" x2="69" y2="69" stroke="#fbbf24" stroke-width="5" stroke-linecap="round"/>
                <path d="M62 130 A28 28 0 0 0 48 106" fill="none" stroke="#38bdf8" stroke-width="2.5"/>
                <text x="78" y="116" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">60 deg</text>
                <text x="74" y="150" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Anterior</text>
                <line x1="200" y1="130" x2="286" y2="130" stroke="#cbd5e1" stroke-width="2.5"/>
                <line x1="200" y1="130" x2="249" y2="81" stroke="#fbbf24" stroke-width="5" stroke-linecap="round"/>
                <path d="M228 130 A28 28 0 0 0 220 110" fill="none" stroke="#38bdf8" stroke-width="2.5"/>
                <text x="244" y="116" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">45 deg</text>
                <text x="240" y="150" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Posterior</text>
                <text x="16" y="190" fill="#f8fafc" font-size="12" text-anchor="start">Polish: quick flame, then wet cotton</text>
                <text x="16" y="208" fill="#f8fafc" font-size="12" text-anchor="start">under running water</text>
                <text x="16" y="234" fill="#fbbf24" font-size="12" text-anchor="start">Palatal thickness: 2-2.5 mm</text>
                <text x="16" y="264" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Characterization</text>
                <text x="16" y="284" fill="#f8fafc" font-size="12" text-anchor="start">Mild chipping, wear facets, small</text>
                <text x="16" y="302" fill="#f8fafc" font-size="12" text-anchor="start">restorations, stains, mild rotations</text>
                <text x="16" y="328" fill="#cbd5e1" font-size="12" text-anchor="start">Must not compromise function</text>
            </g>
        </svg>'''

    elif "cd_ch11_tryin_individual" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">TRY-IN: RETENTION TESTS &amp; TONGUE SPACE (TPR p719-726)</text>
            <g transform="translate(20, 50)">
                <rect width="384" height="350" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MAXILLARY TRIAL DENTURE</text>
                <path d="M54 132 Q60 66 190 60 Q300 58 330 122 L318 132 Q290 84 190 84 Q92 86 78 134 Z" fill="#db2777" fill-opacity="0.7" stroke="#f9a8d4" stroke-width="2"/>
                <rect x="56" y="130" width="22" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="80" y="122" width="22" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="104" y="114" width="26" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="132" y="108" width="26" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="160" y="104" width="30" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="192" y="102" width="38" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="232" y="104" width="38" height="34" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M66 168 V204 M58 194 L66 205 L74 194" fill="none" stroke="#fbbf24" stroke-width="4"/>
                <path d="M50 146 H18 M28 137 L17 146 L28 155" fill="none" stroke="#38bdf8" stroke-width="4"/>
                <path d="M118 150 L92 192 M118 150 L104 158 M118 150 L118 166" fill="none" stroke="#a7f3d0" stroke-width="4"/>
                <circle cx="324" cy="124" r="9" fill="none" stroke="#38bdf8" stroke-width="2.5"/>
                <text x="336" y="106" fill="#38bdf8" font-size="12" text-anchor="start">Seal</text>
                <text x="66" y="222" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">1</text>
                <text x="18" y="128" fill="#38bdf8" font-size="14" text-anchor="middle" font-weight="700">2</text>
                <text x="92" y="210" fill="#a7f3d0" font-size="14" text-anchor="middle" font-weight="700">3</text>
                <text x="16" y="250" fill="#fbbf24" font-size="12" text-anchor="start">1 Pull down at the incisors: overall retention</text>
                <text x="16" y="272" fill="#38bdf8" font-size="12" text-anchor="start">2 Push anterior teeth outward: posterior seal</text>
                <text x="16" y="294" fill="#a7f3d0" font-size="12" text-anchor="start">3 Up and out at the canine: tuberosity and</text>
                <text x="28" y="310" fill="#a7f3d0" font-size="12" text-anchor="start">notch of the opposite side</text>
                <text x="16" y="334" fill="#cbd5e1" font-size="12" text-anchor="start">Open wide: distobuccal flange overextension</text>
            </g>
            <g transform="translate(416, 50)">
                <rect width="384" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MANDIBULAR DENTURE (CORONAL)</text>
                <path d="M12 60 Q52 54 58 110 Q58 170 34 206 L12 214 Z" fill="#9f1239" fill-opacity="0.75" stroke="#fda4af" stroke-width="2"/>
                <path d="M204 60 Q252 54 260 110 Q260 156 240 206 L204 214 Z" fill="#9f1239" fill-opacity="0.75" stroke="#fda4af" stroke-width="2"/>
                <path d="M72 268 Q78 214 118 210 Q158 214 164 268 Z" fill="#fde68a" fill-opacity="0.8" stroke="#a16207" stroke-width="2"/>
                <path d="M66 262 Q74 196 100 180 H136 Q162 196 170 262 L162 264 Q156 212 118 208 Q80 212 74 264 Z" fill="#db2777" fill-opacity="0.7" stroke="#f9a8d4" stroke-width="2"/>
                <path d="M102 182 V142 L110 132 L118 140 L126 132 L134 142 V182 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" transform="rotate(0 118 182)"/>
                <text x="122" y="290" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Tongue space</text>
                <path d="M266 268 Q272 214 312 210 Q352 214 358 268 Z" fill="#fde68a" fill-opacity="0.8" stroke="#a16207" stroke-width="2"/>
                <path d="M260 262 Q268 196 280 180 H316 Q356 196 364 262 L356 264 Q350 212 312 208 Q274 212 268 264 Z" fill="#db2777" fill-opacity="0.7" stroke="#f9a8d4" stroke-width="2"/>
                <path d="M282 182 V142 L290 132 L298 140 L306 132 L314 142 V182 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" transform="rotate(-20 298 182)"/>
                <text x="316" y="290" fill="#fda4af" font-size="12.5" text-anchor="middle" font-weight="700">Crowded tongue</text>
                <text x="34" y="120" fill="#ffffff" font-size="13" text-anchor="middle" font-weight="700">T</text>
                <text x="228" y="120" fill="#ffffff" font-size="13" text-anchor="middle" font-weight="700">T</text>
                <text x="16" y="314" fill="#fbbf24" font-size="12" text-anchor="start">Lifts at once on raising the tongue: no space</text>
                <text x="16" y="334" fill="#cbd5e1" font-size="12" text-anchor="start">Lifts after some distance: flange too long</text>
            </g>
        </svg>'''

    elif "cd_ch11_tryin_both_dentures" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">TRY-IN: PHONETICS &amp; CHECKS WITH BOTH DENTURES (TPR p727-740)</text>
            <g transform="translate(20, 50)">
                <rect width="252" height="186" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SIBILANT s</text>
                <path d="M62 40 Q36 58 38 78 Q38 92 56 92 Q66 88 68 72 L74 40 Z" fill="#9d4257" stroke="#fda4af" stroke-width="2"/>
                <path d="M62 172 Q38 160 40 130 Q42 116 58 116 Q70 120 72 134 L84 172 Z" fill="#9d4257" stroke="#fda4af" stroke-width="2"/>
                <path d="M104 44 Q86 66 76 98 L82 100 Q104 86 122 50 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>
                <path d="M94 106 L100 106 Q114 128 114 170 H98 Q90 130 94 106 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>
                <text x="142" y="72" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Teeth just apart</text>
                <text x="142" y="92" fill="#f8fafc" font-size="12" text-anchor="start">Anterior teeth</text>
                <text x="142" y="110" fill="#f8fafc" font-size="12" text-anchor="start">just out of</text>
                <text x="142" y="128" fill="#cbd5e1" font-size="12" text-anchor="start">contact</text>
            </g>
            <g transform="translate(284, 50)">
                <rect width="252" height="186" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LABIODENTAL f, v</text>
                <path d="M62 40 Q36 58 38 74 Q38 88 56 88 Q66 84 68 68 L74 40 Z" fill="#9d4257" stroke="#fda4af" stroke-width="2"/>
                <path d="M62 172 Q58 160 60 124 Q62 110 78 110 Q90 114 92 128 L84 172 Z" fill="#9d4257" stroke="#fda4af" stroke-width="2"/>
                <path d="M104 44 Q86 66 76 106 L82 108 Q104 86 122 50 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>
                <path d="M94 136 L100 136 Q114 158 114 170 H98 Q90 160 94 136 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>
                <circle cx="77" cy="109" r="5" fill="#fbbf24"/>
                <text x="142" y="72" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Edge on lower lip</text>
                <text x="142" y="92" fill="#f8fafc" font-size="12" text-anchor="start">At moist and</text>
                <text x="142" y="110" fill="#f8fafc" font-size="12" text-anchor="start">dry junction;</text>
                <text x="142" y="128" fill="#cbd5e1" font-size="12" text-anchor="start">molars apart</text>
            </g>
            <g transform="translate(548, 50)">
                <rect width="252" height="186" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BILABIAL p, b</text>
                <path d="M62 40 Q36 58 38 90 Q38 104 56 104 Q66 100 68 84 L74 40 Z" fill="#9d4257" stroke="#fda4af" stroke-width="2"/>
                <path d="M62 172 Q38 160 40 119 Q42 105 58 105 Q70 109 72 123 L84 172 Z" fill="#9d4257" stroke="#fda4af" stroke-width="2"/>
                <path d="M104 44 Q86 66 76 92 L82 94 Q104 86 122 50 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>
                <path d="M94 116 L100 116 Q114 138 114 170 H98 Q90 140 94 116 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>
                <circle cx="54" cy="105" r="5" fill="#fbbf24"/>
                <text x="142" y="72" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Lips touch</text>
                <text x="142" y="92" fill="#f8fafc" font-size="12" text-anchor="start">Space between</text>
                <text x="142" y="110" fill="#f8fafc" font-size="12" text-anchor="start">the upper and</text>
                <text x="142" y="128" fill="#cbd5e1" font-size="12" text-anchor="start">lower teeth</text>
            </g>
            <g transform="translate(20, 248)">
                <rect width="252" height="158" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CENTRIC ERROR</text>
                <text x="16" y="54" fill="#fbbf24" font-size="12" text-anchor="start">1 Space between posterior</text>
                <text x="28" y="70" fill="#fbbf24" font-size="12" text-anchor="start">teeth at first contact</text>
                <text x="16" y="94" fill="#fbbf24" font-size="12" text-anchor="start">2 Lower teeth slide</text>
                <text x="16" y="118" fill="#fbbf24" font-size="12" text-anchor="start">3 Lower midline shifts</text>
                <text x="16" y="144" fill="#cbd5e1" font-size="12" text-anchor="start">Remedy: new centric record</text>
            </g>
            <g transform="translate(284, 248)">
                <rect width="252" height="158" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">EVEN CONTACT</text>
                <text x="16" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Mylar strip: equal pull on both</text>
                <text x="16" y="70" fill="#f8fafc" font-size="12" text-anchor="start">sides, molar then premolar</text>
                <text x="16" y="94" fill="#f8fafc" font-size="12" text-anchor="start">Wax knife between incisors:</text>
                <text x="16" y="110" fill="#f8fafc" font-size="12" text-anchor="start">movement = heavy molars</text>
                <text x="16" y="140" fill="#cbd5e1" font-size="12" text-anchor="start">Remedy: soft wax, deficient side</text>
            </g>
            <g transform="translate(548, 248)">
                <rect width="252" height="158" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LIP AND VERTICAL</text>
                <text x="16" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Distended lip: remove wax or</text>
                <text x="16" y="70" fill="#f8fafc" font-size="12" text-anchor="start">set the teeth in</text>
                <text x="16" y="94" fill="#f8fafc" font-size="12" text-anchor="start">Sunken lip: set teeth forward</text>
                <text x="16" y="118" fill="#fbbf24" font-size="12" text-anchor="start">Occlusal height: rest height</text>
                <text x="16" y="134" fill="#fbbf24" font-size="12" text-anchor="start">minus 2-4 mm (TP2)</text>
            </g>
        </svg>'''

    elif "cd_ch12_waxing_flasking" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">WAX-UP TO CLOSED FLASK: THREE-POUR TECHNIQUE (TPR p745-770)</text>
            <g transform="translate(20, 50)">
                <rect width="424" height="356" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="212.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FLASK IN SECTION</text>
                <rect x="60" y="238" width="250" height="60" fill="#475569" stroke="#fcd34d" stroke-width="3"/>
                <path d="M60 238 L96 226 H274 L310 238 V296 H60 Z" fill="#94a3b8"/>
                <rect x="63" y="126" width="244" height="112" fill="#5eead4" fill-opacity="0.55"/>
                <rect x="63" y="70" width="244" height="56" fill="#cbd5e1" fill-opacity="0.75"/>
                <path d="M96 270 V222 H112 Q120 186 138 184 Q156 186 160 210 Q185 218 210 210 Q214 186 232 184 Q250 186 258 222 H274 V270 Z" fill="#fde68a" stroke="#a16207" stroke-width="2"/>
                <path d="M108 222 Q112 172 128 162 H148 Q160 178 164 204 Q185 211 206 204 Q210 178 222 162 H242 Q258 172 262 222 H254 Q250 188 232 184 Q214 186 210 210 Q185 218 160 210 Q156 186 138 184 Q120 186 116 222 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5"/>
                <path d="M126 164 V132 L132 126 L138 132 L144 126 L150 132 V164 Z" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
                <path d="M220 164 V132 L226 126 L232 132 L238 126 L244 132 V164 Z" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
                <path d="M62 238 L96 226 H108" fill="none" stroke="#fb7185" stroke-width="3" stroke-dasharray="6 3"/><path d="M308 238 L274 226 H262" fill="none" stroke="#fb7185" stroke-width="3" stroke-dasharray="6 3"/>
                <path d="M63 126 H124 M152 126 H218 M246 126 H307" fill="none" stroke="#fb7185" stroke-width="3" stroke-dasharray="6 3"/>
                <path d="M60 68 V238 M310 68 V238" stroke="#fcd34d" stroke-width="4"/>
                <path d="M60 238 V298 H310 V238" fill="none" stroke="#f59e0b" stroke-width="4"/>
                <path d="M54 66 H316" stroke="#fcd34d" stroke-width="6"/>
                <text x="185" y="102" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">3rd pour: plaster</text>
                <text x="185" y="152" fill="#ffffff" font-size="13" text-anchor="middle" font-weight="700">2nd pour</text>
                <text x="185" y="170" fill="#ffffff" font-size="13" text-anchor="middle" font-weight="700">stone</text>
                <text x="185" y="290" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">1st pour: plaster</text>
                <text x="185" y="246" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">Cast</text>
                <text x="320" y="72" fill="#fcd34d" font-size="13" text-anchor="start" font-weight="700">Lid</text>
                <text x="320" y="152" fill="#fcd34d" font-size="13" text-anchor="start" font-weight="700">Body</text>
                <text x="320" y="274" fill="#f59e0b" font-size="13" text-anchor="start" font-weight="700">Base</text>
                <text x="16" y="322" fill="#fda4af" font-size="12" text-anchor="start">Red dashes: separating medium, never on the teeth</text>
                <text x="16" y="340" fill="#fbbf24" font-size="12" text-anchor="start">Occlusal plane parallel to the base; outer rim exposed</text>
            </g>
            <g transform="translate(456, 50)">
                <rect width="344" height="356" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="172.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">KEY POINTS</text>
                <text x="16" y="54" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Carver angle</text>
                <text x="16" y="74" fill="#f8fafc" font-size="12" text-anchor="start">60 deg anterior, 45 deg posterior</text>
                <text x="16" y="92" fill="#f8fafc" font-size="12" text-anchor="start">45 deg at the papilla</text>
                <text x="16" y="122" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Seal the trial base first</text>
                <text x="16" y="142" fill="#f8fafc" font-size="12" text-anchor="start">2 mm wax strip within the land area</text>
                <text x="16" y="160" fill="#f8fafc" font-size="12" text-anchor="start">Keep the index grooves intact</text>
                <text x="16" y="190" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Cold mould seal</text>
                <text x="16" y="210" fill="#f8fafc" font-size="12" text-anchor="start">2% sodium alginate + gypsum</text>
                <text x="16" y="228" fill="#fbbf24" font-size="12" text-anchor="start">= insoluble calcium alginate film</text>
                <text x="16" y="246" fill="#f8fafc" font-size="12" text-anchor="start">Pack the resin within 1 hour</text>
                <text x="16" y="276" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Separator keeps</text>
                <text x="16" y="296" fill="#f8fafc" font-size="12" text-anchor="start">Monomer out of the mould</text>
                <text x="16" y="314" fill="#f8fafc" font-size="12" text-anchor="start">Water out of the resin</text>
                <text x="16" y="338" fill="#cbd5e1" font-size="12" text-anchor="start">Third pour eases deflasking</text>
            </g>
        </svg>'''

    elif "cd_ch12_dewaxing_packing_curing" in ch_id:
        return '''<svg viewBox="0 0 820 406" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="406" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DEWAXING, PACKING &amp; CURING (TPR p771-785)</text>
            <g transform="translate(20, 50)">
                <rect width="780" height="128" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">STAGES OF POLYMERIZATION</text>
                <rect x="16" y="38" width="136" height="56" rx="8" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
                <text x="84" y="62" fill="#ffffff" font-size="14" text-anchor="middle" font-weight="700">Sandy</text>
                <text x="84" y="82" fill="#cbd5e1" font-size="12" text-anchor="middle">Grainy</text>
                <path d="M154 66 H165 M161 61 L166 66 L161 71" fill="none" stroke="#38bdf8" stroke-width="2"/>
                <rect x="168" y="38" width="136" height="56" rx="8" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
                <text x="236" y="62" fill="#ffffff" font-size="14" text-anchor="middle" font-weight="700">Stringy</text>
                <text x="236" y="82" fill="#cbd5e1" font-size="12" text-anchor="middle">Sticky</text>
                <path d="M306 66 H317 M313 61 L318 66 L313 71" fill="none" stroke="#38bdf8" stroke-width="2"/>
                <rect x="320" y="38" width="136" height="56" rx="8" fill="#0c4a6e" stroke="#fbbf24" stroke-width="3"/>
                <text x="388" y="62" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Dough</text>
                <text x="388" y="82" fill="#cbd5e1" font-size="12" text-anchor="middle">Not tacky</text>
                <path d="M458 66 H469 M465 61 L470 66 L465 71" fill="none" stroke="#38bdf8" stroke-width="2"/>
                <rect x="472" y="38" width="136" height="56" rx="8" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
                <text x="540" y="62" fill="#ffffff" font-size="14" text-anchor="middle" font-weight="700">Rubbery</text>
                <text x="540" y="82" fill="#cbd5e1" font-size="12" text-anchor="middle">Rebounds</text>
                <path d="M610 66 H621 M617 61 L622 66 L617 71" fill="none" stroke="#38bdf8" stroke-width="2"/>
                <rect x="624" y="38" width="136" height="56" rx="8" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
                <text x="692" y="62" fill="#ffffff" font-size="14" text-anchor="middle" font-weight="700">Stiff</text>
                <text x="692" y="82" fill="#cbd5e1" font-size="12" text-anchor="middle">Dry</text>
                <text x="390" y="114" fill="#fbbf24" font-size="12" text-anchor="middle">Pack in the dough stage (forms in under 10 min, lasts 5 min). TP2 splits stringy into early and late.</text>
            </g>
            <g transform="translate(20, 190)">
                <rect width="424" height="200" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="212.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CURING CYCLES (TPR)</text>
                <path d="M56 44 V166 H400" fill="none" stroke="#cbd5e1" stroke-width="2"/>
                <path d="M56 156 L76 84 H370" fill="none" stroke="#38bdf8" stroke-width="3.5"/>
                <path d="M56 156 L72 79 H140 L152 50 H190" fill="none" stroke="#fbbf24" stroke-width="3.5"/>
                <text x="50" y="54" fill="#cbd5e1" font-size="12" text-anchor="end">100</text>
                <text x="50" y="88" fill="#cbd5e1" font-size="12" text-anchor="end">70</text>
                <text x="380" y="184" fill="#cbd5e1" font-size="12" text-anchor="end">9 h</text>
                <text x="196" y="54" fill="#fbbf24" font-size="12" text-anchor="start">74 deg 2 h, then 100 deg 1 h</text>
                <text x="200" y="104" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">70 deg C for 9 h</text>
                <text x="228" y="184" fill="#cbd5e1" font-size="12" text-anchor="middle">Time</text>
            </g>
            <g transform="translate(456, 190)">
                <rect width="344" height="200" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="172.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">NUMBERS</text>
                <text x="16" y="52" fill="#f8fafc" font-size="12" text-anchor="start">5 min in boiling water: soften, not melt</text>
                <text x="16" y="74" fill="#fbbf24" font-size="12" text-anchor="start">Polymer : monomer 3:1 volume</text>
                <text x="16" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Trial closure until no flash</text>
                <text x="16" y="118" fill="#f8fafc" font-size="12" text-anchor="start">Bench cure 30 min</text>
                <text x="16" y="140" fill="#fda4af" font-size="12" text-anchor="start">Monomer boils at 100.8 deg C: porosity</text>
                <text x="16" y="162" fill="#f8fafc" font-size="12" text-anchor="start">Cool: 30 min bench + 15 min tap water</text>
                <text x="16" y="184" fill="#cbd5e1" font-size="12" text-anchor="start">Never cool rapidly: distortion</text>
            </g>
        </svg>'''

    elif "cd_ch12_remounting_selective_grinding" in ch_id:
        return '''<svg viewBox="0 0 820 410" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="410" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">SELECTIVE GRINDING AFTER LABORATORY REMOUNT (TPR p796-801)</text>
            <g transform="translate(20, 46)">
                <rect width="252" height="160" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CENTRIC 1</text>
                <path d="M28 36 Q19 66 24 86 L36 98 L56 82 L76 104 L88 86 Q93 66 84 36 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M48 146 Q39 118 44 100 L56 88 L76 104 L96 88 L108 100 Q113 118 104 146 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>
                <path d="M66 96 L76 104 L86 96" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <text x="12" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">B</text>
                <text x="124" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">L</text>
                <text x="142" y="62" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">One pair too long</text>
                <text x="142" y="84" fill="#f8fafc" font-size="12" text-anchor="start">Deepen</text>
                <text x="142" y="102" fill="#f8fafc" font-size="12" text-anchor="start">the fossa</text>
            </g>
            <g transform="translate(284, 46)">
                <rect width="252" height="160" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CENTRIC 2</text>
                <path d="M40 36 Q31 66 36 86 L48 98 L68 82 L88 98 L100 86 Q105 66 96 36 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M40 156 Q31 128 36 110 L48 98 L68 114 L88 98 L100 110 Q105 128 96 156 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>
                <path d="M88 97 L99 87" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <path d="M48 99 L37 109" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <text x="12" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">B</text>
                <text x="124" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">L</text>
                <text x="142" y="62" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Edge to edge</text>
                <text x="142" y="84" fill="#f8fafc" font-size="12" text-anchor="start">Grind the outer</text>
                <text x="142" y="102" fill="#f8fafc" font-size="12" text-anchor="start">inclines of the</text>
                <text x="142" y="120" fill="#f8fafc" font-size="12" text-anchor="start">functional</text>
                <text x="142" y="138" fill="#f8fafc" font-size="12" text-anchor="start">cusps</text>
            </g>
            <g transform="translate(548, 46)">
                <rect width="252" height="160" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CENTRIC 3</text>
                <path d="M22 36 Q13 66 18 86 L30 98 L50 82 L70 98 L82 86 Q87 66 78 36 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M56 151 Q47 123 52 105 L64 93 L84 109 L104 93 L116 105 Q121 123 112 151 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>
                <path d="M69 97 L55 86" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <path d="M66 95 L80 106" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <text x="4" y="56" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">B</text>
                <text x="126" y="56" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">L</text>
                <text x="142" y="62" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Excess overlap</text>
                <text x="142" y="84" fill="#f8fafc" font-size="12" text-anchor="start">Grind the inner</text>
                <text x="142" y="102" fill="#f8fafc" font-size="12" text-anchor="start">inclines of the</text>
                <text x="142" y="120" fill="#f8fafc" font-size="12" text-anchor="start">functional</text>
                <text x="142" y="138" fill="#f8fafc" font-size="12" text-anchor="start">cusps</text>
            </g>
            <g transform="translate(20, 212)">
                <rect width="252" height="160" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WORKING SIDE 1</text>
                <path d="M36 36 Q27 66 32 86 L44 98 L64 82 L84 98 L96 86 Q101 66 92 36 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M44 150 Q35 122 40 104 L52 92 L72 108 L92 92 L104 104 Q109 122 100 150 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>
                <path d="M45 97 L60 85" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <path d="M91 93 L77 104" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <text x="12" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">B</text>
                <text x="124" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">L</text>
                <text x="142" y="62" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Both too long</text>
                <text x="142" y="84" fill="#f8fafc" font-size="12" text-anchor="start">Reduce upper</text>
                <text x="142" y="102" fill="#f8fafc" font-size="12" text-anchor="start">buccal, lower</text>
                <text x="142" y="120" fill="#f8fafc" font-size="12" text-anchor="start">lingual (BULL)</text>
            </g>
            <g transform="translate(284, 212)">
                <rect width="252" height="160" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WORKING SIDE 2</text>
                <path d="M36 36 Q27 66 32 86 L44 98 L64 82 L84 90 L96 86 Q101 66 92 36 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M44 150 Q35 122 40 104 L52 92 L72 108 L92 100 L104 104 Q109 122 100 150 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>
                <path d="M45 97 L60 85" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <text x="12" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">B</text>
                <text x="124" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">L</text>
                <text x="142" y="62" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Buccal only</text>
                <text x="142" y="84" fill="#f8fafc" font-size="12" text-anchor="start">Palatal incline</text>
                <text x="142" y="102" fill="#f8fafc" font-size="12" text-anchor="start">of the upper</text>
                <text x="142" y="120" fill="#f8fafc" font-size="12" text-anchor="start">buccal cusp</text>
            </g>
            <g transform="translate(548, 212)">
                <rect width="252" height="160" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WORKING SIDE 3</text>
                <path d="M36 36 Q27 66 32 86 L44 88 L64 82 L84 98 L96 86 Q101 66 92 36 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <path d="M44 150 Q35 122 40 104 L52 92 L72 108 L92 92 L104 104 Q109 122 100 150 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>
                <path d="M91 93 L77 104" fill="none" stroke="#f97316" stroke-width="6" stroke-linecap="round"/>
                <text x="12" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">B</text>
                <text x="124" y="60" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">L</text>
                <text x="142" y="62" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Lingual only</text>
                <text x="142" y="84" fill="#f8fafc" font-size="12" text-anchor="start">Buccal incline</text>
                <text x="142" y="102" fill="#f8fafc" font-size="12" text-anchor="start">of the lower</text>
                <text x="142" y="120" fill="#f8fafc" font-size="12" text-anchor="start">lingual cusp</text>
            </g>
            <text x="410" y="396" fill="#cbd5e1" font-size="12.5" text-anchor="middle">Orange: area ground. Correct centric first, until the incisal pin touches the centre of the table.</text>
        </svg>'''

    elif "cd_ch12_finishing_polishing" in ch_id:
        return '''<svg viewBox="0 0 820 392" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="392" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">RECOVERY, FINISHING &amp; POLISHING (TPR p803-809)</text>
            <rect x="20" y="54" width="180" height="68" rx="10" fill="#101a33" stroke="#38bdf8" stroke-width="2"/>
            <text x="110" y="82" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">1 Recover from cast</text>
            <text x="110" y="104" fill="#7dd3fc" font-size="12.5" text-anchor="middle">Saw, plaster knife</text>
            <path d="M203 88 H217 M212 83 L218 88 L212 93" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="220" y="54" width="180" height="68" rx="10" fill="#101a33" stroke="#38bdf8" stroke-width="2"/>
            <text x="310" y="82" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">2 Remove flash</text>
            <text x="310" y="104" fill="#7dd3fc" font-size="12.5" text-anchor="middle">Arbor band, large bur</text>
            <path d="M403 88 H417 M412 83 L418 88 L412 93" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="420" y="54" width="180" height="68" rx="10" fill="#101a33" stroke="#38bdf8" stroke-width="2"/>
            <text x="510" y="82" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">3 Clean around teeth</text>
            <text x="510" y="104" fill="#7dd3fc" font-size="12.5" text-anchor="middle">Round bur or chisel</text>
            <path d="M603 88 H617 M612 83 L618 88 L612 93" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="620" y="54" width="180" height="68" rx="10" fill="#101a33" stroke="#38bdf8" stroke-width="2"/>
            <text x="710" y="82" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">4 Remove nodules</text>
            <text x="710" y="104" fill="#7dd3fc" font-size="12.5" text-anchor="middle">Round bur, stones</text>
            <path d="M710 124 V150 M705 144 L710 151 L715 144" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="620" y="154" width="180" height="68" rx="10" fill="#101a33" stroke="#38bdf8" stroke-width="2"/>
            <text x="710" y="182" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">5 Relieve the frena</text>
            <text x="710" y="204" fill="#7dd3fc" font-size="12.5" text-anchor="middle">Straight fissure bur</text>
            <path d="M617 188 H603 M608 183 L602 188 L608 193" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="420" y="154" width="180" height="68" rx="10" fill="#101a33" stroke="#38bdf8" stroke-width="2"/>
            <text x="510" y="182" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">6 Smooth</text>
            <text x="510" y="204" fill="#7dd3fc" font-size="12.5" text-anchor="middle">Stones, rubber points</text>
            <path d="M417 188 H403 M408 183 L402 188 L408 193" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="220" y="154" width="180" height="68" rx="10" fill="#101a33" stroke="#38bdf8" stroke-width="2"/>
            <text x="310" y="182" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">7 Fine scratches</text>
            <text x="310" y="204" fill="#7dd3fc" font-size="12.5" text-anchor="middle">Sandpaper</text>
            <path d="M217 188 H203 M208 183 L202 188 L208 193" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="20" y="154" width="180" height="68" rx="10" fill="#101a33" stroke="#fbbf24" stroke-width="2"/>
            <text x="110" y="182" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">8 Polish</text>
            <text x="110" y="204" fill="#fbbf24" font-size="12.5" text-anchor="middle">Rag wheel, pumice</text>
            <path d="M110 224 V250 M105 244 L110 251 L115 244" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="20" y="254" width="180" height="68" rx="10" fill="#101a33" stroke="#fbbf24" stroke-width="2"/>
            <text x="110" y="282" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">9 High shine</text>
            <text x="110" y="304" fill="#fbbf24" font-size="12.5" text-anchor="middle">Chamois, gold rouge</text>
            <path d="M203 288 H217 M212 283 L218 288 L212 293" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="220" y="254" width="180" height="68" rx="10" fill="#101a33" stroke="#fbbf24" stroke-width="2"/>
            <text x="310" y="282" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">10 Wash</text>
            <text x="310" y="304" fill="#fbbf24" font-size="12.5" text-anchor="middle">Soap</text>
            <path d="M403 288 H417 M412 283 L418 288 L412 293" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="420" y="254" width="180" height="68" rx="10" fill="#101a33" stroke="#fbbf24" stroke-width="2"/>
            <text x="510" y="282" fill="#ffffff" font-size="13.5" text-anchor="middle" font-weight="700">11 Store</text>
            <text x="510" y="304" fill="#fbbf24" font-size="12.5" text-anchor="middle">In water</text>
            <text x="410" y="372" fill="#fbbf24" font-size="12.5" text-anchor="middle">Hold against the light: opaque areas are too thick. Keep 2-2.5 mm; never thin the tissue surface (TP2 p237).</text>
        </svg>'''

    elif "cd_ch13_insertion_fit_function" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DENTURE INSERTION: FIT, FRENAL RELIEF &amp; SPEECH (TPR p816-819; TP2 p239-241)</text>
            <g transform="translate(20, 50)">
                <rect width="384" height="180" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">PRESSURE INDICATING PASTE</text>
                <rect x="12" y="38" width="112" height="72" rx="8" fill="#db2777" stroke="#f9a8d4" stroke-width="2"/>
                <path d="M16 60 V42 H52 Q30 46 26 64 Z M120 88 V106 H82 Q108 102 110 84 Z" fill="#f1f5f9"/>
                <text x="68" y="130" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Paste gone</text>
                <text x="68" y="148" fill="#f8fafc" font-size="12" text-anchor="middle">Pressure spot</text>
                <text x="68" y="165" fill="#cbd5e1" font-size="12" text-anchor="middle">Trim</text>
                <rect x="136" y="38" width="112" height="72" rx="8" fill="#f1f5f9" stroke="#f9a8d4" stroke-width="2"/>
                <path d="M146 48 Q192 42 238 48" fill="none" stroke="#db2777" stroke-width="2.5"/>
                <path d="M146 58 Q192 52 238 58" fill="none" stroke="#db2777" stroke-width="2.5"/>
                <path d="M146 68 Q192 62 238 68" fill="none" stroke="#db2777" stroke-width="2.5"/>
                <path d="M146 78 Q192 72 238 78" fill="none" stroke="#db2777" stroke-width="2.5"/>
                <path d="M146 88 Q192 82 238 88" fill="none" stroke="#db2777" stroke-width="2.5"/>
                <path d="M146 98 Q192 92 238 98" fill="none" stroke="#db2777" stroke-width="2.5"/>
                <text x="192" y="130" fill="#fda4af" font-size="12.5" text-anchor="middle" font-weight="700">Brush streaks</text>
                <text x="192" y="148" fill="#f8fafc" font-size="12" text-anchor="middle">No contact</text>
                <text x="192" y="165" fill="#cbd5e1" font-size="12" text-anchor="middle">Look elsewhere</text>
                <rect x="260" y="38" width="112" height="72" rx="8" fill="#f1f5f9" stroke="#f9a8d4" stroke-width="2"/>
                <text x="316" y="130" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">No streaks</text>
                <text x="316" y="148" fill="#f8fafc" font-size="12" text-anchor="middle">Proper contact</text>
                <text x="316" y="165" fill="#cbd5e1" font-size="12" text-anchor="middle">Leave</text>
            </g>
            <g transform="translate(416, 50)">
                <rect width="384" height="180" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FRENAL RELIEF</text>
                <path d="M14 118 V74 Q14 46 44 44 Q70 44 82 58 Q92 66 104 54 Q120 44 160 44 H180 L190 92 L200 44 H220 Q260 44 276 54 Q288 66 298 58 Q310 44 336 44 Q366 46 366 74 V118 Z" fill="#db2777" fill-opacity="0.75" stroke="#f9a8d4" stroke-width="2"/>
                <rect x="18.0" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="52.6" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="87.2" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="121.8" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="156.4" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="191.0" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="225.6" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="260.2" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="294.8" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <rect x="329.4" y="106" width="32" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
                <text x="190" y="152" fill="#fbbf24" font-size="12" text-anchor="middle">Deep notch: labial frenum (thin)</text>
                <text x="190" y="169" fill="#38bdf8" font-size="12" text-anchor="middle">Shallow notches: buccal frena</text>
            </g>
            <g transform="translate(20, 242)">
                <rect width="524" height="160" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="262.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SPEECH SOUNDS</text>
                <text x="16" y="50" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">b p m</text>
                <text x="100" y="50" fill="#7dd3fc" font-size="12.5" text-anchor="start" font-weight="700">Bilabial</text>
                <text x="230" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Lip support, vertical height</text>
                <text x="16" y="73" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">f v</text>
                <text x="100" y="73" fill="#7dd3fc" font-size="12.5" text-anchor="start" font-weight="700">Labiodental</text>
                <text x="230" y="73" fill="#f8fafc" font-size="12" text-anchor="start">Edges to lower lip; too high: f like v</text>
                <text x="16" y="96" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">th</text>
                <text x="100" y="96" fill="#7dd3fc" font-size="12.5" text-anchor="start" font-weight="700">Linguodental</text>
                <text x="230" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Tongue 3 mm out; 6 mm: teeth lingual</text>
                <text x="16" y="119" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">t d s z l</text>
                <text x="100" y="119" fill="#7dd3fc" font-size="12.5" text-anchor="start" font-weight="700">Linguoalveolar</text>
                <text x="230" y="119" fill="#f8fafc" font-size="12" text-anchor="start">Thick base blunts them: most important</text>
                <text x="16" y="142" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">k g</text>
                <text x="100" y="142" fill="#7dd3fc" font-size="12.5" text-anchor="start" font-weight="700">Velar</text>
                <text x="230" y="142" fill="#f8fafc" font-size="12" text-anchor="start">Not affected by the denture</text>
            </g>
            <g transform="translate(556, 242)">
                <rect width="244" height="160" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="122.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SEAL TESTS</text>
                <text x="16" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Posterior seal first: press</text>
                <text x="16" y="68" fill="#f8fafc" font-size="12" text-anchor="start">on the anterior teeth</text>
                <text x="16" y="94" fill="#38bdf8" font-size="12" text-anchor="start">Anterior seal: pull against</text>
                <text x="16" y="112" fill="#38bdf8" font-size="12" text-anchor="start">the path of insertion</text>
                <text x="16" y="140" fill="#cbd5e1" font-size="12" text-anchor="start">Lower denture holds less</text>
            </g>
        </svg>'''

    elif "cd_ch13_occlusal_correction_clinical_remount" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">CLINICAL REMOUNTING (TPR p819-828)</text>
            <g transform="translate(20, 50)">
                <rect width="424" height="356" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="212.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DENTURES ON THE ARTICULATOR</text>
                <path d="M40 66 H330 V84 H40 Z" fill="#475569" stroke="#cbd5e1" stroke-width="1.5"/>
                <path d="M40 302 H330 V320 H40 Z" fill="#475569" stroke="#cbd5e1" stroke-width="1.5"/>
                <path d="M296 84 V302" stroke="#cbd5e1" stroke-width="14"/>
                <circle cx="296" cy="118" r="13" fill="#0b1329" stroke="#fbbf24" stroke-width="4"/>
                <path d="M58 60 V300" stroke="#fbbf24" stroke-width="5"/>
                <path d="M96 86 H252 V136 H96 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5"/>
                <path d="M96 250 H252 V300 H96 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5"/>
                <path d="M92 132 H256 V160 H92 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5"/>
                <path d="M92 224 H256 V254 H92 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5"/>
                <rect x="96" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="113" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="130" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="147" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="164" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="181" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="198" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="215" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="232" y="160" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="96" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="113" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="130" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="147" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="164" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="181" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="198" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="215" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="232" y="208" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="90" y="178" width="168" height="28" rx="5" fill="#fb923c" fill-opacity="0.8"/>
                <text x="174" y="197" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Check record</text>
                <text x="174" y="116" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Upper cast</text>
                <text x="174" y="282" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Lower cast</text>
                <text x="212" y="56" fill="#fbbf24" font-size="12" text-anchor="middle">Upper: facebow transfer or jig</text>
                <text x="212" y="340" fill="#fdba74" font-size="12" text-anchor="middle">Lower: interocclusal check record</text>
            </g>
            <g transform="translate(456, 50)">
                <rect width="344" height="174" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="172.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">REMOUNT CAST</text>
                <path d="M46 60 H190 V104 H46 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5"/>
                <path d="M36 146 V104 Q36 92 48 92 L60 92 Q68 108 118 108 Q168 108 176 92 L188 92 Q200 92 200 104 V146 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5"/>
                <ellipse cx="66" cy="102" rx="13" ry="6" fill="#38bdf8" transform="rotate(35 66 102)"/>
                <rect x="42" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="59" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="76" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="93" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="110" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="127" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="144" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="161" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <rect x="178" y="146" width="15" height="16" rx="4" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
                <text x="212" y="74" fill="#fbbf24" font-size="12" text-anchor="start">Plaster to the</text>
                <text x="212" y="90" fill="#fbbf24" font-size="12" text-anchor="start">peripheral roll</text>
                <text x="212" y="106" fill="#fbbf24" font-size="12" text-anchor="start">only</text>
                <text x="212" y="132" fill="#38bdf8" font-size="12" text-anchor="start">Blue: undercut</text>
                <text x="212" y="148" fill="#38bdf8" font-size="12" text-anchor="start">blocked out</text>
            </g>
            <g transform="translate(456, 236)">
                <rect width="344" height="170" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="172.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">INTRAORAL CORRECTION: LIMITS</text>
                <text x="16" y="50" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Why not in the mouth?</text>
                <text x="16" y="70" fill="#f8fafc" font-size="12" text-anchor="start">Resilient tissue hides contacts; bases shift;</text>
                <text x="16" y="86" fill="#f8fafc" font-size="12" text-anchor="start">limited view; painful contacts are avoided</text>
                <text x="16" y="112" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">If checked in the mouth</text>
                <text x="16" y="132" fill="#fbbf24" font-size="12" text-anchor="start">Paper on both sides; occlusal wax is better</text>
                <text x="16" y="154" fill="#f8fafc" font-size="12" text-anchor="start">Goal: even contact of all posterior teeth</text>
            </g>
        </svg>'''

    elif "cd_ch13_instructions_recall" in ch_id:
        return '''<svg viewBox="0 0 820 470" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="470" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DENTURE CARE &amp; RECALL (TPR p834-840; TP2 p242-243)</text>
            <g transform="translate(20, 46)">
                <rect width="780" height="152" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DAILY CARE</text>
                <rect x="14" y="38" width="170" height="80" rx="10" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
                <text x="99" y="62" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">After meals</text>
                <text x="99" y="84" fill="#f8fafc" font-size="12.5" text-anchor="middle">Rinse mouth</text>
                <text x="99" y="102" fill="#f8fafc" font-size="12.5" text-anchor="middle">and dentures</text>
                <path d="M187 78 H203 M198 73 L204 78 L198 83" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
                <rect x="208" y="38" width="170" height="80" rx="10" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
                <text x="293" y="62" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Night</text>
                <text x="293" y="84" fill="#f8fafc" font-size="12.5" text-anchor="middle">Soft brush over</text>
                <text x="293" y="102" fill="#f8fafc" font-size="12.5" text-anchor="middle">a bowl of water</text>
                <path d="M381 78 H397 M392 73 L398 78 L392 83" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
                <rect x="402" y="38" width="170" height="80" rx="10" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
                <text x="487" y="62" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Overnight</text>
                <text x="487" y="84" fill="#f8fafc" font-size="12.5" text-anchor="middle">Out of the mouth,</text>
                <text x="487" y="102" fill="#f8fafc" font-size="12.5" text-anchor="middle">soak in cleanser</text>
                <path d="M575 78 H591 M586 73 L592 78 L586 83" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
                <rect x="596" y="38" width="170" height="80" rx="10" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
                <text x="681" y="62" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Morning</text>
                <text x="681" y="84" fill="#f8fafc" font-size="12.5" text-anchor="middle">Brush again,</text>
                <text x="681" y="102" fill="#f8fafc" font-size="12.5" text-anchor="middle">massage ridges</text>
                <text x="390" y="140" fill="#fda4af" font-size="12.5" text-anchor="middle">Never hot water. White vinegar for calculus. No mineral acids (TP2).</text>
            </g>
            <g transform="translate(20, 208)">
                <rect width="780" height="136" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
                <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">RECALL (TPR: EACH COUNTED FROM THE LAST VISIT)</text>
                <path d="M60 76 H720" stroke="#38bdf8" stroke-width="4"/>
                <circle cx="90" cy="76" r="9" fill="#fbbf24"/>
                <text x="90" y="58" fill="#fbbf24" font-size="13.5" text-anchor="middle" font-weight="700">1-3 days</text>
                <text x="90" y="104" fill="#f8fafc" font-size="12.5" text-anchor="middle">First recall</text>
                <text x="90" y="122" fill="#cbd5e1" font-size="12" text-anchor="middle">TP2: 24 hours</text>
                <circle cx="290" cy="76" r="9" fill="#fbbf24"/>
                <text x="290" y="58" fill="#fbbf24" font-size="13.5" text-anchor="middle" font-weight="700">1 week</text>
                <text x="290" y="104" fill="#f8fafc" font-size="12.5" text-anchor="middle">Second recall</text>
                <text x="290" y="122" fill="#cbd5e1" font-size="12" text-anchor="middle">TP2: 1 week</text>
                <circle cx="490" cy="76" r="9" fill="#fbbf24"/>
                <text x="490" y="58" fill="#fbbf24" font-size="13.5" text-anchor="middle" font-weight="700">3-4 months</text>
                <text x="490" y="104" fill="#f8fafc" font-size="12.5" text-anchor="middle">Third recall</text>
                <text x="490" y="122" fill="#cbd5e1" font-size="12" text-anchor="middle">TP2: every 3-6 months</text>
                <circle cx="690" cy="76" r="9" fill="#fbbf24"/>
                <text x="690" y="58" fill="#fbbf24" font-size="13.5" text-anchor="middle" font-weight="700">1 year</text>
                <text x="690" y="104" fill="#f8fafc" font-size="12.5" text-anchor="middle">Maintenance</text>
                <text x="690" y="122" fill="#cbd5e1" font-size="12" text-anchor="middle">TP2: yearly, reline check</text>
            </g>
            <g transform="translate(20, 354)">
                <rect width="384" height="102" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">USE</text>
                <text x="16" y="48" fill="#fbbf24" font-size="12" text-anchor="start">In: upper first. Out: lower first.</text>
                <text x="16" y="68" fill="#f8fafc" font-size="12" text-anchor="start">Tongue forward on the lower front teeth</text>
                <text x="16" y="88" fill="#f8fafc" font-size="12" text-anchor="start">Chewing well takes 6-8 weeks</text>
            </g>
            <g transform="translate(416, 354)">
                <rect width="384" height="102" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">HOME-MADE CLEANSER</text>
                <text x="16" y="48" fill="#f8fafc" font-size="12" text-anchor="start">Sodium hypochlorite 15 cc: bleach, germicide</text>
                <text x="16" y="68" fill="#f8fafc" font-size="12" text-anchor="start">Calgon 4 cc: loosens deposits</text>
                <text x="16" y="88" fill="#f8fafc" font-size="12" text-anchor="start">Water 115 cc</text>
            </g>
        </svg>'''

    elif "cd_ch13_denture_adhesives" in ch_id:
        return '''<svg viewBox="0 0 820 430" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DENTURE ADHESIVES: METHOD OF USE (TPR p844)</text>
            <g transform="translate(20, 46)">
                <rect width="384" height="346" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CREAM</text>
                <path d="M102 236 Q84 130 126 76 Q182 26 238 76 Q280 130 262 236 Q182 218 102 236 Z" fill="#db2777" fill-opacity="0.75" stroke="#f9a8d4" stroke-width="2.5"/><path d="M140 224 Q128 140 156 104 Q182 84 208 104 Q236 140 224 224 Q182 212 140 224 Z" fill="#9d174d" fill-opacity="0.6"/>
                <rect x="143" y="64" width="30" height="12" rx="6" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" transform="rotate(-12 158 70)"/>
                <rect x="191" y="64" width="30" height="12" rx="6" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" transform="rotate(12 206 70)"/>
                <rect x="101" y="190" width="30" height="12" rx="6" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" transform="rotate(80 116 196)"/>
                <rect x="233" y="190" width="30" height="12" rx="6" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" transform="rotate(-80 248 196)"/>
                <rect x="167" y="134" width="30" height="12" rx="6" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" transform="rotate(90 182 140)"/>
                <rect x="167" y="180" width="30" height="12" rx="6" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" transform="rotate(90 182 186)"/>
                <text x="192" y="268" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Surface: DRY</text>
                <text x="192" y="290" fill="#f8fafc" font-size="12.5" text-anchor="middle">1 cm beads: incisor, molar, midpalatal</text>
                <text x="192" y="310" fill="#f8fafc" font-size="12.5" text-anchor="middle">or small spots 5 mm apart</text>
                <text x="192" y="334" fill="#cbd5e1" font-size="12" text-anchor="middle">Stronger and longer lasting; messier</text>
            </g>
            <g transform="translate(416, 46)">
                <rect width="384" height="346" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
                <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">POWDER</text>
                <path d="M102 236 Q84 130 126 76 Q182 26 238 76 Q280 130 262 236 Q182 218 102 236 Z" fill="#db2777" fill-opacity="0.75" stroke="#f9a8d4" stroke-width="2.5"/><path d="M140 224 Q128 140 156 104 Q182 84 208 104 Q236 140 224 224 Q182 212 140 224 Z" fill="#9d174d" fill-opacity="0.6"/>
                <circle cx="138" cy="79" r="1.6" fill="#fef3c7"/>
                <circle cx="165" cy="87" r="1.6" fill="#fef3c7"/>
                <circle cx="109" cy="126" r="1.6" fill="#fef3c7"/>
                <circle cx="252" cy="190" r="1.6" fill="#fef3c7"/>
                <circle cx="227" cy="98" r="1.6" fill="#fef3c7"/>
                <circle cx="188" cy="106" r="1.6" fill="#fef3c7"/>
                <circle cx="134" cy="210" r="1.6" fill="#fef3c7"/>
                <circle cx="237" cy="191" r="1.6" fill="#fef3c7"/>
                <circle cx="232" cy="93" r="1.6" fill="#fef3c7"/>
                <circle cx="150" cy="162" r="1.6" fill="#fef3c7"/>
                <circle cx="221" cy="199" r="1.6" fill="#fef3c7"/>
                <circle cx="200" cy="169" r="1.6" fill="#fef3c7"/>
                <circle cx="183" cy="90" r="1.6" fill="#fef3c7"/>
                <circle cx="178" cy="76" r="1.6" fill="#fef3c7"/>
                <circle cx="255" cy="200" r="1.6" fill="#fef3c7"/>
                <circle cx="190" cy="110" r="1.6" fill="#fef3c7"/>
                <circle cx="251" cy="154" r="1.6" fill="#fef3c7"/>
                <circle cx="246" cy="198" r="1.6" fill="#fef3c7"/>
                <circle cx="183" cy="128" r="1.6" fill="#fef3c7"/>
                <circle cx="199" cy="131" r="1.6" fill="#fef3c7"/>
                <circle cx="125" cy="111" r="1.6" fill="#fef3c7"/>
                <circle cx="106" cy="162" r="1.6" fill="#fef3c7"/>
                <circle cx="145" cy="148" r="1.6" fill="#fef3c7"/>
                <circle cx="177" cy="117" r="1.6" fill="#fef3c7"/>
                <circle cx="167" cy="94" r="1.6" fill="#fef3c7"/>
                <circle cx="204" cy="106" r="1.6" fill="#fef3c7"/>
                <circle cx="158" cy="182" r="1.6" fill="#fef3c7"/>
                <circle cx="152" cy="151" r="1.6" fill="#fef3c7"/>
                <circle cx="227" cy="160" r="1.6" fill="#fef3c7"/>
                <circle cx="138" cy="115" r="1.6" fill="#fef3c7"/>
                <circle cx="128" cy="135" r="1.6" fill="#fef3c7"/>
                <circle cx="105" cy="174" r="1.6" fill="#fef3c7"/>
                <circle cx="249" cy="215" r="1.6" fill="#fef3c7"/>
                <circle cx="221" cy="216" r="1.6" fill="#fef3c7"/>
                <circle cx="260" cy="186" r="1.6" fill="#fef3c7"/>
                <circle cx="167" cy="213" r="1.6" fill="#fef3c7"/>
                <circle cx="202" cy="193" r="1.6" fill="#fef3c7"/>
                <circle cx="147" cy="93" r="1.6" fill="#fef3c7"/>
                <circle cx="173" cy="84" r="1.6" fill="#fef3c7"/>
                <circle cx="162" cy="216" r="1.6" fill="#fef3c7"/>
                <circle cx="154" cy="64" r="1.6" fill="#fef3c7"/>
                <circle cx="230" cy="120" r="1.6" fill="#fef3c7"/>
                <circle cx="147" cy="78" r="1.6" fill="#fef3c7"/>
                <circle cx="212" cy="86" r="1.6" fill="#fef3c7"/>
                <circle cx="105" cy="141" r="1.6" fill="#fef3c7"/>
                <circle cx="140" cy="222" r="1.6" fill="#fef3c7"/>
                <circle cx="119" cy="147" r="1.6" fill="#fef3c7"/>
                <circle cx="228" cy="127" r="1.6" fill="#fef3c7"/>
                <circle cx="139" cy="128" r="1.6" fill="#fef3c7"/>
                <circle cx="104" cy="129" r="1.6" fill="#fef3c7"/>
                <circle cx="140" cy="204" r="1.6" fill="#fef3c7"/>
                <circle cx="238" cy="142" r="1.6" fill="#fef3c7"/>
                <circle cx="139" cy="95" r="1.6" fill="#fef3c7"/>
                <circle cx="137" cy="201" r="1.6" fill="#fef3c7"/>
                <circle cx="254" cy="152" r="1.6" fill="#fef3c7"/>
                <circle cx="249" cy="167" r="1.6" fill="#fef3c7"/>
                <circle cx="231" cy="181" r="1.6" fill="#fef3c7"/>
                <circle cx="181" cy="77" r="1.6" fill="#fef3c7"/>
                <circle cx="133" cy="202" r="1.6" fill="#fef3c7"/>
                <circle cx="249" cy="210" r="1.6" fill="#fef3c7"/>
                <circle cx="155" cy="167" r="1.6" fill="#fef3c7"/>
                <circle cx="232" cy="165" r="1.6" fill="#fef3c7"/>
                <circle cx="235" cy="146" r="1.6" fill="#fef3c7"/>
                <circle cx="208" cy="172" r="1.6" fill="#fef3c7"/>
                <circle cx="143" cy="210" r="1.6" fill="#fef3c7"/>
                <circle cx="261" cy="216" r="1.6" fill="#fef3c7"/>
                <circle cx="210" cy="69" r="1.6" fill="#fef3c7"/>
                <circle cx="261" cy="169" r="1.6" fill="#fef3c7"/>
                <circle cx="205" cy="153" r="1.6" fill="#fef3c7"/>
                <circle cx="223" cy="210" r="1.6" fill="#fef3c7"/>
                <circle cx="234" cy="187" r="1.6" fill="#fef3c7"/>
                <circle cx="245" cy="150" r="1.6" fill="#fef3c7"/>
                <circle cx="211" cy="115" r="1.6" fill="#fef3c7"/>
                <circle cx="248" cy="186" r="1.6" fill="#fef3c7"/>
                <circle cx="177" cy="146" r="1.6" fill="#fef3c7"/>
                <circle cx="198" cy="140" r="1.6" fill="#fef3c7"/>
                <circle cx="243" cy="159" r="1.6" fill="#fef3c7"/>
                <circle cx="121" cy="120" r="1.6" fill="#fef3c7"/>
                <circle cx="227" cy="146" r="1.6" fill="#fef3c7"/>
                <circle cx="189" cy="123" r="1.6" fill="#fef3c7"/>
                <circle cx="230" cy="112" r="1.6" fill="#fef3c7"/>
                <circle cx="137" cy="140" r="1.6" fill="#fef3c7"/>
                <circle cx="117" cy="161" r="1.6" fill="#fef3c7"/>
                <circle cx="247" cy="144" r="1.6" fill="#fef3c7"/>
                <circle cx="171" cy="199" r="1.6" fill="#fef3c7"/>
                <circle cx="149" cy="196" r="1.6" fill="#fef3c7"/>
                <circle cx="169" cy="190" r="1.6" fill="#fef3c7"/>
                <circle cx="126" cy="202" r="1.6" fill="#fef3c7"/>
                <circle cx="128" cy="86" r="1.6" fill="#fef3c7"/>
                <circle cx="181" cy="116" r="1.6" fill="#fef3c7"/>
                <circle cx="189" cy="207" r="1.6" fill="#fef3c7"/>
                <circle cx="150" cy="149" r="1.6" fill="#fef3c7"/>
                <circle cx="180" cy="176" r="1.6" fill="#fef3c7"/>
                <circle cx="179" cy="74" r="1.6" fill="#fef3c7"/>
                <circle cx="139" cy="198" r="1.6" fill="#fef3c7"/>
                <circle cx="158" cy="185" r="1.6" fill="#fef3c7"/>
                <circle cx="212" cy="160" r="1.6" fill="#fef3c7"/>
                <circle cx="151" cy="208" r="1.6" fill="#fef3c7"/>
                <circle cx="176" cy="208" r="1.6" fill="#fef3c7"/>
                <circle cx="149" cy="201" r="1.6" fill="#fef3c7"/>
                <circle cx="230" cy="160" r="1.6" fill="#fef3c7"/>
                <circle cx="172" cy="85" r="1.6" fill="#fef3c7"/>
                <circle cx="228" cy="120" r="1.6" fill="#fef3c7"/>
                <circle cx="209" cy="83" r="1.6" fill="#fef3c7"/>
                <circle cx="234" cy="90" r="1.6" fill="#fef3c7"/>
                <circle cx="250" cy="122" r="1.6" fill="#fef3c7"/>
                <circle cx="195" cy="118" r="1.6" fill="#fef3c7"/>
                <circle cx="202" cy="77" r="1.6" fill="#fef3c7"/>
                <circle cx="166" cy="212" r="1.6" fill="#fef3c7"/>
                <circle cx="128" cy="167" r="1.6" fill="#fef3c7"/>
                <circle cx="153" cy="110" r="1.6" fill="#fef3c7"/>
                <circle cx="257" cy="195" r="1.6" fill="#fef3c7"/>
                <circle cx="233" cy="191" r="1.6" fill="#fef3c7"/>
                <circle cx="196" cy="141" r="1.6" fill="#fef3c7"/>
                <circle cx="194" cy="212" r="1.6" fill="#fef3c7"/>
                <circle cx="226" cy="217" r="1.6" fill="#fef3c7"/>
                <circle cx="118" cy="166" r="1.6" fill="#fef3c7"/>
                <circle cx="211" cy="181" r="1.6" fill="#fef3c7"/>
                <circle cx="202" cy="195" r="1.6" fill="#fef3c7"/>
                <circle cx="149" cy="210" r="1.6" fill="#fef3c7"/>
                <circle cx="166" cy="158" r="1.6" fill="#fef3c7"/>
                <circle cx="249" cy="175" r="1.6" fill="#fef3c7"/>
                <circle cx="150" cy="99" r="1.6" fill="#fef3c7"/>
                <circle cx="153" cy="162" r="1.6" fill="#fef3c7"/>
                <circle cx="165" cy="126" r="1.6" fill="#fef3c7"/>
                <circle cx="235" cy="107" r="1.6" fill="#fef3c7"/>
                <circle cx="167" cy="64" r="1.6" fill="#fef3c7"/>
                <circle cx="129" cy="148" r="1.6" fill="#fef3c7"/>
                <circle cx="214" cy="160" r="1.6" fill="#fef3c7"/>
                <circle cx="159" cy="214" r="1.6" fill="#fef3c7"/>
                <circle cx="203" cy="87" r="1.6" fill="#fef3c7"/>
                <circle cx="109" cy="218" r="1.6" fill="#fef3c7"/>
                <circle cx="199" cy="112" r="1.6" fill="#fef3c7"/>
                <circle cx="135" cy="211" r="1.6" fill="#fef3c7"/>
                <circle cx="248" cy="186" r="1.6" fill="#fef3c7"/>
                <circle cx="123" cy="100" r="1.6" fill="#fef3c7"/>
                <circle cx="148" cy="214" r="1.6" fill="#fef3c7"/>
                <circle cx="125" cy="188" r="1.6" fill="#fef3c7"/>
                <circle cx="212" cy="150" r="1.6" fill="#fef3c7"/>
                <circle cx="186" cy="87" r="1.6" fill="#fef3c7"/>
                <circle cx="151" cy="81" r="1.6" fill="#fef3c7"/>
                <circle cx="108" cy="221" r="1.6" fill="#fef3c7"/>
                <circle cx="147" cy="204" r="1.6" fill="#fef3c7"/>
                <circle cx="216" cy="179" r="1.6" fill="#fef3c7"/>
                <circle cx="208" cy="214" r="1.6" fill="#fef3c7"/>
                <circle cx="246" cy="177" r="1.6" fill="#fef3c7"/>
                <circle cx="192" cy="173" r="1.6" fill="#fef3c7"/>
                <circle cx="220" cy="150" r="1.6" fill="#fef3c7"/>
                <circle cx="182" cy="87" r="1.6" fill="#fef3c7"/>
                <circle cx="240" cy="139" r="1.6" fill="#fef3c7"/>
                <circle cx="164" cy="171" r="1.6" fill="#fef3c7"/>
                <circle cx="163" cy="130" r="1.6" fill="#fef3c7"/>
                <circle cx="103" cy="202" r="1.6" fill="#fef3c7"/>
                <circle cx="124" cy="87" r="1.6" fill="#fef3c7"/>
                <circle cx="241" cy="194" r="1.6" fill="#fef3c7"/>
                <circle cx="137" cy="151" r="1.6" fill="#fef3c7"/>
                <circle cx="178" cy="177" r="1.6" fill="#fef3c7"/>
                <circle cx="129" cy="194" r="1.6" fill="#fef3c7"/>
                <circle cx="253" cy="212" r="1.6" fill="#fef3c7"/>
                <circle cx="162" cy="198" r="1.6" fill="#fef3c7"/>
                <circle cx="238" cy="156" r="1.6" fill="#fef3c7"/>
                <circle cx="116" cy="161" r="1.6" fill="#fef3c7"/>
                <circle cx="207" cy="206" r="1.6" fill="#fef3c7"/>
                <circle cx="199" cy="68" r="1.6" fill="#fef3c7"/>
                <circle cx="204" cy="103" r="1.6" fill="#fef3c7"/>
                <circle cx="242" cy="168" r="1.6" fill="#fef3c7"/>
                <circle cx="150" cy="205" r="1.6" fill="#fef3c7"/>
                <circle cx="203" cy="116" r="1.6" fill="#fef3c7"/>
                <circle cx="238" cy="205" r="1.6" fill="#fef3c7"/>
                <circle cx="248" cy="203" r="1.6" fill="#fef3c7"/>
                <circle cx="209" cy="174" r="1.6" fill="#fef3c7"/>
                <circle cx="200" cy="146" r="1.6" fill="#fef3c7"/>
                <circle cx="112" cy="176" r="1.6" fill="#fef3c7"/>
                <circle cx="182" cy="149" r="1.6" fill="#fef3c7"/>
                <circle cx="198" cy="102" r="1.6" fill="#fef3c7"/>
                <circle cx="229" cy="207" r="1.6" fill="#fef3c7"/>
                <circle cx="215" cy="81" r="1.6" fill="#fef3c7"/>
                <circle cx="184" cy="62" r="1.6" fill="#fef3c7"/>
                <circle cx="240" cy="162" r="1.6" fill="#fef3c7"/>
                <circle cx="203" cy="65" r="1.6" fill="#fef3c7"/>
                <circle cx="221" cy="67" r="1.6" fill="#fef3c7"/>
                <circle cx="178" cy="85" r="1.6" fill="#fef3c7"/>
                <circle cx="158" cy="204" r="1.6" fill="#fef3c7"/>
                <circle cx="224" cy="193" r="1.6" fill="#fef3c7"/>
                <circle cx="148" cy="124" r="1.6" fill="#fef3c7"/>
                <circle cx="200" cy="67" r="1.6" fill="#fef3c7"/>
                <circle cx="167" cy="218" r="1.6" fill="#fef3c7"/>
                <circle cx="225" cy="200" r="1.6" fill="#fef3c7"/>
                <circle cx="148" cy="173" r="1.6" fill="#fef3c7"/>
                <circle cx="231" cy="175" r="1.6" fill="#fef3c7"/>
                <circle cx="171" cy="90" r="1.6" fill="#fef3c7"/>
                <circle cx="225" cy="127" r="1.6" fill="#fef3c7"/>
                <circle cx="203" cy="197" r="1.6" fill="#fef3c7"/>
                <circle cx="152" cy="161" r="1.6" fill="#fef3c7"/>
                <circle cx="141" cy="144" r="1.6" fill="#fef3c7"/>
                <circle cx="146" cy="208" r="1.6" fill="#fef3c7"/>
                <circle cx="120" cy="183" r="1.6" fill="#fef3c7"/>
                <circle cx="113" cy="220" r="1.6" fill="#fef3c7"/>
                <circle cx="134" cy="211" r="1.6" fill="#fef3c7"/>
                <circle cx="210" cy="204" r="1.6" fill="#fef3c7"/>
                <circle cx="182" cy="80" r="1.6" fill="#fef3c7"/>
                <circle cx="155" cy="135" r="1.6" fill="#fef3c7"/>
                <circle cx="139" cy="197" r="1.6" fill="#fef3c7"/>
                <circle cx="117" cy="217" r="1.6" fill="#fef3c7"/>
                <circle cx="148" cy="153" r="1.6" fill="#fef3c7"/>
                <circle cx="209" cy="207" r="1.6" fill="#fef3c7"/>
                <circle cx="111" cy="197" r="1.6" fill="#fef3c7"/>
                <circle cx="128" cy="177" r="1.6" fill="#fef3c7"/>
                <circle cx="103" cy="185" r="1.6" fill="#fef3c7"/>
                <circle cx="128" cy="95" r="1.6" fill="#fef3c7"/>
                <circle cx="153" cy="219" r="1.6" fill="#fef3c7"/>
                <circle cx="200" cy="120" r="1.6" fill="#fef3c7"/>
                <circle cx="134" cy="215" r="1.6" fill="#fef3c7"/>
                <circle cx="258" cy="171" r="1.6" fill="#fef3c7"/>
                <circle cx="250" cy="175" r="1.6" fill="#fef3c7"/>
                <circle cx="210" cy="197" r="1.6" fill="#fef3c7"/>
                <circle cx="121" cy="139" r="1.6" fill="#fef3c7"/>
                <circle cx="190" cy="148" r="1.6" fill="#fef3c7"/>
                <circle cx="159" cy="181" r="1.6" fill="#fef3c7"/>
                <circle cx="239" cy="183" r="1.6" fill="#fef3c7"/>
                <circle cx="135" cy="100" r="1.6" fill="#fef3c7"/>
                <circle cx="194" cy="93" r="1.6" fill="#fef3c7"/>
                <circle cx="203" cy="117" r="1.6" fill="#fef3c7"/>
                <circle cx="159" cy="175" r="1.6" fill="#fef3c7"/>
                <circle cx="157" cy="219" r="1.6" fill="#fef3c7"/>
                <circle cx="130" cy="194" r="1.6" fill="#fef3c7"/>
                <circle cx="221" cy="212" r="1.6" fill="#fef3c7"/>
                <circle cx="182" cy="69" r="1.6" fill="#fef3c7"/>
                <circle cx="149" cy="177" r="1.6" fill="#fef3c7"/>
                <circle cx="164" cy="84" r="1.6" fill="#fef3c7"/>
                <circle cx="161" cy="136" r="1.6" fill="#fef3c7"/>
                <circle cx="158" cy="133" r="1.6" fill="#fef3c7"/>
                <circle cx="230" cy="179" r="1.6" fill="#fef3c7"/>
                <circle cx="168" cy="80" r="1.6" fill="#fef3c7"/>
                <circle cx="148" cy="151" r="1.6" fill="#fef3c7"/>
                <circle cx="248" cy="139" r="1.6" fill="#fef3c7"/>
                <circle cx="262" cy="146" r="1.6" fill="#fef3c7"/>
                <circle cx="128" cy="160" r="1.6" fill="#fef3c7"/>
                <circle cx="199" cy="158" r="1.6" fill="#fef3c7"/>
                <circle cx="220" cy="66" r="1.6" fill="#fef3c7"/>
                <circle cx="171" cy="190" r="1.6" fill="#fef3c7"/>
                <circle cx="129" cy="108" r="1.6" fill="#fef3c7"/>
                <circle cx="171" cy="112" r="1.6" fill="#fef3c7"/>
                <circle cx="205" cy="89" r="1.6" fill="#fef3c7"/>
                <circle cx="156" cy="170" r="1.6" fill="#fef3c7"/>
                <circle cx="189" cy="215" r="1.6" fill="#fef3c7"/>
                <circle cx="154" cy="148" r="1.6" fill="#fef3c7"/>
                <circle cx="189" cy="121" r="1.6" fill="#fef3c7"/>
                <circle cx="177" cy="81" r="1.6" fill="#fef3c7"/>
                <circle cx="246" cy="157" r="1.6" fill="#fef3c7"/>
                <circle cx="217" cy="158" r="1.6" fill="#fef3c7"/>
                <circle cx="107" cy="193" r="1.6" fill="#fef3c7"/>
                <circle cx="256" cy="188" r="1.6" fill="#fef3c7"/>
                <circle cx="200" cy="149" r="1.6" fill="#fef3c7"/>
                <circle cx="142" cy="71" r="1.6" fill="#fef3c7"/>
                <circle cx="178" cy="201" r="1.6" fill="#fef3c7"/>
                <circle cx="133" cy="138" r="1.6" fill="#fef3c7"/>
                <circle cx="145" cy="173" r="1.6" fill="#fef3c7"/>
                <circle cx="259" cy="204" r="1.6" fill="#fef3c7"/>
                <circle cx="146" cy="129" r="1.6" fill="#fef3c7"/>
                <circle cx="241" cy="197" r="1.6" fill="#fef3c7"/>
                <circle cx="110" cy="131" r="1.6" fill="#fef3c7"/>
                <circle cx="111" cy="130" r="1.6" fill="#fef3c7"/>
                <circle cx="240" cy="215" r="1.6" fill="#fef3c7"/>
                <circle cx="235" cy="94" r="1.6" fill="#fef3c7"/>
                <circle cx="252" cy="210" r="1.6" fill="#fef3c7"/>
                <circle cx="185" cy="130" r="1.6" fill="#fef3c7"/>
                <circle cx="114" cy="164" r="1.6" fill="#fef3c7"/>
                <circle cx="210" cy="163" r="1.6" fill="#fef3c7"/>
                <circle cx="184" cy="150" r="1.6" fill="#fef3c7"/>
                <circle cx="214" cy="72" r="1.6" fill="#fef3c7"/>
                <circle cx="171" cy="84" r="1.6" fill="#fef3c7"/>
                <circle cx="115" cy="184" r="1.6" fill="#fef3c7"/>
                <circle cx="152" cy="116" r="1.6" fill="#fef3c7"/>
                <circle cx="145" cy="156" r="1.6" fill="#fef3c7"/>
                <circle cx="118" cy="165" r="1.6" fill="#fef3c7"/>
                <circle cx="110" cy="215" r="1.6" fill="#fef3c7"/>
                <circle cx="124" cy="185" r="1.6" fill="#fef3c7"/>
                <circle cx="190" cy="130" r="1.6" fill="#fef3c7"/>
                <circle cx="149" cy="119" r="1.6" fill="#fef3c7"/>
                <circle cx="225" cy="146" r="1.6" fill="#fef3c7"/>
                <circle cx="188" cy="102" r="1.6" fill="#fef3c7"/>
                <circle cx="203" cy="89" r="1.6" fill="#fef3c7"/>
                <circle cx="179" cy="166" r="1.6" fill="#fef3c7"/>
                <circle cx="189" cy="155" r="1.6" fill="#fef3c7"/>
                <circle cx="194" cy="93" r="1.6" fill="#fef3c7"/>
                <circle cx="259" cy="171" r="1.6" fill="#fef3c7"/>
                <circle cx="220" cy="215" r="1.6" fill="#fef3c7"/>
                <circle cx="174" cy="115" r="1.6" fill="#fef3c7"/>
                <circle cx="149" cy="113" r="1.6" fill="#fef3c7"/>
                <circle cx="148" cy="113" r="1.6" fill="#fef3c7"/>
                <circle cx="133" cy="139" r="1.6" fill="#fef3c7"/>
                <circle cx="147" cy="121" r="1.6" fill="#fef3c7"/>
                <circle cx="209" cy="112" r="1.6" fill="#fef3c7"/>
                <circle cx="243" cy="190" r="1.6" fill="#fef3c7"/>
                <circle cx="153" cy="196" r="1.6" fill="#fef3c7"/>
                <circle cx="191" cy="98" r="1.6" fill="#fef3c7"/>
                <circle cx="139" cy="217" r="1.6" fill="#fef3c7"/>
                <circle cx="164" cy="101" r="1.6" fill="#fef3c7"/>
                <circle cx="172" cy="179" r="1.6" fill="#fef3c7"/>
                <circle cx="147" cy="76" r="1.6" fill="#fef3c7"/>
                <circle cx="222" cy="151" r="1.6" fill="#fef3c7"/>
                <circle cx="157" cy="171" r="1.6" fill="#fef3c7"/>
                <circle cx="226" cy="154" r="1.6" fill="#fef3c7"/>
                <circle cx="180" cy="212" r="1.6" fill="#fef3c7"/>
                <circle cx="171" cy="179" r="1.6" fill="#fef3c7"/>
                <circle cx="164" cy="76" r="1.6" fill="#fef3c7"/>
                <circle cx="163" cy="96" r="1.6" fill="#fef3c7"/>
                <circle cx="119" cy="135" r="1.6" fill="#fef3c7"/>
                <circle cx="222" cy="183" r="1.6" fill="#fef3c7"/>
                <circle cx="210" cy="204" r="1.6" fill="#fef3c7"/>
                <circle cx="165" cy="208" r="1.6" fill="#fef3c7"/>
                <circle cx="115" cy="209" r="1.6" fill="#fef3c7"/>
                <circle cx="246" cy="219" r="1.6" fill="#fef3c7"/>
                <circle cx="238" cy="176" r="1.6" fill="#fef3c7"/>
                <circle cx="171" cy="177" r="1.6" fill="#fef3c7"/>
                <circle cx="246" cy="154" r="1.6" fill="#fef3c7"/>
                <circle cx="202" cy="210" r="1.6" fill="#fef3c7"/>
                <circle cx="146" cy="116" r="1.6" fill="#fef3c7"/>
                <circle cx="104" cy="202" r="1.6" fill="#fef3c7"/>
                <text x="192" y="268" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Surface: MOIST</text>
                <text x="192" y="290" fill="#f8fafc" font-size="12.5" text-anchor="middle">Thin even coat over the whole surface</text>
                <text x="192" y="310" fill="#f8fafc" font-size="12.5" text-anchor="middle">Shake off the excess</text>
                <text x="192" y="334" fill="#cbd5e1" font-size="12" text-anchor="middle">Acts sooner, cleaner; weaker, shorter</text>
            </g>
            <text x="410" y="414" fill="#fda4af" font-size="13" text-anchor="middle" font-weight="700">Least effective amount. Remove daily. Never for a poorly fitting denture.</text>
        </svg>'''

    elif "cd_ch14_loose_denture" in ch_id:
        return '''<svg viewBox="0 0 820 476" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="476" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">THE LOOSE DENTURE: CAUSES (TPR p851-869; TP2 p243-244)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="208" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BORDER TOO SHORT OR TOO LONG</text>
            <path d="M96 50 L104 150 Q112 184 134 172 L250 172 Q272 184 280 150 L288 50" fill="none" stroke="#fb7185" stroke-width="4"/>
            <path d="M136.0 168.0 L138.8 158.3 L141.6 149.2 L144.4 140.9 L147.2 133.2 L150.0 126.1 L152.8 119.7 L155.6 113.9 L158.4 108.7 L161.2 104.0 L164.0 99.9 L166.8 96.4 L169.6 93.3 L172.4 90.8 L175.2 88.7 L178.0 87.0 L180.8 85.8 L183.6 84.9 L186.4 84.3 L189.2 84.1 L192.0 84.0 L194.8 84.1 L197.6 84.3 L200.4 84.9 L203.2 85.8 L206.0 87.0 L208.8 88.7 L211.6 90.8 L214.4 93.3 L217.2 96.4 L220.0 99.9 L222.8 104.0 L225.6 108.7 L228.4 113.9 L231.2 119.7 L234.0 126.1 L236.8 133.2 L239.6 140.9 L242.4 149.2 L245.2 158.3 L248.0 168.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M143.5 131.7 L147.6 121.5 L151.8 112.6 L156.0 104.9 L160.2 98.3 L164.6 92.8 L169.0 88.4 L173.5 85.0 L178.2 82.5 L182.9 80.9 L187.5 80.2 L192.0 80.0 L196.4 80.2 L201.1 80.9 L205.8 82.5 L210.4 84.9 L215.0 88.4 L219.4 92.8 L223.7 98.2 L228.0 104.8 L232.2 112.5 L236.4 121.4 L240.5 131.6 L244.6 143.2 L248.7 156.1 L252.8 170.5 L256.9 186.3 L270.5 183.0 L266.3 166.8 L262.1 152.1 L257.9 138.7 L253.6 126.7 L249.2 115.8 L244.7 106.2 L240.0 97.6 L235.1 90.1 L229.9 83.5 L224.2 77.8 L217.9 73.1 L211.2 69.6 L204.3 67.3 L197.7 66.2 L192.0 66.0 L186.3 66.2 L179.6 67.3 L172.7 69.6 L166.0 73.2 L159.8 77.9 L154.1 83.5 L148.8 90.2 L143.9 97.7 L139.3 106.3 L134.8 116.0 L130.4 126.8 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="180.0" y="42" width="24" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M70 96 L128 122 M122.6 114.8 L128 122 L119.0 122.7" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M330 132 L276 170 M284.9 169.0 L276 170 L280.0 161.9" fill="none" stroke="#fda4af" stroke-width="2.5"/>
            <text x="8" y="60" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Short border</text>
            <text x="8" y="77" fill="#f8fafc" font-size="12" text-anchor="start">no seal</text>
            <text x="300" y="96" fill="#fda4af" font-size="12" text-anchor="start" font-weight="700">Long border</text>
            <text x="300" y="113" fill="#f8fafc" font-size="12" text-anchor="start">displaced</text>
            <text x="192" y="198" fill="#cbd5e1" font-size="12" text-anchor="middle">Add compound and resin on one side; trim the other</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="208" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">AIR BENEATH THE IMPRESSION SURFACE</text>
            <path d="M124.0 172.0 L126.8 163.2 L129.6 155.0 L132.4 147.5 L135.2 140.5 L138.0 134.1 L140.8 128.3 L143.6 123.0 L146.4 118.3 L149.2 114.1 L152.0 110.4 L154.8 107.2 L157.6 104.4 L160.4 102.1 L163.2 100.2 L166.0 98.7 L168.8 97.6 L171.6 96.8 L174.4 96.3 L177.2 96.1 L180.0 96.0 L182.8 96.1 L185.6 96.3 L188.4 96.8 L191.2 97.6 L194.0 98.7 L196.8 100.2 L199.6 102.1 L202.4 104.4 L205.2 107.2 L208.0 110.4 L210.8 114.1 L213.6 118.3 L216.4 123.0 L219.2 128.3 L222.0 134.1 L224.8 140.5 L227.6 147.5 L230.4 155.0 L233.2 163.2 L236.0 172.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M120.0 174.8 L124.4 160.8 L128.9 148.3 L133.3 137.3 L137.8 127.6 L142.3 119.3 L146.8 112.3 L151.4 106.5 L156.1 101.8 L160.8 98.2 L165.6 95.6 L170.5 94.0 L175.3 93.2 L180.0 93.0 L184.7 93.2 L189.5 94.0 L194.4 95.6 L199.2 98.2 L203.9 101.8 L208.6 106.5 L213.2 112.3 L217.7 119.3 L222.2 127.6 L226.7 137.3 L231.1 148.3 L235.6 160.8 L240.0 174.8 L258.2 169.4 L253.6 154.8 L248.9 141.6 L244.1 129.8 L239.2 119.1 L234.1 109.7 L228.7 101.3 L222.9 93.9 L216.5 87.5 L209.5 82.2 L201.9 78.1 L194.0 75.5 L186.4 74.3 L180.0 74.0 L173.6 74.3 L166.0 75.5 L158.1 78.1 L150.5 82.2 L143.5 87.5 L137.1 93.9 L131.3 101.3 L125.9 109.7 L120.8 119.1 L115.9 129.8 L111.1 141.6 L106.4 154.8 L101.8 169.4 Z" fill="#38bdf8" fill-opacity="0.45" stroke="none" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M119.0 174.6 L123.5 160.5 L127.9 148.0 L132.4 136.9 L136.9 127.2 L139.1 117.5 L140.8 108.1 L143.6 99.6 L147.5 92.1 L152.8 85.7 L159.3 80.8 L166.5 77.6 L173.8 76.3 L180.0 76.5 L186.1 77.8 L192.8 80.5 L198.9 84.9 L203.9 90.8 L207.5 97.8 L209.6 105.6 L214.0 111.7 L218.6 118.8 L223.1 127.2 L227.6 136.9 L232.1 148.0 L236.5 160.5 L241.0 174.6 L269.7 166.0 L265.0 151.0 L260.1 137.4 L255.2 125.0 L250.0 113.8 L244.4 103.6 L238.5 94.3 L231.9 86.0 L224.4 78.5 L216.0 72.1 L206.6 67.1 L196.8 63.9 L187.5 62.3 L180.0 62.0 L172.5 62.3 L163.2 63.9 L153.4 67.1 L144.0 72.1 L135.6 78.5 L128.1 86.0 L121.5 94.3 L115.6 103.6 L110.0 113.8 L104.8 125.0 L99.9 137.4 L95.0 151.0 L90.3 166.0 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="168.0" y="38" width="24" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M234 120 L254 166 M254.8 157.0 L254 166 L246.9 160.5" fill="none" stroke="#38bdf8" stroke-width="2.5"/>
            <text x="20" y="60" fill="#38bdf8" font-size="12.5" text-anchor="start" font-weight="700">Trapped air</text>
            <text x="20" y="78" fill="#f8fafc" font-size="12" text-anchor="start">expands as the</text>
            <text x="20" y="94" fill="#f8fafc" font-size="12" text-anchor="start">denture lifts</text>
            <path d="M100 98 L150 92 M141.6 88.7 L150 92 L142.7 97.2" fill="none" stroke="#38bdf8" stroke-width="2.5"/>
            <text x="284" y="134" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Air reaches</text>
            <text x="284" y="151" fill="#f8fafc" font-size="12" text-anchor="start">the border:</text>
            <text x="284" y="168" fill="#f8fafc" font-size="12" text-anchor="start">seal breaks</text>
            <text x="192" y="198" fill="#cbd5e1" font-size="12" text-anchor="middle">Causes: poor fit, undercut, too much relief</text>
            </g>
            <g transform="translate(20, 264)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">NEUTRAL ZONE (CORONAL)</text>
            <ellipse cx="192" cy="104" rx="56" ry="44" fill="#fb7185" fill-opacity=".8"/>
            <text x="192" y="109" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">Tongue</text>
            <path d="M76.0 168.0 L77.2 162.7 L78.4 157.7 L79.6 153.1 L80.8 148.9 L82.0 145.1 L83.2 141.5 L84.4 138.4 L85.6 135.5 L86.8 133.0 L88.0 130.7 L89.2 128.8 L90.4 127.1 L91.6 125.7 L92.8 124.6 L94.0 123.7 L95.2 123.0 L96.4 122.5 L97.6 122.2 L98.8 122.0 L100.0 122.0 L101.2 122.0 L102.4 122.2 L103.6 122.5 L104.8 123.0 L106.0 123.7 L107.2 124.6 L108.4 125.7 L109.6 127.1 L110.8 128.8 L112.0 130.7 L113.2 133.0 L114.4 135.5 L115.6 138.4 L116.8 141.5 L118.0 145.1 L119.2 148.9 L120.4 153.1 L121.6 157.7 L122.8 162.7 L124.0 168.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M72.6 169.6 L74.5 161.1 L76.4 153.5 L78.3 146.8 L80.2 141.0 L82.2 135.9 L84.1 131.6 L86.2 128.0 L88.2 125.0 L90.5 122.6 L92.8 120.9 L95.3 119.7 L97.7 119.1 L100.0 119.0 L102.3 119.1 L104.7 119.7 L107.2 120.9 L109.5 122.6 L111.8 125.0 L113.8 128.0 L115.9 131.6 L117.8 135.9 L119.8 141.0 L121.7 146.8 L123.6 153.5 L125.5 161.1 L127.4 169.6 L136.2 167.8 L134.3 159.0 L132.3 151.2 L130.3 144.2 L128.3 138.0 L126.1 132.4 L123.9 127.5 L121.5 123.2 L118.8 119.3 L115.6 116.0 L111.9 113.2 L107.7 111.2 L103.4 110.2 L100.0 110.0 L96.6 110.2 L92.3 111.2 L88.1 113.2 L84.4 116.0 L81.2 119.3 L78.5 123.2 L76.1 127.5 L73.9 132.4 L71.7 138.0 L69.7 144.2 L67.7 151.2 L65.7 159.0 L63.8 167.8 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="90.0" y="88" width="20" height="24" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M260.0 168.0 L261.2 162.7 L262.4 157.7 L263.6 153.1 L264.8 148.9 L266.0 145.1 L267.2 141.5 L268.4 138.4 L269.6 135.5 L270.8 133.0 L272.0 130.7 L273.2 128.8 L274.4 127.1 L275.6 125.7 L276.8 124.6 L278.0 123.7 L279.2 123.0 L280.4 122.5 L281.6 122.2 L282.8 122.0 L284.0 122.0 L285.2 122.0 L286.4 122.2 L287.6 122.5 L288.8 123.0 L290.0 123.7 L291.2 124.6 L292.4 125.7 L293.6 127.1 L294.8 128.8 L296.0 130.7 L297.2 133.0 L298.4 135.5 L299.6 138.4 L300.8 141.5 L302.0 145.1 L303.2 148.9 L304.4 153.1 L305.6 157.7 L306.8 162.7 L308.0 168.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M256.6 169.6 L258.5 161.1 L260.4 153.5 L262.3 146.8 L264.2 141.0 L266.2 135.9 L268.1 131.6 L270.2 128.0 L272.2 125.0 L274.5 122.6 L276.8 120.9 L279.3 119.7 L281.7 119.1 L284.0 119.0 L286.3 119.1 L288.7 119.7 L291.2 120.9 L293.5 122.6 L295.8 125.0 L297.8 128.0 L299.9 131.6 L301.8 135.9 L303.8 141.0 L305.7 146.8 L307.6 153.5 L309.5 161.1 L311.4 169.6 L320.2 167.8 L318.3 159.0 L316.3 151.2 L314.3 144.2 L312.3 138.0 L310.1 132.4 L307.9 127.5 L305.5 123.2 L302.8 119.3 L299.6 116.0 L295.9 113.2 L291.7 111.2 L287.4 110.2 L284.0 110.0 L280.6 110.2 L276.3 111.2 L272.1 113.2 L268.4 116.0 L265.2 119.3 L262.5 123.2 L260.1 127.5 L257.9 132.4 L255.7 138.0 L253.7 144.2 L251.7 151.2 L249.7 159.0 L247.8 167.8 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="274.0" y="88" width="20" height="24" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M50 48 Q72 104 50 176 L30 176 Q50 104 30 48 Z" fill="#fdba74" fill-opacity=".85"/>
            <path d="M334 48 Q312 104 334 176 L354 176 Q334 104 354 48 Z" fill="#fdba74" fill-opacity=".85"/>
            <path d="M60 72 L84 92 M80.7 83.6 L84 92 L75.2 90.3" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M144 72 L118 92 M126.9 90.6 L118 92 L121.6 83.8" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M324 72 L300 92 M308.8 90.3 L300 92 L303.3 83.6" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M240 72 L266 92 M262.4 83.8 L266 92 L257.1 90.6" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <text x="20" y="44" fill="#fdba74" font-size="12" text-anchor="start" font-weight="700">Cheek</text>
            <text x="330" y="44" fill="#fdba74" font-size="12" text-anchor="start" font-weight="700">Cheek</text>
            <text x="192" y="196" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Muscle doubles the physical retention</text>
            </g>
            <g transform="translate(416, 264)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHAT THE PATIENT SAYS</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Loose on talking</text>
            <text x="150" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Posterior seal overextended</text>
            <text x="14" y="74" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Loose on eating</text>
            <text x="150" y="74" fill="#f8fafc" font-size="12" text-anchor="start">Seal too shallow; occlusion</text>
            <text x="14" y="96" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Bubbles behind</text>
            <text x="150" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Seal not deep enough</text>
            <text x="14" y="118" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Dry mouth</text>
            <text x="150" y="118" fill="#f8fafc" font-size="12" text-anchor="start">Saliva substitute, pilocarpine</text>
            <text x="14" y="140" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Was good before</text>
            <text x="150" y="140" fill="#f8fafc" font-size="12" text-anchor="start">Ridge resorbed: reline</text>
            <text x="14" y="162" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Moves on chewing</text>
            <text x="150" y="162" fill="#f8fafc" font-size="12" text-anchor="start">Plane wrong: large tuberosity</text>
            <text x="14" y="184" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Sinks in (TP2)</text>
            <text x="150" y="184" fill="#f8fafc" font-size="12" text-anchor="start">Fibrous ridge: rebase or reline</text>
            </g>
            </svg>'''

    elif "cd_ch14_discomfort_other_complaints" in ch_id:
        return '''<svg viewBox="0 0 820 478" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="478" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DISCOMFORT &amp; OTHER COMPLAINTS (TPR p870-879)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="212" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">ULCER BESIDE THE LOWER ANTERIOR RIDGE</text>
            <path d="M152.0 180.0 L154.4 170.3 L156.8 161.2 L159.2 152.9 L161.6 145.2 L164.0 138.1 L166.4 131.7 L168.8 125.9 L171.2 120.7 L173.6 116.0 L176.0 111.9 L178.4 108.4 L180.8 105.3 L183.2 102.8 L185.6 100.7 L188.0 99.0 L190.4 97.8 L192.8 96.9 L195.2 96.3 L197.6 96.1 L200.0 96.0 L202.4 96.1 L204.8 96.3 L207.2 96.9 L209.6 97.8 L212.0 99.0 L214.4 100.7 L216.8 102.8 L219.2 105.3 L221.6 108.4 L224.0 111.9 L226.4 116.0 L228.8 120.7 L231.2 125.9 L233.6 131.7 L236.0 138.1 L238.4 145.2 L240.8 152.9 L243.2 161.2 L245.6 170.3 L248.0 180.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M147.1 183.2 L150.9 167.7 L154.7 153.9 L158.5 141.7 L162.4 131.0 L166.2 121.8 L170.1 114.0 L174.1 107.5 L178.2 102.2 L182.4 98.1 L186.8 95.1 L191.3 93.2 L195.8 92.2 L200.0 92.0 L204.2 92.2 L208.7 93.2 L213.2 95.1 L217.6 98.1 L221.8 102.2 L225.9 107.5 L229.9 114.0 L233.8 121.8 L237.6 131.0 L241.5 141.7 L245.3 153.9 L249.1 167.7 L252.9 183.2 L264.5 180.5 L260.7 164.7 L256.8 150.5 L252.8 137.9 L248.8 126.7 L244.7 116.8 L240.4 108.2 L235.8 100.7 L230.8 94.3 L225.3 88.9 L219.1 84.6 L212.3 81.7 L205.7 80.3 L200.0 80.0 L194.3 80.3 L187.7 81.7 L180.9 84.6 L174.7 88.9 L169.2 94.3 L164.2 100.7 L159.6 108.2 L155.3 116.8 L151.2 126.7 L147.2 137.9 L143.2 150.5 L139.3 164.7 L135.5 180.5 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M186 84 L190 40 Q200 32 206 42 L214 84 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <circle cx="164.5" cy="133.8" r="8" fill="#ef4444" stroke="#fef2f2" stroke-width="2"/>
            <circle cx="235.5" cy="133.8" r="8" fill="#ef4444" stroke="#fef2f2" stroke-width="2"/>
            <path d="M116 118 L150 130 M144.0 123.3 L150 130 L141.1 131.4" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M286 118 L250 130 M258.9 131.6 L250 130 L256.1 123.4" fill="none" stroke="#38bdf8" stroke-width="2.5"/>
            <text x="10" y="70" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">LABIAL</text>
            <text x="10" y="90" fill="#f8fafc" font-size="12" text-anchor="start">Too little overjet</text>
            <text x="10" y="108" fill="#f8fafc" font-size="12" text-anchor="start">Trim the labial</text>
            <text x="10" y="126" fill="#f8fafc" font-size="12" text-anchor="start">face of the</text>
            <text x="10" y="144" fill="#f8fafc" font-size="12" text-anchor="start">lower teeth</text>
            <text x="270" y="70" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">LINGUAL</text>
            <text x="270" y="90" fill="#f8fafc" font-size="12" text-anchor="start">Slide, CR to MIP</text>
            <text x="294" y="122" fill="#f8fafc" font-size="12" text-anchor="start">Selective</text>
            <text x="294" y="140" fill="#f8fafc" font-size="12" text-anchor="start">grinding</text>
            <text x="192" y="200" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Then leave the denture out for one day</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="212" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">UPPER DISTOBUCCAL FLANGE (CORONAL)</text>
            <path d="M104.0 48.0 L106.3 56.3 L108.6 64.1 L110.9 71.3 L113.2 77.9 L115.5 83.9 L117.8 89.4 L120.1 94.4 L122.4 98.9 L124.7 102.9 L127.0 106.4 L129.3 109.4 L131.6 112.0 L133.9 114.2 L136.2 116.0 L138.5 117.4 L140.8 118.5 L143.1 119.2 L145.4 119.7 L147.7 119.9 L150.0 120.0 L152.3 119.9 L154.6 119.7 L156.9 119.2 L159.2 118.5 L161.5 117.4 L163.8 116.0 L166.1 114.2 L168.4 112.0 L170.7 109.4 L173.0 106.4 L175.3 102.9 L177.6 98.9 L179.9 94.4 L182.2 89.4 L184.5 83.9 L186.8 77.9 L189.1 71.3 L191.4 64.1 L193.7 56.3 L196.0 48.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M99.2 45.5 L102.8 58.7 L106.4 70.5 L110.1 80.9 L113.7 90.0 L117.4 97.9 L121.1 104.6 L124.9 110.3 L128.8 114.9 L132.8 118.5 L137.0 121.1 L141.2 122.9 L145.5 123.8 L149.5 124.0 L153.5 123.9 L157.7 123.2 L161.9 121.7 L166.1 119.3 L170.2 115.9 L174.1 111.6 L177.9 106.2 L181.7 99.8 L185.4 92.2 L189.0 83.4 L192.6 73.3 L196.3 61.8 L199.9 49.0 L211.5 52.1 L207.8 65.3 L204.0 77.1 L200.2 87.7 L196.3 97.1 L192.3 105.4 L188.0 112.7 L183.5 119.0 L178.5 124.5 L173.0 129.1 L166.9 132.6 L160.6 134.8 L154.5 135.8 L149.4 136.0 L144.0 135.7 L137.8 134.4 L131.5 131.8 L125.5 128.0 L120.2 123.2 L115.3 117.5 L110.9 110.9 L106.7 103.3 L102.7 94.8 L98.8 85.1 L95.0 74.2 L91.3 62.0 L87.6 48.5 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M175.3 124.8 L178.3 121.9 L181.1 118.8 L183.8 115.3 L186.4 111.4 L189.0 107.3 L191.4 102.7 L193.8 97.8 L196.1 92.5 L198.4 86.8 L200.7 80.7 L202.9 74.1 L205.1 67.1 L207.3 59.6 L209.5 51.6 L213.5 51.6 L216.2 59.6 L218.7 67.1 L220.6 74.1 L221.9 80.7 L222.2 86.8 L221.5 92.5 L219.8 97.8 L216.8 102.7 L212.8 107.3 L207.6 111.4 L201.6 115.3 L194.7 118.8 L187.2 121.9 L179.3 124.8 Z" fill="#f472b6" stroke="#fbbf24" stroke-width="2"/>
            <rect x="136.0" y="132" width="28" height="28" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M246 196 L240 120 Q234 74 220 62 Q212 74 220 112 L224 196 Z" fill="#fde68a" stroke="#a16207" stroke-width="2"/>
            <text x="258" y="70" fill="#fde68a" font-size="12.5" text-anchor="start" font-weight="700">Coronoid</text>
            <text x="258" y="87" fill="#fde68a" font-size="12.5" text-anchor="start" font-weight="700">process</text>
            <text x="258" y="112" fill="#f8fafc" font-size="12" text-anchor="start">strikes the</text>
            <text x="258" y="129" fill="#f8fafc" font-size="12" text-anchor="start">flange on</text>
            <text x="258" y="146" fill="#f8fafc" font-size="12" text-anchor="start">opening</text>
            <text x="10" y="176" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Thick distobuccal</text>
            <text x="10" y="193" fill="#f8fafc" font-size="12" text-anchor="start">flange: PIP, trim</text>
            </g>
            <g transform="translate(20, 268)">
            <rect width="384" height="200" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BITING &amp; SORENESS</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Cheek, lip</text>
            <text x="132" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Small overjet; low vertical height</text>
            <text x="14" y="76" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Tongue</text>
            <text x="132" y="76" fill="#f8fafc" font-size="12" text-anchor="start">Teeth lingual to the lower ridge</text>
            <text x="14" y="100" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Throat</text>
            <text x="132" y="100" fill="#f8fafc" font-size="12" text-anchor="start">Postdam too deep</text>
            <text x="14" y="124" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Knife-edge ridge</text>
            <text x="132" y="124" fill="#f8fafc" font-size="12" text-anchor="start">Permanent soft liner</text>
            <text x="14" y="148" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Height + 2 mm</text>
            <text x="132" y="148" fill="#f8fafc" font-size="12" text-anchor="start">More than this: remake</text>
            <text x="14" y="172" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Mouth creases</text>
            <text x="132" y="172" fill="#f8fafc" font-size="12" text-anchor="start">Low lip fullness or height</text>
            </g>
            <g transform="translate(416, 268)">
            <rect width="384" height="200" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SPEECH, TASTE &amp; GAGGING</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Teeth touch in s</text>
            <text x="132" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Height raised, deep overbite</text>
            <text x="14" y="76" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Difficult s</text>
            <text x="132" y="76" fill="#f8fafc" font-size="12" text-anchor="start">Excessive overjet</text>
            <text x="14" y="100" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">p b, f v</text>
            <text x="132" y="100" fill="#f8fafc" font-size="12" text-anchor="start">Height or incisor position wrong</text>
            <text x="14" y="124" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Clatter</text>
            <text x="132" y="124" fill="#f8fafc" font-size="12" text-anchor="start">Height raised, porcelain teeth</text>
            <text x="14" y="148" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Taste</text>
            <text x="132" y="148" fill="#f8fafc" font-size="12" text-anchor="start">Thick acrylic: metal base</text>
            <text x="14" y="172" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Gagging</text>
            <text x="132" y="172" fill="#f8fafc" font-size="12" text-anchor="start">Loose, thick or long behind</text>
            </g>
            </svg>'''

    elif "cd_ch15_tissue_conditioners" in ch_id:
        return '''<svg viewBox="0 0 820 424" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="424" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">TISSUE CONDITIONERS (TPR p883-891; TP2 p244-246)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SECTION THROUGH THE RIDGE</text>
            <path d="M108.0 196.0 L111.1 186.3 L114.2 177.2 L117.3 168.9 L120.4 161.2 L123.5 154.1 L126.6 147.7 L129.7 141.9 L132.8 136.7 L135.9 132.0 L139.0 127.9 L142.1 124.4 L145.2 121.3 L148.3 118.8 L151.4 116.7 L154.5 115.0 L157.6 113.8 L160.7 112.9 L163.8 112.3 L166.9 112.1 L170.0 112.0 L173.1 112.1 L176.2 112.3 L179.3 112.9 L182.4 113.8 L185.5 115.0 L188.6 116.7 L191.7 118.8 L194.8 121.3 L197.9 124.4 L201.0 127.9 L204.1 132.0 L207.2 136.7 L210.3 141.9 L213.4 147.7 L216.5 154.1 L219.6 161.2 L222.7 168.9 L225.8 177.2 L228.9 186.3 L232.0 196.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M105.1 195.1 L109.9 180.3 L114.7 167.2 L119.6 155.5 L124.4 145.4 L129.3 136.6 L134.2 129.2 L139.2 123.1 L144.2 118.2 L149.3 114.4 L154.5 111.7 L159.8 110.0 L165.0 109.2 L170.0 109.0 L175.0 109.2 L180.2 110.0 L185.5 111.7 L190.7 114.4 L195.8 118.2 L200.8 123.1 L205.8 129.2 L210.7 136.6 L215.6 145.4 L220.4 155.5 L225.3 167.2 L230.1 180.3 L234.9 195.1 L246.3 191.6 L241.4 176.4 L236.4 162.8 L231.4 150.7 L226.3 139.9 L221.0 130.4 L215.5 122.2 L209.7 115.1 L203.6 109.1 L197.0 104.2 L190.1 100.6 L183.0 98.3 L176.1 97.2 L170.0 97.0 L163.9 97.2 L157.0 98.3 L149.9 100.6 L143.0 104.2 L136.4 109.1 L130.3 115.1 L124.5 122.2 L119.0 130.4 L113.7 139.9 L108.6 150.7 L103.6 162.8 L98.6 176.4 L93.7 191.6 Z" fill="#a7f3d0" fill-opacity="1" stroke="#10b981" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M92.4 195.8 L97.4 179.9 L102.5 165.7 L107.6 153.0 L112.8 141.7 L118.2 131.8 L123.7 123.2 L129.6 115.8 L135.8 109.6 L142.4 104.6 L149.5 100.8 L156.7 98.4 L163.8 97.3 L170.0 97.0 L176.2 97.3 L183.3 98.4 L190.5 100.8 L197.6 104.6 L204.2 109.6 L210.4 115.8 L216.3 123.2 L221.8 131.8 L227.2 141.7 L232.4 153.0 L237.5 165.7 L242.6 179.9 L247.6 195.8 L262.0 191.5 L256.8 175.2 L251.6 160.4 L246.2 147.0 L240.6 135.0 L234.8 124.2 L228.5 114.5 L221.7 105.9 L214.1 98.3 L205.7 92.0 L196.4 87.0 L186.8 83.8 L177.6 82.3 L170.0 82.0 L162.4 82.3 L153.2 83.8 L143.6 87.0 L134.3 92.0 L125.9 98.3 L118.3 105.9 L111.5 114.5 L105.2 124.2 L99.4 135.0 L93.8 147.0 L88.4 160.4 L83.2 175.2 L78.0 191.5 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="156.0" y="54" width="28" height="28" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M110 59.0 L111.2 91.0 M115.2 82.9 L111.2 91.0 L106.6 83.3" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M230 59.0 L228.8 91.0 M233.4 83.3 L228.8 91.0 L224.8 82.9" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <text x="268" y="70" fill="#f9a8d4" font-size="12" text-anchor="start" font-weight="700">Denture base</text>
            <text x="268" y="86" fill="#f8fafc" font-size="12" text-anchor="start">relieved 1 mm</text>
            <text x="268" y="118" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Conditioner</text>
            <text x="268" y="134" fill="#f8fafc" font-size="12" text-anchor="start">spreads load</text>
            <text x="268" y="166" fill="#fb7185" font-size="12" text-anchor="start" font-weight="700">Mucosa</text>
            <text x="8" y="150" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Border kept</text>
            <text x="8" y="166" fill="#f8fafc" font-size="12" text-anchor="start">vertical stop</text>
            <text x="192" y="222" fill="#cbd5e1" font-size="12" text-anchor="middle">Flows under pressure: no isolated pressure spots</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MATERIAL AND LIMITS</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Powder</text>
            <text x="120" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Poly(ethylmethacrylate)</text>
            <text x="14" y="79" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Liquid</text>
            <text x="120" y="79" fill="#f8fafc" font-size="12" text-anchor="start">Aromatic ester, ethyl alcohol</text>
            <text x="14" y="104" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Setting</text>
            <text x="120" y="104" fill="#f8fafc" font-size="12" text-anchor="start">Physical gel, no polymerization</text>
            <text x="14" y="129" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Helps</text>
            <text x="120" y="129" fill="#f8fafc" font-size="12" text-anchor="start">Abrasion, ulcer, swelling</text>
            <text x="14" y="154" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Cannot help</text>
            <text x="120" y="154" fill="#f8fafc" font-size="12" text-anchor="start">Hyperplasia, hypertrophy</text>
            <text x="14" y="179" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Ratio (TP2)</text>
            <text x="120" y="179" fill="#f8fafc" font-size="12" text-anchor="start">1.25 : 1 : 0.5 cc plasticizer</text>
            <text x="14" y="204" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Life (TP2)</text>
            <text x="120" y="204" fill="#f8fafc" font-size="12" text-anchor="start">Hard and rough in 4-8 weeks</text>
            </g>
            <g transform="translate(20, 294)">
            <rect width="780" height="116" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">PROCEDURE</text>
            <rect x="14" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="81.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Prepare</text>
            <text x="81.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">Correct bite, trim</text>
            <text x="81.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">undercuts, 1 mm</text>
            <path d="M150 70.0 L166 70.0 M158.1 65.7 L166 70.0 L158.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="168" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="235.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Pour</text>
            <text x="235.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">Creamy mix over</text>
            <text x="235.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">the whole surface</text>
            <path d="M304 70.0 L320 70.0 M312.1 65.7 L320 70.0 L312.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="322" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="389.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Seat</text>
            <text x="389.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">Dough stage, centric</text>
            <text x="389.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">5-7 min</text>
            <path d="M458 70.0 L474 70.0 M466.1 65.7 L474 70.0 L466.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="476" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="543.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Day 1</text>
            <text x="543.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">No hard food for 8 h</text>
            <text x="543.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">Review next day</text>
            <path d="M612 70.0 L628 70.0 M620.1 65.7 L628 70.0 L620.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="630" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="697.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Repeat</text>
            <text x="697.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">Every 3-4 days</text>
            <text x="697.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">until healed</text>
            </g>
            </svg>'''

    elif "cd_ch15_resilient_liners" in ch_id:
        return '''<svg viewBox="0 0 820 296" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="296" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">RESILIENT (PERMANENT SOFT) LINER (TPR p891-893)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="238" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LOWER DENTURE IN SECTION</text>
            <path d="M150.0 196.0 L151.5 185.3 L153.0 175.4 L154.5 166.3 L156.0 157.9 L157.5 150.1 L159.0 143.1 L160.5 136.7 L162.0 131.0 L163.5 125.9 L165.0 121.4 L166.5 117.5 L168.0 114.2 L169.5 111.4 L171.0 109.1 L172.5 107.3 L174.0 105.9 L175.5 105.0 L177.0 104.4 L178.5 104.1 L180.0 104.0 L181.5 104.1 L183.0 104.4 L184.5 105.0 L186.0 105.9 L187.5 107.3 L189.0 109.1 L190.5 111.4 L192.0 114.2 L193.5 117.5 L195.0 121.4 L196.5 125.9 L198.0 131.0 L199.5 136.7 L201.0 143.1 L202.5 150.1 L204.0 157.9 L205.5 166.3 L207.0 175.4 L208.5 185.3 L210.0 196.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M147.0 195.6 L149.3 179.5 L151.7 165.1 L154.0 152.4 L156.3 141.4 L158.6 131.9 L161.0 123.9 L163.4 117.3 L165.8 111.9 L168.3 107.7 L171.0 104.5 L174.0 102.4 L177.1 101.3 L180.0 101.0 L182.9 101.3 L186.0 102.4 L189.0 104.5 L191.7 107.7 L194.2 111.9 L196.6 117.3 L199.0 123.9 L201.4 131.9 L203.7 141.4 L206.0 152.4 L208.3 165.1 L210.7 179.5 L213.0 195.6 L228.8 193.4 L226.5 177.1 L224.1 162.4 L221.7 149.4 L219.3 137.9 L216.8 127.8 L214.2 119.0 L211.5 111.3 L208.4 104.6 L204.7 98.5 L200.0 92.9 L193.6 88.3 L186.1 85.6 L180.0 85.0 L173.9 85.6 L166.4 88.3 L160.0 92.9 L155.3 98.5 L151.6 104.6 L148.5 111.3 L145.8 119.0 L143.2 127.8 L140.7 137.9 L138.3 149.4 L135.9 162.4 L133.5 177.1 L131.2 193.4 Z" fill="#c4b5fd" fill-opacity="1" stroke="#8b5cf6" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M130.6 198.0 L133.0 180.8 L135.4 165.5 L137.8 151.8 L140.3 139.8 L142.8 129.3 L145.4 120.1 L148.2 112.2 L151.3 105.2 L154.9 98.9 L159.7 93.2 L166.1 88.4 L173.8 85.6 L180.0 85.0 L186.2 85.6 L193.9 88.4 L200.3 93.2 L205.1 98.9 L208.7 105.2 L211.8 112.2 L214.6 120.1 L217.2 129.3 L219.7 139.8 L222.2 151.8 L224.6 165.5 L227.0 180.8 L229.4 198.0 L248.3 195.5 L245.8 178.1 L243.4 162.4 L240.9 148.3 L238.3 135.7 L235.6 124.5 L232.7 114.4 L229.5 105.3 L225.7 96.6 L220.7 88.2 L213.5 79.6 L203.0 71.8 L190.1 67.0 L180.0 66.0 L169.9 67.0 L157.0 71.8 L146.5 79.6 L139.3 88.2 L134.3 96.6 L130.5 105.3 L127.3 114.4 L124.4 124.5 L121.7 135.7 L119.1 148.3 L116.6 162.4 L114.2 178.1 L111.7 195.5 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="166.0" y="38" width="28" height="30" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <text x="270" y="70" fill="#f9a8d4" font-size="12.5" text-anchor="start" font-weight="700">Hard base</text>
            <text x="270" y="110" fill="#c4b5fd" font-size="12.5" text-anchor="start" font-weight="700">Silicone liner</text>
            <text x="270" y="127" fill="#f8fafc" font-size="12" text-anchor="start">1.5-2 mm</text>
            <text x="270" y="160" fill="#f8fafc" font-size="12" text-anchor="start">Knife-edged</text>
            <text x="270" y="176" fill="#f8fafc" font-size="12" text-anchor="start">lower ridge</text>
            <text x="10" y="80" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Heat processed</text>
            <text x="10" y="97" fill="#f8fafc" font-size="12" text-anchor="start">to the base</text>
            <text x="10" y="150" fill="#f8fafc" font-size="12" text-anchor="start">Not in the</text>
            <text x="10" y="167" fill="#f8fafc" font-size="12" text-anchor="start">upper denture</text>
            <text x="192" y="224" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Prevents soreness; a conditioner treats it</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="238" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">KEY FACTS</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Silicone</text>
            <text x="108" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Permanent; Molloplast B</text>
            <text x="14" y="76" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Acrylic</text>
            <text x="108" y="76" fill="#f8fafc" font-size="12" text-anchor="start">Temporary; tissue conditioner</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Used for</text>
            <text x="108" y="98" fill="#f8fafc" font-size="12" text-anchor="start">6 months to 5 years</text>
            <text x="14" y="120" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Indications</text>
            <text x="108" y="120" fill="#f8fafc" font-size="12" text-anchor="start">Atrophy, bruxism, undercuts,</text>
            <text x="108" y="142" fill="#f8fafc" font-size="12" text-anchor="start">oral defects, dry mouth,</text>
            <text x="108" y="164" fill="#f8fafc" font-size="12" text-anchor="start">natural teeth opposite</text>
            <text x="14" y="186" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Limits</text>
            <text x="108" y="186" fill="#f8fafc" font-size="12" text-anchor="start">Hard to clean, trim and bond</text>
            <text x="14" y="208" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Never</text>
            <text x="108" y="208" fill="#f8fafc" font-size="12" text-anchor="start">To cover a badly made denture</text>
            </g>
            </svg>'''

    elif "cd_ch15_reline_rebase_principles" in ch_id:
        return '''<svg viewBox="0 0 820 420" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">RELINE vs REBASE (TPR p893-895; TP2 p258-261, p268)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="212" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">RELINE: ADD A LAYER</text>
            <path d="M138.0 190.0 L140.7 181.4 L143.4 173.5 L146.1 166.1 L148.8 159.3 L151.5 153.1 L154.2 147.4 L156.9 142.3 L159.6 137.7 L162.3 133.6 L165.0 130.0 L167.7 126.9 L170.4 124.2 L173.1 122.0 L175.8 120.1 L178.5 118.7 L181.2 117.6 L183.9 116.8 L186.6 116.3 L189.3 116.1 L192.0 116.0 L194.7 116.1 L197.4 116.3 L200.1 116.8 L202.8 117.6 L205.5 118.7 L208.2 120.1 L210.9 122.0 L213.6 124.2 L216.3 126.9 L219.0 130.0 L221.7 133.6 L224.4 137.7 L227.1 142.3 L229.8 147.4 L232.5 153.1 L235.2 159.3 L237.9 166.1 L240.6 173.5 L243.3 181.4 L246.0 190.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M135.1 189.1 L139.3 176.1 L143.5 164.5 L147.7 154.2 L151.9 145.3 L156.2 137.5 L160.5 131.0 L164.8 125.6 L169.3 121.2 L173.8 117.8 L178.4 115.4 L183.0 113.9 L187.6 113.2 L192.0 113.0 L196.4 113.2 L201.0 113.9 L205.6 115.4 L210.2 117.8 L214.7 121.2 L219.2 125.6 L223.5 131.0 L227.8 137.5 L232.1 145.3 L236.3 154.2 L240.5 164.5 L244.7 176.1 L248.9 189.1 L260.4 185.6 L256.0 172.2 L251.7 160.2 L247.3 149.4 L242.8 139.8 L238.1 131.4 L233.2 124.0 L228.1 117.6 L222.6 112.1 L216.6 107.7 L210.3 104.4 L203.8 102.2 L197.5 101.2 L192.0 101.0 L186.5 101.2 L180.2 102.2 L173.7 104.4 L167.4 107.7 L161.4 112.1 L155.9 117.6 L150.8 124.0 L145.9 131.4 L141.2 139.8 L136.7 149.4 L132.3 160.2 L128.0 172.2 L123.6 185.6 Z" fill="#38bdf8" fill-opacity="1" stroke="#bae6fd" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M122.5 189.3 L126.9 175.3 L131.3 162.7 L135.8 151.5 L140.4 141.5 L145.1 132.6 L150.1 124.9 L155.3 118.3 L160.9 112.6 L166.9 108.0 L173.3 104.5 L179.9 102.3 L186.4 101.2 L192.0 101.0 L197.6 101.2 L204.1 102.3 L210.7 104.5 L217.1 108.0 L223.1 112.6 L228.7 118.3 L233.9 124.9 L238.9 132.6 L243.6 141.5 L248.2 151.5 L252.7 162.7 L257.1 175.3 L261.5 189.3 L277.8 184.5 L273.2 170.0 L268.6 156.8 L263.8 144.8 L258.8 133.9 L253.5 124.1 L247.8 115.2 L241.5 107.1 L234.4 99.9 L226.4 93.7 L217.5 88.9 L208.1 85.8 L199.2 84.3 L192.0 84.0 L184.8 84.3 L175.9 85.8 L166.5 88.9 L157.6 93.7 L149.6 99.9 L142.5 107.1 L136.2 115.2 L130.5 124.1 L125.2 133.9 L120.2 144.8 L115.4 156.8 L110.8 170.0 L106.2 184.5 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="178.0" y="58" width="28" height="30" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <text x="12" y="64" fill="#f9a8d4" font-size="12" text-anchor="start" font-weight="700">Old base stays</text>
            <text x="288" y="96" fill="#38bdf8" font-size="12" text-anchor="start" font-weight="700">New layer</text>
            <text x="288" y="113" fill="#f8fafc" font-size="12" text-anchor="start">fills the gap</text>
            <text x="192" y="204" fill="#cbd5e1" font-size="12" text-anchor="middle">Minimal or moderate tissue change</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="212" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">REBASE: REPLACE THE BASE</text>
            <path d="M138.0 190.0 L140.7 181.4 L143.4 173.5 L146.1 166.1 L148.8 159.3 L151.5 153.1 L154.2 147.4 L156.9 142.3 L159.6 137.7 L162.3 133.6 L165.0 130.0 L167.7 126.9 L170.4 124.2 L173.1 122.0 L175.8 120.1 L178.5 118.7 L181.2 117.6 L183.9 116.8 L186.6 116.3 L189.3 116.1 L192.0 116.0 L194.7 116.1 L197.4 116.3 L200.1 116.8 L202.8 117.6 L205.5 118.7 L208.2 120.1 L210.9 122.0 L213.6 124.2 L216.3 126.9 L219.0 130.0 L221.7 133.6 L224.4 137.7 L227.1 142.3 L229.8 147.4 L232.5 153.1 L235.2 159.3 L237.9 166.1 L240.6 173.5 L243.3 181.4 L246.0 190.0 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M134.0 192.8 L138.3 179.1 L142.6 166.9 L146.9 156.2 L151.2 146.8 L155.5 138.7 L159.9 131.8 L164.3 126.2 L168.8 121.6 L173.4 118.1 L178.1 115.5 L182.8 114.0 L187.5 113.2 L192.0 113.0 L196.5 113.2 L201.2 114.0 L205.9 115.5 L210.6 118.1 L215.2 121.6 L219.7 126.2 L224.1 131.8 L228.5 138.7 L232.8 146.8 L237.1 156.2 L241.4 166.9 L245.7 179.1 L250.0 192.8 L277.8 184.5 L273.2 170.0 L268.6 156.8 L263.8 144.8 L258.8 133.9 L253.5 124.1 L247.8 115.2 L241.5 107.1 L234.4 99.9 L226.4 93.7 L217.5 88.9 L208.1 85.8 L199.2 84.3 L192.0 84.0 L184.8 84.3 L175.9 85.8 L166.5 88.9 L157.6 93.7 L149.6 99.9 L142.5 107.1 L136.2 115.2 L130.5 124.1 L125.2 133.9 L120.2 144.8 L115.4 156.8 L110.8 170.0 L106.2 184.5 Z" fill="#38bdf8" fill-opacity="1" stroke="#bae6fd" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M150.5 105.9 L153.3 103.3 L156.3 100.8 L159.4 98.5 L162.7 96.5 L166.1 94.7 L169.5 93.1 L173.1 91.8 L176.6 90.8 L180.0 90.0 L183.4 89.5 L186.6 89.2 L189.5 89.0 L192.0 89.0 L194.5 89.0 L197.4 89.2 L200.6 89.5 L204.0 90.0 L207.4 90.8 L210.9 91.8 L214.5 93.1 L217.9 94.7 L221.3 96.5 L224.6 98.5 L227.7 100.8 L230.7 103.3 L233.5 105.9 L237.7 101.6 L234.6 98.8 L231.4 96.1 L227.9 93.6 L224.3 91.3 L220.6 89.3 L216.7 87.6 L212.8 86.1 L208.9 85.0 L205.1 84.1 L201.3 83.5 L197.8 83.2 L194.6 83.0 L192.0 83.0 L189.4 83.0 L186.2 83.2 L182.7 83.5 L178.9 84.1 L175.1 85.0 L171.2 86.1 L167.3 87.6 L163.4 89.3 L159.7 91.3 L156.1 93.6 L152.6 96.1 L149.4 98.8 L146.3 101.6 Z" fill="#db2777" fill-opacity="1" stroke="#f9a8d4" stroke-width="1.5" stroke-linejoin="round"/>
            <rect x="178.0" y="57" width="28" height="30" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <text x="12" y="64" fill="#f9a8d4" font-size="12" text-anchor="start" font-weight="700">Old resin: 2 mm</text>
            <text x="12" y="81" fill="#f8fafc" font-size="12" text-anchor="start">at the teeth</text>
            <text x="288" y="96" fill="#38bdf8" font-size="12" text-anchor="start" font-weight="700">Entire base</text>
            <text x="288" y="113" fill="#f8fafc" font-size="12" text-anchor="start">is new</text>
            <text x="192" y="204" fill="#cbd5e1" font-size="12" text-anchor="middle">Extensive change; height changed (TP2)</text>
            </g>
            <g transform="translate(20, 268)">
            <rect width="384" height="140" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DO NOT RELINE IF</text>
            <text x="14" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Ridge excessively resorbed: new denture</text>
            <text x="14" y="74" fill="#f8fafc" font-size="12" text-anchor="start">Tissue abused, or TMJ problem untreated</text>
            <text x="14" y="98" fill="#f8fafc" font-size="12" text-anchor="start">Appearance, jaw relation or speech is poor</text>
            <text x="14" y="122" fill="#f8fafc" font-size="12" text-anchor="start">Severe bony undercuts</text>
            </g>
            <g transform="translate(416, 268)">
            <rect width="384" height="140" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MOVEMENT AFTER RESORPTION (TP2)</text>
            <text x="14" y="50" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Upper denture</text>
            <text x="130" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Up and back</text>
            <text x="14" y="74" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Lower denture</text>
            <text x="130" y="74" fill="#f8fafc" font-size="12" text-anchor="start">Down and forward</text>
            <text x="14" y="98" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Mandible</text>
            <text x="130" y="98" fill="#f8fafc" font-size="12" text-anchor="start">Up and forward</text>
            <text x="14" y="122" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Fastest</text>
            <text x="130" y="122" fill="#f8fafc" font-size="12" text-anchor="start">First 6 months</text>
            </g>
            </svg>'''

    elif "cd_ch15_reline_impression_techniques" in ch_id:
        return '''<svg viewBox="0 0 820 424" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="424" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">RELINE IMPRESSION TECHNIQUES (TPR p896-903; TP2 p261-265)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="238" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">PALATAL WINDOW</text>
            <path d="M104 206 Q86 110 126 74 Q192 28 258 74 Q298 110 280 206 Q192 190 104 206 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="2"/>
            <ellipse cx="192" cy="136" rx="38" ry="46" fill="#9d174d"/>
            <circle cx="230.0" cy="136.0" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="227.1" cy="153.6" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="218.9" cy="168.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="206.5" cy="178.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="192.0" cy="182.0" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="177.5" cy="178.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="165.1" cy="168.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="156.9" cy="153.6" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="154.0" cy="136.0" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="156.9" cy="118.4" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="165.1" cy="103.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="177.5" cy="93.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="192.0" cy="90.0" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="206.5" cy="93.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="218.9" cy="103.5" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="227.1" cy="118.4" r="3.6" fill="#0b1329" stroke="#fbbf24" stroke-width="1.5"/>
            <circle cx="116.0" cy="138.0" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="118.2" cy="120.8" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="124.7" cy="104.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="135.1" cy="90.3" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="148.8" cy="78.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="165.1" cy="70.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="182.8" cy="66.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="201.2" cy="66.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="218.9" cy="70.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="235.2" cy="78.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="248.9" cy="90.3" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="259.3" cy="104.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="265.8" cy="120.8" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="268.0" cy="138.0" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="115" cy="158" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="114" cy="178" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="269" cy="158" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="270" cy="178" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="99" cy="128" r="3.2" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
            <circle cx="285" cy="128" r="3.2" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
            <circle cx="101" cy="160" r="3.2" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
            <circle cx="283" cy="160" r="3.2" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
            <circle cx="122" cy="80" r="3.2" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
            <circle cx="262" cy="80" r="3.2" fill="#0b1329" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="8" y="56" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Holes 5-6 mm</text>
            <text x="8" y="73" fill="#f8fafc" font-size="12" text-anchor="start">apart</text>
            <text x="300" y="56" fill="#38bdf8" font-size="12" text-anchor="start" font-weight="700">Flange</text>
            <text x="300" y="73" fill="#f8fafc" font-size="12" text-anchor="start">perforations</text>
            <text x="192" y="140" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Window</text>
            <text x="192" y="226" fill="#cbd5e1" font-size="12" text-anchor="middle">Relieves hydrostatic pressure (closed mouth)</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="238" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">STATIC METHODS</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Open mouth</text>
            <text x="112" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Boucher 1973; tissue stops</text>
            <text x="112" y="77" fill="#f8fafc" font-size="12" text-anchor="start">New CR record afterwards</text>
            <text x="14" y="100" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Closed mouth</text>
            <text x="112" y="100" fill="#f8fafc" font-size="12" text-anchor="start">Closes in centric throughout</text>
            <text x="14" y="123" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">A (TP2)</text>
            <text x="112" y="123" fill="#f8fafc" font-size="12" text-anchor="start">New record guides the denture</text>
            <text x="14" y="146" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">B (TP2)</text>
            <text x="112" y="146" fill="#f8fafc" font-size="12" text-anchor="start">Iowa wax, two stages</text>
            <text x="14" y="169" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">C (TP2)</text>
            <text x="112" y="169" fill="#f8fafc" font-size="12" text-anchor="start">Perforated flanges; A with B</text>
            <text x="14" y="192" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">D (TP2)</text>
            <text x="112" y="192" fill="#f8fafc" font-size="12" text-anchor="start">Adhesive tape, molten wax</text>
            <text x="14" y="215" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Chairside</text>
            <text x="112" y="215" fill="#f8fafc" font-size="12" text-anchor="start">Heat, monomer: small area only</text>
            </g>
            <g transform="translate(20, 296)">
            <rect width="780" height="116" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FUNCTIONAL METHOD (WINKLER)</text>
            <rect x="14" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="81.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Conditioner</text>
            <text x="81.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">Centric, function</text>
            <text x="81.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">15 min or more</text>
            <path d="M150 70.0 L166 70.0 M158.1 65.7 L166 70.0 L158.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="168" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="235.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Wear</text>
            <text x="235.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">Review at 3-5 days</text>
            <text x="235.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">Correct spots</text>
            <path d="M304 70.0 L320 70.0 M312.1 65.7 L320 70.0 L312.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="322" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="389.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Renew</text>
            <text x="389.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">Until tissue is</text>
            <text x="389.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">healthy</text>
            <path d="M458 70.0 L474 70.0 M466.1 65.7 L474 70.0 L466.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="476" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="543.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Firm</text>
            <text x="543.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">At 10-14 days</text>
            <text x="543.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">(TP2)</text>
            <path d="M612 70.0 L628 70.0 M620.1 65.7 L628 70.0 L620.1 74.3" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>
            <rect x="630" y="38" width="134" height="64" rx="9" fill="#0b1329" stroke="#38bdf8" stroke-width="2"/>
            <text x="697.0" y="58" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Wash</text>
            <text x="697.0" y="76" fill="#f8fafc" font-size="12" text-anchor="middle">ZOE or light body</text>
            <text x="697.0" y="92" fill="#f8fafc" font-size="12" text-anchor="middle">Pour cast</text>
            </g>
            </svg>'''

    elif "cd_ch15_reline_laboratory" in ch_id:
        return '''<svg viewBox="0 0 820 394" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="394" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">LABORATORY METHODS FOR RELINING &amp; REBASING (TPR p903-916; TP2 p265-268)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="336" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">RELINE JIG</text>
            <rect x="70" y="52" width="244" height="18" rx="5" fill="#475569" stroke="#cbd5e1" stroke-width="1.5"/>
            <rect x="70" y="278" width="244" height="18" rx="5" fill="#475569" stroke="#cbd5e1" stroke-width="1.5"/>
            <rect x="80" y="42" width="12" height="262" rx="5" fill="#cbd5e1"/>
            <rect x="292" y="42" width="12" height="262" rx="5" fill="#cbd5e1"/>
            <path d="M128 70 H256 V136 H128 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5"/>
            <path d="M122 134 H262 V148 H122 Z" fill="#38bdf8" stroke="#bae6fd" stroke-width="1.2"/>
            <path d="M118 148 H266 V182 H118 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5"/>
            <path d="M112 200 H272 V278 H112 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
            <rect x="122.0" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="139.7" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="157.4" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="175.1" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="192.8" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="210.5" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="228.2" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="245.9" y="182" width="16" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M112 209 H272" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="4 3"/>
            <text x="192" y="108" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">Cast</text>
            <text x="192" y="170" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Denture</text>
            <text x="192" y="240" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">Plaster index</text>
            <text x="192" y="258" fill="#0b1329" font-size="12" text-anchor="middle">teeth 2 mm deep</text>
            <text x="318" y="66" fill="#f8fafc" font-size="12" text-anchor="start">Upper</text>
            <text x="318" y="82" fill="#f8fafc" font-size="12" text-anchor="start">member</text>
            <text x="318" y="292" fill="#f8fafc" font-size="12" text-anchor="start">Lower</text>
            <text x="318" y="308" fill="#f8fafc" font-size="12" text-anchor="start">member</text>
            <text x="8" y="146" fill="#38bdf8" font-size="12" text-anchor="start" font-weight="700">Impression</text>
            <text x="12" y="180" fill="#f8fafc" font-size="12" text-anchor="start">Pillars</text>
            <text x="192" y="326" fill="#cbd5e1" font-size="12" text-anchor="middle">The index keeps the teeth at a fixed distance from the cast</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="150" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THREE METHODS</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Flask</text>
            <text x="104" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Invest, warm, open, pack, clamp</text>
            <text x="14" y="74" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Articulator</text>
            <text x="104" y="74" fill="#f8fafc" font-size="12" text-anchor="start">Index on the lower member</text>
            <text x="14" y="96" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Jig</text>
            <text x="104" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Same index between two plates</text>
            <text x="14" y="118" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Hooper</text>
            <text x="104" y="118" fill="#f8fafc" font-size="12" text-anchor="start">Three pillars (TP2)</text>
            <text x="14" y="140" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Jectron</text>
            <text x="104" y="140" fill="#f8fafc" font-size="12" text-anchor="start">Two pillars (TP2)</text>
            </g>
            <g transform="translate(416, 206)">
            <rect width="384" height="176" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">REMEMBER</text>
            <text x="14" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Rebase: only the teeth and 2 mm of base stay</text>
            <text x="14" y="74" fill="#f8fafc" font-size="12" text-anchor="start">Occlusal plane parallel to the floor</text>
            <text x="14" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Cooled wax chips limit shrinkage (TP2)</text>
            <text x="14" y="118" fill="#f8fafc" font-size="12" text-anchor="start">Scrape the posterior seal in the cast (TP2)</text>
            <text x="14" y="140" fill="#f8fafc" font-size="12" text-anchor="start">Cold cure in the jig: 15 psi, 30 min (TP2)</text>
            <text x="14" y="162" fill="#f8fafc" font-size="12" text-anchor="start">Check the occlusion against the index</text>
            </g>
            </svg>'''

    elif "cd_ch15_denture_repair" in ch_id:
        return '''<svg viewBox="0 0 820 452" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="452" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DENTURE FRACTURE &amp; REPAIR (TPR p918-934)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="242" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MIDLINE FRACTURE: REPAIR JOINT</text>
            <path d="M104 212 Q86 112 126 76 Q192 30 258 76 Q298 112 280 212 Q192 194 104 212 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="2"/>
            <circle cx="116.0" cy="138.0" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="118.2" cy="120.8" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="124.7" cy="104.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="135.1" cy="90.3" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="148.8" cy="78.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="165.1" cy="70.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="182.8" cy="66.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="201.2" cy="66.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="218.9" cy="70.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="235.2" cy="78.7" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="248.9" cy="90.3" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="259.3" cy="104.5" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="265.8" cy="120.8" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="268.0" cy="138.0" r="9" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="115" cy="158" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="114" cy="178" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="269" cy="158" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <circle cx="270" cy="178" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.3"/>
            <path d="M192 58 L188 84 L196 110 L189 140 L196 168 L191 198" fill="none" stroke="#0b1329" stroke-width="3.5"/>
            <path d="M150 103 L166 108 H218 L234 103 V121 L218 116 H166 L150 121 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5"/><path d="M156 112 H228" stroke="#475569" stroke-width="2.5"/>
            <path d="M150 141 L166 146 H218 L234 141 V159 L218 154 H166 L150 159 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5"/><path d="M156 150 H228" stroke="#475569" stroke-width="2.5"/>
            <text x="8" y="56" fill="#fde68a" font-size="12" text-anchor="start" font-weight="700">Dovetails</text>
            <text x="8" y="73" fill="#f8fafc" font-size="12" text-anchor="start">across the crack</text>
            <text x="300" y="56" fill="#cbd5e1" font-size="12" text-anchor="start" font-weight="700">Wire</text>
            <text x="300" y="73" fill="#f8fafc" font-size="12" text-anchor="start">in each</text>
            <text x="192" y="230" fill="#cbd5e1" font-size="12" text-anchor="middle">Bevel outward; cold cure resin; 30 min under pressure</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="242" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHY IT BREAKS (CORONAL)</text>
            <path d="M58 40 H326 V72 Q326 96 314 100 L234 100 Q192 72 150 100 L70 100 Q58 96 58 72 Z" fill="#fde68a" stroke="#fb7185" stroke-width="4"/>
            <path d="M42 64 Q46 128 92 132 L128 128 Q156 104 192 98 Q228 104 256 128 L292 132 Q338 128 342 64 L330 64 Q330 108 304 110 L240 108 Q192 76 144 108 L80 110 Q54 108 54 64 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5"/>
            <rect x="50.0" y="124" width="24" height="30" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="310.0" y="124" width="24" height="30" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M62 196 L62 160 M57.7 167.9 L62 160 L66.3 167.9" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M322 196 L322 160 M317.7 167.9 L322 160 L326.3 167.9" fill="none" stroke="#fbbf24" stroke-width="2.5"/>
            <path d="M192 78 L187 88 L197 94 L191 104" fill="none" stroke="#fef2f2" stroke-width="3.5"/>
            <text x="192" y="128" fill="#fda4af" font-size="12.5" text-anchor="middle" font-weight="700">Crack</text>
            <text x="192" y="62" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Ridge acts as a fulcrum</text>
            <text x="192" y="170" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Teeth buccal to the ridge</text>
            <text x="192" y="188" fill="#f8fafc" font-size="12" text-anchor="middle">Force passes to the midline</text>
            <text x="192" y="226" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Prevent: wide base, balance, metal base</text>
            </g>
            <g transform="translate(20, 298)">
            <rect width="384" height="142" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CAUSES</text>
            <text x="14" y="50" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Most common</text>
            <text x="112" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Dropping the denture</text>
            <text x="14" y="71" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Fit</text>
            <text x="112" y="71" fill="#f8fafc" font-size="12" text-anchor="start">Resorption, warpage, relief</text>
            <text x="14" y="92" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Inclusions</text>
            <text x="112" y="92" fill="#f8fafc" font-size="12" text-anchor="start">Pores, dust, nylon, metal mesh</text>
            <text x="14" y="113" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Frenum</text>
            <text x="112" y="113" fill="#f8fafc" font-size="12" text-anchor="start">Deep labial notch</text>
            <text x="14" y="134" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Load</text>
            <text x="112" y="134" fill="#f8fafc" font-size="12" text-anchor="start">Bruxism, single denture</text>
            </g>
            <g transform="translate(416, 298)">
            <rect width="384" height="142" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BROKEN TOOTH</text>
            <text x="14" y="50" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Clear</text>
            <text x="92" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Grind out the old remnant</text>
            <text x="14" y="71" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Anterior</text>
            <text x="92" y="71" fill="#f8fafc" font-size="12" text-anchor="start">Plaster index with neighbours</text>
            <text x="14" y="92" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Posterior</text>
            <text x="92" y="92" fill="#f8fafc" font-size="12" text-anchor="start">Articulate the denture</text>
            <text x="14" y="113" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Resin</text>
            <text x="92" y="113" fill="#f8fafc" font-size="12" text-anchor="start">From the palatal or lingual side</text>
            <text x="14" y="134" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Cure</text>
            <text x="92" y="134" fill="#f8fafc" font-size="12" text-anchor="start">Rubber band, 30 min, pressure</text>
            </g>
            </svg>'''

    elif "cd_ch16_single_denture_occlusal_plane" in ch_id:
        return '''<svg viewBox="0 0 820 490" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="490" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">OCCLUSAL PLANE CORRECTION (TPR p941-947; TP2 p271-272)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THE PROBLEM</text>
            <path d="M30 150 H354 V186 Q192 200 30 186 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <rect x="44" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="77" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="110" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="143" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="176" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="209" y="84" width="28" height="70" rx="7" fill="#fca5a5" stroke="#64748b" stroke-width="1.5"/>
            <rect x="242" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="275" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="308" y="106" width="28" height="48" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <path d="M36 104 H348" fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="6 4"/>
            <text x="223" y="60" fill="#fda4af" font-size="12.5" text-anchor="middle" font-weight="700">Supraerupted premolar</text>
            <path d="M223 65 L223 80 M226.8 73.0 L223 80 L219.2 73.0" fill="none" stroke="#fda4af" stroke-width="2.2" />
            <text x="40" y="96" fill="#38bdf8" font-size="12" text-anchor="start" font-weight="700">Occlusal plane</text>
            <text x="192" y="220" fill="#cbd5e1" font-size="12" text-anchor="middle">Also: malposed, tipped, irregular plane, less space</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">YURKSTAS TEMPLATE</text>
            <path d="M100 196 V130 Q100 52 192 52 Q284 52 284 130 V196 H254 V132 Q254 84 192 84 Q130 84 130 132 V196 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2" />
            <text x="192" y="130" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">U-shaped</text>
            <text x="192" y="147" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">metal plate</text>
            <text x="192" y="220" fill="#cbd5e1" font-size="12" text-anchor="middle">Slightly convex lower surface finds the high cusps</text>
            </g>
            <g transform="translate(20, 294)">
            <rect width="384" height="184" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BRUCE TEMPLATE</text>
            <path d="M20 122 H170 V146 H20 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <rect x="28" y="88" width="29" height="38" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="63" y="88" width="29" height="38" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="98" y="72" width="29" height="54" rx="7" fill="#fca5a5" stroke="#64748b" stroke-width="1.5"/>
            <rect x="133" y="88" width="29" height="38" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="22" y="58" width="146" height="12" rx="4" fill="#38bdf8" stroke="#bae6fd" stroke-width="1.2"/>
            <path d="M214 122 H364 V146 H214 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <rect x="222" y="88" width="29" height="38" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="257" y="88" width="29" height="38" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="292" y="88" width="29" height="38" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="327" y="88" width="29" height="38" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="216" y="74" width="146" height="12" rx="4" fill="#38bdf8" stroke="#bae6fd" stroke-width="1.2"/>
            <path d="M178 108 L206 108 M199.0 104.2 L206 108 L199.0 111.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <text x="95" y="46" fill="#fda4af" font-size="12.5" text-anchor="middle" font-weight="700">Template rocks</text>
            <text x="289" y="46" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Template seats</text>
            <text x="192" y="172" fill="#cbd5e1" font-size="12" text-anchor="middle">Grind the natural tooth until it seats</text>
            </g>
            <g transform="translate(416, 294)">
            <rect width="384" height="184" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FOUR METHODS</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Swenson</text>
            <text x="96" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Trial arrangement, pencil marks</text>
            <text x="14" y="81" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Yurkstas</text>
            <text x="96" y="81" fill="#f8fafc" font-size="12" text-anchor="start">U-shaped metal template</text>
            <text x="14" y="108" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Bruce</text>
            <text x="96" y="108" fill="#f8fafc" font-size="12" text-anchor="start">Acrylic template, altered cast</text>
            <text x="14" y="135" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Boucher</text>
            <text x="96" y="135" fill="#f8fafc" font-size="12" text-anchor="start">Porcelain teeth grind the stone</text>
            <text x="14" y="162" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">All</text>
            <text x="96" y="162" fill="#f8fafc" font-size="12" text-anchor="start">The cast guides the natural teeth</text>
            </g>
            </svg>'''

    elif "cd_ch16_single_denture_teeth_balance" in ch_id:
        return '''<svg viewBox="0 0 820 502" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="502" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">BALANCING A SINGLE COMPLETE DENTURE (TPR p948-952)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="276" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">STANSBURY CHEW-IN (CORONAL)</text>
            <path d="M30 62 Q110 34 190 62 L182 92 Q110 74 38 92 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="2" />
            <path d="M44 90 L98 82 V160 Q84 146 74 142 Q56 146 50 166 Z" fill="#fda4af" stroke="#fb7185" stroke-width="1.5" /><path d="M176 90 L122 82 V160 Q136 146 146 142 Q164 146 170 166 Z" fill="#fda4af" stroke="#fb7185" stroke-width="1.5" />
            <path d="M98 80 H122 V160 L110 174 L98 160 Z" fill="#92400e" stroke="#fbbf24" stroke-width="1.5" />
            <path d="M58 236 V188 Q58 158 76 152 Q94 156 110 176 Q126 156 144 152 Q162 158 162 188 V236 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" />
            <text x="110" y="216" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">Lower molar</text>
            <text x="208" y="70" fill="#f9a8d4" font-size="12" text-anchor="start" font-weight="700">Record base</text>
            <text x="208" y="108" fill="#fda4af" font-size="12" text-anchor="start" font-weight="700">Carding wax</text>
            <text x="208" y="125" fill="#f8fafc" font-size="12" text-anchor="start">moulded by chewing</text>
            <text x="208" y="156" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Compound rim</text>
            <text x="208" y="173" fill="#f8fafc" font-size="12" text-anchor="start">in the central fossa</text>
            <text x="208" y="190" fill="#f8fafc" font-size="12" text-anchor="start">keeps the height</text>
            <path d="M74 256 L24 256 M31.0 259.8 L24 256 L31.0 252.2" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <path d="M146 256 L196 256 M189.0 252.2 L196 256 L189.0 259.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <text x="110" y="260" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Lateral</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="276" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">VIG'S MODIFICATION</text>
            <path d="M30 62 Q110 34 190 62 L182 92 Q110 74 38 92 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="2" />
            <path d="M44 90 L98 82 V160 Q84 146 74 142 Q56 146 50 166 Z" fill="#fda4af" stroke="#fb7185" stroke-width="1.5" /><path d="M176 90 L122 82 V160 Q136 146 146 142 Q164 146 170 166 Z" fill="#fda4af" stroke="#fb7185" stroke-width="1.5" />
            <path d="M106 80 H114 V170 L110 176 L106 170 Z" fill="#38bdf8" stroke="#bae6fd" stroke-width="1.2" />
            <path d="M58 236 V188 Q58 158 76 152 Q94 156 110 176 Q126 156 144 152 Q162 158 162 188 V236 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" />
            <text x="110" y="216" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">Lower molar</text>
            <text x="208" y="100" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Vig, 1964</text>
            <text x="208" y="120" fill="#f8fafc" font-size="12" text-anchor="start">Fin of acrylic resin</text>
            <text x="208" y="137" fill="#f8fafc" font-size="12" text-anchor="start">replaces the</text>
            <text x="208" y="154" fill="#f8fafc" font-size="12" text-anchor="start">compound rim</text>
            <text x="192" y="260" fill="#cbd5e1" font-size="12" text-anchor="middle">Needs a stable base and good muscle control</text>
            </g>
            <g transform="translate(20, 334)">
            <rect width="384" height="156" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">METHODS</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Stansbury</text>
            <text x="96" y="52" fill="#f8fafc" font-size="12" text-anchor="start">1928: first; compound and carding wax</text>
            <text x="14" y="74" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Vig</text>
            <text x="96" y="74" fill="#f8fafc" font-size="12" text-anchor="start">1964: acrylic fin</text>
            <text x="14" y="96" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Sharry</text>
            <text x="96" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Soft wax rim at raised height</text>
            <text x="14" y="118" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Rudd</text>
            <text x="96" y="118" fill="#f8fafc" font-size="12" text-anchor="start">Two bases; baseplate and counter wax</text>
            <text x="14" y="140" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Articulator</text>
            <text x="96" y="140" fill="#f8fafc" font-size="12" text-anchor="start">Most used; base unstable</text>
            </g>
            <g transform="translate(416, 334)">
            <rect width="384" height="156" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TOOTH MATERIALS</text>
            <text x="14" y="52" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Porcelain</text>
            <text x="96" y="52" fill="#f8fafc" font-size="12" text-anchor="start">Keeps height, wears natural teeth</text>
            <text x="14" y="74" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Acrylic</text>
            <text x="96" y="74" fill="#f8fafc" font-size="12" text-anchor="start">Spares teeth, loses height</text>
            <text x="14" y="96" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Gold</text>
            <text x="96" y="96" fill="#f8fafc" font-size="12" text-anchor="start">Best to oppose natural teeth</text>
            <text x="14" y="118" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Amalgam</text>
            <text x="96" y="118" fill="#f8fafc" font-size="12" text-anchor="start">Stops in acrylic (Winkler)</text>
            <text x="14" y="140" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">IPN resin</text>
            <text x="96" y="140" fill="#f8fafc" font-size="12" text-anchor="start">Good wear resistance</text>
            </g>
            </svg>'''

    elif "cd_ch16_combination_syndrome" in ch_id:
        return '''<svg viewBox="0 0 820 568" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="568" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">COMBINATION SYNDROME: KELLY, 1972 (TPR p955-960; TP2 p272-275)</text>
            <g transform="translate(20, 46)">
            <rect width="464" height="316" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="232.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FIVE FEATURES (LATERAL VIEW)</text>
            <path d="M60 86 Q80 66 130 62 Q260 52 380 62 Q430 66 440 100 Q442 136 420 140 Q396 140 386 116 Q280 96 130 104 Q92 108 76 124 Q58 112 60 86 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3" />
            <path d="M50 94 Q48 134 74 140 Q100 118 140 116 Q280 108 384 130 Q396 158 424 156 L424 168 L120 146 L56 128 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <g transform="rotate(6 100 146)"><rect x="88" y="140.0" width="30" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/></g>
            <g transform="rotate(6 142 151)"><rect x="130" y="144.5" width="30" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/></g>
            <g transform="rotate(6 184 156)"><rect x="172" y="149.0" width="30" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/></g>
            <g transform="rotate(6 226 161)"><rect x="214" y="153.5" width="30" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/></g>
            <g transform="rotate(6 268 166)"><rect x="256" y="158.0" width="30" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/></g>
            <g transform="rotate(6 310 171)"><rect x="298" y="162.5" width="30" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/></g>
            <g transform="rotate(6 352 176)"><rect x="340" y="167.0" width="30" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/></g>
            <path d="M66 256 Q64 236 84 234 L170 236 Q190 252 240 256 Q340 262 440 240 V296 Q250 312 80 296 Q66 280 66 256 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3" />
            <path d="M180 234 Q300 246 436 226 V242 Q320 260 240 256 Q196 250 180 246 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <path d="M82 238 L80 186 Q92 172 104 186 L102 238 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <path d="M110 238 L108 186 Q120 172 132 186 L130 238 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <path d="M138 238 L136 186 Q148 172 160 186 L158 238 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <rect x="200" y="212.0" width="34" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="244" y="210.5" width="34" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="288" y="209.0" width="34" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="332" y="207.5" width="34" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <rect x="376" y="206.0" width="34" height="26" rx="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
            <circle cx="250" cy="100" r="4" fill="#dc2626" stroke="none" stroke-width="1.3"/>
            <circle cx="264" cy="105" r="4" fill="#dc2626" stroke="none" stroke-width="1.3"/>
            <circle cx="278" cy="100" r="4" fill="#dc2626" stroke="none" stroke-width="1.3"/>
            <circle cx="292" cy="105" r="4" fill="#dc2626" stroke="none" stroke-width="1.3"/>
            <circle cx="306" cy="100" r="4" fill="#dc2626" stroke="none" stroke-width="1.3"/>
            <circle cx="52" cy="74" r="10" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/><text x="52" y="78.5" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">1</text>
            <circle cx="278" cy="78" r="10" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/><text x="278" y="82.5" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">2</text>
            <circle cx="446" cy="126" r="10" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/><text x="446" y="130.5" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">3</text>
            <circle cx="66" cy="212" r="10" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/><text x="66" y="216.5" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">4</text>
            <circle cx="330" cy="278" r="10" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/><text x="330" y="282.5" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">5</text>
            <path d="M184 170 L172 192 H196 Z" fill="#38bdf8" stroke="#bae6fd" stroke-width="1.2" />
            <text x="18" y="52" fill="#cbd5e1" font-size="12" text-anchor="start">Anterior</text>
            <text x="446" y="52" fill="#cbd5e1" font-size="12" text-anchor="end">Posterior</text>
            </g>
            <g transform="translate(496, 46)">
            <rect width="304" height="316" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="152.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">KEY</text>
            <text x="14" y="54" fill="#f8fafc" font-size="12" text-anchor="start">1  Anterior maxillary bone loss</text>
            <text x="14" y="80" fill="#f8fafc" font-size="12" text-anchor="start">2  Papillary hyperplasia of the palate</text>
            <text x="14" y="106" fill="#f8fafc" font-size="12" text-anchor="start">3  Enlarged tuberosity</text>
            <text x="14" y="132" fill="#f8fafc" font-size="12" text-anchor="start">4  Supraerupted lower anteriors</text>
            <text x="14" y="158" fill="#f8fafc" font-size="12" text-anchor="start">5  Bone loss under the lower base</text>
            <text x="14" y="196" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Saunders et al., 1978, added:</text>
            <text x="14" y="218" fill="#f8fafc" font-size="12" text-anchor="start">Lost height, plane discrepancy, forward</text>
            <text x="14" y="236" fill="#f8fafc" font-size="12" text-anchor="start">mandible, lost stability, epulis</text>
            <text x="14" y="254" fill="#f8fafc" font-size="12" text-anchor="start">fissuratum, periodontal problems</text>
            <text x="14" y="280" fill="#38bdf8" font-size="12" text-anchor="start" font-weight="700">Blue triangle: fulcrum, canine-premolar</text>
            <text x="14" y="301" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Plane: up in front, down behind</text>
            </g>
            <g transform="translate(20, 374)">
            <rect width="780" height="182" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">VICIOUS CYCLE</text>
            <rect x="14" y="42" width="172" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="100.0" y="64.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Lower posterior</text><text x="100.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle">bone loss</text>
            <rect x="206" y="42" width="172" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="292.0" y="64.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Anterior load rises,</text><text x="292.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle">anterior maxilla resorbs</text>
            <rect x="398" y="42" width="172" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="484.0" y="64.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Plane tilts,</text><text x="484.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle">tuberosity grows</text>
            <rect x="590" y="42" width="176" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="678.0" y="64.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Stability lost,</text><text x="678.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle">epulis fissuratum</text>
            <rect x="590" y="122" width="176" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="678.0" y="144.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Lower anteriors</text><text x="678.0" y="160.0" fill="#f8fafc" font-size="12" text-anchor="middle">supraerupt</text>
            <rect x="206" y="122" width="364" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="388.0" y="144.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Still more load on the anterior maxilla:</text><text x="388.0" y="160.0" fill="#f8fafc" font-size="12" text-anchor="middle">the cycle repeats</text>
            <path d="M187 67 L204 67 M197.0 63.2 L204 67 L197.0 70.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <path d="M379 67 L396 67 M389.0 63.2 L396 67 L389.0 70.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <path d="M571 67 L588 67 M581.0 63.2 L588 67 L581.0 70.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <path d="M678 93 L678 119 M681.8 112.0 L678 119 L674.2 112.0" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <path d="M588 147 L573 147 M580.0 150.8 L573 147 L580.0 143.2" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <path d="M292 120 L292 95 M288.2 102.0 L292 95 L295.8 102.0" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <text x="100" y="144" fill="#cbd5e1" font-size="12" text-anchor="middle">TPR and TP2 sequence 2</text>
            <text x="100" y="161" fill="#cbd5e1" font-size="12" text-anchor="middle">start here</text>
            <path d="M100 128 L100 96 M96.2 103.0 L100 96 L103.8 103.0" fill="none" stroke="#cbd5e1" stroke-width="2.2" />
            </g>
            </svg>'''

    elif "cd_ch17_immediate_principles" in ch_id:
        return '''<svg viewBox="0 0 820 534" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="534" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">IMMEDIATE DENTURES: TWO TYPES (TPR p964-967, p993; TP2 p275-278)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="158" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CONVENTIONAL IMMEDIATE DENTURE</text>
            <rect x="14.0" y="58" width="139.2" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="83.6" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Extract</text><text x="83.6" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">posterior teeth</text>
            <path d="M154.2 87 L166.2 87 M159.2 83.2 L166.2 87 L159.2 90.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="167.2" y="58" width="139.2" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="236.79999999999998" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Heal</text><text x="236.79999999999998" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">6-8 weeks</text>
            <path d="M307.4 87 L319.4 87 M312.4 83.2 L319.4 87 L312.4 90.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="320.4" y="58" width="139.2" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="390.0" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Make denture</text><text x="390.0" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">posterior try-in</text>
            <path d="M460.6 87 L472.6 87 M465.6 83.2 L472.6 87 L465.6 90.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="473.6" y="58" width="139.2" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="543.2" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Extract anteriors</text><text x="543.2" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">insert same day</text>
            <path d="M613.8 87 L625.8 87 M618.8 83.2 L625.8 87 L618.8 90.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="626.8" y="58" width="139.2" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="696.4" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Reline</text><text x="696.4" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">after healing</text>
            <text x="390" y="142" fill="#a7f3d0" font-size="12.5" text-anchor="middle">Only the anterior teeth remain. One denture at the end. Costs less.</text>
            </g>
            <g transform="translate(20, 214)">
            <rect width="780" height="158" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">INTERIM IMMEDIATE DENTURE</text>
            <rect x="14.0" y="58" width="177.5" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="102.75" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Make denture</text><text x="102.75" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">copy all teeth in resin</text>
            <path d="M192.5 87 L204.5 87 M197.5 83.2 L204.5 87 L197.5 90.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="205.5" y="58" width="177.5" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="294.25" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Extract all teeth</text><text x="294.25" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">insert same day</text>
            <path d="M384.0 87 L396.0 87 M389.0 83.2 L396.0 87 L389.0 90.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="397.0" y="58" width="177.5" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="485.75" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Heal</text><text x="485.75" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">conditioner if needed</text>
            <path d="M575.5 87 L587.5 87 M580.5 83.2 L587.5 87 L580.5 90.8" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="588.5" y="58" width="177.5" height="58" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="677.25" y="84.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">New dentures</text><text x="677.25" y="100.0" fill="#f8fafc" font-size="12" text-anchor="middle">4-6 months</text>
            <text x="390" y="142" fill="#a7f3d0" font-size="12.5" text-anchor="middle">Anterior and posterior teeth remain. Two dentures at the end. Costs more.</text>
            </g>
            <g transform="translate(20, 382)">
            <rect width="384" height="140" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">ADVANTAGES</text>
            <text x="14" y="50" fill="#f8fafc" font-size="12" text-anchor="start">No day without teeth</text>
            <text x="14" y="70" fill="#f8fafc" font-size="12" text-anchor="start">Splint: less bleeding, less pain</text>
            <text x="14" y="90" fill="#f8fafc" font-size="12" text-anchor="start">Height, muscle tone, tongue position kept</text>
            <text x="14" y="110" fill="#f8fafc" font-size="12" text-anchor="start">Less ridge resorption</text>
            <text x="14" y="130" fill="#f8fafc" font-size="12" text-anchor="start">Teeth in their natural position</text>
            </g>
            <g transform="translate(416, 382)">
            <rect width="384" height="140" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DISADVANTAGES</text>
            <text x="14" y="50" fill="#f8fafc" font-size="12" text-anchor="start">No anterior try-in</text>
            <text x="14" y="70" fill="#f8fafc" font-size="12" text-anchor="start">More visits, time and cost</text>
            <text x="14" y="90" fill="#f8fafc" font-size="12" text-anchor="start">Fast shrinkage, frequent relines</text>
            <text x="14" y="110" fill="#f8fafc" font-size="12" text-anchor="start">Records may be inaccurate</text>
            <text x="14" y="130" fill="#f8fafc" font-size="12" text-anchor="start">Avoid: poor health or surgical risk</text>
            </g>
            </svg>'''

    elif "cd_ch17_conventional_immediate_records" in ch_id:
        return '''<svg viewBox="0 0 820 712" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="712" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">CONVENTIONAL IMMEDIATE DENTURE: CAST AND TRAY (TPR p968-981)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="250" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TRIMMING THE CAST (JERBI, 1966): STEPS 1-3</text>
            <g transform="translate(40, 40)"><path d="M10 160 L14 116 L20 84 L30 62 L84 46 Q110 74 136 100 L150 106 L150 160 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" /><path d="M38 78 L78 64 L112 144 Q104 152 96 146 Z" fill="#0b1329" stroke="#94a3b8" stroke-width="1.2" fill-opacity="0.55"/><path d="M30 62 L28 34 Q22 16 34 10 Q46 10 56 34 L84 46 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><path d="M22 65 L92 43" fill="none" stroke="#ef4444" stroke-width="2.5" /></g>
            <text x="118" y="222" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">1 Cut tooth at</text>
            <text x="118" y="239" fill="#f8fafc" font-size="12" text-anchor="middle">gingival level</text>
            <g transform="translate(294, 40)"><path d="M10 160 L14 116 L20 84 L30 62 L33 72 L82 56 L84 46 Q110 74 136 100 L150 106 L150 160 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" /><path d="M38 78 L78 64 L112 144 Q104 152 96 146 Z" fill="#0b1329" stroke="#94a3b8" stroke-width="1.2" fill-opacity="0.55"/><path d="M33 72 L82 56" fill="none" stroke="#ef4444" stroke-width="3" /></g>
            <text x="372" y="222" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">2 Recess the</text>
            <text x="372" y="239" fill="#f8fafc" font-size="12" text-anchor="middle">socket 1 mm</text>
            <g transform="translate(548, 40)"><path d="M10 160 L14 116 L16 96 L36 71 L82 56 L84 46 Q110 74 136 100 L150 106 L150 160 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" /><path d="M38 78 L78 64 L112 144 Q104 152 96 146 Z" fill="#0b1329" stroke="#94a3b8" stroke-width="1.2" fill-opacity="0.55"/><path d="M16 96 L36 71" fill="none" stroke="#22c55e" stroke-width="3.5" /></g>
            <text x="626" y="222" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">3 Labial cut to</text>
            <text x="626" y="239" fill="#f8fafc" font-size="12" text-anchor="middle">incisal third</text>
            <text x="766" y="24" fill="#cbd5e1" font-size="12" text-anchor="end">Labial side is on the left</text>
            </g>
            <g transform="translate(20, 306)">
            <rect width="780" height="208" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">STEPS 4-6</text>
            <g transform="translate(40, -2)"><path d="M10 160 L14 116 L16 96 L25 84 L52 66 L82 56 L84 46 Q110 74 136 100 L150 106 L150 160 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" /><path d="M38 78 L78 64 L112 144 Q104 152 96 146 Z" fill="#0b1329" stroke="#94a3b8" stroke-width="1.2" fill-opacity="0.55"/><path d="M25 84 L52 66" fill="none" stroke="#38bdf8" stroke-width="3.5" /></g>
            <text x="118" y="180" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">4 Mid-recess to</text>
            <text x="118" y="197" fill="#f8fafc" font-size="12" text-anchor="middle">mid labial cut</text>
            <g transform="translate(294, -2)"><path d="M10 160 L14 116 L16 96 L25 84 L52 66 L80 57 Q92 56 100 66 Q118 84 136 100 L150 106 L150 160 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" /><path d="M38 78 L78 64 L112 144 Q104 152 96 146 Z" fill="#0b1329" stroke="#94a3b8" stroke-width="1.2" fill-opacity="0.55"/><path d="M80 57 Q92 56 100 66" fill="none" stroke="#c084fc" stroke-width="3.5" /></g>
            <text x="372" y="180" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">5 Round the</text>
            <text x="372" y="197" fill="#f8fafc" font-size="12" text-anchor="middle">lingual side</text>
            <g transform="translate(548, -2)"><path d="M10 160 L13 116 Q18 84 52 66 L80 57 Q92 56 100 66 Q118 84 136 100 L150 106 L150 160 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" /><path d="M38 78 L78 64 L112 144 Q104 152 96 146 Z" fill="#0b1329" stroke="#94a3b8" stroke-width="1.2" fill-opacity="0.55"/><path d="M13 116 Q18 84 52 66" fill="none" stroke="#c084fc" stroke-width="3.5" /></g>
            <text x="626" y="180" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">6 Round labial to</text>
            <text x="626" y="197" fill="#f8fafc" font-size="12" text-anchor="middle">middle third</text>
            </g>
            <g transform="translate(20, 524)">
            <rect width="384" height="176" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SINGLE IMPRESSION TRAY</text>
            <path d="M20 130 V104 Q92 84 164 104 V130 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M20 96 Q92 74 164 96 V104 Q92 84 20 104 Z" fill="#ef4444" stroke="#fecaca" stroke-width="1" />
            <path d="M14 90 Q92 62 170 90 V100 H164 V96 Q92 74 20 96 V100 H14 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="92" y="150" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Ridge: 2 mm wax</text>
            <path d="M224 130 V112 H354 V130 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M236 114 V72 Q289 44 342 72 V114 H326 V84 Q289 66 252 84 V114 Z" fill="#ef4444" stroke="#fecaca" stroke-width="1" />
            <path d="M228 116 V66 Q289 34 350 66 V116 H342 V72 Q289 44 236 72 V116 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.2" />
            <path d="M260 114 V94 Q289 72 318 94 V114 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
            <text x="289" y="150" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Teeth: 4 mm wax</text>
            <text x="192" y="166" fill="#cbd5e1" font-size="12" text-anchor="middle">Three stops. Tray 2 mm short of the vestibule</text>
            </g>
            <g transform="translate(416, 524)">
            <rect width="384" height="176" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">ANTERIOR TEETH</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Same look</text>
            <text x="96" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Cut alternate teeth, one at a time</text>
            <text x="14" y="79" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">New look</text>
            <text x="96" y="79" fill="#f8fafc" font-size="12" text-anchor="start">Make the cast edentulous</text>
            <text x="14" y="104" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Depth</text>
            <text x="96" y="104" fill="#f8fafc" font-size="12" text-anchor="start">1-2 mm labial, flush lingual</text>
            <text x="14" y="129" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Teeth</text>
            <text x="96" y="129" fill="#f8fafc" font-size="12" text-anchor="start">Acrylic: easy to trim</text>
            <text x="14" y="154" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Try-in</text>
            <text x="96" y="154" fill="#f8fafc" font-size="12" text-anchor="start">Posterior teeth only</text>
            </g>
            </svg>'''

    elif "cd_ch17_immediate_insertion_care" in ch_id:
        return '''<svg viewBox="0 0 820 438" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="438" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">INSERTION AND POSTINSERTION CARE (TPR p982-984)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="232" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SURGICAL GUIDE</text>
            <path d="M60 214 V150 Q66 96 120 90 Q160 78 200 92 Q246 100 250 150 V214 Z" fill="#fb7185" stroke="#fecdd3" stroke-width="2" />
            <path d="M84 214 V158 Q88 116 128 110 Q160 100 194 112 Q224 118 226 158 V214 Z" fill="#fde68a" stroke="#a16207" stroke-width="1.5" />
            <ellipse cx="116" cy="99" rx="26" ry="8" fill="#fef2f2" stroke="#fbbf24" stroke-width="2" transform="rotate(-14 116 99)"/>
            <path d="M44 176 V146 Q52 78 116 74 Q160 62 204 76 Q262 84 266 146 V176 H254 V150 Q250 96 202 88 Q160 74 118 86 Q62 94 56 150 V176 Z" fill="#38bdf8" stroke="#bae6fd" stroke-width="1.5" fill-opacity="0.55"/>
            <path d="M116 48 L116 70 M119.8 63.0 L116 70 L112.2 63.0" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <text x="116" y="44" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Blanched = pressure</text>
            <text x="278" y="112" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Clear acrylic</text>
            <text x="278" y="129" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">surgical guide</text>
            <text x="155" y="170" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Ridge</text>
            <text x="278" y="172" fill="#f8fafc" font-size="12" text-anchor="start">Relieve denture</text>
            <text x="278" y="189" fill="#f8fafc" font-size="12" text-anchor="start">or trim bone</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="232" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FIRST DAY</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Wear</text>
            <text x="72" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Do not remove for 24 hours</text>
            <text x="14" y="79" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Why</text>
            <text x="72" y="79" fill="#f8fafc" font-size="12" text-anchor="start">Oedema: cannot go back for days</text>
            <text x="14" y="104" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Avoid</text>
            <text x="72" y="104" fill="#f8fafc" font-size="12" text-anchor="start">Spitting, gargling, smoking</text>
            <text x="14" y="129" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700"></text>
            <text x="72" y="129" fill="#f8fafc" font-size="12" text-anchor="start">Hot liquids, alcohol</text>
            <text x="14" y="154" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Use</text>
            <text x="72" y="154" fill="#f8fafc" font-size="12" text-anchor="start">Cold packs, soft diet, cold drinks</text>
            <text x="14" y="179" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Bite</text>
            <text x="72" y="179" fill="#f8fafc" font-size="12" text-anchor="start">Gross correction only on day 1</text>
            <text x="14" y="204" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Nights</text>
            <text x="72" y="204" fill="#f8fafc" font-size="12" text-anchor="start">Wear for 1 week</text>
            </g>
            <g transform="translate(20, 290)">
            <rect width="780" height="134" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">RECALL TIMELINE</text>
            <path d="M40 66 H740" fill="none" stroke="#38bdf8" stroke-width="3" />
            <circle cx="66" cy="66" r="8" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/>
            <text x="66" y="50" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Day 0</text>
            <text x="66" y="96" fill="#f8fafc" font-size="12" text-anchor="middle">Extract</text>
            <text x="66" y="113" fill="#f8fafc" font-size="12" text-anchor="middle">and insert</text>
            <circle cx="196" cy="66" r="8" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/>
            <text x="196" y="50" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">24 hours</text>
            <text x="196" y="96" fill="#f8fafc" font-size="12" text-anchor="middle">Remove, clean,</text>
            <text x="196" y="113" fill="#f8fafc" font-size="12" text-anchor="middle">pressure spots</text>
            <circle cx="326" cy="66" r="8" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/>
            <text x="326" y="50" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">1 week</text>
            <text x="326" y="96" fill="#f8fafc" font-size="12" text-anchor="middle">Final occlusion,</text>
            <text x="326" y="113" fill="#f8fafc" font-size="12" text-anchor="middle">weekly conditioner</text>
            <circle cx="456" cy="66" r="8" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/>
            <text x="456" y="50" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">1 month</text>
            <text x="456" y="96" fill="#f8fafc" font-size="12" text-anchor="middle">Clinical</text>
            <text x="456" y="113" fill="#f8fafc" font-size="12" text-anchor="middle">remount</text>
            <circle cx="586" cy="66" r="8" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/>
            <text x="586" y="50" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">6 months</text>
            <text x="586" y="96" fill="#f8fafc" font-size="12" text-anchor="middle">Reline</text>
            <text x="586" y="113" fill="#f8fafc" font-size="12" text-anchor="middle">(functional)</text>
            <circle cx="716" cy="66" r="8" fill="#fbbf24" stroke="#0b1329" stroke-width="1.3"/>
            <text x="716" y="50" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">8-12 months</text>
            <text x="716" y="96" fill="#f8fafc" font-size="12" text-anchor="middle">Complete</text>
            <text x="716" y="113" fill="#f8fafc" font-size="12" text-anchor="middle">healing</text>
            </g>
            </svg>'''

    elif "cd_ch17_interim_immediate_denture" in ch_id:
        return '''<svg viewBox="0 0 820 442" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="442" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">INTERIM IMMEDIATE DENTURE: TWO-CAST METHOD (TPR p985-992; TP2 p275-277)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="186" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">POURING THE FIRST CAST</text>
            <path d="M24 60 H224 V170 H24 Z" fill="#0e7490" stroke="#67e8f9" stroke-width="2" />
            <path d="M44 60 H204 V112 H44 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5" />
            <rect x="54" y="108" width="26" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="82" y="108" width="26" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="110" y="108" width="26" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="138" y="108" width="26" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="166" y="108" width="26" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/>
            <text x="124" y="90" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Stone</text>
            <text x="124" y="162" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Alginate impression</text>
            <text x="236" y="88" fill="#f8fafc" font-size="12" text-anchor="start">2 Stone fills</text>
            <text x="236" y="105" fill="#f8fafc" font-size="12" text-anchor="start">the rest</text>
            <text x="236" y="130" fill="#fda4af" font-size="12" text-anchor="start" font-weight="700">1 Wax in teeth,</text>
            <text x="236" y="147" fill="#fda4af" font-size="12" text-anchor="start" font-weight="700">to the gum line</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="186" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THE TWO CASTS</text>
            <rect x="30" y="62" width="24" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="56" y="62" width="24" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="82" y="62" width="24" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="108" y="62" width="24" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/><rect x="134" y="62" width="24" height="34" rx="7" fill="#ef4444" stroke="#64748b" stroke-width="1.5"/>
            <path d="M20 94 H168 V146 H20 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5" />
            <rect x="216" y="62" width="24" height="34" rx="7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/><rect x="242" y="62" width="24" height="34" rx="7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/><rect x="268" y="62" width="24" height="34" rx="7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/><rect x="294" y="62" width="24" height="34" rx="7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/><rect x="320" y="62" width="24" height="34" rx="7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>
            <path d="M206 94 H354 V146 H206 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5" />
            <text x="94" y="124" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Wax teeth</text>
            <text x="280" y="124" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">All stone</text>
            <text x="94" y="166" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">For processing</text>
            <text x="280" y="166" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">For jaw records</text>
            </g>
            <g transform="translate(20, 244)">
            <rect width="384" height="186" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">PACKING</text>
            <path d="M24 50 H224 V176 H24 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2" />
            <path d="M44 66 H204 Q210 112 200 118 H48 Q38 112 44 66 Z" fill="#db2777" stroke="#f9a8d4" stroke-width="1.5" />
            <rect x="54" y="114" width="26" height="34" rx="7" fill="#fef3c7" stroke="#64748b" stroke-width="1.5"/><rect x="82" y="114" width="26" height="34" rx="7" fill="#fef3c7" stroke="#64748b" stroke-width="1.5"/><rect x="110" y="114" width="26" height="34" rx="7" fill="#fef3c7" stroke="#64748b" stroke-width="1.5"/><rect x="138" y="114" width="26" height="34" rx="7" fill="#fef3c7" stroke="#64748b" stroke-width="1.5"/><rect x="166" y="114" width="26" height="34" rx="7" fill="#fef3c7" stroke="#64748b" stroke-width="1.5"/>
            <text x="124" y="96" fill="#f8fafc" font-size="12.5" text-anchor="middle" font-weight="700">Pink resin</text>
            <text x="124" y="168" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Flask</text>
            <text x="236" y="90" fill="#f9a8d4" font-size="12" text-anchor="start" font-weight="700">Base: heat-cure</text>
            <text x="236" y="122" fill="#fef3c7" font-size="12" text-anchor="start" font-weight="700">Teeth: one shade</text>
            <text x="236" y="139" fill="#f8fafc" font-size="12" text-anchor="start">TPR heat-cure</text>
            <text x="236" y="156" fill="#f8fafc" font-size="12" text-anchor="start">TP2 self-cure</text>
            </g>
            <g transform="translate(416, 244)">
            <rect width="384" height="186" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">REMEMBER</text>
            <text x="14" y="56" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">For</text>
            <text x="76" y="56" fill="#f8fafc" font-size="12" text-anchor="start">Loose periodontal teeth</text>
            <text x="14" y="82" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Carve</text>
            <text x="76" y="82" fill="#f8fafc" font-size="12" text-anchor="start">Sharp gingival margins in wax</text>
            <text x="14" y="108" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Remove</text>
            <text x="76" y="108" fill="#f8fafc" font-size="12" text-anchor="start">Factory teeth from the mould</text>
            <text x="14" y="134" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Extract</text>
            <text x="76" y="134" fill="#f8fafc" font-size="12" text-anchor="start">No flap, no alveoloplasty (TP2)</text>
            <text x="14" y="160" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Later</text>
            <text x="76" y="160" fill="#f8fafc" font-size="12" text-anchor="start">New dentures at 4-6 months</text>
            </g>
            </svg>'''

    elif "rpd_ch18_definitions_types" in ch_id:
        return '''<svg viewBox="0 0 820 596" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="596" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">REMOVABLE PARTIAL DENTURES: TYPES (TPR p999-1007; TP2 p286-287)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BY MATERIAL AND RETENTION</text>
            <rect x="290" y="38" width="200" height="36" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="390.0" y="60.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Removable partial denture</text>
            <path d="M390 74 V90 M160 90 H620 M160 90 V102 M620 90 V102" fill="none" stroke="#38bdf8" stroke-width="2" />
            <rect x="70" y="102" width="180" height="44" rx="7" fill="#7c2d12" stroke="#fb923c" stroke-width="1.5"/><text x="160.0" y="121.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Acrylic</text><text x="160.0" y="137.0" fill="#f8fafc" font-size="12" text-anchor="middle">flipper, gum stripper</text>
            <rect x="530" y="102" width="180" height="44" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="620.0" y="121.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Cast</text><text x="620.0" y="137.0" fill="#f8fafc" font-size="12" text-anchor="middle">lost wax metal framework</text>
            <path d="M160 146 V160 M84 160 H236 M84 160 V170 M236 160 V170" fill="none" stroke="#fb923c" stroke-width="2" />
            <path d="M620 146 V160 M528 160 H704 M528 160 V170 M704 160 V170" fill="none" stroke="#38bdf8" stroke-width="2" />
            <rect x="14" y="170" width="140" height="44" rx="7" fill="#431407" stroke="#fb923c" stroke-width="1.5"/><text x="84.0" y="189.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">No clasps</text><text x="84.0" y="205.0" fill="#f8fafc" font-size="12" text-anchor="middle">tissue only</text>
            <rect x="166" y="170" width="140" height="44" rx="7" fill="#431407" stroke="#fb923c" stroke-width="1.5"/><text x="236.0" y="189.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">With clasps</text><text x="236.0" y="205.0" fill="#f8fafc" font-size="12" text-anchor="middle">wrought wire</text>
            <rect x="448" y="170" width="160" height="44" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="528.0" y="189.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Clasp retained</text><text x="528.0" y="205.0" fill="#f8fafc" font-size="12" text-anchor="middle">cast metal clasps</text>
            <rect x="620" y="170" width="150" height="44" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="695.0" y="189.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Attachment</text><text x="695.0" y="205.0" fill="#f8fafc" font-size="12" text-anchor="middle">prefabricated</text>
            <text x="377" y="196" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Temporary | Definitive</text>
            </g>
            <g transform="translate(20, 292)">
            <rect width="252" height="178" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TOOTH SUPPORTED</text>
            <path d="M65.3 131.1 L69.0 110.9 L74.5 93.4 L80.9 78.7 L90.1 65.8 L103.0 56.6 L117.7 52.0 L134.3 52.0 L149.0 56.6 L161.9 65.8 L171.1 78.7 L177.5 93.4 L183.0 110.9 L186.7 131.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M171.1 78.7 L177.5 93.4 L183.0 110.9" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M171.1 78.7 L177.5 93.4 L183.0 110.9" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="56.4" y="122.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="60.1" y="102.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.7" y="86.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="74.1" y="71.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="83.3" y="59.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="96.7" y="50.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="110.5" y="44.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="127.1" y="44.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="142.7" y="50.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="155.1" y="59.0" width="13.5" height="13.5" rx="4.4" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="177.8" y="122.2" width="17.8" height="17.8" rx="5.8" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/>
            <text x="126" y="160" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Tooth at each end</text>
            </g>
            <g transform="translate(284, 292)">
            <rect width="252" height="178" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DISTAL EXTENSION</text>
            <path d="M65.3 131.1 L69.0 110.9 L74.5 93.4 L80.9 78.7 L90.1 65.8 L103.0 56.6 L117.7 52.0 L134.3 52.0 L149.0 56.6 L161.9 65.8 L171.1 78.7 L177.5 93.4 L183.0 110.9 L186.7 131.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M171.1 78.7 L177.5 93.4 L183.0 110.9 L186.7 131.1" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M171.1 78.7 L177.5 93.4 L183.0 110.9 L186.7 131.1" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="56.4" y="122.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="60.1" y="102.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.7" y="86.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="74.1" y="71.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="83.3" y="59.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="96.7" y="50.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="110.5" y="44.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="127.1" y="44.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="142.7" y="50.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="155.1" y="59.0" width="13.5" height="13.5" rx="4.4" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/>
            <text x="126" y="160" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Tooth at one end, ridge at the other</text>
            </g>
            <g transform="translate(548, 292)">
            <rect width="252" height="178" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TEMPORARY RPD</text>
            <text x="14" y="60" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Interim</text>
            <text x="106" y="60" fill="#f8fafc" font-size="12" text-anchor="start">short time only</text>
            <text x="14" y="90" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Transitional</text>
            <text x="106" y="90" fill="#f8fafc" font-size="12" text-anchor="start">teeth are added</text>
            <text x="14" y="120" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Treatment</text>
            <text x="106" y="120" fill="#f8fafc" font-size="12" text-anchor="start">carries conditioner</text>
            <text x="126" y="156" fill="#fca5a5" font-size="12" text-anchor="middle" font-weight="700">Never as permanent treatment</text>
            </g>
            <g transform="translate(20, 480)">
            <rect width="780" height="104" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THREE PROPERTIES</text>
            <text x="136" y="52" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">RETENTION</text>
            <text x="136" y="72" fill="#f8fafc" font-size="12" text-anchor="middle">resists lifting away</text>
            <text x="136" y="90" fill="#cbd5e1" font-size="12" text-anchor="middle">gravity, sticky food</text>
            <text x="390" y="52" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">SUPPORT</text>
            <text x="390" y="72" fill="#f8fafc" font-size="12" text-anchor="middle">resists sinking in</text>
            <text x="390" y="90" fill="#cbd5e1" font-size="12" text-anchor="middle">biting load</text>
            <text x="644" y="52" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">STABILITY</text>
            <text x="644" y="72" fill="#f8fafc" font-size="12" text-anchor="middle">resists sideways force</text>
            <text x="644" y="90" fill="#cbd5e1" font-size="12" text-anchor="middle">horizontal, rotational</text>
            </g>
            </svg>'''

    elif "rpd_ch18_indications_contraindications" in ch_id:
        return '''<svg viewBox="0 0 820 604" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="604" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">RPD: INDICATIONS AND CONTRAINDICATIONS (TPR p1008-1012; TP2 p287-290)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="268" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">EXTRAORAL FACTORS</text>
            <text x="14" y="56" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Age</text>
            <text x="86" y="56" fill="#f8fafc" font-size="12" text-anchor="start">under 17: large pulp, short crown</text>
            <text x="14" y="84" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700"></text>
            <text x="86" y="84" fill="#f8fafc" font-size="12" text-anchor="start">old: failing health</text>
            <text x="14" y="112" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Sex</text>
            <text x="86" y="112" fill="#f8fafc" font-size="12" text-anchor="start">value placed on appearance</text>
            <text x="14" y="140" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Health</text>
            <text x="86" y="140" fill="#f8fafc" font-size="12" text-anchor="start">short, easy visits</text>
            <text x="14" y="168" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Work</text>
            <text x="86" y="168" fill="#f8fafc" font-size="12" text-anchor="start">cost; contact sports</text>
            <text x="14" y="196" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Desires</text>
            <text x="86" y="196" fill="#f8fafc" font-size="12" text-anchor="start">no cutting of sound teeth</text>
            <text x="14" y="224" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Time</text>
            <text x="86" y="224" fill="#f8fafc" font-size="12" text-anchor="start">interim denture first</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="268" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">INTRAORAL FACTORS</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Free end</text>
            <text x="104" y="54" fill="#f8fafc" font-size="12" text-anchor="start">no posterior abutment</text>
            <text x="14" y="81" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Long span</text>
            <text x="104" y="81" fill="#f8fafc" font-size="12" text-anchor="start">ridge shares the load</text>
            <text x="14" y="108" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Weak perio</text>
            <text x="104" y="108" fill="#f8fafc" font-size="12" text-anchor="start">teeth splinted, load shared</text>
            <text x="14" y="135" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Cross-arch</text>
            <text x="104" y="135" fill="#f8fafc" font-size="12" text-anchor="start">lateral stabilization</text>
            <text x="14" y="162" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Ridge loss</text>
            <text x="104" y="162" fill="#f8fafc" font-size="12" text-anchor="start">flange restores contour</text>
            <text x="14" y="189" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Extraction</text>
            <text x="104" y="189" fill="#f8fafc" font-size="12" text-anchor="start">interim, can be relined</text>
            <text x="14" y="216" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Defect</text>
            <text x="104" y="216" fill="#f8fafc" font-size="12" text-anchor="start">obturation of cleft</text>
            <text x="14" y="243" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Height</text>
            <text x="104" y="243" fill="#f8fafc" font-size="12" text-anchor="start">raised in 2-3 increments</text>
            </g>
            <g transform="translate(20, 324)">
            <rect width="384" height="160" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">ANTE'S LAW</text>
            <rect x="40" y="46" width="40" height="26" rx="7" fill="#38bdf8" stroke="#64748b" stroke-width="1.3"/><path d="M44 74 L60.0 122 L76 74 Z" fill="#bae6fd" stroke="#64748b" stroke-width="1.3"/><rect x="90" y="46" width="40" height="26" rx="7" fill="none" stroke="#64748b" stroke-width="1.3" stroke-dasharray="4 3"/><path d="M94 74 L110.0 122 L126 74 Z" fill="none" stroke="#64748b" stroke-width="1.3" stroke-dasharray="4 3"/><rect x="140" y="46" width="40" height="26" rx="7" fill="#38bdf8" stroke="#64748b" stroke-width="1.3"/><path d="M144 74 L160.0 122 L176 74 Z" fill="#bae6fd" stroke="#64748b" stroke-width="1.3"/>
            <text x="60" y="64" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">3</text>
            <text x="110" y="64" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">4</text>
            <text x="160" y="64" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">5</text>
            <text x="110" y="142" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Root area 3 + 5 is not less than 4</text>
            <text x="212" y="66" fill="#f8fafc" font-size="12" text-anchor="start">If 3 and 4 are lost:</text>
            <text x="212" y="86" fill="#f8fafc" font-size="12" text-anchor="start">use 2 and 5</text>
            <text x="212" y="106" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">too little: add tooth 1</text>
            </g>
            <g transform="translate(416, 324)">
            <rect width="384" height="160" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DE VAN, 1952</text>
            <text x="192" y="60" fill="#f8fafc" font-size="13" text-anchor="middle">Preservation of that which remains</text>
            <text x="192" y="80" fill="#f8fafc" font-size="13" text-anchor="middle">is of utmost importance,</text>
            <text x="192" y="100" fill="#f8fafc" font-size="13" text-anchor="middle">not the meticulous replacement</text>
            <text x="192" y="120" fill="#f8fafc" font-size="13" text-anchor="middle">of that which has been lost.</text>
            <text x="192" y="146" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">FPD is the first choice when all is favourable</text>
            </g>
            <g transform="translate(20, 494)">
            <rect width="780" height="98" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">AVOID AN RPD IN</text>
            <rect x="14" y="38" width="176" height="46" rx="7" fill="#450a0a" stroke="#ef4444" stroke-width="1.5"/><text x="102.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Poor dexterity</text><text x="102.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">TPR</text>
            <rect x="204" y="38" width="176" height="46" rx="7" fill="#450a0a" stroke="#ef4444" stroke-width="1.5"/><text x="292.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Epilepsy</text><text x="292.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">may swallow it (TPR)</text>
            <rect x="394" y="38" width="176" height="46" rx="7" fill="#450a0a" stroke="#ef4444" stroke-width="1.5"/><text x="482.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Poor hygiene</text><text x="482.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">TPR and TP2</text>
            <rect x="584" y="38" width="182" height="46" rx="7" fill="#450a0a" stroke="#ef4444" stroke-width="1.5"/><text x="675.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Large tongue</text><text x="675.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">pushes it out (TP2)</text>
            </g>
            </svg>'''

    elif "rpd_ch18_fabrication_steps" in ch_id:
        return '''<svg viewBox="0 0 820 664" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="664" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">FIFTEEN STEPS IN A CAST PARTIAL DENTURE (TPR p1013-1015)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="440" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FOLLOW THE ARROWS</text>
            <rect x="24" y="40" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="136.0" y="62.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">1 Examine</text><text x="136.0" y="78.0" fill="#f8fafc" font-size="12" text-anchor="middle">alginate impression</text>
            <path d="M250 65 L276 65 M269.9 61.6 L276 65 L269.9 68.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="278" y="40" width="224" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="390.0" y="62.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">2 Survey, design</text><text x="390.0" y="78.0" fill="#f8fafc" font-size="12" text-anchor="middle">diagnostic cast</text>
            <path d="M504 65 L530 65 M523.9 61.6 L530 65 L523.9 68.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="532" y="40" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="644.0" y="62.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">3 Prepare mouth</text><text x="644.0" y="78.0" fill="#f8fafc" font-size="12" text-anchor="middle">wait 6 weeks</text>
            <path d="M644 92 L644 112 M647.4 105.9 L644 112 L640.6 105.9" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="532" y="114" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="644.0" y="136.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">4 Abutments</text><text x="644.0" y="152.0" fill="#f8fafc" font-size="12" text-anchor="middle">rests, guide planes</text>
            <path d="M530 139 L504 139 M510.1 142.4 L504 139 L510.1 135.6" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="278" y="114" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="390.0" y="136.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">5 Final impression</text><text x="390.0" y="152.0" fill="#f8fafc" font-size="12" text-anchor="middle">pour master cast</text>
            <path d="M276 139 L250 139 M256.1 142.4 L250 139 L256.1 135.6" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="24" y="114" width="224" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="136.0" y="136.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">6 Survey master</text><text x="136.0" y="152.0" fill="#f8fafc" font-size="12" text-anchor="middle">relief, blockout, bead</text>
            <path d="M136 166 L136 186 M139.4 179.9 L136 186 L132.6 179.9" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="24" y="188" width="224" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="136.0" y="210.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">7 Duplicate</text><text x="136.0" y="226.0" fill="#f8fafc" font-size="12" text-anchor="middle">agar</text>
            <path d="M250 213 L276 213 M269.9 209.6 L276 213 L269.9 216.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="278" y="188" width="224" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="390.0" y="210.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">8 Refractory cast</text><text x="390.0" y="226.0" fill="#f8fafc" font-size="12" text-anchor="middle">investment</text>
            <path d="M504 213 L530 213 M523.9 209.6 L530 213 L523.9 216.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="532" y="188" width="224" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="644.0" y="210.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">9 Wax up</text><text x="644.0" y="226.0" fill="#f8fafc" font-size="12" text-anchor="middle">sprue and invest</text>
            <path d="M644 240 L644 260 M647.4 253.9 L644 260 L640.6 253.9" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="532" y="262" width="224" height="50" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="644.0" y="284.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">10 Cast</text><text x="644.0" y="300.0" fill="#f8fafc" font-size="12" text-anchor="middle">induction casting</text>
            <path d="M530 287 L504 287 M510.1 290.4 L504 287 L510.1 283.6" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="278" y="262" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="390.0" y="284.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">11 Framework try-in</text><text x="390.0" y="300.0" fill="#f8fafc" font-size="12" text-anchor="middle">fit, interference</text>
            <path d="M276 287 L250 287 M256.1 290.4 L250 287 L256.1 283.6" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="24" y="262" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="136.0" y="284.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">12 Jaw relation</text><text x="136.0" y="300.0" fill="#f8fafc" font-size="12" text-anchor="middle">articulate casts</text>
            <path d="M136 314 L136 334 M139.4 327.9 L136 334 L132.6 327.9" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="24" y="336" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="136.0" y="358.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">13 Trial denture</text><text x="136.0" y="374.0" fill="#f8fafc" font-size="12" text-anchor="middle">teeth arranged</text>
            <path d="M250 361 L276 361 M269.9 357.6 L276 361 L269.9 364.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="278" y="336" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="390.0" y="358.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">14 Insert</text><text x="390.0" y="374.0" fill="#f8fafc" font-size="12" text-anchor="middle">after processing</text>
            <path d="M504 361 L530 361 M523.9 357.6 L530 361 L523.9 364.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <rect x="532" y="336" width="224" height="50" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="644.0" y="358.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">15 Recall</text><text x="644.0" y="374.0" fill="#f8fafc" font-size="12" text-anchor="middle">maintenance</text>
            <rect x="250" y="412" width="14" height="14" rx="3" fill="#14532d" stroke="#4ade80"/><text x="272" y="424" fill="#f8fafc" font-size="12" text-anchor="start">Clinical</text><rect x="420" y="412" width="14" height="14" rx="3" fill="#0c4a6e" stroke="#38bdf8"/><text x="442" y="424" fill="#f8fafc" font-size="12" text-anchor="start">Laboratory</text>
            </g>
            <g transform="translate(20, 496)">
            <rect width="780" height="156" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THREE CASTS</text>
            <path d="M70 104 V74 Q84 54 104 60 Q130 44 156 60 Q176 54 190 74 V104 Z" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1.5" /><text x="130" y="92" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Plaster</text><text x="130" y="124" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Diagnostic cast</text><text x="130" y="142" fill="#f8fafc" font-size="12" text-anchor="middle">survey and design (TP2)</text>
            <path d="M210 84 L310 84 M303.9 80.6 L310 84 L303.9 87.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <path d="M330 104 V74 Q344 54 364 60 Q390 44 416 60 Q436 54 450 74 V104 Z" fill="#fde68a" stroke="#e2e8f0" stroke-width="1.5" /><text x="390" y="92" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Stone</text><text x="390" y="124" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Master cast</text><text x="390" y="142" fill="#f8fafc" font-size="12" text-anchor="middle">block out, fit framework (TP2)</text>
            <path d="M470 84 L570 84 M563.9 80.6 L570 84 L563.9 87.4" fill="none" stroke="#fbbf24" stroke-width="2.2" />
            <text x="520" y="74" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">agar</text>
            <path d="M590 104 V74 Q604 54 624 60 Q650 44 676 60 Q696 54 710 74 V104 Z" fill="#fda4af" stroke="#e2e8f0" stroke-width="1.5" /><text x="650" y="92" fill="#0b1329" font-size="12.5" text-anchor="middle" font-weight="700">Investment</text><text x="650" y="124" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Refractory cast</text><text x="650" y="142" fill="#f8fafc" font-size="12" text-anchor="middle">wax and cast (TPR)</text>
            </g>
            </svg>'''

    elif "rpd_ch18_component_parts_overview" in ch_id:
        return '''<svg viewBox="0 0 820 560" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="560" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">COMPONENT PARTS OF A CAST PARTIAL DENTURE (TPR p1029-1030; TP2 p310-311)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="318" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">UPPER ARCH, TOOTH-SIDE VIEW (free end on the right of the picture)</text>
            <path d="M104.6 237.4 L112.2 195.6 L123.6 159.5 L136.9 129.1 L155.9 102.5 L182.5 83.5 L212.9 74.0 L247.1 74.0 L277.5 83.5 L304.1 102.5 L323.1 129.1 L336.4 159.5 L347.8 195.6 L355.4 237.4" fill="none" stroke="#7f1d3a" stroke-width="51.3" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M336.4 159.5 L347.8 195.6 L355.4 237.4" fill="none" stroke="#fecaca" stroke-width="32.3" stroke-linecap="round" stroke-linejoin="round" /><path d="M336.4 159.5 L347.8 195.6 L355.4 237.4" fill="none" stroke="#ef4444" stroke-width="27.549999999999997" stroke-linecap="round" stroke-linejoin="round" /><rect x="86.2" y="219.0" width="36.7" height="36.7" rx="12.0" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="93.8" y="177.2" width="36.7" height="36.7" rx="12.0" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="109.6" y="145.5" width="28.0" height="28.0" rx="9.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="122.9" y="115.1" width="28.0" height="28.0" rx="9.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="141.9" y="88.5" width="28.0" height="28.0" rx="9.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="169.4" y="70.4" width="26.2" height="26.2" rx="8.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="198.0" y="59.1" width="29.7" height="29.7" rx="9.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="232.2" y="59.1" width="29.7" height="29.7" rx="9.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="264.4" y="70.4" width="26.2" height="26.2" rx="8.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="290.1" y="88.5" width="28.0" height="28.0" rx="9.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="309.1" y="115.1" width="28.0" height="28.0" rx="9.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <path d="M142 204 Q150 176 178 166 Q230 150 282 160 L300 168 Q304 190 300 214 L306 200 L330 196 L346 252 L310 256 Q318 262 316 270 Q262 252 230 254 Q180 254 134 262 L124 246 Q140 236 142 204 Z M166 206 Q166 234 178 236 Q230 226 280 236 Q286 214 278 188 Q230 172 180 188 Q168 194 166 206 Z" fill="#94a3b8" stroke="#f1f5f9" stroke-width="1.5" fill-rule="evenodd"/>
            <path d="M284 162 L308 142 L316 150 L298 174 Z" fill="#94a3b8" stroke="#f1f5f9" stroke-width="1.2" />
            <ellipse cx="320" cy="140" rx="8" ry="6" fill="#fbbf24" stroke="#0b1329"/>
            <path d="M330 146 Q344 134 336 116" fill="none" stroke="#4ade80" stroke-width="5" stroke-linecap="round" />
            <path d="M308 142 Q300 128 308 114" fill="none" stroke="#c084fc" stroke-width="5" stroke-linecap="round" />
            <path d="M126 246 L112 240 L108 252 L130 262 Z" fill="#94a3b8" stroke="#f1f5f9" stroke-width="1.2" />
            <ellipse cx="108" cy="246" rx="8" ry="6" fill="#fbbf24" stroke="#0b1329"/>
            <path d="M94 254 Q80 244 84 224" fill="none" stroke="#4ade80" stroke-width="5" stroke-linecap="round" />
            <path d="M118 236 Q128 226 124 212" fill="none" stroke="#c084fc" stroke-width="5" stroke-linecap="round" />
            <path d="M158 178 L146 128 Q152 118 162 126 L176 168 Z" fill="#fb923c" stroke="#fed7aa" stroke-width="1.2" />
            <path d="M446 52 L340 122" fill="none" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="452" y="56" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Retentive arm</text>
            <text x="452" y="72" fill="#f8fafc" font-size="12" text-anchor="start">resists dislodging force</text>
            <path d="M446 96 L322 140" fill="none" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="452" y="100" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Rest</text>
            <text x="452" y="116" fill="#f8fafc" font-size="12" text-anchor="start">load down the long axis</text>
            <path d="M446 140 L304 122" fill="none" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="452" y="144" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Reciprocal arm</text>
            <text x="452" y="160" fill="#f8fafc" font-size="12" text-anchor="start">third part of the clasp unit</text>
            <path d="M446 184 L300 162" fill="none" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="452" y="188" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Minor connector</text>
            <text x="452" y="204" fill="#f8fafc" font-size="12" text-anchor="start">links parts to the major connector</text>
            <path d="M446 228 L340 206" fill="none" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="452" y="232" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Replacement teeth, denture base</text>
            <text x="452" y="248" fill="#f8fafc" font-size="12" text-anchor="start">carry load over the ridge</text>
            <path d="M446 272 L270 246" fill="none" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="452" y="276" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Major connector</text>
            <text x="452" y="292" fill="#f8fafc" font-size="12" text-anchor="start">largest part; joins both sides</text>
            <path d="M60 70 L150 132" fill="none" stroke="#e2e8f0" stroke-width="1.2" />
            <text x="14" y="50" fill="#fdba74" font-size="12.5" text-anchor="start" font-weight="700">Indirect retainer</text>
            <text x="14" y="66" fill="#f8fafc" font-size="12" text-anchor="start">stops rotation</text>
            </g>
            <g transform="translate(20, 374)">
            <rect width="780" height="174" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TREE OF PARTS (TPR FLOWCHART 18.1)</text>
            <rect x="290" y="36" width="200" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="390.0" y="55.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Cast RPD</text>
            <path d="M390 66 V76 M136 76 H664 M136 76 V86 M390 76 V86 M664 76 V86" fill="none" stroke="#38bdf8" stroke-width="2" />
            <rect x="66" y="86" width="140" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="136.0" y="105.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Connectors</text>
            <rect x="320" y="86" width="140" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="390.0" y="105.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Retainers</text>
            <rect x="566" y="86" width="196" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="664.0" y="105.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Base and teeth</text>
            <rect x="24" y="130" width="106" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="77.0" y="149.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Major</text>
            <rect x="142" y="130" width="106" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="195.0" y="149.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Minor</text>
            <rect x="272" y="130" width="330" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="437.0" y="149.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Direct: rest, retentive, reciprocal arm</text>
            <rect x="616" y="130" width="146" height="30" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="689.0" y="149.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Indirect</text>
            <path d="M136 116 V123 M77 123 H195 M77 123 V130 M195 123 V130 M390 116 V130 M430 116 V123 H689 V130" fill="none" stroke="#38bdf8" stroke-width="2" />
            </g>
            </svg>'''

    elif "rpd_ch19_sequelae_tooth_loss" in ch_id:
        return '''<svg viewBox="0 0 820 578" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="578" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">WHAT HAPPENS AFTER ONE MOLAR IS LOST (TPR p1033-1043)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="346" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">LOWER FIRST MOLAR MISSING, NOT REPLACED</text>
            <path d="M30 40 H442 V136 H326 Q316 176 306 178 H256 Q246 176 236 136 H30 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3" />
            <g transform="matrix(1 0 0 -1 0 190.0)"><path d="M60 54 Q57 24.3 70.8 4 Q78.0 -5 85.2 4 Q99 24.3 96 54 L79.8 120 L76.2 120 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/></g>
            <g transform="matrix(1 0 0 -1 0 190.0)"><path d="M112 52 Q109 23.400000000000002 122.8 4 Q130.0 -5 137.2 4 Q151 23.400000000000002 148 52 L131.8 116 L128.2 116 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/></g>
            <g transform="matrix(1 0 0 -1 0 190.0)"><path d="M160 50 Q157 22.5 172.0 4 Q180.0 -5 188.0 4 Q203 22.5 200 50 L182.0 112 L178.0 112 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/></g>
            <g transform="matrix(1 0 0 -1 0 232.0)"><path d="M252 52 Q247 20.8 255 3 Q266.5 -6 281.0 4 Q295.5 -6 307 3 Q315 20.8 310 52 L301.88 150 L294.92 150 L281.0 86.3 L267.08 150 L260.12 150 Z" fill="#fed7aa" stroke="#64748b" stroke-width="1.6"/></g>
            <g transform="matrix(1 0 0 -1 0 190.0)"><path d="M344 50 Q339 20.0 347 3 Q358.5 -6 373.0 4 Q387.5 -6 399 3 Q407 20.0 402 50 L393.88 112 L386.92 112 L373.0 71.7 L359.08 112 L352.12 112 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/></g>
            <path d="M30 262 H232 Q246 262 256 286 Q290 296 320 284 Q330 262 344 262 H442 V330 H30 Z" fill="#fde68a" stroke="#fb7185" stroke-width="3" />
            <path d="M60 254 Q57 224.3 70.2 204 Q77.0 195 83.8 204 Q97 224.3 94 254 L78.7 312 L75.3 312 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/>
            <path d="M108 252 Q105 224.5 118.2 206 Q125.0 197 131.8 206 Q145 224.5 142 252 L126.7 308 L123.3 308 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/>
            <path d="M160 252 Q157 224.5 171.4 206 Q179.0 197 186.6 206 Q201 224.5 198 252 L180.9 308 L177.1 308 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" transform="rotate(8 179.0 252)"/>
            <path d="M350 252 Q345 220.8 353 203 Q365.0 194 380.0 204 Q395.0 194 407 203 Q415 220.8 410 252 L401.6 306 L394.4 306 L380.0 270.9 L365.6 306 L358.4 306 Z" fill="#fecaca" stroke="#64748b" stroke-width="1.6" transform="rotate(-20 380.0 252)"/>
            
            
            <path d="M452 78 L312 196" fill="none" stroke="#cbd5e1" stroke-width="1.2" />
            <text x="460" y="74" fill="#fdba74" font-size="12.5" text-anchor="start" font-weight="700">Opposing tooth erupts</text>
            <text x="460" y="91" fill="#f8fafc" font-size="12" text-anchor="start">no space, occlusal trauma</text>
            <path d="M452 132 L198 214" fill="none" stroke="#cbd5e1" stroke-width="1.2" />
            <text x="460" y="128" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Premolar drifts</text>
            <text x="460" y="145" fill="#f8fafc" font-size="12" text-anchor="start">contact lost, occlusion disturbed</text>
            <path d="M452 190 L392 214" fill="none" stroke="#cbd5e1" stroke-width="1.2" />
            <text x="460" y="186" fill="#fca5a5" font-size="12.5" text-anchor="start" font-weight="700">Second molar tips mesially</text>
            <text x="460" y="203" fill="#f8fafc" font-size="12" text-anchor="start">blocks lingual bar and clasps</text>
            <path d="M452 246 L336 254" fill="none" stroke="#cbd5e1" stroke-width="1.2" />
            <text x="460" y="242" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Food trap</text>
            <text x="460" y="259" fill="#f8fafc" font-size="12" text-anchor="start">caries, periodontal breakdown</text>
            <path d="M452 300 L300 294" fill="none" stroke="#cbd5e1" stroke-width="1.2" />
            <text x="460" y="298" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Ridge resorbs for life</text>
            <text x="460" y="315" fill="#f8fafc" font-size="12" text-anchor="start">uneven height, uneven load</text>
            </g>
            <g transform="translate(20, 402)">
            <rect width="252" height="164" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">PATIENT NOTICES</text>
            <text x="14" y="56" fill="#f8fafc" font-size="12" text-anchor="start">Face: sunken cheeks, thin lip</text>
            <text x="14" y="82" fill="#f8fafc" font-size="12" text-anchor="start">Speech: s, sh, f, v</text>
            <text x="14" y="108" fill="#f8fafc" font-size="12" text-anchor="start">Chewing: large particles</text>
            <text x="14" y="134" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Most come for appearance</text>
            </g>
            <g transform="translate(284, 402)">
            <rect width="252" height="164" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TEETH</text>
            <text x="14" y="56" fill="#f8fafc" font-size="12" text-anchor="start">Drift and tilt</text>
            <text x="14" y="82" fill="#f8fafc" font-size="12" text-anchor="start">Supraerupt: Class I to IV</text>
            <text x="14" y="108" fill="#f8fafc" font-size="12" text-anchor="start">Overload: wear, mobility</text>
            <text x="14" y="134" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Few teeth carry all the load</text>
            </g>
            <g transform="translate(548, 402)">
            <rect width="252" height="164" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">JAWS</text>
            <text x="14" y="56" fill="#f8fafc" font-size="12" text-anchor="start">Vertical dimension falls</text>
            <text x="14" y="82" fill="#f8fafc" font-size="12" text-anchor="start">Deviation: muscle, TMJ pain</text>
            <text x="14" y="108" fill="#f8fafc" font-size="12" text-anchor="start">Alveolar bone is lost</text>
            <text x="14" y="134" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Kelly 1972: combination</text>
            </g>
            </svg>'''

    elif "rpd_ch19_tipped_supraerupted_teeth" in ch_id:
        return '''<svg viewBox="0 0 820 662" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="662" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">SUPRAERUPTED AND TIPPED TEETH (TPR p1037-1040)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="280" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SUPRAERUPTED UPPER MOLAR: FOUR CLASSES</text>
            <path d="M24 32 H756 V66 H24 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M64 64 Q76 76 84 78 H148 Q156 76 168 64 Z" fill="#fde68a" stroke="#fde68a" stroke-width="1" />
            <path d="M64 66 Q76 76 84 78 H148 Q156 76 168 66" fill="none" stroke="#fb7185" stroke-width="2.5" />
            <g transform="matrix(1 0 0 -1 0 118.0)"><path d="M88 44 Q83 17.6 91 3 Q102.0 -6 116.0 4 Q130.0 -6 141 3 Q149 17.6 144 44 L136.16 88 L129.44 88 L116.0 59.4 L102.56 88 L95.84 88 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/></g>
            <text x="116" y="226" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Class I</text>
            <text x="116" y="246" fill="#f8fafc" font-size="12" text-anchor="middle">No problem</text>
            <text x="116" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">No treatment</text>
            <path d="M246 64 Q258 90 266 92 H330 Q338 90 350 64 Z" fill="#fde68a" stroke="#fde68a" stroke-width="1" />
            <path d="M246 66 Q258 90 266 92 H330 Q338 90 350 66" fill="none" stroke="#fb7185" stroke-width="2.5" />
            <g transform="matrix(1 0 0 -1 0 132.0)"><path d="M270 44 Q265 17.6 273 3 Q284.0 -6 298.0 4 Q312.0 -6 323 3 Q331 17.6 326 44 L318.15999999999997 88 L311.44 88 L298.0 59.4 L284.56 88 L277.84 88 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/></g>
            <text x="298" y="226" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Class II</text>
            <text x="298" y="246" fill="#f8fafc" font-size="12" text-anchor="middle">Enameloplasty</text>
            <text x="298" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">reduce cusp tips</text>
            <path d="M428 64 Q440 110 448 112 H512 Q520 110 532 64 Z" fill="#fde68a" stroke="#fde68a" stroke-width="1" />
            <path d="M428 66 Q440 110 448 112 H512 Q520 110 532 66" fill="none" stroke="#fb7185" stroke-width="2.5" />
            <g transform="matrix(1 0 0 -1 0 152.0)"><path d="M452 44 Q447 17.6 455 3 Q466.0 -6 480.0 4 Q494.0 -6 505 3 Q513 17.6 508 44 L500.15999999999997 88 L493.44 88 L480.0 59.4 L466.56 88 L459.84 88 Z" fill="#fed7aa" stroke="#64748b" stroke-width="1.6"/></g>
            <text x="480" y="226" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Class III</text>
            <text x="480" y="246" fill="#f8fafc" font-size="12" text-anchor="middle">Cut into dentine</text>
            <text x="480" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">cast restoration</text>
            <path d="M610 64 Q622 138 630 140 H694 Q702 138 714 64 Z" fill="#fde68a" stroke="#fde68a" stroke-width="1" />
            <path d="M610 66 Q622 138 630 140 H694 Q702 138 714 66" fill="none" stroke="#fb7185" stroke-width="2.5" />
            <g transform="matrix(1 0 0 -1 0 180.0)"><path d="M634 44 Q629 17.6 637 3 Q648.0 -6 662.0 4 Q676.0 -6 687 3 Q695 17.6 690 44 L682.16 88 L675.44 88 L662.0 59.4 L648.56 88 L641.84 88 Z" fill="#fecaca" stroke="#64748b" stroke-width="1.6"/></g>
            <text x="662" y="226" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Class IV</text>
            <text x="662" y="246" fill="#f8fafc" font-size="12" text-anchor="middle">Severe extrusion</text>
            <text x="662" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">see below</text>
            <path d="M24 121 H756" fill="none" stroke="#4ade80" stroke-width="2" stroke-dasharray="7 5" />
            <text x="200" y="142" fill="#86efac" font-size="12" text-anchor="middle" font-weight="700">Occlusal</text>
            <text x="200" y="157" fill="#86efac" font-size="12" text-anchor="middle" font-weight="700">plane</text>
            </g>
            <g transform="translate(20, 336)">
            <rect width="780" height="96" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS IV: THREE CHOICES</text>
            <rect x="14" y="38" width="240" height="46" rx="7" fill="#450a0a" stroke="#ef4444" stroke-width="1.5"/><text x="134.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Not needed</text><text x="134.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">extract</text>
            <rect x="270" y="38" width="240" height="46" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="390.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">IV(E): useful for support</text><text x="390.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">endodontics, overdenture abutment</text>
            <rect x="526" y="38" width="240" height="46" rx="7" fill="#14532d" stroke="#4ade80" stroke-width="1.5"/><text x="646.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">IV(O): essential</text><text x="646.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">surgical or orthodontic repositioning</text>
            </g>
            <g transform="translate(20, 442)">
            <rect width="384" height="208" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">TIPPED LOWER MOLAR</text>
            <path d="M30 146 H354 V192 H30 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M60 140 Q57 109.2 71.4 88 Q79.0 79 86.6 88 Q101 109.2 98 140 L80.9 184 L77.1 184 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/>
            <path d="M236 140 Q231 104.0 239 83 Q254.0 74 272.0 84 Q290.0 74 305 83 Q313 104.0 308 140 L297.92 182 L289.28 182 L272.0 154.7 L254.72 182 L246.08 182 Z" fill="#fecaca" stroke="#64748b" stroke-width="1.6" transform="rotate(-22 272.0 140)"/>
            <path d="M206 112 Q244 96 292 134" fill="none" stroke="#38bdf8" stroke-width="2.6" stroke-dasharray="6 4" />
            <text x="16" y="58" fill="#cbd5e1" font-size="12" text-anchor="start">Mesial</text>
            <text x="366" y="58" fill="#cbd5e1" font-size="12" text-anchor="end">Distal</text>
            <path d="M170 84 L212 108" fill="none" stroke="#bae6fd" stroke-width="1.2" />
            <text x="150" y="62" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Survey line</text>
            <text x="150" y="78" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">high mesially</text>
            <text x="158" y="138" fill="#fca5a5" font-size="12" text-anchor="middle" font-weight="700">Food trap</text>
            </g>
            <g transform="translate(416, 442)">
            <rect width="384" height="208" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHAT TO REMEMBER</text>
            <text x="14" y="56" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Tilt</text>
            <text x="88" y="56" fill="#f8fafc" font-size="12" text-anchor="start">Mesial; upper buccal, lower lingual</text>
            <text x="14" y="85" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Blocks</text>
            <text x="88" y="85" fill="#f8fafc" font-size="12" text-anchor="start">Lingual bar, minor connector, clasp</text>
            <text x="14" y="114" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Clasp</text>
            <text x="88" y="114" fill="#f8fafc" font-size="12" text-anchor="start">Approach the mesial undercut distally</text>
            <text x="14" y="143" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Moderate</text>
            <text x="88" y="143" fill="#f8fafc" font-size="12" text-anchor="start">Grind 5-10 degrees</text>
            <text x="14" y="172" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Severe</text>
            <text x="88" y="172" fill="#f8fafc" font-size="12" text-anchor="start">15 degrees or more; orthodontics best</text>
            </g>
            </svg>'''

    elif "rpd_ch20_need_kennedy" in ch_id:
        return '''<svg viewBox="0 0 820 616" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="616" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">KENNEDY'S CLASSIFICATION, 1923 (TPR p1050-1053; TP2 p291-293)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS I</text>
            <path d="M131.3 133.1 L135.0 112.9 L140.5 95.4 L146.9 80.7 L156.1 67.8 L169.0 58.6 L183.7 54.0 L200.3 54.0 L215.0 58.6 L227.9 67.8 L237.1 80.7 L243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M131.3 133.1 L135.0 112.9 L140.5 95.4" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M131.3 133.1 L135.0 112.9 L140.5 95.4" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><path d="M243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="140.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="149.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="162.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="176.5" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="193.1" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="208.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="221.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="230.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="192.0" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Bilateral, posterior to the teeth</text>
            <text x="192.0" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Most common; tooth-tissue support</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS II</text>
            <path d="M131.3 133.1 L135.0 112.9 L140.5 95.4 L146.9 80.7 L156.1 67.8 L169.0 58.6 L183.7 54.0 L200.3 54.0 L215.0 58.6 L227.9 67.8 L237.1 80.7 L243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="122.4" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="126.1" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="133.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="140.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="149.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="162.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="176.5" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="193.1" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="208.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="221.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="230.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="192.0" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Unilateral, posterior to the teeth</text>
            <text x="192.0" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Tooth-tissue support</text>
            </g>
            <g transform="translate(20, 252)">
            <rect width="384" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS III</text>
            <path d="M131.3 133.1 L135.0 112.9 L140.5 95.4 L146.9 80.7 L156.1 67.8 L169.0 58.6 L183.7 54.0 L200.3 54.0 L215.0 58.6 L227.9 67.8 L237.1 80.7 L243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M243.5 95.4 L249.0 112.9" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M243.5 95.4 L249.0 112.9" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="122.4" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="126.1" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="133.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="140.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="149.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="162.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="176.5" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="193.1" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="208.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="221.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="230.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="243.8" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="192.0" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Unilateral, teeth in front and behind</text>
            <text x="192.0" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Tooth support (long span: tooth-tissue, TP2)</text>
            </g>
            <g transform="translate(416, 252)">
            <rect width="384" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS IV</text>
            <path d="M131.3 133.1 L135.0 112.9 L140.5 95.4 L146.9 80.7 L156.1 67.8 L169.0 58.6 L183.7 54.0 L200.3 54.0 L215.0 58.6 L227.9 67.8 L237.1 80.7 L243.5 95.4 L249.0 112.9 L252.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M169.0 58.6 L183.7 54.0 L200.3 54.0 L215.0 58.6" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M169.0 58.6 L183.7 54.0 L200.3 54.0 L215.0 58.6" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="122.4" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="126.1" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="133.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="140.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="149.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="221.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="230.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="236.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="240.2" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="243.8" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="192.0" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Single, anterior, crosses the midline</text>
            <text x="192.0" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Least common; no modification</text>
            </g>
            <g transform="translate(20, 458)">
            <rect width="252" height="146" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">NEED</text>
            <text x="14" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Communicate the condition</text>
            <text x="14" y="72" fill="#f8fafc" font-size="12" text-anchor="start">Bring order</text>
            <text x="14" y="94" fill="#f8fafc" font-size="12" text-anchor="start">Learn design, foresee problems</text>
            <text x="14" y="116" fill="#f8fafc" font-size="12" text-anchor="start">Design for the expected load</text>
            <text x="14" y="138" fill="#f8fafc" font-size="12" text-anchor="start">Plan the treatment</text>
            </g>
            <g transform="translate(284, 458)">
            <rect width="252" height="146" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MERITS</text>
            <text x="14" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Simple, accepted by all</text>
            <text x="14" y="72" fill="#f8fafc" font-size="12" text-anchor="start">Clear picture of the arch</text>
            <text x="14" y="94" fill="#f8fafc" font-size="12" text-anchor="start">Support is easily known</text>
            <text x="14" y="116" fill="#f8fafc" font-size="12" text-anchor="start">Shows number of spaces</text>
            <text x="14" y="138" fill="#f8fafc" font-size="12" text-anchor="start">Design for each class</text>
            </g>
            <g transform="translate(548, 458)">
            <rect width="252" height="146" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DEMERITS: DOES NOT SHOW</text>
            <text x="14" y="50" fill="#f8fafc" font-size="12" text-anchor="start">Condition of abutments</text>
            <text x="14" y="72" fill="#f8fafc" font-size="12" text-anchor="start">Hard and soft tissues</text>
            <text x="14" y="94" fill="#f8fafc" font-size="12" text-anchor="start">Position of each tooth</text>
            <text x="14" y="116" fill="#f8fafc" font-size="12" text-anchor="start">Occlusion</text>
            <text x="14" y="138" fill="#f8fafc" font-size="12" text-anchor="start">Number of missing teeth</text>
            </g>
            </svg>'''

    elif "rpd_ch20_applegate_rules" in ch_id:
        return '''<svg viewBox="0 0 820 640" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="640" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">APPLEGATE'S RULES AND CLASSES V, VI (TPR p1053-1067; TP2 p292-293)</text>
            <g transform="translate(20, 46)">
            <rect width="252" height="188" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS I MOD 1</text>
            <path d="M65.3 133.1 L69.0 112.9 L74.5 95.4 L80.9 80.7 L90.1 67.8 L103.0 58.6 L117.7 54.0 L134.3 54.0 L149.0 58.6 L161.9 67.8 L171.1 80.7 L177.5 95.4 L183.0 112.9 L186.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M65.3 133.1 L69.0 112.9" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M65.3 133.1 L69.0 112.9" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><path d="M183.0 112.9 L186.7 133.1" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M183.0 112.9 L186.7 133.1" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><path d="M103.0 58.6 L117.7 54.0 L134.3 54.0 L149.0 58.6" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M103.0 58.6 L117.7 54.0 L134.3 54.0 L149.0 58.6" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="67.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="74.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="83.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="155.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="164.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="170.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="126.0" y="170" fill="#f8fafc" font-size="12" text-anchor="middle">Both ends free, one extra space</text>
            
            </g>
            <g transform="translate(284, 46)">
            <rect width="252" height="188" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS II MOD 1</text>
            <path d="M65.3 133.1 L69.0 112.9 L74.5 95.4 L80.9 80.7 L90.1 67.8 L103.0 58.6 L117.7 54.0 L134.3 54.0 L149.0 58.6 L161.9 67.8 L171.1 80.7 L177.5 95.4 L183.0 112.9 L186.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M183.0 112.9 L186.7 133.1" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M183.0 112.9 L186.7 133.1" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><path d="M74.5 95.4 L80.9 80.7" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M74.5 95.4 L80.9 80.7" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="56.4" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="60.1" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="83.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="96.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="110.5" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="127.1" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="142.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="155.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="164.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="170.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="126.0" y="170" fill="#f8fafc" font-size="12" text-anchor="middle">One end free, one extra space</text>
            
            </g>
            <g transform="translate(548, 46)">
            <rect width="252" height="188" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS III MOD 2</text>
            <path d="M65.3 133.1 L69.0 112.9 L74.5 95.4 L80.9 80.7 L90.1 67.8 L103.0 58.6 L117.7 54.0 L134.3 54.0 L149.0 58.6 L161.9 67.8 L171.1 80.7 L177.5 95.4 L183.0 112.9 L186.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M177.5 95.4 L183.0 112.9" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M177.5 95.4 L183.0 112.9" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><circle cx="74.5" cy="95.4" r="7.4" fill="#ef4444" stroke="#fecaca" stroke-width="1"/><circle cx="103.0" cy="58.6" r="7.4" fill="#ef4444" stroke="#fecaca" stroke-width="1"/><rect x="56.4" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="60.1" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="74.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="83.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="110.5" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="127.1" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="142.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="155.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="164.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="177.8" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="126.0" y="170" fill="#f8fafc" font-size="12" text-anchor="middle">Bounded, two extra spaces</text>
            
            </g>
            <g transform="translate(20, 244)">
            <rect width="252" height="200" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS V</text>
            <path d="M65.3 133.1 L69.0 112.9 L74.5 95.4 L80.9 80.7 L90.1 67.8 L103.0 58.6 L117.7 54.0 L134.3 54.0 L149.0 58.6 L161.9 67.8 L171.1 80.7 L177.5 95.4 L183.0 112.9 L186.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M161.9 67.8 L171.1 80.7 L177.5 95.4 L183.0 112.9" fill="none" stroke="#fecaca" stroke-width="15.64" stroke-linecap="round" stroke-linejoin="round" /><path d="M161.9 67.8 L171.1 80.7 L177.5 95.4 L183.0 112.9" fill="none" stroke="#ef4444" stroke-width="13.34" stroke-linecap="round" stroke-linejoin="round" /><rect x="56.4" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="60.1" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="74.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="83.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="96.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="110.5" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="127.1" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="142.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#fde68a" stroke="#b45309" stroke-width="1.2"/><rect x="177.8" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="126.0" y="168" fill="#f8fafc" font-size="12" text-anchor="middle">Long space, weak front abutment</text>
            <text x="126.0" y="186" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Yellow tooth gives no support</text>
            </g>
            <g transform="translate(284, 244)">
            <rect width="252" height="200" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CLASS VI</text>
            <path d="M65.3 133.1 L69.0 112.9 L74.5 95.4 L80.9 80.7 L90.1 67.8 L103.0 58.6 L117.7 54.0 L134.3 54.0 L149.0 58.6 L161.9 67.8 L171.1 80.7 L177.5 95.4 L183.0 112.9 L186.7 133.1" fill="none" stroke="#7f1d3a" stroke-width="24.84" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><circle cx="177.5" cy="95.4" r="7.4" fill="#ef4444" stroke="#fecaca" stroke-width="1"/><rect x="56.4" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="60.1" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.7" y="88.6" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="74.1" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="83.3" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="96.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="110.5" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="127.1" y="46.8" width="14.4" height="14.4" rx="4.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="142.7" y="52.3" width="12.7" height="12.7" rx="4.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="155.1" y="61.0" width="13.5" height="13.5" rx="4.4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="164.3" y="73.9" width="13.5" height="13.5" rx="4.4" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="174.2" y="104.0" width="17.8" height="17.8" rx="5.8" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="177.8" y="124.2" width="17.8" height="17.8" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="126.0" y="168" fill="#f8fafc" font-size="12" text-anchor="middle">Strong abutments on both sides</text>
            <text x="126.0" y="186" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Fully tooth borne; young adult</text>
            </g>
            <g transform="translate(548, 244)">
            <rect width="252" height="200" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SWENSON, 1955</text>
            <text x="14" y="54" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">I</text>
            <text x="44" y="54" fill="#f8fafc" font-size="12" text-anchor="start">One free end</text>
            <text x="14" y="80" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">II</text>
            <text x="44" y="80" fill="#f8fafc" font-size="12" text-anchor="start">Two free ends</text>
            <text x="14" y="106" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">III</text>
            <text x="44" y="106" fill="#f8fafc" font-size="12" text-anchor="start">Bounded posterior space</text>
            <text x="14" y="132" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">IV</text>
            <text x="44" y="132" fill="#f8fafc" font-size="12" text-anchor="start">Five or more anteriors lost</text>
            <text x="14" y="160" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Extra spaces: A, P or AP</text>
            <text x="14" y="180" fill="#fca5a5" font-size="12" text-anchor="start" font-weight="700">I and II are reverse of Kennedy</text>
            </g>
            <g transform="translate(20, 454)">
            <rect width="780" height="174" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">EIGHT RULES</text>
            <circle cx="34" cy="54" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="34" y="58" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">1</text>
            <text x="54" y="58" fill="#f8fafc" font-size="12.5" text-anchor="start">Classify after extractions</text>
            <circle cx="34" cy="84" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="34" y="88" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">2</text>
            <text x="54" y="88" fill="#f8fafc" font-size="12.5" text-anchor="start">Third molar missing, not replaced: ignore</text>
            <circle cx="34" cy="114" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="34" y="118" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">3</text>
            <text x="54" y="118" fill="#f8fafc" font-size="12.5" text-anchor="start">Third molar as abutment: count it</text>
            <circle cx="34" cy="144" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="34" y="148" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">4</text>
            <text x="54" y="148" fill="#f8fafc" font-size="12.5" text-anchor="start">Second molar not replaced: ignore</text>
            <circle cx="424" cy="54" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="424" y="58" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">5</text>
            <text x="444" y="58" fill="#f8fafc" font-size="12.5" text-anchor="start">Most posterior space decides the class</text>
            <circle cx="424" cy="84" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="424" y="88" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">6</text>
            <text x="444" y="88" fill="#f8fafc" font-size="12.5" text-anchor="start">Other spaces are modifications</text>
            <circle cx="424" cy="114" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="424" y="118" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">7</text>
            <text x="444" y="118" fill="#f8fafc" font-size="12.5" text-anchor="start">Count spaces, not missing teeth</text>
            <circle cx="424" cy="144" r="11" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/>
            <text x="424" y="148" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">8</text>
            <text x="444" y="148" fill="#f8fafc" font-size="12.5" text-anchor="start">Class IV has no modification</text>
            </g>
            </svg>'''

    elif "rpd_ch20_support_based_systems" in ch_id:
        return '''<svg viewBox="0 0 820 692" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="692" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">SYSTEMS BASED ON SUPPORT (TPR p1071-1104; TP2 p293-307)</text>
            <g transform="translate(20, 46)">
            <rect width="188" height="184" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="94.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BAILYN P I</text>
            <path d="M39.9 124.5 L43.2 106.5 L48.1 90.9 L53.8 77.8 L62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M139.9 90.9 L144.8 106.5" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M139.9 90.9 L144.8 106.5" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.0" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="35.2" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.0" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="47.8" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="56.0" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="80.2" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="95.0" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="108.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="119.9" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="128.1" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="140.2" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="94.0" y="152" fill="#f8fafc" font-size="12" text-anchor="middle">Bounded, up to 3</text>
            <text x="94.0" y="170" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Tooth</text>
            </g>
            <g transform="translate(217, 46)">
            <rect width="188" height="184" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="94.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BAILYN P II</text>
            <path d="M39.9 124.5 L43.2 106.5 L48.1 90.9 L53.8 77.8 L62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.0" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="35.2" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.0" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="47.8" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="56.0" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="80.2" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="95.0" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="108.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="119.9" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="128.1" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="94.0" y="152" fill="#f8fafc" font-size="12" text-anchor="middle">Free end</text>
            <text x="94.0" y="170" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Tooth-tissue</text>
            </g>
            <g transform="translate(414, 46)">
            <rect width="188" height="184" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="94.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BAILYN P III</text>
            <path d="M39.9 124.5 L43.2 106.5 L48.1 90.9 L53.8 77.8 L62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.0" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="35.2" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.0" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="47.8" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="56.0" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="80.2" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="95.0" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="108.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="140.2" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="94.0" y="152" fill="#f8fafc" font-size="12" text-anchor="middle">Bounded, over 3</text>
            <text x="94.0" y="170" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Tooth-tissue</text>
            </g>
            <g transform="translate(611, 46)">
            <rect width="189" height="184" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="94.5" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">BAILYN A I, P II</text>
            <path d="M40.4 124.5 L43.7 106.5 L48.6 90.9 L54.3 77.8 L62.5 66.3 L74.0 58.1 L87.1 54.0 L101.9 54.0 L115.0 58.1 L126.5 66.3 L134.7 77.8 L140.4 90.9 L145.3 106.5 L148.6 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M87.1 54.0 L101.9 54.0" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M87.1 54.0 L101.9 54.0" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><path d="M140.4 90.9 L145.3 106.5 L148.6 124.5" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M140.4 90.9 L145.3 106.5 L148.6 124.5" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.5" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="35.7" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.5" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="48.3" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="56.5" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="68.3" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="109.3" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="120.4" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="128.6" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="94.5" y="152" fill="#f8fafc" font-size="12" text-anchor="middle">A anterior, P posterior</text>
            <text x="94.5" y="170" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Written together</text>
            </g>
            <g transform="translate(20, 240)">
            <rect width="780" height="306" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">WHAT CLASS I, II, III MEAN</text>
            <text x="265" y="48" fill="#7dd3fc" font-size="12.5" text-anchor="middle" font-weight="700">Class I</text>
            <text x="465" y="48" fill="#7dd3fc" font-size="12.5" text-anchor="middle" font-weight="700">Class II</text>
            <text x="665" y="48" fill="#7dd3fc" font-size="12.5" text-anchor="middle" font-weight="700">Class III</text>
            <text x="14" y="72" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Bailyn</text>
            <text x="14" y="88" fill="#cbd5e1" font-size="12" text-anchor="start">1928</text>
            <rect x="170" y="58" width="190" height="36" rx="7" fill="#0c4a6e" stroke="#94a3b8" stroke-width="1.5"/><text x="265.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tooth</text>
            <rect x="370" y="58" width="190" height="36" rx="7" fill="#5b21b6" stroke="#94a3b8" stroke-width="1.5"/><text x="465.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Free end: both</text>
            <rect x="570" y="58" width="190" height="36" rx="7" fill="#5b21b6" stroke="#94a3b8" stroke-width="1.5"/><text x="665.0" y="80.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Long space: both</text>
            <text x="14" y="120" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Neurohr</text>
            <text x="14" y="136" fill="#cbd5e1" font-size="12" text-anchor="start">1939</text>
            <rect x="170" y="106" width="190" height="36" rx="7" fill="#0c4a6e" stroke="#94a3b8" stroke-width="1.5"/><text x="265.0" y="128.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tooth</text>
            <rect x="370" y="106" width="190" height="36" rx="7" fill="#5b21b6" stroke="#94a3b8" stroke-width="1.5"/><text x="465.0" y="128.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tooth and tissue</text>
            <rect x="570" y="106" width="190" height="36" rx="7" fill="#7f1d1d" stroke="#94a3b8" stroke-width="1.5"/><text x="665.0" y="128.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tissue</text>
            <text x="14" y="168" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Beckett</text>
            <text x="14" y="184" fill="#cbd5e1" font-size="12" text-anchor="start">1953 (TPR)</text>
            <rect x="170" y="154" width="190" height="36" rx="7" fill="#0c4a6e" stroke="#94a3b8" stroke-width="1.5"/><text x="265.0" y="176.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tooth</text>
            <rect x="370" y="154" width="190" height="36" rx="7" fill="#7f1d1d" stroke="#94a3b8" stroke-width="1.5"/><text x="465.0" y="176.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Mucosa</text>
            <rect x="570" y="154" width="190" height="36" rx="7" fill="#5b21b6" stroke="#94a3b8" stroke-width="1.5"/><text x="665.0" y="176.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Weak abutments</text>
            <text x="14" y="216" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Craddock</text>
            <text x="14" y="232" fill="#cbd5e1" font-size="12" text-anchor="start">1954 (TP2)</text>
            <rect x="170" y="202" width="190" height="36" rx="7" fill="#0c4a6e" stroke="#94a3b8" stroke-width="1.5"/><text x="265.0" y="224.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tooth, both ends</text>
            <rect x="370" y="202" width="190" height="36" rx="7" fill="#7f1d1d" stroke="#94a3b8" stroke-width="1.5"/><text x="465.0" y="224.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Soft tissue</text>
            <rect x="570" y="202" width="190" height="36" rx="7" fill="#5b21b6" stroke="#94a3b8" stroke-width="1.5"/><text x="665.0" y="224.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tooth at one end</text>
            <text x="14" y="264" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Osborne, Lammie</text>
            <text x="14" y="280" fill="#cbd5e1" font-size="12" text-anchor="start">1974 (TP2)</text>
            <rect x="170" y="250" width="190" height="36" rx="7" fill="#7f1d1d" stroke="#94a3b8" stroke-width="1.5"/><text x="265.0" y="272.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Mucosa</text>
            <rect x="370" y="250" width="190" height="36" rx="7" fill="#0c4a6e" stroke="#94a3b8" stroke-width="1.5"/><text x="465.0" y="272.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Tooth</text>
            <rect x="570" y="250" width="190" height="36" rx="7" fill="#5b21b6" stroke="#94a3b8" stroke-width="1.5"/><text x="665.0" y="272.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">Combination</text>
            </g>
            <g transform="translate(20, 556)">
            <rect width="780" height="124" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">GODFREY, 1951: NO MODIFICATIONS</text>
            <rect x="14" y="38" width="180" height="46" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="104.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">A: anterior</text><text x="104.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">tooth-borne, 4-5 teeth</text>
            <rect x="204" y="38" width="180" height="46" rx="7" fill="#7f1d1d" stroke="#38bdf8" stroke-width="1.5"/><text x="294.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">B: anterior</text><text x="294.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">mucosa-borne, 5-6 teeth</text>
            <rect x="394" y="38" width="180" height="46" rx="7" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.5"/><text x="484.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">C: posterior</text><text x="484.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">tooth-borne, 2-3 teeth</text>
            <rect x="584" y="38" width="182" height="46" rx="7" fill="#7f1d1d" stroke="#38bdf8" stroke-width="1.5"/><text x="675.0" y="58.0" fill="#f8fafc" font-size="12" text-anchor="middle" font-weight="700">D: posterior</text><text x="675.0" y="74.0" fill="#f8fafc" font-size="12" text-anchor="middle">mucosa-borne, 1-4 teeth</text>
            <text x="390" y="108" fill="#cbd5e1" font-size="12" text-anchor="middle">Blue: tooth support. Red: tissue support. Purple: both.</text>
            </g>
            </svg>'''

    elif "rpd_ch20_position_based_systems" in ch_id:
        return '''<svg viewBox="0 0 820 696" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="696" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">SYSTEMS BASED ON POSITION (TPR p1067-1110; TP2 p290-307)</text>
            <g transform="translate(20, 46)">
            <rect width="188" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="94.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">CUMMER: DIAGONAL</text>
            <path d="M39.9 124.5 L43.2 106.5 L48.1 90.9 L53.8 77.8 L62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.0" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="35.2" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.0" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="47.8" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="56.0" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="80.2" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="95.0" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="108.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="119.9" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><path d="M39.9 124.5 L126.0 66.3" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-dasharray="6 4" />
            <text x="94.0" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Two retainers,</text>
            <text x="94.0" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">diagonally opposite</text>
            </g>
            <g transform="translate(217, 46)">
            <rect width="188" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="94.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DIAMETRIC</text>
            <path d="M39.9 124.5 L43.2 106.5 L48.1 90.9 L53.8 77.8 L62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.0" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="35.2" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.0" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="47.8" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="128.1" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="133.9" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="136.9" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="140.2" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><path d="M53.8 77.8 L134.2 77.8" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-dasharray="6 4" />
            <text x="94.0" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Two retainers,</text>
            <text x="94.0" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">straight across</text>
            </g>
            <g transform="translate(414, 46)">
            <rect width="188" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="94.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">UNILATERAL</text>
            <path d="M39.9 124.5 L43.2 106.5 L48.1 90.9 L53.8 77.8 L62.0 66.3 L73.5 58.1 L86.6 54.0 L101.4 54.0 L114.5 58.1 L126.0 66.3 L134.2 77.8 L139.9 90.9 L144.8 106.5 L148.1 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M139.9 90.9 L144.8 106.5" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M139.9 90.9 L144.8 106.5" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.0" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="35.2" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.0" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="47.8" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="56.0" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="67.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="80.2" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="95.0" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="108.8" y="52.4" width="11.3" height="11.3" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="119.9" y="60.3" width="12.1" height="12.1" rx="3.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="128.1" y="71.7" width="12.1" height="12.1" rx="3.9" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="140.2" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><path d="M134.2 77.8 L148.1 124.5" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-dasharray="6 4" />
            <text x="94.0" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Same side;</text>
            <text x="94.0" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">most designs</text>
            </g>
            <g transform="translate(611, 46)">
            <rect width="189" height="196" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="94.5" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MULTILATERAL</text>
            <path d="M40.4 124.5 L43.7 106.5 L48.6 90.9 L54.3 77.8 L62.5 66.3 L74.0 58.1 L87.1 54.0 L101.9 54.0 L115.0 58.1 L126.5 66.3 L134.7 77.8 L140.4 90.9 L145.3 106.5 L148.6 124.5" fill="none" stroke="#7f1d3a" stroke-width="22.139999999999997" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M54.3 77.8 L62.5 66.3 L74.0 58.1" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M54.3 77.8 L62.5 66.3 L74.0 58.1" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><path d="M115.0 58.1 L126.5 66.3 L134.7 77.8" fill="none" stroke="#fecaca" stroke-width="13.94" stroke-linecap="round" stroke-linejoin="round" /><path d="M115.0 58.1 L126.5 66.3 L134.7 77.8" fill="none" stroke="#ef4444" stroke-width="11.889999999999999" stroke-linecap="round" stroke-linejoin="round" /><rect x="32.5" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="35.7" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="42.5" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="80.7" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="95.5" y="47.6" width="12.8" height="12.8" rx="4.2" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="134.4" y="84.9" width="12.1" height="12.1" rx="3.9" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2"/><rect x="137.4" y="98.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="140.7" y="116.6" width="15.8" height="15.8" rx="5.2" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><path d="M48.6 90.9 L140.4 90.9 L101.9 54.0 L48.6 90.9" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-dasharray="6 4" />
            <text x="94.5" y="164" fill="#f8fafc" font-size="12" text-anchor="middle">Three or more:</text>
            <text x="94.5" y="182" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">triangle or square</text>
            </g>
            <g transform="translate(20, 252)">
            <rect width="780" height="206" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">SKINNER: 131,072 COMBINATIONS</text>
            <text x="80" y="48" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Class I</text>
            <path d="M28.5 135.1 L31.6 117.9 L36.3 103.1 L41.8 90.6 L49.6 79.7 L60.5 71.9 L73.0 68.0 L87.0 68.0 L99.5 71.9 L110.4 79.7 L118.2 90.6 L123.7 103.1 L128.4 117.9 L131.5 135.1" fill="none" stroke="#7f1d3a" stroke-width="21.060000000000002" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M118.2 90.6 L123.7 103.1" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M118.2 90.6 L123.7 103.1" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><rect x="21.0" y="127.5" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="24.1" y="110.4" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="30.6" y="97.4" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="36.0" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="43.8" y="74.0" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="55.1" y="66.5" width="10.8" height="10.8" rx="3.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="66.9" y="61.9" width="12.2" height="12.2" rx="4.0" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="80.9" y="61.9" width="12.2" height="12.2" rx="4.0" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="94.1" y="66.5" width="10.8" height="10.8" rx="3.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="104.7" y="74.0" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="120.8" y="110.4" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="123.9" y="127.5" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="80" y="176" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">14%</text>
            <text x="80" y="194" fill="#f8fafc" font-size="12" text-anchor="middle">teeth both sides</text>
            <text x="235" y="48" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Class II</text>
            <path d="M183.5 135.1 L186.6 117.9 L191.3 103.1 L196.8 90.6 L204.6 79.7 L215.5 71.9 L228.0 68.0 L242.0 68.0 L254.5 71.9 L265.4 79.7 L273.2 90.6 L278.7 103.1 L283.4 117.9 L286.5 135.1" fill="none" stroke="#7f1d3a" stroke-width="21.060000000000002" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M204.6 79.7 L215.5 71.9 L228.0 68.0 L242.0 68.0 L254.5 71.9 L265.4 79.7" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M204.6 79.7 L215.5 71.9 L228.0 68.0 L242.0 68.0 L254.5 71.9 L265.4 79.7" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><rect x="176.0" y="127.5" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="179.1" y="110.4" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="185.6" y="97.4" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="191.0" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="267.5" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="272.9" y="97.4" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="275.8" y="110.4" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="278.9" y="127.5" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="235" y="176" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">8.5%</text>
            <text x="235" y="194" fill="#f8fafc" font-size="12" text-anchor="middle">teeth behind</text>
            <text x="390" y="48" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Class III</text>
            <path d="M338.5 135.1 L341.6 117.9 L346.3 103.1 L351.8 90.6 L359.6 79.7 L370.5 71.9 L383.0 68.0 L397.0 68.0 L409.5 71.9 L420.4 79.7 L428.2 90.6 L433.7 103.1 L438.4 117.9 L441.5 135.1" fill="none" stroke="#7f1d3a" stroke-width="21.060000000000002" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M338.5 135.1 L341.6 117.9 L346.3 103.1" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M338.5 135.1 L341.6 117.9 L346.3 103.1" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><path d="M433.7 103.1 L438.4 117.9 L441.5 135.1" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M433.7 103.1 L438.4 117.9 L441.5 135.1" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><rect x="346.0" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="353.8" y="74.0" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="365.1" y="66.5" width="10.8" height="10.8" rx="3.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="376.9" y="61.9" width="12.2" height="12.2" rx="4.0" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="390.9" y="61.9" width="12.2" height="12.2" rx="4.0" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="404.1" y="66.5" width="10.8" height="10.8" rx="3.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="414.7" y="74.0" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="422.5" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="390" y="176" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">72%</text>
            <text x="390" y="194" fill="#f8fafc" font-size="12" text-anchor="middle">teeth in front</text>
            <text x="545" y="48" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Class IV</text>
            <path d="M493.5 135.1 L496.6 117.9 L501.3 103.1 L506.8 90.6 L514.6 79.7 L525.5 71.9 L538.0 68.0 L552.0 68.0 L564.5 71.9 L575.4 79.7 L583.2 90.6 L588.7 103.1 L593.4 117.9 L596.5 135.1" fill="none" stroke="#7f1d3a" stroke-width="21.060000000000002" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M493.5 135.1 L496.6 117.9" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M493.5 135.1 L496.6 117.9" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><path d="M593.4 117.9 L596.5 135.1" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M593.4 117.9 L596.5 135.1" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><path d="M525.5 71.9 L538.0 68.0 L552.0 68.0 L564.5 71.9" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M525.5 71.9 L538.0 68.0 L552.0 68.0 L564.5 71.9" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><rect x="495.6" y="97.4" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="501.0" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="508.8" y="74.0" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="569.7" y="74.0" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="577.5" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="582.9" y="97.4" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="545" y="176" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">3%</text>
            <text x="545" y="194" fill="#f8fafc" font-size="12" text-anchor="middle">base both ends</text>
            <text x="700" y="48" fill="#fbbf24" font-size="12.5" text-anchor="middle" font-weight="700">Class V</text>
            <path d="M648.5 135.1 L651.6 117.9 L656.3 103.1 L661.8 90.6 L669.6 79.7 L680.5 71.9 L693.0 68.0 L707.0 68.0 L719.5 71.9 L730.4 79.7 L738.2 90.6 L743.7 103.1 L748.4 117.9 L751.5 135.1" fill="none" stroke="#7f1d3a" stroke-width="21.060000000000002" stroke-linecap="round" stroke-linejoin="round" opacity="0.55" /><path d="M707.0 68.0 L719.5 71.9 L730.4 79.7 L738.2 90.6 L743.7 103.1 L748.4 117.9 L751.5 135.1" fill="none" stroke="#fecaca" stroke-width="13.26" stroke-linecap="round" stroke-linejoin="round" /><path d="M707.0 68.0 L719.5 71.9 L730.4 79.7 L738.2 90.6 L743.7 103.1 L748.4 117.9 L751.5 135.1" fill="none" stroke="#ef4444" stroke-width="11.31" stroke-linecap="round" stroke-linejoin="round" /><rect x="641.0" y="127.5" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="644.1" y="110.4" width="15.1" height="15.1" rx="4.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="650.6" y="97.4" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="656.0" y="84.9" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="663.8" y="74.0" width="11.5" height="11.5" rx="3.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="675.1" y="66.5" width="10.8" height="10.8" rx="3.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/><rect x="686.9" y="61.9" width="12.2" height="12.2" rx="4.0" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="700" y="176" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">2.5%</text>
            <text x="700" y="194" fill="#f8fafc" font-size="12" text-anchor="middle">teeth on one side</text>
            </g>
            <g transform="translate(20, 468)">
            <rect width="384" height="216" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">MAUK, 1942</text>
            <text x="20" y="54" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">I</text>
            <text x="60" y="54" fill="#f8fafc" font-size="12" text-anchor="start">Both sides, no teeth behind</text>
            <text x="20" y="81" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">II</text>
            <text x="60" y="81" fill="#f8fafc" font-size="12" text-anchor="start">Both sides, tooth behind one</text>
            <text x="20" y="108" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">III</text>
            <text x="60" y="108" fill="#f8fafc" font-size="12" text-anchor="start">Both sides, teeth behind both</text>
            <text x="20" y="135" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">IV</text>
            <text x="60" y="135" fill="#f8fafc" font-size="12" text-anchor="start">One side only</text>
            <text x="20" y="162" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">V</text>
            <text x="60" y="162" fill="#f8fafc" font-size="12" text-anchor="start">Anterior only</text>
            <text x="20" y="189" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">VI</text>
            <text x="60" y="189" fill="#f8fafc" font-size="12" text-anchor="start">Irregular spaces</text>
            </g>
            <g transform="translate(416, 468)">
            <rect width="384" height="216" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">THREE MORE</text>
            <text x="16" y="54" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Friedman, 1953</text>
            <text x="16" y="73" fill="#f8fafc" font-size="12" text-anchor="start">Anterior, Bounded, Cantilever (free end)</text>
            <text x="16" y="104" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Austin and Lidge, 1957</text>
            <text x="16" y="123" fill="#f8fafc" font-size="12" text-anchor="start">A, P, AP; B1 is bilateral construction</text>
            <text x="16" y="142" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">65,000 combinations (TP2)</text>
            <text x="16" y="173" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Wild (TP2)</text>
            <text x="16" y="192" fill="#f8fafc" font-size="12" text-anchor="start">Interruption, shortening, both</text>
            </g>
            </svg>'''

    elif "rpd_ch20_acp_classification" in ch_id:
        return '''<svg viewBox="0 0 820 586" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="586" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">ACP CLASSIFICATION OF PARTIAL EDENTULISM, 2002 (TPR p1113-1121)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="436" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">FROM EASIEST TO HARDEST: HEIGHT OF THE MANDIBLE FALLS</text>
            <text x="104" y="50" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Class I</text>
            <text x="104" y="68" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Minimal</text>
            <path d="M46 218 V108 Q104 92 162 108 V218 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M36 218 V104 M31 218 H41 M31 104 H41" fill="none" stroke="#7dd3fc" stroke-width="1.6" />
            <text x="104" y="167.0" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">21 mm</text>
            <text x="104" y="246" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Space</text>
            <text x="104" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">one arch, small</text>
            <text x="104" y="296" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Abutments</text>
            <text x="104" y="313" fill="#f8fafc" font-size="12" text-anchor="middle">sound</text>
            <text x="104" y="346" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Occlusion</text>
            <text x="104" y="363" fill="#f8fafc" font-size="12" text-anchor="middle">no therapy</text>
            <text x="104" y="396" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Maxilla</text>
            <text x="104" y="413" fill="#f8fafc" font-size="12" text-anchor="middle">type A</text>
            <path d="M200 44 V420" fill="none" stroke="#1e3a5f" stroke-width="1.5" />
            <text x="293" y="50" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Class II</text>
            <text x="293" y="68" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Moderate</text>
            <path d="M235 218 V132 Q293 116 351 132 V218 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M225 218 V128 M220 218 H230 M220 128 H230" fill="none" stroke="#7dd3fc" stroke-width="1.6" />
            <text x="293" y="179.0" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">16-20 mm</text>
            <text x="293" y="246" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Space</text>
            <text x="293" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">or a missing canine</text>
            <text x="293" y="296" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Abutments</text>
            <text x="293" y="313" fill="#f8fafc" font-size="12" text-anchor="middle">1-2 sextants</text>
            <text x="293" y="346" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Occlusion</text>
            <text x="293" y="363" fill="#f8fafc" font-size="12" text-anchor="middle">localized therapy</text>
            <text x="293" y="396" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Maxilla</text>
            <text x="293" y="413" fill="#f8fafc" font-size="12" text-anchor="middle">type A or B</text>
            <path d="M389 44 V420" fill="none" stroke="#1e3a5f" stroke-width="1.5" />
            <text x="482" y="50" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Class III</text>
            <text x="482" y="68" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Substantial</text>
            <path d="M424 218 V158 Q482 142 540 158 V218 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M414 218 V154 M409 218 H419 M409 154 H419" fill="none" stroke="#7dd3fc" stroke-width="1.6" />
            <text x="482" y="192.0" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">11-15 mm</text>
            <text x="482" y="246" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Space</text>
            <text x="482" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">over 3 teeth, 2 molars</text>
            <text x="482" y="296" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Abutments</text>
            <text x="482" y="313" fill="#f8fafc" font-size="12" text-anchor="middle">3 sextants, fair</text>
            <text x="482" y="346" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Occlusion</text>
            <text x="482" y="363" fill="#f8fafc" font-size="12" text-anchor="middle">rebuilt, same height</text>
            <text x="482" y="396" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Maxilla</text>
            <text x="482" y="413" fill="#f8fafc" font-size="12" text-anchor="middle">type C</text>
            <path d="M578 44 V420" fill="none" stroke="#1e3a5f" stroke-width="1.5" />
            <text x="671" y="50" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">Class IV</text>
            <text x="671" y="68" fill="#a7f3d0" font-size="12" text-anchor="middle" font-weight="700">Severe</text>
            <path d="M613 218 V182 Q671 166 729 182 V218 Z" fill="#fde68a" stroke="#fb7185" stroke-width="2.5" />
            <path d="M603 218 V178 M598 218 H608 M598 178 H608" fill="none" stroke="#7dd3fc" stroke-width="1.6" />
            <text x="671" y="204.0" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">10 mm</text>
            <text x="671" y="246" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Space</text>
            <text x="671" y="263" fill="#f8fafc" font-size="12" text-anchor="middle">extensive; defects</text>
            <text x="671" y="296" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Abutments</text>
            <text x="671" y="313" fill="#f8fafc" font-size="12" text-anchor="middle">4 or more, guarded</text>
            <text x="671" y="346" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Occlusion</text>
            <text x="671" y="363" fill="#f8fafc" font-size="12" text-anchor="middle">rebuilt, new height</text>
            <text x="671" y="396" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Maxilla</text>
            <text x="671" y="413" fill="#f8fafc" font-size="12" text-anchor="middle">type D</text>
            </g>
            <g transform="translate(20, 492)">
            <rect width="780" height="82" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="24" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">DO NOT CONFUSE</text>
            <text x="390" y="48" fill="#f8fafc" font-size="12.5" text-anchor="middle">Kennedy Class I is a bilateral free end. ACP Class I is the simplest patient.</text>
            <text x="390" y="68" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Kennedy shows where the spaces are. ACP shows how difficult the case is.</text>
            </g>
            </svg>'''

    elif "rpd_ch21_major_connector_design" in ch_id:
        return '''<svg viewBox="0 0 820 542" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="542" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">MAJOR CONNECTOR: DESIGN RULES (TPR p1126-1152; TP2 p347-356)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">UPPER: 6 mm CLEARANCE</text>
            <path d="M38.9 176.7 L43.4 152.4 L50.0 131.3 L57.7 113.6 L68.8 98.1 L84.3 87.0 L102.0 81.5 L122.0 81.5 L139.7 87.0 L155.2 98.1 L166.3 113.6 L174.0 131.3 L180.6 152.4 L185.1 176.7 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M27.0 176.7 L32.2 148.5 L39.9 124.0 L48.9 103.4 L61.7 85.3 L79.8 72.4 L100.4 66.0 L123.6 66.0 L144.2 72.4 L162.3 85.3 L175.1 103.4 L184.1 124.0 L191.8 148.5 L197.0 176.7" fill="none" stroke="#7f1d3a" stroke-width="36.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M44.0 177.3 L48.2 154.6 L54.3 135.0 L61.5 118.6 L71.8 104.1 L86.2 93.8 L102.7 88.7 L121.3 88.7 L137.8 93.8 L152.2 104.1 L162.5 118.6 L169.7 135.0 L175.8 154.6 L180.0 177.3" fill="none" stroke="#e2e8f0" stroke-width="23.5" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M44.0 177.3 L48.2 154.6 L54.3 135.0 L61.5 118.6 L71.8 104.1 L86.2 93.8 L102.7 88.7 L121.3 88.7 L137.8 93.8 L152.2 104.1 L162.5 118.6 L169.7 135.0 L175.8 154.6 L180.0 177.3" fill="none" stroke="#94a3b8" stroke-width="21.0" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M47.6 169.6 L112.0 166.8 L176.4 169.6" fill="none" stroke="#e2e8f0" stroke-width="20.7" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M47.6 169.6 L112.0 166.8 L176.4 169.6" fill="none" stroke="#94a3b8" stroke-width="18.2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M27.0 176.7 L32.2 148.5" fill="none" stroke="#f472b6" stroke-width="21.0" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="30.4" y="114.5" width="18.9" height="18.9" rx="6.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="39.5" y="94.0" width="18.9" height="18.9" rx="6.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="52.2" y="75.8" width="18.9" height="18.9" rx="6.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="70.9" y="63.5" width="17.8" height="17.8" rx="5.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="90.3" y="55.9" width="20.2" height="20.2" rx="6.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="113.5" y="55.9" width="20.2" height="20.2" rx="6.7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="135.3" y="63.5" width="17.8" height="17.8" rx="5.9" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="152.9" y="75.8" width="18.9" height="18.9" rx="6.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="165.7" y="94.0" width="18.9" height="18.9" rx="6.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="174.7" y="114.5" width="18.9" height="18.9" rx="6.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="179.4" y="136.1" width="24.9" height="24.9" rx="8.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="184.6" y="164.2" width="24.9" height="24.9" rx="8.3" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <path d="M163 131 L178 131" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" />
            <text x="234" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">6 mm or more</text>
            <text x="234" y="88" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">from the gum</text>
            <text x="234" y="110" fill="#f8fafc" font-size="13" text-anchor="start">Straight across</text>
            <text x="234" y="132" fill="#f8fafc" font-size="13" text-anchor="start">Symmetrical</text>
            <text x="234" y="154" fill="#f8fafc" font-size="13" text-anchor="start">Front border: valley</text>
            <text x="234" y="176" fill="#f8fafc" font-size="13" text-anchor="start">of the rugae</text>
            <text x="234" y="198" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Beaded; no relief</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LOWER: 3 mm + 5 mm = 8 mm</text>
            <path d="M44 205 C48 150 54 118 66 100 Q84 92 101 100 C104 130 110 160 120 180 Q144 188 189 176 L189 210 L44 210 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M80 42 Q84 38 88 43 C89 62 101 70 102 84 Q102 96 98 106 C96 140 90 170 83 186 C76 170 70 140 69 104 C66 84 74 60 80 42 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M108 126 C114.5 128.1 124.6 144.9 127 157.5 C127 170 118 171 114 168 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M146 100 V126 M141 100 H151 M141 126 H151" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M146 126 V168 M141 126 H151 M141 168 H151" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="156" y="118" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">3 mm</text>
            <text x="156" y="152" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">5 mm</text>
            <text x="154" y="200" fill="#f8fafc" font-size="12" text-anchor="middle">Floor</text>
            <text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Clearance 3 mm</text>
            <text x="222" y="88" fill="#f8fafc" font-size="13" text-anchor="start">Bar 5 mm</text>
            <text x="222" y="110" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Always relieved</text>
            <text x="222" y="132" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Never beaded</text>
            <text x="222" y="154" fill="#f8fafc" font-size="13" text-anchor="start">More relief:</text>
            <text x="222" y="176" fill="#f8fafc" font-size="13" text-anchor="start">distal extension;</text>
            <text x="222" y="198" fill="#f8fafc" font-size="13" text-anchor="start">sloping tissue</text>
            </g>
            <g transform="translate(20, 292)">
            <rect width="384" height="232" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CROSSING THE GINGIVAL MARGIN</text>
            <path d="M24 118 H360 V206 H24 Z" fill="#be5a6e" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.75"/>
            <path d="M30 62 Q68 48 106 62 Q112 96 96 122 Q68 144 40 122 Q24 96 30 62 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M112 62 Q150 48 188 62 Q194 96 178 122 Q150 144 122 122 Q106 96 112 62 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M194 62 Q232 48 270 62 Q276 96 260 122 Q232 144 204 122 Q188 96 194 62 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M276 62 Q314 48 352 62 Q358 96 342 122 Q314 144 286 122 Q270 96 276 62 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M24 176 H360 V194 H24 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M102 176 V84 H118 V176 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M118 162 H132 V176" fill="none" stroke="#fbbf24" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" />
            <text x="140" y="168" fill="#f8fafc" font-size="13" text-anchor="start" font-weight="700">90 degrees</text>
            <text x="192" y="219" fill="#a7f3d0" font-size="12.5" text-anchor="middle" font-weight="700">Border parallel to the margin; cross it at a right angle</text>
            </g>
            <g transform="translate(416, 292)">
            <rect width="384" height="232" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">BEADING (SECTION)</text>
            <path d="M24 128 C110 112 180 112 232 122 L242 136 L252 124 C290 128 330 138 360 150 L360 190 L24 190 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M24 128 C110 112 180 112 232 122 L242 136 L252 124 L252 112 C180 100 110 100 24 116 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <text x="120" y="92" fill="#f8fafc" font-size="13" text-anchor="middle">Major connector</text>
            <text x="318" y="178" fill="#f8fafc" font-size="12.5" text-anchor="middle">Soft palate</text>
            <path d="M242 138 L242 164" stroke="#fbbf24" stroke-width="1.6" fill="none" />
            <text x="242" y="180" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Bead</text>
            <text x="192" y="56" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">0.5 to 1 mm wide and deep, posterior border</text>
            <text x="192" y="210" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Fades out 6 mm from the gingival margin</text>
            </g>
            </svg>'''

    elif "rpd_ch21_maxillary_major_connectors" in ch_id:
        return '''<svg viewBox="0 0 820 910" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="910" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">MAXILLARY MAJOR CONNECTORS (TPR p1138-1150; TP2 p349-354)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">PALATAL BAR</text>
            <path d="M41.0 171.6 L45.3 147.9 L51.8 127.5 L59.3 110.3 L70.0 95.2 L85.1 84.4 L102.3 79.0 L121.7 79.0 L138.9 84.4 L154.0 95.2 L164.7 110.3 L172.2 127.5 L178.7 147.9 L183.0 171.6 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3 L50.7 100.3 L63.2 82.8 L80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3 L160.8 82.8 L173.3 100.3 L182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#7f1d3a" stroke-width="35.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M37.2 145.6 L78.0 138.8 L112.0 137.4 L146.0 138.8 L186.8 145.6" fill="none" stroke="#e2e8f0" stroke-width="9.9" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M37.2 145.6 L78.0 138.8 L112.0 137.4 L146.0 138.8 L186.8 145.6" fill="none" stroke="#94a3b8" stroke-width="7.5" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M32.9 134.6 L36.0 153.6" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M191.1 134.6 L188.0 153.6" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="17.3" y="159.5" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="32.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="41.5" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="54.0" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="72.0" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="90.9" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="113.5" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="134.7" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="151.6" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="164.1" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="172.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="182.5" y="159.5" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Narrow half oval</text>
            <text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Interim denture</text>
            <text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Short Class III</text>
            <text x="222" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Bulky</text>
            <text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Little support</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">PALATAL STRAP</text>
            <path d="M41.0 171.6 L45.3 147.9 L51.8 127.5 L59.3 110.3 L70.0 95.2 L85.1 84.4 L102.3 79.0 L121.7 79.0 L138.9 84.4 L154.0 95.2 L164.7 110.3 L172.2 127.5 L178.7 147.9 L183.0 171.6 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3 L50.7 100.3 L63.2 82.8 L80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3 L160.8 82.8 L173.3 100.3 L182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#7f1d3a" stroke-width="35.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M46.7 137.4 L78.0 132.0 L112.0 130.6 L146.0 132.0 L186.8 140.2" fill="none" stroke="#e2e8f0" stroke-width="25.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M46.7 137.4 L78.0 132.0 L112.0 130.6 L146.0 132.0 L186.8 140.2" fill="none" stroke="#94a3b8" stroke-width="23.1" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M189.5 144.1 L194.6 171.6" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="17.3" y="159.5" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="22.4" y="132.0" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="32.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="41.5" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="54.0" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="72.0" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="90.9" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="113.5" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="134.7" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="151.6" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="164.1" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="172.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="222" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">8 mm or wider</text>
            <text x="222" y="90" fill="#f8fafc" font-size="13" text-anchor="start">Three planes</text>
            <text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Class II and III</text>
            <text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Most versatile</text>
            <text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Not over a torus</text>
            </g>
            <g transform="translate(20, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">BROAD PLATE (TP2)</text>
            <path d="M41.0 171.6 L45.3 147.9 L51.8 127.5 L59.3 110.3 L70.0 95.2 L85.1 84.4 L102.3 79.0 L121.7 79.0 L138.9 84.4 L154.0 95.2 L164.7 110.3 L172.2 127.5 L178.7 147.9 L183.0 171.6 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3 L50.7 100.3 L63.2 82.8 L80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3 L160.8 82.8 L173.3 100.3 L182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#7f1d3a" stroke-width="35.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M48.1 110.2 L71.2 102.1 L112.0 99.4 L152.8 102.1 L175.9 110.2 L185.4 167.4 L112.0 164.6 L38.6 167.4 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M29.4 171.6 L34.5 144.1" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M189.5 144.1 L194.6 171.6" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="32.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="41.5" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="54.0" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="72.0" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="90.9" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="113.5" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="134.7" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="151.6" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="164.1" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="172.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Thin, broad</text>
            <text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Class I, little</text>
            <text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">resorption</text>
            <text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Strong abutments</text>
            <text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Hyperplasia</text>
            </g>
            <g transform="translate(416, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DOUBLE PALATAL BAR</text>
            <path d="M41.0 171.6 L45.3 147.9 L51.8 127.5 L59.3 110.3 L70.0 95.2 L85.1 84.4 L102.3 79.0 L121.7 79.0 L138.9 84.4 L154.0 95.2 L164.7 110.3 L172.2 127.5 L178.7 147.9 L183.0 171.6 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3 L50.7 100.3 L63.2 82.8 L80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3 L160.8 82.8 L173.3 100.3 L182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#7f1d3a" stroke-width="35.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M44.0 159.2 L52.2 121.1 L65.8 104.8 L90.2 98.0 L133.8 98.0 L158.2 104.8 L171.8 121.1 L180.0 159.2" fill="none" stroke="#e2e8f0" stroke-width="12.0" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M44.0 159.2 L52.2 121.1 L65.8 104.8 L90.2 98.0 L133.8 98.0 L158.2 104.8 L171.8 121.1 L180.0 159.2" fill="none" stroke="#94a3b8" stroke-width="9.5" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M41.3 160.6 L112.0 156.5 L182.7 160.6" fill="none" stroke="#e2e8f0" stroke-width="9.2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M41.3 160.6 L112.0 156.5 L182.7 160.6" fill="none" stroke="#94a3b8" stroke-width="6.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M34.5 144.1 L42.0 120.3" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M182.0 120.3 L189.5 144.1" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="17.3" y="159.5" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="41.5" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="54.0" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="72.0" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="90.9" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="113.5" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="134.7" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="151.6" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="164.1" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="182.5" y="159.5" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Ring, open centre</text>
            <text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Inoperable torus</text>
            <text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Widely separated</text>
            <text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">abutments</text>
            <text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Little support</text>
            </g>
            <g transform="translate(20, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">HORSESHOE</text>
            <path d="M41.0 171.6 L45.3 147.9 L51.8 127.5 L59.3 110.3 L70.0 95.2 L85.1 84.4 L102.3 79.0 L121.7 79.0 L138.9 84.4 L154.0 95.2 L164.7 110.3 L172.2 127.5 L178.7 147.9 L183.0 171.6 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3 L50.7 100.3 L63.2 82.8 L80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3 L160.8 82.8 L173.3 100.3 L182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#7f1d3a" stroke-width="35.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M46.0 172.1 L50.0 150.1 L56.0 131.1 L62.9 115.1 L72.9 101.0 L87.0 91.0 L103.0 86.0 L121.0 86.0 L137.0 91.0 L151.1 101.0 L161.1 115.1 L168.0 131.1 L174.0 150.1 L178.0 172.1" fill="none" stroke="#e2e8f0" stroke-width="22.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M46.0 172.1 L50.0 150.1 L56.0 131.1 L62.9 115.1 L72.9 101.0 L87.0 91.0 L103.0 86.0 L121.0 86.0 L137.0 91.0 L151.1 101.0 L161.1 115.1 L168.0 131.1 L174.0 150.1 L178.0 172.1" fill="none" stroke="#94a3b8" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="17.3" y="159.5" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="22.4" y="132.0" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="32.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="41.5" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="54.0" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="151.6" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="164.1" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="172.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="177.4" y="132.0" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="182.5" y="159.5" width="24.2" height="24.2" rx="8.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">6 to 8 mm on palate</text>
            <text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Class IV</text>
            <text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Torus, deep bite</text>
            <text x="222" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Open end flexes</text>
            <text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">No distal extension</text>
            </g>
            <g transform="translate(416, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CLOSED HORSESHOE</text>
            <path d="M41.0 171.6 L45.3 147.9 L51.8 127.5 L59.3 110.3 L70.0 95.2 L85.1 84.4 L102.3 79.0 L121.7 79.0 L138.9 84.4 L154.0 95.2 L164.7 110.3 L172.2 127.5 L178.7 147.9 L183.0 171.6 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3 L50.7 100.3 L63.2 82.8 L80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3 L160.8 82.8 L173.3 100.3 L182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#7f1d3a" stroke-width="35.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M46.0 172.1 L50.0 150.1 L56.0 131.1 L62.9 115.1 L72.9 101.0 L87.0 91.0 L103.0 86.0 L121.0 86.0 L137.0 91.0 L151.1 101.0 L161.1 115.1 L168.0 131.1 L174.0 150.1 L178.0 172.1" fill="none" stroke="#e2e8f0" stroke-width="22.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M46.0 172.1 L50.0 150.1 L56.0 131.1 L62.9 115.1 L72.9 101.0 L87.0 91.0 L103.0 86.0 L121.0 86.0 L137.0 91.0 L151.1 101.0 L161.1 115.1 L168.0 131.1 L174.0 150.1 L178.0 172.1" fill="none" stroke="#94a3b8" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M49.4 164.6 L112.0 161.9 L174.6 164.6" fill="none" stroke="#e2e8f0" stroke-width="20.1" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M49.4 164.6 L112.0 161.9 L174.6 164.6" fill="none" stroke="#94a3b8" stroke-width="17.7" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M29.4 171.6 L34.5 144.1" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M189.5 144.1 L194.6 171.6" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="32.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="41.5" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="54.0" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="151.6" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="164.1" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="172.8" y="111.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Two straps joined</text>
            <text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Many teeth lost</text>
            <text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">with a torus</text>
            <text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Class I, II, IV</text>
            <text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Phonetics</text>
            </g>
            <g transform="translate(20, 688)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">COMPLETE PALATE</text>
            <path d="M41.0 171.6 L45.3 147.9 L51.8 127.5 L59.3 110.3 L70.0 95.2 L85.1 84.4 L102.3 79.0 L121.7 79.0 L138.9 84.4 L154.0 95.2 L164.7 110.3 L172.2 127.5 L178.7 147.9 L183.0 171.6 Z" fill="#7f1d3a" stroke="none" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3 L50.7 100.3 L63.2 82.8 L80.7 70.3 L100.7 64.0 L123.3 64.0 L143.3 70.3 L160.8 82.8 L173.3 100.3 L182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#7f1d3a" stroke-width="35.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.55"/>
            <path d="M41.0 172.4 L45.3 148.2 L51.8 127.3 L59.3 109.7 L70.0 94.2 L85.1 83.2 L102.3 77.7 L121.7 77.7 L138.9 83.2 L154.0 94.2 L164.7 109.7 L172.2 127.3 L178.7 148.2 L183.0 172.4 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M29.4 171.6 L34.5 144.1 L42.0 120.3" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M182.0 120.3 L189.5 144.1 L194.6 171.6" fill="none" stroke="#f472b6" stroke-width="20.4" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="41.5" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="54.0" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="72.0" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="90.9" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="113.5" y="54.2" width="19.6" height="19.6" rx="6.5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="134.7" y="61.6" width="17.3" height="17.3" rx="5.8" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="151.6" y="73.6" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <rect x="164.1" y="91.1" width="18.4" height="18.4" rx="6.1" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>
            <text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Whole hard palate</text>
            <text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Best rigidity</text>
            <text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Long Class I</text>
            <text x="222" y="138" fill="#f8fafc" font-size="13" text-anchor="start">Bead, no post dam</text>
            <text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Tissue reaction</text>
            </g>
            <g transform="translate(416, 688)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">BY KENNEDY CLASS (TPR)</text>
            <text x="24" y="60" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Class I</text>
            <text x="24" y="94" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Class II</text>
            <text x="24" y="128" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Class III</text>
            <text x="24" y="162" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Class IV</text>
            <text x="112" y="60" fill="#f8fafc" font-size="13" text-anchor="start">Closed horseshoe, complete palate</text>
            <text x="112" y="94" fill="#f8fafc" font-size="13" text-anchor="start">Palatal strap, closed horseshoe</text>
            <text x="112" y="128" fill="#f8fafc" font-size="13" text-anchor="start">Palatal strap, palatal bar</text>
            <text x="112" y="162" fill="#f8fafc" font-size="13" text-anchor="start">Horseshoe, closed horseshoe,</text>
            <text x="112" y="180" fill="#f8fafc" font-size="13" text-anchor="start">complete palate</text>
            </g>
            </svg>'''

    elif "rpd_ch21_mandibular_major_connectors" in ch_id:
        return '''<svg viewBox="0 0 820 746" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="746" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">MANDIBULAR MAJOR CONNECTORS IN SECTION (TPR p1152-1166; TP2 p356-360)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="220" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LINGUAL BAR</text>
            <path d="M44 205 C48 150 54 118 66 100 Q84 92 101 100 C104 130 110 160 120 180 Q144 188 189 176 L189 210 L44 210 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M80 42 Q84 38 88 43 C89 62 101 70 102 84 Q102 96 98 106 C96 140 90 170 83 186 C76 170 70 140 69 104 C66 84 74 60 80 42 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M108 126 C114.5 128.1 124.6 144.9 127 157.5 C127 170 118 171 114 168 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <text x="212" y="72" fill="#f8fafc" font-size="13" text-anchor="start">Half pear</text>
            <text x="212" y="98" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">8 mm of space</text>
            <text x="212" y="124" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Most common</text>
            <text x="212" y="150" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">No tooth contact</text>
            <text x="212" y="176" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Not with tori</text>
            <text x="30" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Lip</text>
            <text x="134" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Tongue</text>
            <path d="M148 100 V126 M143 100 H153 M143 126 H153" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="156" y="118" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">3</text>
            <path d="M148 126 V168 M143 126 H153 M143 168 H153" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="156" y="152" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">5</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="220" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">SUBLINGUAL BAR</text>
            <path d="M44 205 C48 150 54 118 66 100 Q84 92 101 100 C104 130 110 160 120 180 Q144 188 189 176 L189 210 L44 210 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M80 42 Q84 38 88 43 C89 62 101 70 102 84 Q102 96 98 106 C96 140 90 170 83 186 C76 170 70 140 69 104 C66 84 74 60 80 42 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M115 158 C122 148 142 156 154 166 C162 176 152 184 140 180 C130 176 118 174 115 158 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <text x="212" y="72" fill="#f8fafc" font-size="13" text-anchor="start">Kidney shape (TPR)</text>
            <text x="212" y="98" fill="#f8fafc" font-size="13" text-anchor="start">Lies deeper</text>
            <text x="212" y="124" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Little space</text>
            <text x="212" y="150" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Lingual undercut</text>
            <text x="212" y="176" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Not with tori</text>
            <text x="30" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Lip</text>
            <text x="134" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Tongue</text>
            </g>
            <g transform="translate(20, 276)">
            <rect width="384" height="220" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LINGUAL PLATE</text>
            <path d="M44 205 C48 150 54 118 66 100 Q84 92 101 100 C104 130 110 160 120 180 Q144 188 189 176 L189 210 L44 210 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M80 42 Q84 38 88 43 C89 62 101 70 102 84 Q102 96 98 106 C96 140 90 170 83 186 C76 170 70 140 69 104 C66 84 74 60 80 42 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M94 64 C105 72 107 84 107 100 C109 116 118 130 126 150 C130 168 120 174 114 168 C108 140 103 120 102 100 L102 84 Q101 73 94 64 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <text x="212" y="72" fill="#f8fafc" font-size="13" text-anchor="start">Pear + thin plate</text>
            <text x="212" y="98" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Most rigid</text>
            <text x="212" y="124" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Weak teeth</text>
            <text x="212" y="150" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">High frenum, tori</text>
            <text x="212" y="176" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Decalcification</text>
            <text x="30" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Lip</text>
            <text x="134" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Tongue</text>
            </g>
            <g transform="translate(416, 276)">
            <rect width="384" height="220" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DOUBLE LINGUAL BAR</text>
            <path d="M44 205 C48 150 54 118 66 100 Q84 92 101 100 C104 130 110 160 120 180 Q144 188 189 176 L189 210 L44 210 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M80 42 Q84 38 88 43 C89 62 101 70 102 84 Q102 96 98 106 C96 140 90 170 83 186 C76 170 70 140 69 104 C66 84 74 60 80 42 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M108 126 C114.5 128.1 124.6 144.9 127 157.5 C127 170 118 171 114 168 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M95 66 Q107 66 106 76 Q105 82 102 82 Q100 73 95 66 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <text x="212" y="72" fill="#f8fafc" font-size="13" text-anchor="start">Kennedy's bar</text>
            <text x="212" y="98" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Upper: 2-3 mm x 1</text>
            <text x="212" y="124" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Crowding</text>
            <text x="212" y="150" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Diastema</text>
            <text x="212" y="176" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Annoys the tongue</text>
            <text x="30" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Lip</text>
            <text x="134" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Tongue</text>
            </g>
            <g transform="translate(20, 506)">
            <rect width="384" height="220" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CINGULUM BAR (TP2)</text>
            <path d="M44 205 C48 150 54 118 66 100 Q84 92 101 100 C104 130 110 160 120 180 Q144 188 189 176 L189 210 L44 210 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M80 42 Q84 38 88 43 C89 62 101 70 102 84 Q102 96 98 106 C96 140 90 170 83 186 C76 170 70 140 69 104 C66 84 74 60 80 42 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M95 66 Q107 66 106 76 Q105 82 102 82 Q100 73 95 66 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <text x="212" y="72" fill="#f8fafc" font-size="13" text-anchor="start">On the cingula</text>
            <text x="212" y="98" fill="#f8fafc" font-size="13" text-anchor="start">Alone, or with a</text>
            <text x="212" y="124" fill="#f8fafc" font-size="13" text-anchor="start">lingual bar</text>
            <text x="212" y="150" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Large embrasures</text>
            <text x="212" y="176" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Diastema</text>
            <text x="30" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Lip</text>
            <text x="134" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Tongue</text>
            </g>
            <g transform="translate(416, 506)">
            <rect width="384" height="220" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LABIAL BAR</text>
            <path d="M44 205 C48 150 54 118 66 100 Q84 92 101 100 C104 130 110 160 120 180 Q144 188 189 176 L189 210 L44 210 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M80 42 Q84 38 88 43 C89 62 101 70 102 84 Q102 96 98 106 C96 140 90 170 83 186 C76 170 70 140 69 104 C66 84 74 60 80 42 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M54 122 C46.5 124.5 36.6 144.5 35 159.5 C35 174 46 175 50 172 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <text x="212" y="72" fill="#f8fafc" font-size="13" text-anchor="start">Longer and thicker</text>
            <text x="212" y="98" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Lingual inclination</text>
            <text x="212" y="124" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Undercut, big tori</text>
            <text x="212" y="150" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Distorts the lip</text>
            <text x="212" y="176" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Last choice</text>
            <text x="30" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Lip</text>
            <text x="134" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Tongue</text>
            </g>
            </svg>'''

    elif "rpd_ch21_minor_connectors" in ch_id:
        return '''<svg viewBox="0 0 820 640" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="640" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">MINOR CONNECTORS, TISSUE STOP AND FINISH LINES (TPR p1167-1179; TP2 p360-365)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="230" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LATTICEWORK (FROM ABOVE)</text>
            <path d="M96 62 C150 48 320 50 344 92 C352 130 320 152 230 150 L96 146 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.7"/>
            <path d="M28 66 Q60 48 92 66 Q102 104 90 142 Q60 158 30 142 Q18 104 28 66 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" />
            <text x="60" y="108" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">Abutment</text>
            <path d="M96 104 L340 104" stroke="#fda4af" stroke-width="1.4" fill="none" stroke-dasharray="5 5"/>
            <path d="M94 76 H290 M94 132 H290" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M140 76 V132" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M190 76 V132" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M240 76 V132" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M290 76 V132" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" />
            <rect x="284" y="96" width="14" height="14" fill="#fbbf24" stroke="#0b1329"/>
            <text x="192" y="176" fill="#f8fafc" font-size="12.5" text-anchor="middle">Two long struts off the crest; cross struts between teeth</text>
            <text x="192" y="196" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Tissue stop: 2 mm square at the back end</text>
            <text x="192" y="217" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Strongest hold, easiest to reline</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="230" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MESH (FROM ABOVE)</text>
            <path d="M96 62 C150 48 320 50 344 92 C352 130 320 152 230 150 L96 146 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.7"/>
            <path d="M28 66 Q60 48 92 66 Q102 104 90 142 Q60 158 30 142 Q18 104 28 66 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" />
            <text x="60" y="108" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">Abutment</text>
            <path d="M94 70 H296 V138 H94 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <circle cx="108" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="108" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="108" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="126" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="126" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="126" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="144" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="144" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="144" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="162" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="162" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="162" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="180" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="180" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="180" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="198" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="198" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="198" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="216" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="216" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="216" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="234" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="234" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="234" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="252" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="252" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="252" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="270" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="270" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="270" cy="126" r="4.5" fill="#7f1d3a"/>
            <circle cx="288" cy="82" r="4.5" fill="#7f1d3a"/>
            <circle cx="288" cy="104" r="4.5" fill="#7f1d3a"/>
            <circle cx="288" cy="126" r="4.5" fill="#7f1d3a"/>
            <rect x="286" y="103" width="14" height="14" fill="#fbbf24" stroke="#0b1329"/>
            <text x="192" y="176" fill="#f8fafc" font-size="12.5" text-anchor="middle">Metal sheet with small holes; relief below</text>
            <text x="192" y="196" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Also needs a tissue stop</text>
            <text x="192" y="217" fill="#fca5a5" font-size="13" text-anchor="middle" font-weight="700">Weaker hold than latticework</text>
            </g>
            <g transform="translate(20, 286)">
            <rect width="384" height="234" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LATTICE BASE (SECTION)</text>
            <path d="M120 152 C150 142 230 140 262 146 L330 158 C338 110 300 66 230 62 C170 60 124 80 120 142 Z" fill="#f472b6" stroke="#fbcfe8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M24 160 C100 150 130 130 190 128 C260 126 310 150 360 158 V186 H24 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M24 160 C66 156 96 150 120 141 L126 104 L112 96 C96 124 60 140 24 146 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M140 116 h14" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M176 106 h14" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M212 104 h14" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M248 108 h14" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M284 122 h14" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M120 112 H138" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M112 94 L84 66" stroke="#fbbf24" stroke-width="1.6" fill="none" />
            <text x="16" y="60" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">External: under 90</text>
            <path d="M120 144 L104 180" stroke="#fbbf24" stroke-width="1.6" fill="none" />
            <text x="40" y="200" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">Internal: edge of the relief wax</text>
            <text x="228" y="84" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">Acrylic</text>
            <text x="50" y="151" fill="#0b1329" font-size="12.5" text-anchor="start" font-weight="700">Metal</text>
            <text x="192" y="220" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Acrylic flows under the lattice: two finish lines</text>
            </g>
            <g transform="translate(416, 286)">
            <rect width="384" height="234" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">BEAD, WIRE OR NAIL HEAD (SECTION)</text>
            <path d="M112 124 C150 126 220 124 262 130 L334 148 C338 100 300 62 230 60 C170 58 122 72 112 118 Z" fill="#f472b6" stroke="#fbcfe8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M24 160 C100 150 130 130 190 128 C260 126 310 150 360 158 V186 H24 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" opacity="0.8"/>
            <path d="M24 160 C100 150 130 130 190 128 C260 126 310 150 344 156 L336 142 C300 132 250 114 190 114 C150 114 128 120 116 126 L110 100 C90 126 60 140 24 146 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <circle cx="140" cy="112" r="5" fill="#94a3b8" stroke="#e2e8f0"/>
            <circle cx="164" cy="107" r="5" fill="#94a3b8" stroke="#e2e8f0"/>
            <circle cx="190" cy="106" r="5" fill="#94a3b8" stroke="#e2e8f0"/>
            <circle cx="216" cy="107" r="5" fill="#94a3b8" stroke="#e2e8f0"/>
            <circle cx="242" cy="111" r="5" fill="#94a3b8" stroke="#e2e8f0"/>
            <circle cx="268" cy="118" r="5" fill="#94a3b8" stroke="#e2e8f0"/>
            <circle cx="294" cy="127" r="5" fill="#94a3b8" stroke="#e2e8f0"/>
            <path d="M110 98 L84 66" stroke="#fbbf24" stroke-width="1.6" fill="none" />
            <text x="16" y="60" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">External only</text>
            <text x="228" y="86" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">Acrylic</text>
            <text x="192" y="200" fill="#f8fafc" font-size="12.5" text-anchor="middle">Metal touches the ridge: no relief, no internal line</text>
            <text x="192" y="220" fill="#fca5a5" font-size="13" text-anchor="middle" font-weight="700">Weakest hold; cannot be relined</text>
            </g>
            <g transform="translate(20, 530)">
            <rect width="780" height="92" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">FOUR TYPES OF MINOR CONNECTOR</text>
            <text x="390" y="50" fill="#f8fafc" font-size="14" text-anchor="middle" font-weight="700">1 Clasp assembly   |   2 Auxiliary rest   |   3 Denture base   |   4 Approach arm</text>
            <text x="390" y="74" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">All rigid except the approach arm. Never on a convex lingual surface.</text>
            </g>
            </svg>'''

    elif "rpd_ch21_rests_occlusal_rest" in ch_id:
        return '''<svg viewBox="0 0 820 578" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="578" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">OCCLUSAL REST AND REST SEAT (TPR p1180-1192; TP2 p365-368)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="252" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">OUTLINE (OCCLUSAL VIEW)</text>
            <path d="M86 66 Q160 40 236 62 Q262 120 240 184 Q160 210 84 186 Q58 124 86 66 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M98 122 Q160 112 226 122 M160 76 Q152 122 162 176" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M246 92 Q256 122 247 156 Q212 146 186 128 Q180 122 186 116 Q212 98 246 92 Z" fill="#38bdf8" stroke="#0369a1" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <circle cx="204" cy="122" r="4.5" fill="#0b1329"/>
            <path d="M184 216 H250 M184 211 V221 M250 211 V221" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="217" y="236" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">1/3 to 1/2</text>
            <path d="M276 92 V156 M271 92 H281 M271 156 H281" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="286" y="120" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">1/2 of the</text>
            <text x="286" y="138" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">cusp width</text>
            <path d="M204 122 L120 150" stroke="#0b1329" stroke-width="1.4" fill="none" />
            <text x="82" y="164" fill="#0b1329" font-size="12.5" text-anchor="start" font-weight="700">Deepest</text>
            <text x="24" y="236" fill="#a7f3d0" font-size="12.5" text-anchor="start" font-weight="700">Base at the marginal ridge</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="252" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CORRECT (PROXIMAL SECTION)</text>
            <path d="M92 236 C70 180 72 100 90 74 Q108 56 126 84 Q142 118 166 116 Q184 112 198 96 C212 140 206 190 196 236 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M126 84 Q142 118 166 116 Q184 112 198 96 Q206 110 207 128 L207 214 H220 V120 Q220 84 196 78 Q176 78 126 84 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M150 158 V216 M143 206 L150 218 L157 206" fill="none" stroke="#16a34a" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M238 79 V98 M233 79 H243 M233 98 H243" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="248" y="86" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">1 to 1.5 mm</text>
            <text x="248" y="104" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">at the ridge</text>
            <text x="248" y="146" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Angle under 90</text>
            <text x="248" y="168" fill="#f8fafc" font-size="13" text-anchor="start">Force goes down</text>
            <text x="248" y="186" fill="#f8fafc" font-size="13" text-anchor="start">the long axis</text>
            </g>
            <g transform="translate(20, 308)">
            <rect width="384" height="252" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">TYPES AND RESTORATIONS</text>
            <text x="24" y="60" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Primary rest</text>
            <text x="24" y="84" fill="#f8fafc" font-size="13" text-anchor="start">On the clasp assembly: support</text>
            <text x="24" y="108" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Secondary (auxiliary) rest</text>
            <text x="24" y="132" fill="#f8fafc" font-size="13" text-anchor="start">Away from the clasp: indirect retention</text>
            <text x="24" y="156" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">By area</text>
            <text x="24" y="180" fill="#f8fafc" font-size="13" text-anchor="start">Occlusal, lingual (cingulum), incisal</text>
            <text x="24" y="204" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Restorations</text>
            <text x="24" y="228" fill="#f8fafc" font-size="13" text-anchor="start">Cast: cut in wax. Amalgam: interim only</text>
            </g>
            <g transform="translate(416, 308)">
            <rect width="384" height="252" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">WRONG (PROXIMAL SECTION)</text>
            <path d="M92 236 C70 180 72 100 90 74 Q108 56 126 84 L150 92 L198 124 C212 140 206 190 196 236 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M126 84 L150 92 L198 124 L207 134 V214 H220 V116 Q214 92 180 84 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M160 66 L222 82 M212 72 L224 83 L209 88" fill="none" stroke="#fca5a5" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" />
            <text x="248" y="86" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Angle over 90</text>
            <text x="248" y="110" fill="#f8fafc" font-size="13" text-anchor="start">Inclined plane:</text>
            <text x="248" y="130" fill="#f8fafc" font-size="13" text-anchor="start">rest slips off,</text>
            <text x="248" y="150" fill="#f8fafc" font-size="13" text-anchor="start">tooth is moved,</text>
            <text x="248" y="170" fill="#f8fafc" font-size="13" text-anchor="start">pain, bone loss</text>
            </g>
            </svg>'''

    elif "rpd_ch21_canine_lingual_incisal_rests" in ch_id:
        return '''<svg viewBox="0 0 820 578" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="578" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">CANINE RESTS: LINGUAL AND INCISAL (TPR p1192-1203; TP2 p368-370)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="252" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LINGUAL REST: LINGUAL VIEW</text>
            <path d="M112 40 C130 52 164 84 170 112 C172 146 152 172 148 196 L148 224 H76 L76 196 C72 172 52 146 54 112 C60 84 94 52 112 40 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M72 196 Q112 214 152 196 V224 H72 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M74 188 Q84 156 112 146 Q140 156 150 188" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M70 160 Q88 128 112 122 Q136 128 154 160 Q136 150 112 142 Q88 150 70 160 Z" fill="#38bdf8" stroke="#0369a1" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M88 236 H136 M88 231 V241 M136 231 V241" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="146" y="240" fill="#fbbf24" font-size="12.5" text-anchor="start" font-weight="700">2.5 to 3 mm</text>
            <text x="190" y="70" fill="#f8fafc" font-size="13" text-anchor="start">Half-moon outline</text>
            <text x="190" y="94" fill="#f8fafc" font-size="13" text-anchor="start">Broad inverted V</text>
            <text x="190" y="118" fill="#f8fafc" font-size="13" text-anchor="start">Apex towards the edge</text>
            <text x="190" y="142" fill="#f8fafc" font-size="13" text-anchor="start">Above the cingulum</text>
            <text x="190" y="166" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Maxillary canine</text>
            <text x="190" y="190" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Low caries, clean mouth</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="252" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LINGUAL REST: SECTION</text>
            <path d="M66 48 C54 90 46 140 54 190 L54 226 H140 V190 C146 170 136 150 120 142 L98 160 L92 104 C84 80 76 62 66 48 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M54 196 Q46 210 44 226 H54 Z M140 192 Q150 206 152 226 H140 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M92 104 L98 160" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M98 160 L120 142" fill="none" stroke="#fbbf24" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M96 120 L176 84" stroke="#38bdf8" stroke-width="1.6" fill="none" />
            <text x="182" y="78" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Labial incline: parallel</text>
            <text x="182" y="96" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">to the labial surface</text>
            <path d="M110 150 L176 140" stroke="#fbbf24" stroke-width="1.6" fill="none" />
            <text x="182" y="134" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Lingual incline: from the</text>
            <text x="182" y="152" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">top of the cingulum</text>
            <path d="M98 162 L176 186" stroke="#f8fafc" stroke-width="1.6" fill="none" />
            <text x="182" y="190" fill="#f8fafc" font-size="13" text-anchor="start" font-weight="700">Apex: deepest point</text>
            <text x="182" y="214" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">2 mm wide, 1.5 mm deep</text>
            <text x="16" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Lip</text>
            <text x="104" y="60" fill="#7dd3fc" font-size="12.5" text-anchor="start">Tongue</text>
            </g>
            <g transform="translate(20, 308)">
            <rect width="384" height="252" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">INCISAL REST</text>
            <g transform="translate(0, 12)">
            <path d="M112 44 L124 52 Q128 82 138 84 Q148 84 152 70 L160 76 C170 92 172 104 170 118 C168 150 152 172 148 196 L148 224 H76 L76 196 C72 172 52 146 54 112 C60 84 94 52 112 44 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M72 196 Q112 214 152 196 V224 H72 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M124 52 Q128 82 138 84 Q148 84 152 70 Z" fill="#38bdf8" stroke="#0369a1" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M124 38 H152 M124 33 V43 M152 33 V43" fill="none" stroke="#fbbf24" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" />
            <text x="158" y="43" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">2.5 mm wide</text>
            <path d="M140 74 L184 74" stroke="#fbbf24" stroke-width="1.6" fill="none" />
            <text x="190" y="78" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">1.5 mm deep</text>
            <path d="M161 86 L184 102" stroke="#fbbf24" stroke-width="1.6" fill="none" />
            <text x="190" y="106" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">1.5 to 2 mm from the angle</text>
            <text x="190" y="134" fill="#f8fafc" font-size="13" text-anchor="start">Mandibular canine</text>
            <text x="190" y="158" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Bar clasp: mesioincisal</text>
            <text x="190" y="182" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Others: distoincisal</text>
            <text x="190" y="206" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Never on a cast crown</text>
            </g>
            </g>
            <g transform="translate(416, 308)">
            <rect width="384" height="252" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192.0" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">WHY LINGUAL IS PREFERRED</text>
            <path d="M98 52 C120 70 128 100 122 128 L110 214 Q98 226 86 214 L74 128 C68 100 76 70 98 52 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <circle cx="98" cy="180" r="5" fill="#0b1329"/>
            <path d="M164 58 L126 72 M136 61 L125 73 L140 76" fill="none" stroke="#fca5a5" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M58 72 V180 M53 72 H63 M53 180 H63" fill="none" stroke="#fca5a5" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" />
            <text x="98" y="242" fill="#fca5a5" font-size="13" text-anchor="middle" font-weight="700">Incisal: long lever, tips</text>
            <path d="M280 52 C302 70 310 100 304 128 L292 214 Q280 226 268 214 L256 128 C250 100 258 70 280 52 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" />
            <circle cx="280" cy="180" r="5" fill="#0b1329"/>
            <path d="M346 104 L308 118 M318 107 L307 119 L322 122" fill="none" stroke="#a7f3d0" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" />
            <path d="M240 118 V180 M235 118 H245 M235 180 H245" fill="none" stroke="#a7f3d0" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" />
            <text x="280" y="242" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Lingual: short lever</text>
            <text x="188" y="178" fill="#f8fafc" font-size="12" text-anchor="middle">Centre of</text>
            <text x="188" y="193" fill="#f8fafc" font-size="12" text-anchor="middle">rotation</text>
            <path d="M110 180 L150 180" stroke="#64748b" stroke-width="1.6" fill="none" />
            </g>
            </svg>'''

    elif "rpd_ch21_direct_retainers_clasp_assembly" in ch_id:
        return '''<svg viewBox="0 0 820 548" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="548" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">CLASP ASSEMBLY AND CONE THEORY (TPR p1210-1219; TP2 p372-375)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CLASP ASSEMBLY: OCCLUSAL VIEW</text>
            <rect x="177" y="182" width="42" height="36" rx="10" fill="#be5a6e" opacity="0.8"/><text x="198.0" y="204.0" fill="#f8fafc" font-size="12" text-anchor="middle">Space</text><circle cx="112" cy="128" r="44" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M98 128 H126 M112 114 V142" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M166 128 L166 194" fill="none" stroke="#e2e8f0" stroke-width="15.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M166 128 L166 194" fill="none" stroke="#94a3b8" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/><path d="M164.0 128.0 A52 52 0 0 1 67.0 154.0" fill="none" stroke="#e2e8f0" stroke-width="11.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M164.0 128.0 A52 52 0 0 1 67.0 154.0" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path d="M164.0 128.0 A52 52 0 0 0 141.8 85.4" fill="none" stroke="#38bdf8" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/><path d="M141.8 85.4 A52 52 0 0 0 98.5 77.8" fill="none" stroke="#fbbf24" stroke-width="8.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M98.5 77.8 A52 52 0 0 0 67.0 102.0" fill="none" stroke="#22c55e" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M164 128 L144 128" fill="none" stroke="#e2e8f0" stroke-width="11.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M164 128 L144 128" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><circle cx="142" cy="128" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><text x="222" y="66" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Retentive terminal</text><text x="222" y="90" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Shoulder</text><text x="222" y="114" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">Body</text><text x="222" y="138" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Rest (blue dot)</text><text x="222" y="162" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Reciprocal arm</text><text x="222" y="186" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Minor connector</text><text x="16" y="62" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Buccal</text><text x="16" y="212" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Lingual</text><text x="222" y="212" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Only green is flexible</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">PROTHERO CONE THEORY</text>
            <path d="M112 48 L172 128 H52 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M112 208 L172 128 H52 Z" fill="#fecdd3" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M44 128 H180" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M58 136 Q92 156 132 152" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="60" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Prothero, 1916</text><text x="222" y="84" fill="#f8fafc" font-size="13" text-anchor="start">Two cones, one base</text><text x="222" y="108" fill="#f8fafc" font-size="13" text-anchor="start">Upper: suprabulge</text><text x="222" y="132" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Dashed line: height</text><text x="222" y="156" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">of contour</text><text x="222" y="180" fill="#f8fafc" font-size="13" text-anchor="start">Lower: infrabulge</text><text x="222" y="204" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Clasp tip: lower cone</text>
            </g>
            <g transform="translate(20, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">POSITION OF THE TWO ARMS</text>
            <rect x="14" y="166" width="198" height="44" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M82 56 Q98 70 112 68 Q126 70 142 56 C160 82 162 100 156 118 L140 172 H84 L68 118 C62 100 64 82 82 56 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M54 104 H170" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="72" cy="130" r="6" fill="#22c55e"/><circle cx="164" cy="94" r="6" fill="#cbd5e1"/><text x="30" y="64" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">B</text><text x="182" y="64" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">L</text><text x="222" y="66" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Proximal view</text><text x="222" y="90" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Retentive tip: below</text><text x="222" y="114" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Reciprocal arm: above</text><text x="222" y="138" fill="#f8fafc" font-size="13" text-anchor="start">Rigid, not tapered</text><text x="222" y="162" fill="#f8fafc" font-size="13" text-anchor="start">Touches first</text><text x="222" y="186" fill="#f8fafc" font-size="13" text-anchor="start">Gingival-middle third</text>
            </g>
            <g transform="translate(416, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">THREE THIRDS OF THE RETENTIVE ARM</text>
            <path d="M40 88 C80 70 150 74 196 118" fill="none" stroke="#e2e8f0" stroke-width="14.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M40 88 C80 70 150 74 196 118" fill="none" stroke="#94a3b8" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/><path d="M106 77 C130 78 142 82 156 90" fill="none" stroke="#fbbf24" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path d="M158 91 Q180 100 196 118" fill="none" stroke="#22c55e" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M40 88 C62 78 84 77 104 77" fill="none" stroke="#38bdf8" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="66" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">Body</text><text x="112" y="62" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Shoulder</text><text x="150" y="146" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Terminal</text><text x="24" y="178" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">Rigid: above the height of contour</text><text x="24" y="200" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Limited flexibility: at or near it</text><text x="24" y="222" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Flexible: in the undercut</text>
            </g>
            </svg>'''

    elif "rpd_ch21_clasp_requirements_retention" in ch_id:
        return '''<svg viewBox="0 0 820 548" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="548" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">CLASP RETENTION AND ENCIRCLEMENT (TPR p1221-1227; TP2 p376-378)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">UNDERCUT AND ITS ANGLE</text>
            <rect x="14" y="174" width="198" height="44" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M82 64 Q98 78 112 76 Q126 78 142 64 C160 90 162 108 156 126 L140 180 H84 L68 126 C62 108 64 90 82 64 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M46 114 H178" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M63 52 V192" fill="none" stroke="#fca5a5" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><path d="M63 160 A46 46 0 0 0 78 159" fill="none" stroke="#22c55e" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M40 150 L62 150 M55.0 146.2 L62 150 L55.0 153.8" fill="none" stroke="#22c55e" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M98 150 L78 150 M85.0 153.8 L78 150 L85.0 146.2" fill="none" stroke="#22c55e" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="60" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Red: vertical plane</text><text x="222" y="84" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Dashed: height of</text><text x="222" y="108" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">contour</text><text x="222" y="132" fill="#f8fafc" font-size="13" text-anchor="start">Angle between them:</text><text x="222" y="156" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">cervical convergence</text><text x="222" y="180" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Arrows: undercut depth</text><text x="222" y="204" fill="#f8fafc" font-size="13" text-anchor="start">Small angle: tip lower</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">UNDERCUT FOR EACH ALLOY</text>
            <rect x="40" y="124" width="74" height="60" rx="6" fill="#94a3b8"/><text x="77" y="118" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">0.010 in</text><text x="77" y="202" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">Chrome</text><rect x="150" y="94" width="74" height="90" rx="6" fill="#fbbf24"/><text x="187" y="88" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">0.015 in</text><text x="187" y="202" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">Gold</text><rect x="260" y="64" width="74" height="120" rx="6" fill="#22c55e"/><text x="297" y="58" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">0.020 in</text><text x="297" y="202" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">Wire</text><text x="192" y="226" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">More flexible metal, deeper undercut</text>
            </g>
            <g transform="translate(20, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">FLEXIBILITY OF THE ARM</text>
            <path d="M30 62 L30 92 L200 84 L200 70 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="112" fill="#f8fafc" font-size="12" text-anchor="start">Origin: full</text><text x="200" y="112" fill="#fbbf24" font-size="12" text-anchor="end" font-weight="700">Tip: half</text><circle cx="70" cy="156" r="16" fill="#22c55e"/><path d="M134 164 A20 20 0 0 1 174 164 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="70" y="196" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Round</text><text x="70" y="214" fill="#f8fafc" font-size="12" text-anchor="middle">all planes</text><text x="154" y="196" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Half round</text><text x="154" y="214" fill="#f8fafc" font-size="12" text-anchor="middle">one plane</text><text x="222" y="60" fill="#f8fafc" font-size="13" text-anchor="start">Length: flexure varies</text><text x="222" y="84" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">with its cube</text><text x="222" y="108" fill="#f8fafc" font-size="13" text-anchor="start">Diameter: inverse</text><text x="222" y="132" fill="#f8fafc" font-size="13" text-anchor="start">Curve into the</text><text x="222" y="156" fill="#f8fafc" font-size="13" text-anchor="start">undercut</text><text x="222" y="180" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Push retains better</text><text x="222" y="204" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">than pull</text>
            </g>
            <g transform="translate(416, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">ENCIRCLEMENT</text>
            <circle cx="84" cy="122" r="38" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M70 122 H98 M84 108 V136" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M130 122 V176" fill="none" stroke="#e2e8f0" stroke-width="12.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M130 122 V176" fill="none" stroke="#94a3b8" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/><path d="M130.0 122.0 A46 46 0 0 0 44.2 99.0" fill="none" stroke="#e2e8f0" stroke-width="10.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M130.0 122.0 A46 46 0 0 0 44.2 99.0" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><path d="M130.0 122.0 A46 46 0 0 1 44.2 145.0" fill="none" stroke="#e2e8f0" stroke-width="10.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M130.0 122.0 A46 46 0 0 1 44.2 145.0" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="112" cy="122" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><text x="84" y="206" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Continuous</text><text x="84" y="224" fill="#f8fafc" font-size="12" text-anchor="middle">over 180 degrees</text><circle cx="284" cy="122" r="38" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M270 122 H298 M284 108 V136" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="312" cy="122" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><path d="M330 122 H346 V176" fill="none" stroke="#e2e8f0" stroke-width="11.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M330 122 H346 V176" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path d="M299.7 78.8 A46 46 0 0 0 268.3 78.8" fill="none" stroke="#22c55e" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><path d="M299.7 165.2 A46 46 0 0 1 268.3 165.2" fill="none" stroke="#cbd5e1" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><text x="284" y="66" fill="#86efac" font-size="12" text-anchor="middle" font-weight="700">1 retentive terminal</text><text x="354" y="108" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">2 rest</text><text x="262" y="186" fill="#cbd5e1" font-size="12" text-anchor="middle" font-weight="700">3 reciprocal</text><text x="284" y="206" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Broken (bar clasp)</text><text x="284" y="224" fill="#f8fafc" font-size="12" text-anchor="middle">at least three areas</text>
            </g>
            </svg>'''

    elif "rpd_ch21_cast_circumferential_clasps" in ch_id:
        return '''<svg viewBox="0 0 820 698" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="698" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">CAST CIRCUMFERENTIAL CLASPS (TPR p1231-1241; TP2 p379-381)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">SIMPLE CIRCLET</text>
            <rect x="150" y="92" width="60" height="52" rx="10" fill="#be5a6e" opacity="0.8"/><text x="180.0" y="122.0" fill="#f8fafc" font-size="12" text-anchor="middle">Space</text><circle cx="96" cy="118" r="34" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M82 118 H110 M96 104 V132" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M138 118 V170" fill="none" stroke="#e2e8f0" stroke-width="11.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M138 118 V170" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path d="M137.0 118.0 A41 41 0 0 1 60.5 138.5" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M137.0 118.0 A41 41 0 0 1 60.5 138.5" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M137.0 118.0 A41 41 0 0 0 85.4 78.4" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M137.0 118.0 A41 41 0 0 0 85.4 78.4" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M85.4 78.4 A41 41 0 0 0 60.5 97.5" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><circle cx="120" cy="118" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><text x="20" y="60" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Buccal</text><text x="222" y="66" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Most versatile</text><text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Class III</text><text x="222" y="114" fill="#f8fafc" font-size="13" text-anchor="start">Tip away from space</text><text x="222" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Not in distal</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">extension</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">REVERSE CIRCLET</text>
            <rect x="150" y="92" width="60" height="52" rx="10" fill="#be5a6e" opacity="0.8"/><text x="180.0" y="122.0" fill="#f8fafc" font-size="12" text-anchor="middle">Space</text><circle cx="30" cy="118" r="26" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M16 118 H44 M30 104 V132" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="104" cy="118" r="34" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M90 118 H118 M104 104 V132" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M62 118 V172" fill="none" stroke="#e2e8f0" stroke-width="11.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M62 118 V172" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path d="M63.0 118.0 A41 41 0 0 0 135.4 144.4" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M63.0 118.0 A41 41 0 0 0 135.4 144.4" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M63.0 118.0 A41 41 0 0 1 114.6 78.4" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M63.0 118.0 A41 41 0 0 1 114.6 78.4" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M114.6 78.4 A41 41 0 0 1 138.8 96.3" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><circle cx="80" cy="118" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><text x="222" y="66" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Mesial rest</text><text x="222" y="90" fill="#f8fafc" font-size="13" text-anchor="start">Tip next to space</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Distal extension when</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">no bar clasp possible</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Aesthetics, wedging</text>
            </g>
            <g transform="translate(20, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MULTIPLE CIRCLET</text>
            <circle cx="72" cy="112" r="30" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M58 112 H86 M72 98 V126" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="142" cy="112" r="30" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M128 112 H156 M142 98 V126" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M35.0 112.0 A37 37 0 0 1 68.8 75.1" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M35.0 112.0 A37 37 0 0 1 68.8 75.1" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M68.8 75.1 A37 37 0 0 1 98.2 85.8" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M179.0 112.0 A37 37 0 0 0 145.2 75.1" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M179.0 112.0 A37 37 0 0 0 145.2 75.1" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M145.2 75.1 A37 37 0 0 0 115.8 85.8" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M35 112 A37 37 0 0 0 72 149 Q107 160 142 149 A37 37 0 0 0 179 112" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M35 112 A37 37 0 0 0 72 149 Q107 160 142 149 A37 37 0 0 0 179 112" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><circle cx="50" cy="112" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><circle cx="164" cy="112" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><text x="107" y="182" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Joined here</text><path d="M107 172 L107 160 M103.2 167.0 L107 160 L110.8 167.0" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Two opposed circlets</text><text x="222" y="90" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Joined at the ends of</text><text x="222" y="114" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">the reciprocal arms</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Weak abutment</text><text x="222" y="162" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Shares retention</text>
            </g>
            <g transform="translate(416, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">EMBRASURE CLASP</text>
            <circle cx="66" cy="118" r="32" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M52 118 H80 M66 104 V132" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="152" cy="118" r="32" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M138 118 H166 M152 104 V132" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 104 V178" fill="none" stroke="#e2e8f0" stroke-width="13.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 104 V178" fill="none" stroke="#94a3b8" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 104 Q104 78 66 79" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 104 Q104 78 66 79" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M66.0 79.0 A39 39 0 0 0 36.1 92.9" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 104 Q114 78 152 79" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 104 Q114 78 152 79" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M152.0 79.0 A39 39 0 0 1 181.9 92.9" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 128 Q104 158 66 157 Q46 154 38 142" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 128 Q104 158 66 157 Q46 154 38 142" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 128 Q114 158 152 157 Q172 154 180 142" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M109 128 Q114 158 152 157 Q172 154 180 142" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><circle cx="92" cy="118" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><circle cx="126" cy="118" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">No space on this side</text><text x="222" y="90" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Joined at the body</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Class II, III without</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">modifications</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Breaks if under-cut</text>
            </g>
            <g transform="translate(20, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">RING CLASP (LOWER MOLAR)</text>
            <rect x="16" y="92" width="62" height="52" rx="10" fill="#be5a6e" opacity="0.8"/><text x="47.0" y="122.0" fill="#f8fafc" font-size="12" text-anchor="middle">Space</text><circle cx="126" cy="118" r="34" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M112 118 H140 M126 104 V132" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86.4 107.4 A41 41 0 1 1 126.0 159.0" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86.4 107.4 A41 41 0 1 1 126.0 159.0" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M126.0 159.0 A41 41 0 0 1 91.2 139.7" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><circle cx="102" cy="118" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><circle cx="150" cy="118" r="7.5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.4"/><path d="M78 104 H88" fill="none" stroke="#e2e8f0" stroke-width="11.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M78 104 H88" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path d="M46 92 V62 H126 V76" fill="none" stroke="#e2e8f0" stroke-width="8.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M46 92 V62 H126 V76" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><text x="24" y="52" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Buccal</text><text x="24" y="184" fill="#86efac" font-size="12" text-anchor="start" font-weight="700">Tip: mesiolingual</text><text x="222" y="66" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Tipped lower molar</text><text x="222" y="90" fill="#f8fafc" font-size="13" text-anchor="start">Upper: mesiobuccal</text><text x="222" y="114" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Bracing arm (top)</text><text x="222" y="138" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Auxiliary rest</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Not near buccinator</text>
            </g>
            <g transform="translate(416, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">HAIRPIN CLASP (BUCCAL VIEW)</text>
            <rect x="14" y="150" width="198" height="40" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M62 64 Q79 44 96 56 Q113 44 130 64 C140 94 130 134 120 156 Q96 168 72 156 C62 134 52 94 62 64 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M58 100 Q96 92 138 80" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M140 62 V160 M140 72 Q100 88 70 90 Q56 96 70 106 L88 108" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M140 62 V160 M140 72 Q100 88 70 90 Q56 96 70 106 L88 108" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M88 108 Q110 110 124 116" fill="none" stroke="#22c55e" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><text x="160" y="140" fill="#f8fafc" font-size="12" text-anchor="start">Space</text><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Loops back below its</text><text x="222" y="90" fill="#f8fafc" font-size="13" text-anchor="start">point of origin</text><text x="222" y="114" fill="#f8fafc" font-size="13" text-anchor="start">Upper part rigid</text><text x="222" y="138" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Lower part flexible</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Food trap</text>
            </g>
            </svg>'''

    elif "rpd_ch21_combination_bar_clasps" in ch_id:
        return '''<svg viewBox="0 0 820 698" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="698" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">BAR AND COMBINATION CLASPS (TPR p1244-1254; TP2 p382-385)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">T CLASP</text>
            <rect x="14" y="140" width="198" height="50" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M50 54 Q67 34 84 46 Q101 34 118 54 C128 84 118 124 108 146 Q84 158 60 146 C50 124 40 84 50 54 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="150" y="118" width="62" height="34" rx="6" fill="#f472b6" opacity="0.85"/><path d="M46 104 Q84 96 124 74" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M160 140 Q150 174 118 174 Q88 174 86 146 V112" fill="none" stroke="#e2e8f0" stroke-width="8.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M160 140 Q150 174 118 174 Q88 174 86 146 V112" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 112 Q70 108 56 90" fill="none" stroke="#e2e8f0" stroke-width="8.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 112 Q70 108 56 90" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 112 Q104 110 117 98" fill="none" stroke="#22c55e" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Distal finger: undercut</text><text x="222" y="90" fill="#f8fafc" font-size="13" text-anchor="start">Mesial finger: above</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Distal extension</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Distobuccal undercut</text><text x="222" y="162" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Crosses gum at 90</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MODIFIED T CLASP</text>
            <rect x="14" y="140" width="198" height="50" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M50 54 Q67 34 84 46 Q101 34 118 54 C128 84 118 124 108 146 Q84 158 60 146 C50 124 40 84 50 54 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="150" y="118" width="62" height="34" rx="6" fill="#f472b6" opacity="0.85"/><path d="M46 104 Q84 96 124 74" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M160 140 Q150 174 118 174 Q88 174 86 146 V112" fill="none" stroke="#e2e8f0" stroke-width="8.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M160 140 Q150 174 118 174 Q88 174 86 146 V112" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 112 Q104 110 117 98" fill="none" stroke="#22c55e" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Mesial finger removed</text><text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Canines, premolars</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Better aesthetics</text><text x="222" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">No 180 degree</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">encirclement</text>
            </g>
            <g transform="translate(20, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">Y CLASP</text>
            <rect x="14" y="140" width="198" height="50" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M50 54 Q67 34 84 46 Q101 34 118 54 C128 84 118 124 108 146 Q84 158 60 146 C50 124 40 84 50 54 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="150" y="118" width="62" height="34" rx="6" fill="#f472b6" opacity="0.85"/><path d="M44 80 Q84 134 124 80" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M160 140 Q150 174 118 174 Q88 174 86 146 V126" fill="none" stroke="#e2e8f0" stroke-width="8.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M160 140 Q150 174 118 174 Q88 174 86 146 V126" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 126 L62 104" fill="none" stroke="#22c55e" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 126 L110 104" fill="none" stroke="#22c55e" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Survey line high at</text><text x="222" y="90" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">the line angles, low</text><text x="222" y="114" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">at the centre</text><text x="222" y="138" fill="#f8fafc" font-size="13" text-anchor="start">T clasp with raised</text><text x="222" y="162" fill="#f8fafc" font-size="13" text-anchor="start">fingers</text>
            </g>
            <g transform="translate(416, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">I CLASP</text>
            <rect x="14" y="140" width="198" height="50" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M50 54 Q67 34 84 46 Q101 34 118 54 C128 84 118 124 108 146 Q84 158 60 146 C50 124 40 84 50 54 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="150" y="118" width="62" height="34" rx="6" fill="#f472b6" opacity="0.85"/><path d="M46 104 Q84 96 124 74" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M160 140 Q150 174 128 174 Q108 174 108 146 V120" fill="none" stroke="#e2e8f0" stroke-width="8.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M160 140 Q150 174 128 174 Q108 174 108 146 V120" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M108 120 V100" fill="none" stroke="#22c55e" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Maxillary canine,</text><text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">distobuccal</text><text x="222" y="114" fill="#f8fafc" font-size="13" text-anchor="start">2 to 3 mm contact</text><text x="222" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Less encirclement</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Less stabilization</text>
            </g>
            <g transform="translate(20, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">COMBINATION CLASP</text>
            <rect x="14" y="140" width="198" height="50" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M50 54 Q67 34 84 46 Q101 34 118 54 C128 84 118 124 108 146 Q84 158 60 146 C50 124 40 84 50 54 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="150" y="118" width="62" height="34" rx="6" fill="#f472b6" opacity="0.85"/><path d="M44 76 Q84 96 126 106" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M128 60 V126 M128 74 Q112 82 100 86" fill="none" stroke="#e2e8f0" stroke-width="9.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M128 60 V126 M128 74 Q112 82 100 86" fill="none" stroke="#94a3b8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M102 85 Q74 94 54 104" fill="none" stroke="#fb923c" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><text x="10" y="46" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Mesial</text><text x="222" y="66" fill="#fb923c" font-size="13" text-anchor="start" font-weight="700">Wrought wire arm</text><text x="222" y="90" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Cast reciprocal arm</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Mesiobuccal undercut</text><text x="222" y="138" fill="#f8fafc" font-size="13" text-anchor="start">Flexes in all planes</text><text x="222" y="162" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Undercut 0.020 inch</text>
            </g>
            <g transform="translate(416, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CHOOSING THE CLASP</text>
            <text x="192" y="50" fill="#f8fafc" font-size="13" text-anchor="middle">Abutment beside a distal extension</text><rect x="22" y="62" width="160" height="40" rx="8" fill="#0b1329" stroke="#a7f3d0" stroke-width="1.6"/><text x="102.0" y="79" fill="#f8fafc" font-size="12" text-anchor="middle">Mesiobuccal</text><text x="102.0" y="95" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Combination</text><rect x="202" y="62" width="160" height="40" rx="8" fill="#0b1329" stroke="#a7f3d0" stroke-width="1.6"/><text x="282.0" y="79" fill="#f8fafc" font-size="12" text-anchor="middle">Distobuccal</text><text x="282.0" y="95" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Bar clasp</text><path d="M282 104 L282 116 M285.8 109.0 L282 116 L278.2 109.0" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="202" y="118" width="160" height="40" rx="8" fill="#0b1329" stroke="#fbbf24" stroke-width="1.6"/><text x="282.0" y="135" fill="#f8fafc" font-size="12" text-anchor="middle">Bar contraindicated</text><text x="282.0" y="151" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Reverse circlet</text><path d="M200 138 L184 138 M191.0 141.8 L184 138 L191.0 134.2" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="22" y="118" width="160" height="40" rx="8" fill="#0b1329" stroke="#fbbf24" stroke-width="1.6"/><text x="102.0" y="135" fill="#f8fafc" font-size="12" text-anchor="middle">No occlusal space</text><text x="102.0" y="151" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Hairpin</text><text x="192" y="186" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">Tooth-supported: simple circlet</text>
            </g>
            </svg>'''

    elif "rpd_ch21_intracoronal_retainers_attachments" in ch_id:
        return '''<svg viewBox="0 0 820 548" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="548" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">INTRACORONAL RETAINERS AND ATTACHMENTS (TPR p1205-1208; TP2 p385-390)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MATRIX AND PATRIX</text>
            <rect x="14" y="166" width="198" height="44" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M46 72 Q63 52 80 64 Q97 52 114 72 C124 102 114 142 104 164 Q80 176 56 164 C46 142 36 102 46 72 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="92" y="66" width="20" height="58" fill="#0b1329" stroke="#fbbf24" stroke-width="2"/><rect x="150" y="66" width="15" height="54" rx="2" fill="#38bdf8" stroke="#0369a1"/><rect x="165" y="76" width="40" height="84" rx="8" fill="#f472b6" opacity="0.85"/><path d="M144 92 L120 92 M127.0 95.8 L120 92 L127.0 88.2" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="60" y="54" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Matrix</text><text x="166" y="54" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Patrix</text><text x="222" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Matrix: female, tooth</text><text x="222" y="90" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Patrix: male, denture</text><text x="222" y="114" fill="#f8fafc" font-size="13" text-anchor="start">Close fit: friction</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Chayes, 1906</text><text x="222" y="162" fill="#f8fafc" font-size="13" text-anchor="start">Beyeler, Biloc,</text><text x="222" y="186" fill="#f8fafc" font-size="13" text-anchor="start">Interlock</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DISTAL EXTENSION</text>
            <rect x="14" y="150" width="198" height="60" rx="6" fill="#be5a6e" opacity="0.8"/><path d="M32 60 Q49 40 66 52 Q83 40 100 60 C110 90 100 130 90 152 Q66 164 42 152 C32 130 22 90 32 60 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><rect x="74" y="54" width="14" height="50" fill="#38bdf8" stroke="#0369a1"/><rect x="88" y="64" width="20" height="14" fill="#94a3b8"/><circle cx="114" cy="71" r="7" fill="#fbbf24"/><rect x="122" y="60" width="88" height="86" rx="10" fill="#f472b6" opacity="0.85"/><path d="M166 82 L166 124 M169.8 117.0 L166 124 L162.2 117.0" fill="none" stroke="#0b1329" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="114" y="50" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">Hinge</text><text x="222" y="66" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Rigid attachment: all</text><text x="222" y="90" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">tipping force goes</text><text x="222" y="114" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">to the abutment</text><text x="222" y="138" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Hinge: stress-breaker</text><text x="222" y="162" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">shares load with the</text><text x="222" y="186" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">ridge</text>
            </g>
            <g transform="translate(20, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CONTRAINDICATIONS</text>
            <text x="24" y="66" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Large pulp</text><text x="24" y="90" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Short or abraded teeth</text><text x="24" y="114" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Distal extension</text><text x="24" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">without stress-breaker</text><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Risk of exposure</text><text x="222" y="90" fill="#f8fafc" font-size="13" text-anchor="start">Too little friction</text><text x="222" y="114" fill="#f8fafc" font-size="13" text-anchor="start">Abutment overloaded</text><text x="24" y="178" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Gains: no visible clasp or rest seat;</text><text x="24" y="200" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">vertical massage of the tissues</text>
            </g>
            <g transform="translate(416, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">OTHER ATTACHMENTS</text>
            <text x="24" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">External</text><text x="24" y="90" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Stud</text><text x="24" y="114" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Bar</text><text x="24" y="138" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Zest anchor</text><text x="24" y="162" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Neurohr 1930</text><text x="24" y="186" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Rotherman</text><text x="200" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Dalbo, Ceka, ERA</text><text x="200" y="90" fill="#f8fafc" font-size="13" text-anchor="start">Gerber, Dalla Bona</text><text x="200" y="114" fill="#f8fafc" font-size="13" text-anchor="start">Dolder, Hader</text><text x="200" y="138" fill="#f8fafc" font-size="13" text-anchor="start">Nylon male post</text><text x="200" y="162" fill="#f8fafc" font-size="13" text-anchor="start">Spring-lock</text><text x="200" y="186" fill="#f8fafc" font-size="13" text-anchor="start">Low profile stud</text><text x="24" y="218" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">All from TP2 p387-390</text>
            </g>
            </svg>'''

    elif "rpd_ch21_indirect_retainers" in ch_id:
        return '''<svg viewBox="0 0 820 698" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="698" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">INDIRECT RETAINERS (TPR p1256-1269; TP2 p390-396)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">NO RETAINER</text>
            <path d="M30 162 H354" fill="none" stroke="#be5a6e" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M230 120 L218 162 H242 Z" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 102 L330 78" fill="none" stroke="#e2e8f0" stroke-width="12.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 102 L330 78" fill="none" stroke="#94a3b8" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/><path d="M340 70 L340 42 M336.2 49.0 L340 42 L343.8 49.0" fill="none" stroke="#fca5a5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="326" y="46" fill="#fca5a5" font-size="13" text-anchor="end" font-weight="700">Lift</text><text x="192" y="186" fill="#fca5a5" font-size="13" text-anchor="middle" font-weight="700">The whole beam lifts off its support</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DIRECT RETAINER ONLY</text>
            <path d="M30 162 H354" fill="none" stroke="#be5a6e" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M230 120 L218 162 H242 Z" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 160 L330 84" fill="none" stroke="#e2e8f0" stroke-width="12.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 160 L330 84" fill="none" stroke="#94a3b8" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/><circle cx="230" cy="112" r="8" fill="#fbbf24"/><path d="M340 76 L340 46 M336.2 53.0 L340 46 L343.8 53.0" fill="none" stroke="#fca5a5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M66 112 L66 146 M69.8 139.0 L66 146 L62.2 139.0" fill="none" stroke="#fca5a5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="214" y="92" fill="#fbbf24" font-size="13" text-anchor="end" font-weight="700">Direct retainer</text><text x="192" y="186" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Back end rises, front end dips</text>
            </g>
            <g transform="translate(20, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DIRECT AND INDIRECT RETAINER</text>
            <path d="M30 162 H354" fill="none" stroke="#be5a6e" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M230 120 L218 162 H242 Z" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 116 H330" fill="none" stroke="#e2e8f0" stroke-width="12.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 116 H330" fill="none" stroke="#94a3b8" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/><circle cx="230" cy="116" r="8" fill="#fbbf24"/><path d="M66 122 V160" fill="none" stroke="#22c55e" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><path d="M340 108 L340 78 M336.2 85.0 L340 78 L343.8 85.0" fill="none" stroke="#fca5a5" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="230" y="96" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Direct</text><text x="66" y="96" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Indirect</text><text x="192" y="186" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">No movement</text>
            </g>
            <g transform="translate(416, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CLASS I</text>
            <circle cx="26" cy="186" r="13" fill="#f472b6" opacity="0.8"/><circle cx="32" cy="150" r="13" fill="#f472b6" opacity="0.8"/><circle cx="40" cy="120" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="50" cy="96" r="10" fill="#22c55e" stroke="#64748b" stroke-width="1.4"/><circle cx="63" cy="74" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="79" cy="59" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="98" cy="52" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="118" cy="52" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="137" cy="59" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="153" cy="74" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="166" cy="96" r="10" fill="#22c55e" stroke="#64748b" stroke-width="1.4"/><circle cx="176" cy="120" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="184" cy="150" r="13" fill="#f472b6" opacity="0.8"/><circle cx="190" cy="186" r="13" fill="#f472b6" opacity="0.8"/><path d="M20 120.5 H196" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M108 120.5 L108 74 M104.2 81.0 L108 74 L111.8 81.0" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Fulcrum line</text><text x="222" y="90" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Perpendicular falls on</text><text x="222" y="114" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">an incisor: weak</text><text x="222" y="138" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">Use both first</text><text x="222" y="162" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">premolars</text>
            </g>
            <g transform="translate(20, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CLASS II</text>
            <circle cx="26" cy="186" r="13" fill="#f472b6" opacity="0.8"/><circle cx="32" cy="150" r="13" fill="#f472b6" opacity="0.8"/><circle cx="40" cy="120" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="50" cy="96" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="63" cy="74" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="79" cy="59" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="98" cy="52" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="118" cy="52" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="137" cy="59" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="153" cy="74" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="166" cy="96" r="10" fill="#22c55e" stroke="#64748b" stroke-width="1.4"/><circle cx="176" cy="120" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="184" cy="150" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><circle cx="190" cy="186" r="10" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/><path d="M24 110 L202 192" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M115.5 153.0 L137.8 101.6 M131.5 106.5 L137.8 101.6 L138.5 109.6" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Oblique fulcrum line</text><text x="222" y="90" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Perpendicular runs to</text><text x="222" y="114" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">the opposite side</text><text x="222" y="138" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">First premolar of that</text><text x="222" y="162" fill="#86efac" font-size="13" text-anchor="start" font-weight="700">side</text>
            </g>
            <g transform="translate(416, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">FOUR FACTORS AND A TEST</text>
            <text x="24" y="58" fill="#f8fafc" font-size="13" text-anchor="start">1. Direct retainer works first</text><text x="24" y="82" fill="#f8fafc" font-size="13" text-anchor="start">2. Far from the fulcrum line</text><text x="24" y="106" fill="#f8fafc" font-size="13" text-anchor="start">3. Rigid minor connector</text><text x="24" y="130" fill="#f8fafc" font-size="13" text-anchor="start">4. Definite rest seat, sound tooth</text><text x="24" y="160" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Press the base: if the indirect</text><text x="24" y="180" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">retainer lifts, reline</text>
            </g>
            </svg>'''

    elif "rpd_ch21_denture_base" in ch_id:
        return '''<svg viewBox="0 0 820 548" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="548" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DENTURE BASES (TPR p1270-1273; TP2 p396-397)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">ACRYLIC</text>
            <path d="M22 206 C40 200 52 130 112 128 C172 130 184 200 202 206 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 200 C34 186 46 112 78 92 H146 C178 112 190 186 204 200 C184 200 170 130 112 126 C54 130 40 200 20 200 Z" fill="#f472b6" stroke="#fbcfe8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 50 Q100 38 112 48 Q124 38 138 50 C146 68 140 90 134 96 H90 C84 90 78 68 86 50 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Acrylic only</text><text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Interim or temporary</text><text x="222" y="114" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Has all the problems</text><text x="222" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">of acrylic</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="236" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">METAL-ACRYLIC COMBINATION</text>
            <path d="M22 206 C40 200 52 130 112 128 C172 130 184 200 202 206 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 200 C34 186 46 112 78 92 H146 C178 112 190 186 204 200 C184 200 170 130 112 126 C54 130 40 200 20 200 Z" fill="#f472b6" stroke="#fbcfe8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="48" cy="156" r="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><circle cx="64" cy="128" r="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><circle cx="88" cy="112" r="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><circle cx="112" cy="108" r="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><circle cx="136" cy="112" r="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><circle cx="160" cy="128" r="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><circle cx="176" cy="156" r="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M86 50 Q100 38 112 48 Q124 38 138 50 C146 68 140 90 134 96 H90 C84 90 78 68 86 50 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Acrylic round lattice</text><text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Most commonly used</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Distal extension</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Can be relined</text><text x="222" y="162" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">At least 1.5 mm (TP2)</text><text x="222" y="186" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Needs bulk; distorts</text>
            </g>
            <g transform="translate(20, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">METAL</text>
            <path d="M22 206 C40 200 52 130 112 128 C172 130 184 200 202 206 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M22 200 C42 190 54 124 112 121 C170 124 182 190 202 200" fill="none" stroke="#e2e8f0" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/><path d="M22 200 C42 190 54 124 112 121 C170 124 182 190 202 200" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 68 Q100 56 112 66 Q124 56 138 68 C146 86 140 110 134 116 H90 C84 110 78 86 86 68 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Metal on the ridge</text><text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Tooth-supported</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Deep bite, allergy</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Permanent fit</text><text x="222" y="162" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Conducts heat</text><text x="222" y="186" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Hard to reline</text>
            </g>
            <g transform="translate(416, 292)">
            <rect width="384" height="236" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CHOOSING THE BASE</text>
            <text x="24" y="60" fill="#f8fafc" font-size="14" text-anchor="start" font-weight="700">Will the ridge need relining?</text><rect x="24" y="78" width="336" height="40" rx="8" fill="#0b1329" stroke="#a7f3d0" stroke-width="1.6"/><text x="192.0" y="95" fill="#f8fafc" font-size="12" text-anchor="middle">Yes: distal extension</text><text x="192.0" y="111" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Acrylic on a metal framework</text><rect x="24" y="128" width="336" height="40" rx="8" fill="#0b1329" stroke="#fbbf24" stroke-width="1.6"/><text x="192.0" y="145" fill="#f8fafc" font-size="12" text-anchor="middle">No: tooth-supported, little space</text><text x="192.0" y="161" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Metal base</text><rect x="24" y="178" width="336" height="40" rx="8" fill="#0b1329" stroke="#7dd3fc" stroke-width="1.6"/><text x="192.0" y="195" fill="#f8fafc" font-size="12" text-anchor="middle">Short-term denture</text><text x="192.0" y="211" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">Acrylic only</text>
            </g>
            </svg>'''

    elif "rpd_ch21_tooth_replacements" in ch_id:
        return '''<svg viewBox="0 0 820 698" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="698" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">TOOTH REPLACEMENTS IN SECTION (TPR p1273-1281; TP2 p397-400)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DENTURE TOOTH ON ACRYLIC</text>
            <path d="M22 192 C40 186 52 142 112 140 C172 142 184 186 202 192 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 186 C34 172 52 118 80 100 H144 C172 118 190 172 204 186 C184 186 170 142 112 138 C54 142 40 186 20 186 Z" fill="#f472b6" stroke="#fbcfe8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 54 Q100 42 112 52 Q124 42 138 54 C146 72 140 100 134 106 H90 C84 100 78 72 86 54 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Acrylic: most used</text><text x="222" y="90" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Wears, stains</text><text x="222" y="114" fill="#f8fafc" font-size="13" text-anchor="start">Porcelain: pins or</text><text x="222" y="138" fill="#f8fafc" font-size="13" text-anchor="start">diatoric holes; only</text><text x="222" y="162" fill="#f8fafc" font-size="13" text-anchor="start">against a denture</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="204" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">FACING</text>
            <path d="M22 192 C40 186 52 142 112 140 C172 142 184 186 202 192 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M96 48 Q114 60 124 84 L136 134 H96 Q88 90 96 48 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M92 48 Q66 88 78 134 H94 Q86 90 92 48 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="52" y="60" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Labial</text><text x="158" y="60" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Lingual</text><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Tooth-coloured front</text><text x="222" y="90" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Metal backing</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Anterior, deep bite</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Strongest</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Metal shows through</text>
            </g>
            <g transform="translate(20, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">TUBE TOOTH</text>
            <path d="M22 192 C40 186 52 142 112 140 C172 142 184 186 202 192 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 56 Q100 44 112 54 Q124 44 138 56 C146 74 140 130 134 136 H90 C84 130 78 74 86 56 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M112 136 V84" fill="none" stroke="#94a3b8" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/><path d="M66 138 H158" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Channel in the tooth</text><text x="222" y="90" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Cast post, cemented</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Single premolar</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Resin occlusion</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Cannot be relined</text>
            </g>
            <g transform="translate(416, 260)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">REINFORCED ACRYLIC PONTIC</text>
            <path d="M22 192 C40 186 52 142 112 140 C172 142 184 186 202 192 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 56 Q100 44 112 54 Q124 44 138 56 C146 74 140 130 134 136 H90 C84 130 78 74 86 56 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M134 136 V104 Q134 94 124 94 Q114 94 114 104 V136" fill="none" stroke="#94a3b8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M66 138 H158" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><text x="222" y="66" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Metal loop, gingival</text><text x="222" y="90" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">half, lingual side</text><text x="222" y="114" fill="#f8fafc" font-size="13" text-anchor="start">Acrylic over the loop</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Restricted space</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Cannot be relined</text>
            </g>
            <g transform="translate(20, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">METAL PONTIC WITH WINDOW</text>
            <path d="M22 192 C40 186 52 142 112 140 C172 142 184 186 202 192 Z" fill="#be5a6e" stroke="#fda4af" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M86 56 Q100 44 112 54 Q124 44 138 56 C146 74 140 130 134 136 H90 C84 130 78 74 86 56 Z" fill="#94a3b8" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M84 66 Q76 94 90 130 L104 130 Q98 92 102 66 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="48" y="60" fill="#7dd3fc" font-size="12" text-anchor="middle" font-weight="700">Buccal</text><text x="222" y="66" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Metal, posterior only</text><text x="222" y="90" fill="#f8fafc" font-size="13" text-anchor="start">White: acrylic window</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Little height or width</text><text x="222" y="138" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Chrome wears teeth;</text><text x="222" y="162" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">cover with resin</text>
            </g>
            <g transform="translate(416, 474)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CHOOSING THE TOOTH</text>
            <text x="24" y="66" fill="#f8fafc" font-size="13" text-anchor="start">Plenty of space</text><text x="24" y="90" fill="#f8fafc" font-size="13" text-anchor="start">Anterior, deep bite</text><text x="24" y="114" fill="#f8fafc" font-size="13" text-anchor="start">One premolar</text><text x="24" y="138" fill="#f8fafc" font-size="13" text-anchor="start">Restricted space</text><text x="24" y="162" fill="#f8fafc" font-size="13" text-anchor="start">Posterior, no height</text><text x="222" y="66" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Acrylic tooth</text><text x="222" y="90" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Facing</text><text x="222" y="114" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Tube tooth</text><text x="222" y="138" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">RAP</text><text x="222" y="162" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Metal pontic</text>
            </g>
            </svg>'''

    elif "rpd_ch22_history_examination" in ch_id:
        return '''<svg viewBox="0 0 820 416" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="416" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">THE DIAGNOSTIC PATHWAY (TPR p1285-1300; TP2 p313-319)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="356" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">FROM COMPLAINT TO PLAN</text>
            <rect x="52" y="44" width="280" height="30" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="63.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">Chief complaint and concerns</text><path d="M192.0 74 V83" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="83" width="280" height="30" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="102.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">History: general, medical, dental</text><path d="M192.0 113 V122" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="122" width="280" height="30" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="141.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">Preliminary examination (1st visit)</text><path d="M192.0 152 V161" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="161" width="280" height="30" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="180.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">Radiographs: OPG and periapical</text><path d="M192.0 191 V200" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="200" width="280" height="30" rx="6" fill="#17294d" stroke="#fbbf24" stroke-width="1.4"/><text x="192.0" y="219.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">Diagnostic casts: survey and mount</text><path d="M192.0 230 V239" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="239" width="280" height="30" rx="6" fill="#17294d" stroke="#fbbf24" stroke-width="1.4"/><text x="192.0" y="258.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">Definitive examination (2nd visit)</text><path d="M192.0 269 V278" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="278" width="280" height="30" rx="6" fill="#17294d" stroke="#22c55e" stroke-width="1.4"/><text x="192.0" y="297.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">Derived diagnosis</text><path d="M192.0 308 V317" fill="none" stroke="#22c55e" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="52" y="317" width="280" height="30" rx="6" fill="#17294d" stroke="#22c55e" stroke-width="1.4"/><text x="192.0" y="336.5" fill="#f8fafc" font-size="12.5" text-anchor="middle">Treatment plan: six phases</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="356" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">WHAT TO CHECK ON AN ABUTMENT</text>
            <path d="M20 178 Q50 170 78 178 H140 Q170 170 200 178 V300 H20 Z" fill="#d6b48a" stroke="#92704a" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 160 Q56 148 76 140 L77 176 Q50 170 20 178 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><path d="M200 160 Q164 148 144 140 L141 176 Q170 170 200 178 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><path d="M70 92 Q70 62 92 64 Q108 74 124 64 Q148 62 148 92 Q150 122 140 146 L134 236 Q128 250 122 236 L112 172 Q109 164 106 172 L96 236 Q90 250 84 236 L78 146 Q68 122 70 92 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="134" cy="84" r="8" fill="#7c2d12" stroke="none" stroke-width="1.4"/><circle cx="109" cy="178" r="5" fill="#fca5a5" stroke="none" stroke-width="1.4"/><path d="M218 78 L146 83 M153.3 86.3 L146 83 L152.7 78.7" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M218 128 L150 142 M157.6 144.3 L150 142 L156.1 136.8" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M218 178 L117 178 M124.0 181.8 L117 178 L124.0 174.2" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M218 228 L164 186 M167.2 193.3 L164 186 L171.9 187.3" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M218 278 L136 240 M140.8 246.4 L136 240 L144.0 239.5" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="224" y="82" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Caries, restorations</text><text x="224" y="132" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Pocket depth</text><text x="224" y="182" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Furcation</text><text x="224" y="232" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Bone level</text><text x="224" y="282" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Root length, form</text><text x="192" y="332" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Also: vitality, mobility, occlusion</text>
            </g>
            </svg>'''

    elif "rpd_ch22_diagnostic_impressions_casts" in ch_id:
        return '''<svg viewBox="0 0 820 504" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="504" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DIAGNOSTIC CAST: DIMENSIONS AND BASE (TPR p1315-1318; TP2 p317)</text>
            <g transform="translate(20, 46)">
            <rect width="780" height="190" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="390" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CROSS-SECTION</text>
            <path d="M60 176 V84 H92 Q94 112 106 112 Q118 110 118 76 L112 52 Q126 44 140 52 L148 92 Q160 128 192 128 H588 Q620 128 632 92 L640 52 Q654 44 668 52 L662 76 Q662 110 674 112 Q686 112 688 84 H720 V176 Z" fill="#86c99a" stroke="#166534" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><path d="M390 130 V174 M385 138 L390 130 L395 138 M385 166 L390 174 L395 166" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="402" y="158" fill="#0b1329" font-size="13.5" text-anchor="start" font-weight="700">10 mm at the thinnest point</text><path d="M60 72 H92 M60 66 V78 M92 66 V78" fill="none" stroke="#fbbf24" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><text x="76" y="58" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">3 mm</text><path d="M688 72 H720 M688 66 V78 M720 66 V78" fill="none" stroke="#fbbf24" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><text x="704" y="58" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">3 mm</text><text x="390" y="72" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Thinnest point: centre of the palate, or depth of the lingual sulcus</text><text x="390" y="96" fill="#f8fafc" font-size="13" text-anchor="middle">Land area 2-3 mm (TPR), 3 mm (TP2)</text>
            </g>
            <g transform="translate(20, 248)">
            <rect width="384" height="244" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MAXILLARY BASE: SEVEN SIDES</text>
            <path d="M192 48 L272 92 L288 158 L246 196 H138 L96 158 L112 92 Z" fill="#17294d" stroke="#e2e8f0" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><path d="M130 176 Q116 84 192 78 Q268 84 254 176" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><text x="146" y="64" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">1</text><text x="238" y="64" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">2</text><text x="292" y="124" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">3</text><text x="272" y="186" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">4</text><text x="192" y="214" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">5</text><text x="112" y="186" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">6</text><text x="92" y="124" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">7</text><text x="192" y="236" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Two front surfaces meet at the midline</text>
            </g>
            <g transform="translate(416, 248)">
            <rect width="384" height="244" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MANDIBULAR BASE: SIX SIDES</text>
            <path d="M108 92 Q192 26 276 92 L288 158 L246 196 H138 L96 158 Z" fill="#17294d" stroke="#e2e8f0" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><path d="M130 176 Q116 92 192 84 Q268 92 254 176" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><text x="192" y="52" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">1</text><text x="294" y="124" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">2</text><text x="272" y="186" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">3</text><text x="192" y="214" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">4</text><text x="112" y="186" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">5</text><text x="90" y="124" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">6</text><text x="192" y="150" fill="#7dd3fc" font-size="13" text-anchor="middle" font-weight="700">Tongue space flat</text><text x="192" y="236" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">One curve, canine to canine</text>
            </g>
            </svg>'''

    elif "rpd_ch22_treatment_planning" in ch_id:
        return '''<svg viewBox="0 0 820 574" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="574" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">SIX PHASES OF TREATMENT PLANNING (TPR p1320-1321; TP2 p318-325)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="300" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">TPR REFERENCE</text>
            <rect x="24" y="44" width="336" height="32" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="64.5" fill="#f8fafc" font-size="13" text-anchor="middle">I  Emergency, data, design and plan</text><path d="M192.0 76 V85" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="85" width="336" height="32" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="105.5" fill="#f8fafc" font-size="13" text-anchor="middle">II  Mouth preparation</text><path d="M192.0 117 V126" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="126" width="336" height="32" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="146.5" fill="#f8fafc" font-size="13" text-anchor="middle">III  Abutments, impression, master cast</text><path d="M192.0 158 V167" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="167" width="336" height="32" rx="6" fill="#17294d" stroke="#fbbf24" stroke-width="1.4"/><text x="192.0" y="187.5" fill="#f8fafc" font-size="13" text-anchor="middle">IV  Fabrication</text><path d="M192.0 199 V208" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="208" width="336" height="32" rx="6" fill="#17294d" stroke="#22c55e" stroke-width="1.4"/><text x="192.0" y="228.5" fill="#f8fafc" font-size="13" text-anchor="middle">V  Insertion and instructions</text><path d="M192.0 240 V249" fill="none" stroke="#22c55e" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="249" width="336" height="32" rx="6" fill="#17294d" stroke="#22c55e" stroke-width="1.4"/><text x="192.0" y="269.5" fill="#f8fafc" font-size="13" text-anchor="middle">VI  Maintenance and recall</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="300" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">TP2 REFERENCE</text>
            <rect x="24" y="44" width="336" height="32" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="64.5" fill="#f8fafc" font-size="13" text-anchor="middle">I  Data, emergency, type of prosthesis</text><path d="M192.0 76 V85" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="85" width="336" height="32" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="105.5" fill="#f8fafc" font-size="13" text-anchor="middle">II  Preprosthetic preparation, impression</text><path d="M192.0 117 V126" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="126" width="336" height="32" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="146.5" fill="#f8fafc" font-size="13" text-anchor="middle">III  Designing the RPD</text><path d="M192.0 158 V167" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="167" width="336" height="32" rx="6" fill="#17294d" stroke="#38bdf8" stroke-width="1.4"/><text x="192.0" y="187.5" fill="#f8fafc" font-size="13" text-anchor="middle">IV  Prosthetic preparation, impression</text><path d="M192.0 199 V208" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="208" width="336" height="32" rx="6" fill="#17294d" stroke="#fbbf24" stroke-width="1.4"/><text x="192.0" y="228.5" fill="#f8fafc" font-size="13" text-anchor="middle">V  Fabrication</text><path d="M192.0 240 V249" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="249" width="336" height="32" rx="6" fill="#17294d" stroke="#22c55e" stroke-width="1.4"/><text x="192.0" y="269.5" fill="#f8fafc" font-size="13" text-anchor="middle">VI  Insertion, management, recall</text>
            </g>
            <g transform="translate(20, 358)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MOCK SURGERY ON THE CAST</text>
            <path d="M40 190 V120 Q58 118 72 102 Q60 74 88 54 Q128 40 164 58 Q184 80 176 118 Q184 150 214 160 V190 Z" fill="#86c99a" stroke="#166534" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><path d="M72 102 Q60 74 88 54 Q82 80 84 118 Q78 112 72 102 Z" fill="#fca5a5" stroke="#7f1d1d" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M84 46 V150" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><text x="232" y="66" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Tuberosity</text><text x="232" y="92" fill="#f8fafc" font-size="13" text-anchor="start">1. Mark the height</text><text x="232" y="112" fill="#f8fafc" font-size="13" text-anchor="start">    of contour</text><text x="232" y="132" fill="#f8fafc" font-size="13" text-anchor="start">2. Gauge the undercut</text><text x="232" y="152" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">3. Scrape the cast</text><text x="232" y="172" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">4. Shaded part =</text><text x="232" y="192" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">    surgery needed</text><text x="14" y="62" fill="#fca5a5" font-size="12" text-anchor="start" font-weight="700">Undercut</text>
            </g>
            <g transform="translate(416, 358)">
            <rect width="384" height="204" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DECISIONS TO REMEMBER</text>
            <text x="24" y="62" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Maximum tilt</text><text x="24" y="87" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Posterior teeth remain</text><text x="24" y="112" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Centric stops missing</text><text x="24" y="137" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Primary impression</text><text x="24" y="162" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">Primary cast</text><text x="24" y="187" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">No Phase II needed</text><text x="196" y="62" fill="#f8fafc" font-size="13" text-anchor="start">10 degrees</text><text x="196" y="87" fill="#f8fafc" font-size="13" text-anchor="start">Intercuspal position</text><text x="196" y="112" fill="#f8fafc" font-size="13" text-anchor="start">Centric relation</text><text x="196" y="137" fill="#f8fafc" font-size="13" text-anchor="start">6 weeks after surgery</text><text x="196" y="162" fill="#f8fafc" font-size="13" text-anchor="start">Dental plaster</text><text x="196" y="187" fill="#f8fafc" font-size="13" text-anchor="start">Use diagnostic cast</text>
            </g>
            </svg>'''

    elif "rpd_ch23_surveyor_parts_uses" in ch_id:
        return '''<svg viewBox="0 0 820 518" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="518" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">DENTAL SURVEYOR: PARTS AND TOOLS (TPR p1326-1333; TP2 p328-330)</text>
            <g transform="translate(20, 46)">
            <rect width="400" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="200" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">PARTS</text>
            <rect x="40" y="312" width="240" height="22" rx="6" fill="#334155" stroke="#94a3b8" stroke-width="1.4"/><text x="160" y="328" fill="#f8fafc" font-size="14" text-anchor="middle" font-weight="700">1</text><rect x="56" y="60" width="16" height="252" rx="3" fill="#475569" stroke="#94a3b8" stroke-width="1.4"/><text x="64" y="200" fill="#f8fafc" font-size="14" text-anchor="middle" font-weight="700">3</text><rect x="56" y="60" width="150" height="16" rx="3" fill="#475569" stroke="#94a3b8" stroke-width="1.4"/><text x="130" y="73" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">4</text><rect x="190" y="44" width="14" height="120" rx="3" fill="#64748b" stroke="#e2e8f0" stroke-width="1.4"/><text x="222" y="110" fill="#f8fafc" font-size="14" text-anchor="middle" font-weight="700">5</text><rect x="186" y="164" width="22" height="20" rx="3" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M197 184 V226" fill="none" stroke="#fbbf24" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M150 312 L164 286 H214 L228 312 Z" fill="#475569" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="189" cy="280" r="9" fill="#cbd5e1" stroke="#64748b" stroke-width="1.4"/><rect x="118" y="258" width="142" height="14" rx="4" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><text x="189" y="303" fill="#f8fafc" font-size="14" text-anchor="middle" font-weight="700">2</text><path d="M130 258 V236 Q140 226 150 236 Q158 222 168 234 Q178 220 188 234 L190 258 Z" fill="#86c99a" stroke="#166534" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M190 258 L188 240 H250 V258 Z" fill="#86c99a" stroke="#166534" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="300" y="70" fill="#f8fafc" font-size="12" text-anchor="start">1 Platform</text><text x="300" y="92" fill="#f8fafc" font-size="12" text-anchor="start">2 Table: base,</text><text x="300" y="114" fill="#f8fafc" font-size="12" text-anchor="start">   cast holder</text><text x="300" y="136" fill="#f8fafc" font-size="12" text-anchor="start">3 Vertical arm</text><text x="300" y="158" fill="#f8fafc" font-size="12" text-anchor="start">4 Horizontal</text><text x="300" y="180" fill="#f8fafc" font-size="12" text-anchor="start">   arm</text><text x="300" y="202" fill="#f8fafc" font-size="12" text-anchor="start">5 Surveying</text><text x="300" y="224" fill="#f8fafc" font-size="12" text-anchor="start">   arm, mandrel</text><text x="300" y="246" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">6 Tool</text><text x="212" y="208" fill="#fbbf24" font-size="14" text-anchor="start" font-weight="700">6</text>
            </g>
            <g transform="translate(432, 46)">
            <rect width="368" height="350" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="184" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">TOOLS</text>
            <rect x="16" y="48" width="336" height="62" rx="8" fill="#17294d" stroke="#1e3a5f" stroke-width="1.4"/><rect x="48" y="54" width="8" height="22" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><rect x="49" y="76" width="6" height="28" rx="2" fill="#e2e8f0" stroke="none" stroke-width="1.4"/><text x="82" y="74" fill="#fbbf24" font-size="14" text-anchor="start" font-weight="700">Analysing rod</text><text x="82" y="95" fill="#f8fafc" font-size="13" text-anchor="start">First. Finds undercuts, parallelism</text><rect x="16" y="120" width="336" height="62" rx="8" fill="#17294d" stroke="#1e3a5f" stroke-width="1.4"/><rect x="48" y="126" width="8" height="22" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M48 148 H56 V168 L52 176 L48 168 Z" fill="#111827" stroke="#e2e8f0" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><text x="82" y="146" fill="#fbbf24" font-size="14" text-anchor="start" font-weight="700">Carbon marker</text><text x="82" y="167" fill="#f8fafc" font-size="13" text-anchor="start">Draws the survey line</text><rect x="16" y="192" width="336" height="62" rx="8" fill="#17294d" stroke="#1e3a5f" stroke-width="1.4"/><rect x="48" y="198" width="8" height="22" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><rect x="50" y="220" width="4" height="24" rx="1" fill="#e2e8f0" stroke="none" stroke-width="1.4"/><rect x="42" y="242" width="20" height="5" rx="2" fill="#fbbf24" stroke="none" stroke-width="1.4"/><text x="82" y="218" fill="#fbbf24" font-size="14" text-anchor="start" font-weight="700">Undercut gauge</text><text x="82" y="239" fill="#f8fafc" font-size="13" text-anchor="start">0.010, 0.020, 0.030 inch</text><rect x="16" y="264" width="336" height="62" rx="8" fill="#17294d" stroke="#1e3a5f" stroke-width="1.4"/><rect x="48" y="270" width="8" height="22" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M46 292 H58 V318 L46 308 Z" fill="#cbd5e1" stroke="#e2e8f0" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><text x="82" y="290" fill="#fbbf24" font-size="14" text-anchor="start" font-weight="700">Wax trimmer</text><text x="82" y="311" fill="#f8fafc" font-size="13" text-anchor="start">Block out, wax patterns</text>
            </g>
            <g transform="translate(20, 408)">
            <rect width="780" height="98" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">HORIZONTAL ARM: THREE SURVEYORS</text>
            <text x="140" y="56" fill="#f8fafc" font-size="13.5" text-anchor="middle" font-weight="700">Ney: fixed</text><text x="140" y="78" fill="#cbd5e1" font-size="13" text-anchor="middle">Circular marker</text><text x="390" y="56" fill="#f8fafc" font-size="13.5" text-anchor="middle" font-weight="700">Jelenko (Wills): swivels</text><text x="390" y="78" fill="#cbd5e1" font-size="13" text-anchor="middle">Spring loaded; triangular marker</text><text x="640" y="56" fill="#f8fafc" font-size="13.5" text-anchor="middle" font-weight="700">Williams: split and jointed</text><text x="640" y="78" fill="#cbd5e1" font-size="13" text-anchor="middle">Precision attachments (TP2)</text>
            </g>
            </svg>'''

    elif "rpd_ch23_surveying_tripoding" in ch_id:
        return '''<svg viewBox="0 0 820 690" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="690" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">TILTING AND TRIPODING THE CAST (TPR p1338-1373; TP2 p332-338)</text>
            <g transform="translate(20, 46)">
            <rect width="250" height="250" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="125" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">0 DEGREE TILT</text>
            <path d="M125 42 V88" fill="none" stroke="#fbbf24" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(125,142) rotate(0)"><rect x="-62" y="14" width="124" height="8" rx="3" fill="#94a3b8" stroke="none" stroke-width="1.4"/><path d="M-52 14 V-14 Q-42 -28 -32 -16 Q-22 -32 -12 -17 Q-2 -32 8 -17 Q18 -32 28 -17 Q38 -34 50 -30 L52 14 Z" fill="#86c99a" stroke="#166534" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="44" y="8" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">F</text></g><path d="M108 188 L118 170 H132 L142 188 Z" fill="#475569" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="125" y="212" fill="#a7f3d0" font-size="13" text-anchor="middle" font-weight="700">Occlusal plane level</text><text x="125" y="232" fill="#f8fafc" font-size="12.5" text-anchor="middle">Always start here</text>
            </g>
            <g transform="translate(285, 46)">
            <rect width="250" height="250" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="125" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">ANTERIOR TILT</text>
            <path d="M125 42 V88" fill="none" stroke="#fbbf24" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(125,142) rotate(9)"><rect x="-62" y="14" width="124" height="8" rx="3" fill="#94a3b8" stroke="none" stroke-width="1.4"/><path d="M-52 14 V-14 Q-42 -28 -32 -16 Q-22 -32 -12 -17 Q-2 -32 8 -17 Q18 -32 28 -17 Q38 -34 50 -30 L52 14 Z" fill="#86c99a" stroke="#166534" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="44" y="8" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">F</text></g><path d="M108 188 L118 170 H132 L142 188 Z" fill="#475569" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="125" y="212" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Front lowered (F = front)</text><text x="125" y="232" fill="#f8fafc" font-size="12.5" text-anchor="middle">Changes guiding planes</text>
            </g>
            <g transform="translate(550, 46)">
            <rect width="250" height="250" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="125" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">RIGHT LATERAL TILT</text>
            <path d="M125 42 V88" fill="none" stroke="#fbbf24" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(125,142) rotate(9)"><rect x="-62" y="14" width="124" height="8" rx="3" fill="#94a3b8" stroke="none" stroke-width="1.4"/><path d="M-52 14 V-24 Q-44 -36 -34 -24 L-28 -4 H28 L34 -24 Q44 -36 52 -24 V14 Z" fill="#86c99a" stroke="#166534" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="44" y="8" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">R</text><text x="-44" y="8" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">L</text></g><path d="M108 188 L118 170 H132 L142 188 Z" fill="#475569" stroke="#94a3b8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="125" y="212" fill="#fbbf24" font-size="13" text-anchor="middle" font-weight="700">Right side lowered</text><text x="125" y="232" fill="#f8fafc" font-size="12.5" text-anchor="middle">More buccal undercut on right</text>
            </g>
            <g transform="translate(20, 308)">
            <rect width="384" height="234" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">TISSUE SURFACE INDEXING</text>
            <path d="M50 210 V120 Q50 46 130 46 Q210 46 210 120 V210 H172 V130 Q172 88 130 88 Q88 88 88 130 V210 Z" fill="#86c99a" stroke="#166534" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M88 210 V130 Q88 88 130 88 Q172 88 172 130 V210 Z" fill="#a7d9b5" stroke="#166534" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="130" cy="108" r="10" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M124 102 L136 114 M136 102 L124 114" fill="none" stroke="#b91c1c" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="103" cy="186" r="10" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M97 180 L109 192 M109 180 L97 192" fill="none" stroke="#b91c1c" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="157" cy="186" r="10" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M151 180 L163 192 M163 180 L151 192" fill="none" stroke="#b91c1c" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><text x="226" y="76" fill="#f8fafc" font-size="13" text-anchor="start">Three marks</text><text x="226" y="100" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">One plane</text><text x="226" y="124" fill="#f8fafc" font-size="13" text-anchor="start">Widely spaced</text><text x="226" y="148" fill="#f8fafc" font-size="13" text-anchor="start">Outside the</text><text x="226" y="172" fill="#f8fafc" font-size="13" text-anchor="start">design</text>
            </g>
            <g transform="translate(416, 308)">
            <rect width="384" height="234" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">ART PORTION INDEXING</text>
            <path d="M40 96 Q130 30 220 96 L232 186 H28 Z" fill="#86c99a" stroke="#166534" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M130 146 V186 M46 120 L38 172 M214 120 L222 172" fill="none" stroke="#b91c1c" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/><text x="130" y="140" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">Posterior</text><text x="244" y="76" fill="#f8fafc" font-size="13" text-anchor="start">Three lines on</text><text x="244" y="100" fill="#f8fafc" font-size="13" text-anchor="start">the base:</text><text x="244" y="124" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">1 posterior</text><text x="244" y="148" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">2 lateral</text><text x="244" y="172" fill="#f8fafc" font-size="13" text-anchor="start">Parallel to blade</text>
            </g>
            <g transform="translate(20, 554)">
            <rect width="780" height="124" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">TRANSFERRING THE MARKS</text>
            <text x="24" y="58" fill="#7dd3fc" font-size="13" text-anchor="start" font-weight="700">To the master cast, mark in one plane:</text><text x="24" y="82" fill="#f8fafc" font-size="13" text-anchor="start">1. Distal marginal ridge of a first premolar     2. Lingual cusp tip of the opposite first premolar</text><text x="24" y="104" fill="#f8fafc" font-size="13" text-anchor="start">3. Incisal edge of the lateral incisor.     To a refractory cast: score the marks, then duplicate</text>
            </g>
            </svg>'''

    elif "rpd_ch23_path_of_insertion" in ch_id:
        return '''<svg viewBox="0 0 820 650" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="650" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">PATH OF INSERTION AND INTERFERENCES (TPR p1342-1363; TP2 p341-344)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="214" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CLASS III: SINGLE PATH</text>
            <path d="M20 160 H364 V206 H20 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(40,62) rotate(0 40 60) scale(0.95)"><path d="M8 34 Q8 26 16 18 L40 0 L64 18 Q72 26 72 34 Q74 66 62 104 Q40 114 18 104 Q6 66 8 34 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><g transform="translate(262,62) rotate(0 40 60) scale(0.95)"><path d="M8 34 Q8 26 16 18 L40 0 L64 18 Q72 26 72 34 Q74 66 62 104 Q40 114 18 104 Q6 66 8 34 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><path d="M116 90 V150 M264 90 V150" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><rect x="126" y="96" width="128" height="62" rx="6" fill="#fecdd3" stroke="#e11d48" stroke-width="1.4"/><path d="M190 140 L190 52 M186.2 59.0 L190 52 L193.8 59.0" fill="none" stroke="#fbbf24" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M182 62 L190 52 L198 62" fill="none" stroke="#fbbf24" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/><text x="192" y="196" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">Guide planes at both ends</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="214" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">CLASS I: MULTIPLE PATHS</text>
            <path d="M20 160 H364 V206 H20 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(40,62) rotate(0 40 60) scale(0.95)"><path d="M8 34 Q8 26 16 18 L40 0 L64 18 Q72 26 72 34 Q74 66 62 104 Q40 114 18 104 Q6 66 8 34 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><path d="M116 90 V150" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><rect x="126" y="96" width="200" height="62" rx="6" fill="#fecdd3" stroke="#e11d48" stroke-width="1.4"/><path d="M170 138 L170 50 M166.2 57.0 L170 50 L173.8 57.0" fill="none" stroke="#fbbf24" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M170 138 L238 62 M230.5 64.7 L238 62 L236.2 69.8" fill="none" stroke="#fbbf24" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M170 138 L290 126 M282.6 122.9 L290 126 L283.4 130.5" fill="none" stroke="#fbbf24" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><text x="192" y="196" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">One end is open</text>
            </g>
            <g transform="translate(20, 272)">
            <rect width="384" height="208" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">ANTERIOR UNDERCUT: ZERO TILT</text>
            <path d="M20 166 Q110 152 200 166 V200 H20 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(70,120) rotate(16 20 44)"><path d="M0 -46 Q20 -56 40 -46 Q46 0 34 44 Q20 54 6 44 Q-6 0 0 -46 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><path d="M136 40 V170" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M136 58 H188 V160 H136 Z" fill="#fecdd3" stroke="#e11d48" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M131 96 L136 96 V162 H107 Q122 130 131 96 Z" fill="#7f1d1d" stroke="#fca5a5" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="206" y="74" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Large undercut</text><text x="206" y="98" fill="#f8fafc" font-size="13" text-anchor="start">beside the space</text><text x="206" y="122" fill="#f8fafc" font-size="13" text-anchor="start">Vertical path leaves</text><text x="206" y="146" fill="#f8fafc" font-size="13" text-anchor="start">a dark gap: food trap</text>
            </g>
            <g transform="translate(416, 272)">
            <rect width="384" height="208" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">AFTER A POSTERIOR TILT</text>
            <path d="M20 166 Q110 152 200 166 V200 H20 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(70,120) rotate(0 20 44)"><path d="M0 -46 Q20 -56 40 -46 Q46 0 34 44 Q20 54 6 44 Q-6 0 0 -46 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><path d="M116 40 V170" fill="none" stroke="#fbbf24" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M116 58 H180 V160 H113 Z" fill="#fecdd3" stroke="#e11d48" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="206" y="74" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Path more labial</text><text x="206" y="98" fill="#f8fafc" font-size="13" text-anchor="start">Space closes</text><text x="206" y="122" fill="#f8fafc" font-size="13" text-anchor="start">Better aesthetics</text><text x="206" y="146" fill="#f8fafc" font-size="13" text-anchor="start">Or recontour, crown</text>
            </g>
            <g transform="translate(20, 492)">
            <rect width="384" height="146" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MANDIBULAR INTERFERENCES</text>
            <text x="24" y="58" fill="#f8fafc" font-size="13" text-anchor="start">Lingual tori: relief or surgery</text><text x="24" y="82" fill="#f8fafc" font-size="13" text-anchor="start">Lingual tilt: tilt cast; labial bar if bilateral</text><text x="24" y="106" fill="#f8fafc" font-size="13" text-anchor="start">Retromolar area: tilt; trim the base</text><text x="24" y="130" fill="#f8fafc" font-size="13" text-anchor="start">Buccal bone: tilt if mild, surgery if severe</text>
            </g>
            <g transform="translate(416, 492)">
            <rect width="384" height="146" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MAXILLARY INTERFERENCES</text>
            <text x="24" y="58" fill="#f8fafc" font-size="13" text-anchor="start">Palatal torus: horseshoe connector or surgery</text><text x="24" y="82" fill="#f8fafc" font-size="13" text-anchor="start">Buccal bony undercut: surgery</text><text x="24" y="106" fill="#f8fafc" font-size="13" text-anchor="start">Facial tipping: tilt, recontour or crown</text><text x="24" y="130" fill="#f8fafc" font-size="13" text-anchor="start">Anterior undercut: posterior tilt or gum fit</text>
            </g>
            </svg>'''

    elif "rpd_ch23_guiding_planes" in ch_id:
        return '''<svg viewBox="0 0 820 412" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="412" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">GUIDING PLANES (TPR p1364-1365; TP2 p344-347)</text>
            <g transform="translate(20, 46)">
            <rect width="460" height="250" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="230" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">PARALLEL PLANES GIVE ONE PATH</text>
            <path d="M20 190 H440 V236 H20 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(50,82) scale(1.1)"><path d="M8 34 Q8 26 16 18 L40 0 L64 18 Q70 26 70 32 V74 Q68 90 62 104 Q40 114 18 104 Q6 66 8 34 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><g transform="translate(410,82) scale(-1.1,1.1)"><path d="M8 34 Q8 26 16 18 L40 0 L64 18 Q70 26 70 32 V74 Q68 90 62 104 Q40 114 18 104 Q6 66 8 34 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><path d="M127 118 V163 M333 118 V163" fill="none" stroke="#38bdf8" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><rect x="134" y="96" width="9" height="68" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><rect x="317" y="96" width="9" height="68" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><rect x="143" y="112" width="174" height="58" rx="6" fill="#fecdd3" stroke="#e11d48" stroke-width="1.4"/><path d="M230 50 L230 104 M233.8 97.0 L230 104 L226.2 97.0" fill="none" stroke="#fbbf24" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/><text x="242" y="68" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Path of insertion</text><text x="230" y="146" fill="#0b1329" font-size="13" text-anchor="middle" font-weight="700">Denture</text><path d="M40 118 H30 V163 H40" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="108" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">2-3 mm</text><text x="230" y="214" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">Blue: guiding planes. Grey: proximal plates</text>
            </g>
            <g transform="translate(492, 46)">
            <rect width="308" height="250" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="154" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">WIDTH: OCCLUSAL VIEW</text>
            <path d="M44 140 Q36 88 76 72 Q110 62 144 72 Q160 78 160 110 V170 Q160 202 144 208 Q110 218 76 208 Q36 192 44 140 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="104" cy="100" r="6" fill="#94a3b8" stroke="none" stroke-width="1.4"/><circle cx="104" cy="180" r="6" fill="#94a3b8" stroke="none" stroke-width="1.4"/><text x="104" y="92" fill="#334155" font-size="11" text-anchor="middle">Buccal cusp</text><text x="104" y="200" fill="#334155" font-size="11" text-anchor="middle">Lingual cusp</text><path d="M160 113 V167" fill="none" stroke="#38bdf8" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M110 100 H192 M110 180 H192" fill="none" stroke="#cbd5e1" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M172 113 H184 V167 H172" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="196" y="138" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">2/3 of the</text><text x="196" y="156" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">cusp distance</text>
            </g>
            <g transform="translate(20, 308)">
            <rect width="780" height="92" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="390" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">FUNCTIONS</text>
            <text x="24" y="54" fill="#f8fafc" font-size="12.5" text-anchor="start">Easy insertion   |   Less wedging   |   Resists horizontal force   |   Stabilizes teeth   |   Less food entrapment   |   Retention</text><text x="24" y="76" fill="#a7f3d0" font-size="13" text-anchor="start" font-weight="700">Never natural: made by enamel recontouring, or in the wax pattern of a crown</text>
            </g>
            </svg>'''

    elif "rpd_ch23_survey_lines" in ch_id:
        return '''<svg viewBox="0 0 820 482" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="482" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">BLATTERFEIN'S ZONES AND SURVEY LINES (TPR p1373-1376; TP2 p330-332)</text>
            <g transform="translate(20, 46)">
            <rect width="252" height="206" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="126" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">ZONES</text>
            <g transform="translate(12,14)"><path d="M4 178 Q30 146 64 168 Q98 146 124 178 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 60 L64 30 L108 60 Q116 78 106 112 L98 158 Q64 176 30 158 L22 112 Q12 78 20 60 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M64 30 V166" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 4"/><text x="20" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">N</text><text x="108" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">F</text></g><text x="152" y="66" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">N = near zone</text><text x="152" y="88" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">F = far zone</text><text x="152" y="120" fill="#f8fafc" font-size="12" text-anchor="start">Near: next to</text><text x="152" y="140" fill="#f8fafc" font-size="12" text-anchor="start">the space</text><text x="152" y="160" fill="#f8fafc" font-size="12" text-anchor="start">Far: next to the</text><text x="152" y="180" fill="#f8fafc" font-size="12" text-anchor="start">adjacent tooth</text>
            </g>
            <g transform="translate(284, 46)">
            <rect width="252" height="206" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="126" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">MEDIUM</text>
            <g transform="translate(12,14)"><path d="M4 178 Q30 146 64 168 Q98 146 124 178 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 60 L64 30 L108 60 Q116 78 106 112 L98 158 Q64 176 30 158 L22 112 Q12 78 20 60 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M64 30 V166" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 4"/><path d="M17 88 Q60 122 102 134" fill="none" stroke="#dc2626" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/><text x="20" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">N</text><text x="108" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">F</text></g><text x="152" y="66" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Near: middle</text><text x="152" y="88" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Far: gingival</text><text x="152" y="120" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Circumferential</text><text x="152" y="140" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">or bar clasp</text><text x="152" y="160" fill="#a7f3d0" font-size="12" text-anchor="start" font-weight="700">Best line</text>
            </g>
            <g transform="translate(548, 46)">
            <rect width="252" height="206" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">DIAGONAL</text>
            <g transform="translate(12,14)"><path d="M4 178 Q30 146 64 168 Q98 146 124 178 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 60 L64 30 L108 60 Q116 78 106 112 L98 158 Q64 176 30 158 L22 112 Q12 78 20 60 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M64 30 V166" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 4"/><path d="M18 66 Q58 100 100 146" fill="none" stroke="#dc2626" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/><text x="20" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">N</text><text x="108" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">F</text></g><text x="152" y="66" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Near: occlusal</text><text x="152" y="88" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Far: gingival</text><text x="152" y="120" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Reverse circlet,</text><text x="152" y="140" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">hairpin, T,</text><text x="152" y="160" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">modified T</text>
            </g>
            <g transform="translate(20, 264)">
            <rect width="252" height="206" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">HIGH</text>
            <g transform="translate(12,14)"><path d="M4 178 Q30 146 64 168 Q98 146 124 178 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 60 L64 30 L108 60 Q116 78 106 112 L98 158 Q64 176 30 158 L22 112 Q12 78 20 60 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M64 30 V166" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 4"/><path d="M18 68 Q64 76 110 68" fill="none" stroke="#dc2626" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/><text x="20" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">N</text><text x="108" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">F</text></g><text x="152" y="66" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Near: occlusal</text><text x="152" y="88" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Far: occlusal</text><text x="152" y="120" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">Wrought wire</text><text x="152" y="140" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">combination;</text><text x="152" y="160" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="700">ring clasp</text>
            </g>
            <g transform="translate(284, 264)">
            <rect width="252" height="206" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">LOW</text>
            <g transform="translate(12,14)"><path d="M4 178 Q30 146 64 168 Q98 146 124 178 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 60 L64 30 L108 60 Q116 78 106 112 L98 158 Q64 176 30 158 L22 112 Q12 78 20 60 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M64 30 V166" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 4"/><path d="M27 142 Q64 156 101 142" fill="none" stroke="#dc2626" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/><text x="20" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">N</text><text x="108" y="42" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">F</text></g><text x="152" y="66" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Near: gingival</text><text x="152" y="88" fill="#7dd3fc" font-size="12" text-anchor="start" font-weight="700">Far: gingival</text><text x="152" y="120" fill="#fca5a5" font-size="12" text-anchor="start" font-weight="700">Reciprocal arm;</text><text x="152" y="140" fill="#fca5a5" font-size="12" text-anchor="start" font-weight="700">change contour;</text><text x="152" y="160" fill="#fca5a5" font-size="12" text-anchor="start" font-weight="700">mod. T (TP2)</text>
            </g>
            <g transform="translate(548, 264)">
            <rect width="252" height="206" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="126" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">REMEMBER</text>
            <text x="18" y="58" fill="#7dd3fc" font-size="12.5" text-anchor="start" font-weight="700">Differs in TP2 (p331):</text><text x="18" y="81" fill="#f8fafc" font-size="12.5" text-anchor="start">Medium runs from the</text><text x="18" y="104" fill="#f8fafc" font-size="12.5" text-anchor="start">occlusal third to the</text><text x="18" y="127" fill="#f8fafc" font-size="12.5" text-anchor="start">middle third</text><text x="18" y="150" fill="#7dd3fc" font-size="12.5" text-anchor="start" font-weight="700">High to medium:</text><text x="18" y="173" fill="#f8fafc" font-size="12.5" text-anchor="start">tilt, recontour, crown</text><text x="18" y="196" fill="#cbd5e1" font-size="12.5" text-anchor="start" font-weight="700">Names above = thirds</text>
            </g>
            </svg>'''

    elif "rpd_ch23_master_cast_blockout_relief" in ch_id:
        return '''<svg viewBox="0 0 820 526" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="526" fill="#0b1329" rx="12"/>
<text x="410" y="32" fill="#38bdf8" font-size="15" text-anchor="middle" font-weight="700">BLOCK OUT, RELIEF AND INTERNAL REST (TPR p1336-1337, p1378-1384)</text>
            <g transform="translate(20, 46)">
            <rect width="384" height="238" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">PARALLEL BLOCK OUT</text>
            <path d="M20 196 H270 V228 H20 Z" fill="#be5a6e" stroke="none" stroke-width="0" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(60,68) scale(1.2)"><path d="M8 34 Q8 26 16 18 L40 0 L64 18 Q70 26 70 32 V74 Q68 90 62 104 Q40 114 18 104 Q6 66 8 34 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g><path d="M144 160 Q142 180 134 194 H146 V158 Z" fill="#ef4444" stroke="#991b1b" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><path d="M144 106 V157" fill="none" stroke="#38bdf8" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><rect x="148" y="50" width="14" height="144" rx="2" fill="#cbd5e1" stroke="#64748b" stroke-width="1.4"/><text x="172" y="84" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Trimmer = path</text><text x="172" y="126" fill="#38bdf8" font-size="13" text-anchor="start" font-weight="700">Guiding plane</text><text x="172" y="178" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Block out wax</text><text x="172" y="216" fill="#f8fafc" font-size="12.5" text-anchor="start">below the plane</text>
            </g>
            <g transform="translate(416, 46)">
            <rect width="384" height="238" fill="#101a33" stroke="#38bdf8" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">STYLUS TAPER</text>
            <rect x="66" y="48" width="8" height="58" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M55 106 H85 L85 180 H55 Z" fill="#64748b" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="70" y="200" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">0 degree</text><text x="70" y="220" fill="#f8fafc" font-size="12" text-anchor="middle">Tooth-bound</text><rect x="188" y="48" width="8" height="58" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M177 106 H207 L203 180 H181 Z" fill="#64748b" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="192" y="200" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">2 degrees</text><text x="192" y="220" fill="#f8fafc" font-size="12" text-anchor="middle">Distal extension</text><rect x="310" y="48" width="8" height="58" rx="2" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M299 106 H329 L321 180 H307 Z" fill="#64748b" stroke="#e2e8f0" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><text x="314" y="200" fill="#fbbf24" font-size="14" text-anchor="middle" font-weight="700">4 degrees</text><text x="314" y="220" fill="#f8fafc" font-size="12" text-anchor="middle">Distal extension</text>
            </g>
            <g transform="translate(20, 296)">
            <rect width="384" height="218" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">RELIEF UNDER A LINGUAL BAR</text>
            <path d="M150 50 Q182 60 176 110 Q172 160 196 196 H60 V50 Z" fill="#be5a6e" stroke="#7f1d1d" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M176 104 Q172 134 180 160" fill="none" stroke="#ef4444" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><path d="M184 102 Q200 104 200 126 Q202 150 190 162 Q180 134 184 102 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><text x="212" y="108" fill="#cbd5e1" font-size="13" text-anchor="start" font-weight="700">Lingual bar</text><text x="212" y="134" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Relief wax (red)</text><text x="212" y="160" fill="#f8fafc" font-size="13" text-anchor="start">Also: under mesh,</text><text x="212" y="182" fill="#f8fafc" font-size="13" text-anchor="start">palatal raphe</text><text x="108" y="126" fill="#f8fafc" font-size="13" text-anchor="middle" font-weight="700">Mucosa</text>
            </g>
            <g transform="translate(416, 296)">
            <rect width="384" height="218" fill="#101a33" stroke="#1e3a5f" stroke-width="1.5" rx="10"/>
            <text x="192" y="26" fill="#7dd3fc" font-size="14.5" text-anchor="middle" font-weight="700">INTERNAL REST</text>
            <path d="M36 96 Q36 70 60 60 H88 V124 H146 V60 H174 Q198 70 198 96 Q200 160 180 198 H54 Q34 160 36 96 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/><rect x="91" y="62" width="52" height="59" rx="1" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.4"/><path d="M88 60 V124 H146 V60" fill="none" stroke="#fbbf24" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><text x="212" y="76" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Vertical walls</text><text x="212" y="100" fill="#fbbf24" font-size="13" text-anchor="start" font-weight="700">Flat floor</text><text x="212" y="130" fill="#f8fafc" font-size="13" text-anchor="start">Support, stability</text><text x="212" y="156" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">Not with a distal</text><text x="212" y="178" fill="#fca5a5" font-size="13" text-anchor="start" font-weight="700">extension</text><text x="117" y="96" fill="#0b1329" font-size="12" text-anchor="middle" font-weight="700">Rest</text>
            </g>
            </svg>'''

    else:
        return '''<svg viewBox="0 0 820 340" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:'Plus Jakarta Sans',sans-serif; background:#0b1329; border-radius:12px;">
            <rect width="820" height="340" fill="#0b1329" rx="12"/>
            <text x="410" y="36" fill="#38bdf8" font-size="15" font-weight="700" text-anchor="middle">COMPLETE DENTURES CH 2: HIGH-YIELD DIAGNOSTIC NUMBERS &amp; CLASSIFICATIONS</text>
            <rect x="40" y="60" width="230" height="230" fill="#101a33" stroke="#38bdf8" rx="8"/>
            <text x="155" y="88" fill="#7dd3fc" font-size="12" font-weight="700" text-anchor="middle">PATIENT &amp; HISTORY</text>
            <text x="55" y="120" fill="#cbd5e1" font-size="11">• House Attitude: I-IV (1950)</text>
            <text x="55" y="148" fill="#cbd5e1" font-size="11">• Diet Record: 3-5 days</text>
            <text x="55" y="176" fill="#cbd5e1" font-size="11">• House Mucosa Cl.1: ~1 mm</text>
            <text x="55" y="204" fill="#cbd5e1" font-size="11">• Chief Complaint: Verbatim</text>
            <text x="55" y="232" fill="#cbd5e1" font-size="11">• Casts: Facebow + Surveyor</text>

            <rect x="295" y="60" width="230" height="230" fill="#101a33" stroke="#38bdf8" rx="8"/>
            <text x="410" y="88" fill="#7dd3fc" font-size="12" font-weight="700" text-anchor="middle">EXAMINATION</text>
            <text x="310" y="120" fill="#cbd5e1" font-size="11">• Face Form: Leon Williams (4)</text>
            <text x="310" y="148" fill="#cbd5e1" font-size="11">• Ridge: Atwood Orders I-VI</text>
            <text x="310" y="176" fill="#cbd5e1" font-size="11">• Soft Palate: &lt;10 / 45 / 70 deg</text>
            <text x="310" y="204" fill="#cbd5e1" font-size="11">• Throat Form: Neil I-III</text>
            <text x="310" y="232" fill="#cbd5e1" font-size="11">• Tongue: Wright I-III</text>

            <rect x="550" y="60" width="230" height="230" fill="#101a33" stroke="#38bdf8" rx="8"/>
            <text x="665" y="88" fill="#7dd3fc" font-size="12" font-weight="700" text-anchor="middle">RADIOGRAPH &amp; PDI</text>
            <text x="565" y="120" fill="#cbd5e1" font-size="11">• Wical &amp; Swoope: 3 x D</text>
            <text x="565" y="148" fill="#cbd5e1" font-size="11">• PDI I: &gt;= 21 mm</text>
            <text x="565" y="176" fill="#cbd5e1" font-size="11">• PDI II: 16 - 20 mm</text>
            <text x="565" y="204" fill="#cbd5e1" font-size="11">• PDI III: 11 - 15 mm</text>
            <text x="565" y="232" fill="#cbd5e1" font-size="11">• PDI IV: &lt;= 10 mm</text>
        </svg>'''


LAYMAN_ANALOGIES = {
    "cd_ch01_ageing_nutrition": {
        "title": "An Old House and Its New Roof",
        "analogy": "Before fitting a new roof you check whether the walls are still sound. An ageing mouth has thinner walls, weaker supports and less rain in the gutters. Feed and rest the tissues first, then fit the denture."
    },
    "cd_ch01_residual_ridge_resorption": {
        "title": "A Sand Bank Without Its Grass",
        "analogy": "Grass roots hold a sand bank together. Pull them out and the bank shrinks quickly in the first season, then slowly for ever. Teeth hold the ridge in the same way, which is why a few saved roots or an implant slow the loss."
    },
    "cd_ch01_definitions_surfaces_parts": {
        "title": "A Shoe Has Three Surfaces Too",
        "analogy": "The insole must match the foot, the sole must meet the ground evenly, and the upper must sit comfortably against the trouser leg. Impression, occlusal and polished surfaces do the same three jobs."
    },
    "cd_ch01_denture_teeth_fabrication_steps": {
        "title": "Tailoring a Suit",
        "analogy": "The tailor measures you, cuts the cloth, calls you for a trial and then stitches. Measurements and trials happen in the clinic; cutting and stitching happen in the laboratory. Missing one fitting spoils the suit."
    },
    "cd_ch02_diagnosis_evaluation_history": {
        "title": "Inspecting the Terrain and Driver Before Building the Bridge",
        "analogy": "Fabricating a complete denture without thorough diagnosis and history is like building a highway bridge without testing the soil or interviewing the drivers. Observing gait, complexion, and House's mental attitude reveals who will drive smoothly (Philosophical), who wants every blueprint checked (Exacting), and who needs counselling before construction even starts (Hysterical)."
    },
    "cd_ch02_clinical_examination": {
        "title": "Reading the Foundation, Curbs, and Anchor Walls",
        "analogy": "Think of the edentulous mouth as a harbour dock. The residual ridge and U-shaped palate are the foundation piers; a knife-edge ridge is a razor rail that hurts under load. The soft palate curtain, lateral throat pocket, and Wright's tongue position act like harbour floodgates — if they stay high and sealed (Class I), the denture stays locked in place; if they drop away (Class III), the seal leaks."
    },
    "cd_ch02_radiographic_treatment_planning_pdi": {
        "title": "Measuring How Much Pier Remains Below the Waterline",
        "analogy": "On a panoramic radiograph, the mental foramen acts like a fixed benchmark painted on a harbour wall. Even after decades of ridge resorption erase the upper crest, multiplying the distance from the mandible's lower edge to that benchmark by three (Wical and Swoope) tells you the original height of the wall — and the ACP PDI scores how much structural support remains."
    },
    "chap_rapid_revision_cheat_sheet": {
        "title": "The Pre-Flight Checklist for Complete Dentures",
        "analogy": "Before taking a single impression, every number and classification in Chapter 2 serves as a pre-flight safety check: mental attitude, systemic drugs, ridge order, soft palate angle, tongue posture, and remaining mandibular millimetres."
    },
    "cd_ch03_denture_stomatitis": {
        "title": "Damp Socks Worn Day and Night",
        "analogy": "Feet stay healthy if the socks are washed and taken off at bedtime. Skin kept damp, rubbed and covered all day and night grows fungus. The palate under a denture is no different, and washing the foot without washing the sock will not cure it."
    },
    "cd_ch03_hyperplasia_flabby_ulcer_cancer": {
        "title": "A Tight Shoe",
        "analogy": "A new tight shoe gives a blister in a day or two. Keep wearing it and the skin thickens into a corn. A blister that never heals after the shoe is changed needs a doctor, not another shoe."
    },
    "cd_ch03_burning_mouth_functional_indirect": {
        "title": "An Alarm Without a Fire",
        "analogy": "In burning mouth syndrome the alarm rings although the house looks normal. First check for a real fire: friction, Candida or allergy. If none is found, reassure the owner and look at the wiring: hormones, vitamins, medicines and mood."
    },
    "cd_ch03_mouth_preparation_soft_tissue": {
        "title": "Preparing a Wall Before Painting",
        "analogy": "Damp, loose plaster and old nails are dealt with before the first coat. Infection, pathology, bruised tissue, poor diet and tight frena are the same. Paint over them and the finish fails."
    },
    "cd_ch03_bony_surgery_ridge_enlargement": {
        "title": "Levelling the Site Before Building",
        "analogy": "A builder smooths sharp rocks, removes a boulder that would rock the floor, and digs deeper where the foundation is shallow. Small stones can stay. Alveoloplasty, torus removal and vestibuloplasty follow the same sense."
    },
    "cd_ch04_principles_objectives_classifications": {
        "title": "Two Wet Glass Slabs vs Submerged Glass Slabs",
        "analogy": "Picture two glass panes sandwiching a thin film of water: they slide easily sideways yet resist being pulled straight apart -- that is interfacial surface tension (Stephan's law). Drop both panes into a bucket of water and they float apart instantly because the air-water edge vanished -- just like the mandibular denture sitting in a pool of saliva."
    },
    "cd_ch04_maxillary_landmarks_pps": {
        "title": "The Suction Cup Gasket at the Back of the Palate",
        "analogy": "The posterior palatal seal behaves like a contoured rubber weather-strip along a door frame. It hugs the compressible soft tissue between the anterior (Cupid's bow) and posterior vibrating lines, sealing out air and gag-triggering gaps without digging into the sharp bony hamulus."
    },
    "cd_ch04_mandibular_landmarks": {
        "title": "The Bicycle Saddle & the S-Curved Harbour Wall",
        "analogy": "In the lower jaw, the narrow ridge crest is too spongy to carry heavy weight, so the broad cortical buccal shelf carries the load like a sturdy saddle. On the inside, the lingual flange curves in an S-shape -- tucking beneath the mylohyoid shelf so the tongue holds it down instead of flicking it up."
    },
    "cd_ch04_preliminary_impressions_primary_cast": {
        "title": "The Blueprint Cast Before the Custom Suit",
        "analogy": "A preliminary impression with a stock tray is like taking quick rough measurements with an off-the-rack jacket so the tailor can cut your custom pattern (special tray). You always do the lower jaw first before saliva pools or gagging rattles the patient, and pour the plaster model to exact flat-base dimensions."
    },
    "cd_ch04_special_tray_prep_tp2_ch06": {
        "title": "Four Stilts Holding a Uniform Paint Gap",
        "analogy": "The 2 mm wax spacer reserves uniform room for elastic impression material like a gap gauge, while the four tissue stoppers act as tiny stilts resting directly on the cast so the tray seats at the exact same depth every time without squashing the ridge."
    },
    "cd_ch04_custom_trays": {
        "title": "Three Moulds for Three Kinds of Ground",
        "analogy": "A builder pours concrete differently on firm rock, on rock with a soft spot, and on marsh. The spaced tray is the even formwork for firm rock; the relieved close-fitting tray leaves a pad over the soft spot; the window tray simply leaves the marshy patch open so it can be filled gently without being squashed."
    },
    "cd_ch04_border_moulding": {
        "title": "Tailoring the Hem While the Wearer Moves",
        "analogy": "A tailor pins a trouser hem while the customer walks, sits and climbs a step, so the hem is long enough to look right but never catches. Border moulding pins the denture's hem: the lips, cheeks and tongue move through their normal actions so the flange fills the sulcus without being kicked loose."
    },
    "cd_ch04_final_impressions": {
        "title": "The Final Fingerprint After the Rough Sketch",
        "analogy": "The preliminary impression is a rough sketch; the final impression is the signed fingerprint. The tray is trimmed back so a thin wash can flow, holes let the excess escape instead of pushing tissue, and the seal material at the back is left in place like a gasket so the fingerprint is taken with the door already closed."
    },
    "cd_ch04_definitive_cast_indexing": {
        "title": "A Mould With a Rim and a Docking Key",
        "analogy": "Beading is the rim on a cake tin that keeps the edge of the cake full and rounded; boxing is the tin wall that gives the base its shape. Indexing is the docking key cut into the base, so the cast can leave the articulator for processing and click back into exactly the same place for remounting."
    },
    "cd_ch05_record_bases": {
        "title": "The Scaffold Before the Building",
        "analogy": "Builders put up a temporary scaffold to measure and mark the walls before the real structure goes up. The record base is that scaffold: it must stand firm without rocking, because every measurement taken from it (the bite, the height, the midline) is copied into the finished denture."
    },
    "cd_ch05_occlusal_rims": {
        "title": "A Wax Mock-Up of the Smile",
        "analogy": "An architect builds a foam model before cutting stone. The wax rim is the foam model of the teeth: it is shaped to hold the lips like the teeth will, trimmed to the line the lip rests at, levelled to the face, and marked with the midline and canine lines so the technician knows where each tooth goes."
    },
    "cd_ch06_tmj_mandibular_movements": {
        "title": "A Door That Can Also Slide",
        "analogy": "The jaw joint is a door hinge mounted on a sliding track. For the first small opening the door just swings on its hinge (rotation in the lower compartment); open further and the whole hinge slides forward down the ramp (translation in the upper compartment). In a side movement one hinge pivots while the other slides forward and inward."
    },
    "cd_ch06_border_functional_movements": {
        "title": "The Fence Around the Playground",
        "analogy": "Border movements are the fence of a playground: the jaw can run up to it and always meets it at the same place. Everyday chewing and talking are the children playing inside: busy, varied and never quite the same twice, which is why we record the fence, not the play."
    },
    "cd_ch06_orientation_facebow": {
        "title": "Hanging the Picture at the Right Tilt",
        "analogy": "Before hanging a picture you note how it tilts relative to the floor. The facebow notes the tilt of the upper jaw relative to the skull, using two points at the jaw joints and one under the eye, so the model can be hung on the articulator at exactly the same tilt."
    },
    "cd_ch06_vertical_relation": {
        "title": "The Gap a Resting Door Leaves",
        "analogy": "A good door rests slightly ajar and closes with a small push. The jaw at rest also leaves a small gap (the freeway space); the dentures are made a few millimetres shorter than the resting height, so the teeth meet only when the patient closes, never while resting."
    },
    "cd_ch06_centric_relation_records": {
        "title": "Parking in the Same Garage Every Night",
        "analogy": "Centric relation is the garage the jaw parks in: the back-most comfortable spot it can return to again and again. Without natural teeth to warn it of bumps, the dentures must meet exactly where the jaw parks, so we teach the patient to back in, then lock the position with nicks and notches."
    },
    "cd_ch06_graphic_eccentric_records": {
        "title": "Reading the Skid Marks",
        "analogy": "A pen on one rim draws on a plate on the other as the jaw slides forward and to each side. The marks meet at a sharp point like an arrow head, and that point is where the jaw parks. A blunt or doubled tip tells you the driver was not reversing properly."
    },
    "cd_ch07_articulators_classification": {
        "title": "From a Door Hinge to a Flight Simulator",
        "analogy": "A slab or hinge articulator is a door hinge: it only opens and shuts. A mean value instrument is a one-size-fits-all mannequin, a semi-adjustable one is a suit altered to your main measurements, and a fully adjustable one is a flight simulator loaded with your own flight data."
    },
    "cd_ch07_mounting_programming": {
        "title": "Setting the Seat Before You Drive",
        "analogy": "Before driving a new car you put every control at its standard position, then set the seat and mirrors to your own body. Zeroing is the standard position; the facebow, centric and protrusive records are the adjustments that make the machine fit this patient."
    },
    "cd_ch08_denture_occlusion_requirements": {
        "title": "Fence Posts Versus a Raft",
        "analogy": "Natural teeth are fence posts, each fixed in its own hole: push one and the rest stay put. Denture teeth are people standing on a raft: if one jumps at the edge, the whole raft tips. So the load must be light, straight down and near the middle."
    },
    "cd_ch08_balanced_occlusion_concepts": {
        "title": "The Three-Legged Stool",
        "analogy": "A stool stands steady if at least three legs touch the floor. Balanced occlusion keeps at least one front and two back contacts whenever the jaw slides, so the denture does not rock during the many times a day teeth meet without food."
    },
    "cd_ch08_factors_balanced_occlusion": {
        "title": "Two People Opening a Door, Three Closing It",
        "analogy": "The condylar and incisal guidances push the back teeth apart like two people opening a door. The occlusal plane, compensating curve and cusps push it shut. One opener, the condyle, cannot be asked to stop, so you calm the other one and give the closers just enough strength."
    },
    "cd_ch08_monoplane_lingualized": {
        "title": "Table Top and Pestle",
        "analogy": "Monoplane teeth are two table tops sliding over each other: nothing catches, but they do not cut well. Lingualized occlusion is a pestle in a wide bowl: one upper cusp works in a broad lower fossa, so it grinds well and still has room to move."
    },
    "cd_ch09_anterior_teeth_size": {
        "title": "Choosing a Picture Frame",
        "analogy": "A frame is chosen to fit both the picture and the wall. The face is the wall: its width and length give the size of the frame. The mouth corners, nose and papilla are pencil marks on the wall that show where the frame should begin and end."
    },
    "cd_ch09_anterior_teeth_form_colour": {
        "title": "Tailoring a Suit",
        "analogy": "Form is the cut of the suit, chosen for the person's build, age and personality. Colour is the cloth, held up against the skin in different positions. If your eye goes to the cloth first, it is wrong; the best cloth is the one you stop noticing."
    },
    "cd_ch09_posterior_teeth": {
        "title": "Tyres for the Road",
        "analogy": "Cusped teeth are deep-tread tyres: excellent grip, but on a weak road they tear up the surface. Flat teeth are smooth tyres: gentle on a poor road but with less grip. You choose the tread for the road, which is the ridge."
    },
    "cd_ch09_tooth_materials_forms": {
        "title": "Rubber Soles Versus Steel Heels",
        "analogy": "Resin teeth are rubber soles: quiet, kind to the floor and easy to trim, but they wear down. Porcelain teeth are steel heels: they last and stay clean, but they click, chip and scratch any floor softer than themselves."
    },
    "cd_ch10_arrangement_guidelines": {
        "title": "Seating Guests by the Fixed Furniture",
        "analogy": "The natural teeth have left the room, but the furniture has not moved: the papilla, rugae, nose, philtrum and retromolar pad are still there. Each one tells you where a particular guest used to sit. Follow the furniture and the seating looks natural again."
    },
    "cd_ch10_individual_teeth_class1": {
        "title": "Setting a Row of Chairs on a Floor",
        "analogy": "The occlusal plane is the floor. Some chairs stand flat on it, some touch with one leg and the last one hangs slightly above it. The pattern is deliberate: it gives the row its curve, just as the raised second molar gives the arch its curve."
    },
    "cd_ch10_class2_class3_balance": {
        "title": "Two Trains on Unequal Platforms",
        "analogy": "If one platform is shorter than the other, you take a coach off the train that stops there. In Class II the lower platform is short, so a lower premolar goes. In Class III the upper one is short, so an upper premolar goes. The doors, that is the molars, must still line up."
    },
    "cd_ch10_neutral_zone": {
        "title": "A Tent Held Up by Two Teams",
        "analogy": "A tent pole stays upright when both teams pull with equal force. The tongue is one team and the cheek the other. The neutral zone is the spot where the pole stands still, and the soft compound is how you find it."
    },
    "cd_ch10_waxup_characterization": {
        "title": "Dressing a Mannequin",
        "analogy": "Teeth on plain wax look like a bare mannequin. The wax-up is the clothing: folds, hollows and texture in the right places. Characterization is the small crease that makes you think a real person is wearing it."
    },
    "cd_ch11_tryin_individual": {
        "title": "Trying On a Tacked Suit",
        "analogy": "A tailor tacks the suit with loose thread and asks you to lift your arms before the final stitching. The wax denture is the tacked suit. Moving the cheek, lips and tongue is lifting your arms, and it is far easier to move a tack than to unpick a finished seam."
    },
    "cd_ch11_tryin_both_dentures": {
        "title": "Dress Rehearsal Before Opening Night",
        "analogy": "Both actors are on stage for the first time. You check that they meet at the right mark (centric), stand at the right height (vertical), speak clearly (phonetics) and look right to the audience (aesthetics). The patient is the director who must sign off before opening night."
    },
    "cd_ch12_waxing_flasking": {
        "title": "Burying a Shell in Sand",
        "analogy": "Press a shell in wet sand and you can cast its exact shape. The flask is the sandbox, the waxed denture is the shell, and the separating medium is the oil that stops one layer of the mould sticking to the next. Three layers mean that you can lift the top one off without breaking the rest."
    },
    "cd_ch12_dewaxing_packing_curing": {
        "title": "Baking Bread in a Closed Tin",
        "analogy": "Mix flour and water, wait until the dough stops sticking, press it into the tin, trim what spills over, let it rest, then bake slowly. Bake too fast and bubbles form inside. Take it out too quickly and it warps."
    },
    "cd_ch12_remounting_selective_grinding": {
        "title": "Rehanging a Door After Painting",
        "analogy": "Paint makes the door slightly too big, so it no longer shuts. You put it back on its own hinges, find where it rubs and plane only those spots. The index keys are the hinges, the articulating paper marks the rub and the incisal pin tells you when it shuts fully."
    },
    "cd_ch12_finishing_polishing": {
        "title": "Sanding a Table",
        "analogy": "Coarse tools first for the shape, finer ones for the scratches, wax for the shine. If you skip a grade, the scratches show through the polish."
    },
    "cd_ch13_insertion_fit_function": {
        "title": "Breaking In New Shoes",
        "analogy": "A shoe shop dusts the inside to see where the foot rubs. Pressure indicating paste does the same: where the paste is wiped away the denture rubs, and where the brush marks survive nothing touches at all."
    },
    "cd_ch13_occlusal_correction_clinical_remount": {
        "title": "Balancing a Table on a Carpet",
        "analogy": "On thick carpet a wobbly table feels level, because the pile hides the short leg. Put it on a hard floor and you see it at once. The mucosa is the carpet and the articulator is the hard floor."
    },
    "cd_ch13_instructions_recall": {
        "title": "A Pilot's First Solo",
        "analogy": "The aircraft is ready, but the pilot is not. Dentures need training too: where to keep the tongue, how to chew on both sides, how to clean, and fixed dates to return for a check."
    },
    "cd_ch13_denture_adhesives": {
        "title": "Double-Sided Tape Under a Rug",
        "analogy": "A little tape stops a good rug from slipping. It cannot flatten a rug that is the wrong size. If you need more tape each week, it is time to look at the rug."
    },
    "cd_ch14_loose_denture": {
        "title": "A Suction Cup on a Tile",
        "analogy": "A suction cup holds only while its rim touches the tile all the way round. A short rim, a bubble under it, a dry surface or a push from the side will free it. A denture fails in the same four ways."
    },
    "cd_ch14_discomfort_other_complaints": {
        "title": "A Stone in the Shoe",
        "analogy": "Where the foot hurts tells you where the stone is. The position of a denture ulcer does the same: labial means the overjet, lingual means the bite is sliding, and the sulcus means the border is long."
    },
    "cd_ch15_tissue_conditioners": {
        "title": "A Gel Insole for a Blister",
        "analogy": "The best cure for a blister is to stop walking. If you must walk, a fresh gel insole spreads the load while the skin heals. An old insole that has gone hard makes a new blister."
    },
    "cd_ch15_resilient_liners": {
        "title": "A Sprung Floor",
        "analogy": "A sports hall has a sprung floor so that knees do not take each jump. It needs depth to work: a thin layer of rubber on concrete does almost nothing. A soft liner needs 1.5-2 mm for the same reason."
    },
    "cd_ch15_reline_rebase_principles": {
        "title": "Loose Shoes: New Insole or New Upper?",
        "analogy": "If the foot has become a little thinner, a new insole is enough: that is a reline. If the whole shoe has lost its shape, the cobbler keeps only the part you see and rebuilds the rest: that is a rebase."
    },
    "cd_ch15_reline_impression_techniques": {
        "title": "Fitting a Lid on a Full Jar",
        "analogy": "Press a lid straight on a jar full of honey and it sits too high, because the honey cannot escape. A few holes let it out and the lid seats. Reline material under a palate behaves in the same way."
    },
    "cd_ch15_reline_laboratory": {
        "title": "A Key Cutting Machine",
        "analogy": "The machine clamps the original and the blank at a fixed distance, so the copy matches. The reline jig does this for the teeth and the cast while the base between them is replaced."
    },
    "cd_ch15_denture_repair": {
        "title": "Mending a Broken Plank",
        "analogy": "Glue on a straight break fails at the first load. A carpenter cuts dovetails across the break, lays in a strip and then glues. If the plank snapped because it bridged a gap, the gap must be filled too."
    },
    "cd_ch16_single_denture_occlusal_plane": {
        "title": "Levelling the Floor Before the Cupboard",
        "analogy": "A new cupboard rocks if one floor tile stands proud. You do not cut the cupboard to fit the bad tile. You lay a straight edge across, mark the high tile and grind it down. The lower natural teeth are the floor."
    },
    "cd_ch16_single_denture_teeth_balance": {
        "title": "Wax That Remembers the Dance",
        "analogy": "Walk in fresh snow and your path stays there. In a chew-in, the lower teeth walk through soft wax and leave their exact path. The new teeth are then set to that path. If the ground slides under you, the path is useless."
    },
    "cd_ch16_combination_syndrome": {
        "title": "A Table With One Leg Sinking",
        "analogy": "When the back legs of a table sink into soft ground, everything slides and presses on the front. The front then wears away, the table tips more, and the back sinks again. Support the back legs and the cycle stops."
    },
    "cd_ch17_immediate_principles": {
        "title": "A Shop That Never Closes",
        "analogy": "An owner can shut the shop for two months to rebuild it, or build the new front behind the old one and swap them overnight. The customers never see a gap, but nobody can preview the new front, and it will need adjusting as the building settles."
    },
    "cd_ch17_conventional_immediate_records": {
        "title": "Replacing Fence Posts One by One",
        "analogy": "To keep a fence in line, pull out every second post and set the new ones against their neighbours. Pull them all at once and you must guess the line. Alternate teeth are cut from the cast for the same reason."
    },
    "cd_ch17_immediate_insertion_care": {
        "title": "A Boot on a Sprained Ankle",
        "analogy": "Take the boot off an ankle that has just been sprained and it will not go back on, because the foot swells. The denture holds the tissue in the same way for the first 24 hours."
    },
    "cd_ch17_interim_immediate_denture": {
        "title": "A Photocopy You Can Wear",
        "analogy": "The impression copies the old teeth, wax holds their shape, and resin takes the place of the wax. The patient wears a copy of their own teeth while the real design is prepared."
    },
    "rpd_ch18_definitions_types": {
        "title": "A Rented Flat and a Built House",
        "analogy": "An acrylic flipper is a rented flat: quick, cheap and meant for a short stay, and it damages the ground if you never leave. A cast partial denture is a house on proper pillars, the teeth. You choose the flat only while the ground is still settling."
    },
    "rpd_ch18_indications_contraindications": {
        "title": "A Bridge or a Pontoon",
        "analogy": "A bridge needs a solid pillar at each end. If one bank has no pillar, or the river is too wide, you use a pontoon that also floats on the water. A fixed partial denture is the bridge; the removable one also rests on the ridge."
    },
    "rpd_ch18_fabrication_steps": {
        "title": "Blueprint Before Bricks",
        "analogy": "A builder surveys the plot and draws the plan before digging. In the same way the cast is surveyed and the denture designed before any tooth is cut. Rests cut before the design are holes dug in the wrong place."
    },
    "rpd_ch18_component_parts_overview": {
        "title": "Parts of a Backpack",
        "analogy": "The frame joins both sides (major connector), small stitched links hold the straps to it (minor connectors), the shoulder straps stop it falling off (direct retainers), the waist belt stops it swinging (indirect retainer), and the padding spreads the load (denture base)."
    },
    "rpd_ch19_sequelae_tooth_loss": {
        "title": "One Book Taken Off the Shelf",
        "analogy": "Pull one book from a tightly packed shelf and leave the gap. The neighbours lean into it, the row loosens, and soon others fall. Slide the right book back early and nothing moves."
    },
    "rpd_ch19_tipped_supraerupted_teeth": {
        "title": "A Nail Standing Proud",
        "analogy": "A nail that is level needs nothing. One slightly high is filed, one higher is cut and capped, and one that stands far out is pulled out, cut down to a stump, or hammered back. These are Classes I to IV."
    },
    "rpd_ch20_need_kennedy": {
        "title": "Addresses for Gaps",
        "analogy": "Postal codes turn thousands of streets into a few numbers that every postman understands. Kennedy does the same for gaps in the arch: one number on the phone, and the other dentist can picture the mouth."
    },
    "rpd_ch20_applegate_rules": {
        "title": "The Last Coach Names the Train",
        "analogy": "Think of the arch as a train named after its last coach. The rear space gives the class; any other empty coaches are only counted, whatever their size. If the only empty coach is at the front, the train is Class IV, and nothing is left to count."
    },
    "rpd_ch20_support_based_systems": {
        "title": "Who Holds Up the Shelf?",
        "analogy": "A short shelf between two brackets needs only the brackets. A shelf fixed at one end leans on the wall below. A very long shelf sags in the middle even with two brackets. These are Bailyn's Classes I, II and III."
    },
    "rpd_ch20_position_based_systems": {
        "title": "Tent Pegs",
        "analogy": "Two pegs at opposite corners, two pegs straight across, two on one side, or three in a triangle: the same tent, held in four ways. Cummer named partial dentures by where the pegs, the direct retainers, are placed."
    },
    "rpd_ch20_acp_classification": {
        "title": "Grading a Mountain Trail",
        "analogy": "One map shows where the path is broken; a grade tells you how hard the climb is. Kennedy is the map. ACP is the grade, from an easy walk to a climb that needs a guide."
    },
    "rpd_ch21_major_connector_design": {
        "title": "The Chassis of a Car",
        "analogy": "Wheels, doors and engine are useless if the chassis bends. The major connector is the chassis: it joins the two sides, must not flex, and must not rub on anything soft along its way."
    },
    "rpd_ch21_maxillary_major_connectors": {
        "title": "Bridges Across a Valley",
        "analogy": "A narrow beam must be thick to be stiff. A wide curved sheet is stiff even when thin, because it bends in several directions, like a corrugated roof. That is why the palatal strap beats the palatal bar."
    },
    "rpd_ch21_mandibular_major_connectors": {
        "title": "A Shelf Below a Window",
        "analogy": "If the wall below the window has room, fix a simple rail there. If not, extend the board up the glass. If the window has gaps, use two thin rails. If the inside wall is blocked, fix it outside. These are the lingual bar, plate, double bar and labial bar."
    },
    "rpd_ch21_minor_connectors": {
        "title": "Steel Rods in Concrete",
        "analogy": "Concrete holds best when it flows all round the rods. Latticework is the rods with space around them. Beads are like stones stuck on a flat plate: the grip is only on one side."
    },
    "rpd_ch21_rests_occlusal_rest": {
        "title": "A Saddle on a Fence Post",
        "analogy": "A saddle scooped into the top of the post sits still under load and presses straight down. On a sloping top it slides off and pushes the post over. The rest seat is the scoop, and its angle must be under 90 degrees."
    },
    "rpd_ch21_canine_lingual_incisal_rests": {
        "title": "Pushing a Pole",
        "analogy": "Push a planted pole near the ground and it hardly moves. Push it at the top and it tips. A lingual rest pushes low; an incisal rest pushes high."
    },
    "rpd_ch21_direct_retainers_clasp_assembly": {
        "title": "A Peg That Clicks Into Place",
        "analogy": "A snap button holds because its spring edge must bend to pass the rim. The retentive tip is that spring edge. The reciprocal arm is the thumb you put behind the cloth so that pressing does not push it away."
    },
    "rpd_ch21_clasp_requirements_retention": {
        "title": "A Diving Board",
        "analogy": "A long, thin board bends easily; a short, thick one does not. A clasp arm is the same. Stiff chrome is given a small bend, and springy wire a bigger one."
    },
    "rpd_ch21_cast_circumferential_clasps": {
        "title": "Hugging a Pillar",
        "analogy": "You can hug a pillar from the near side, from the far side, or walk all the way round it. The simple circlet, reverse circlet and ring clasp are those three hugs. The one you choose depends on where the grip is."
    },
    "rpd_ch21_combination_bar_clasps": {
        "title": "Pushing or Pulling a Heavy Box",
        "analogy": "The circumferential clasp drags its tip up over the bulge. The bar clasp shoves its tip up from below, and that is harder to undo. The wire arm of a combination clasp is a soft rope that gives before the tooth does."
    },
    "rpd_ch21_intracoronal_retainers_attachments": {
        "title": "A Drawer in Its Slot",
        "analogy": "A drawer slides in and out but not sideways. An internal attachment is the same. If the floor under the drawer sinks, the cabinet is wrenched, unless a hinge is fitted."
    },
    "rpd_ch21_indirect_retainers": {
        "title": "A See-Saw With a Stop",
        "analogy": "If one end of a see-saw is lifted, the other end dips. Put a block under that end and the see-saw cannot tip. The indirect retainer is the block, and it works best far from the pivot."
    },
    "rpd_ch21_denture_base": {
        "title": "Shoes on Changing Feet",
        "analogy": "A child's feet grow, so you buy shoes that can be adjusted. A free-end ridge also changes, so its base should be relinable acrylic. A bounded space changes little, so a fitted metal shoe is fine."
    },
    "rpd_ch21_tooth_replacements": {
        "title": "Hanging a Picture",
        "analogy": "A normal picture is glued to the wall, a facing is a poster on a steel plate, a tube tooth slides on a peg, and a RAP is cast around a hook. How much wall you have decides which one you use."
    },
    "rpd_ch22_history_examination": {
        "title": "Checking a House Before Adding a Floor",
        "analogy": "A builder checks the old pillars, the soil and the pipes before adding a floor. The remaining teeth are the pillars, the bone is the soil, and general health is the plumbing."
    },
    "rpd_ch22_diagnostic_impressions_casts": {
        "title": "A Footprint in Wet Sand",
        "analogy": "A footprint is accurate only for a short time. Fill it with plaster at once and you keep the foot forever. Alginate is the same: pour it within 12 minutes."
    },
    "rpd_ch22_treatment_planning": {
        "title": "Planning a Journey",
        "analogy": "You fix the destination first, then the route, then the stops. If a road is already clear you skip the repair. The six phases work in the same way."
    },
    "rpd_ch23_surveyor_parts_uses": {
        "title": "The Plumb Line of the Builder",
        "analogy": "A mason hangs a plumb line to see which walls lean. The surveyor's rod is that line, and the leaning teeth are the walls. The line never tilts; only the model does."
    },
    "rpd_ch23_surveying_tripoding": {
        "title": "Three Marks Under a Table",
        "analogy": "If you mark where three table legs stand, you can take the table away and put it back in exactly the same place. Tripod marks do this for the cast."
    },
    "rpd_ch23_path_of_insertion": {
        "title": "A Drawer in Its Slot",
        "analogy": "A drawer with walls on both sides slides in one way only. Remove one wall and it can go in at many angles. That is Class III against Class I."
    },
    "rpd_ch23_guiding_planes": {
        "title": "Lift Doors on Rails",
        "analogy": "A lift moves smoothly because two rails are parallel. If one rail leans, the lift jams. Guiding planes are the rails for the denture."
    },
    "rpd_ch23_survey_lines": {
        "title": "The Waterline of a Ship",
        "analogy": "The waterline shows the widest level of the hull. If the ship leans, the line shifts higher on one side and lower on the other, just as a high line on one side of a tilted tooth goes with a low line on the other."
    },
    "rpd_ch23_master_cast_blockout_relief": {
        "title": "Filling Potholes and Adding a Cushion",
        "analogy": "Before a road roller passes you fill the potholes: that is block out. Under a heavy bag strap you put a soft pad: that is relief."
    }
}

FLASHCARDS = {
    "cd_ch01_ageing_nutrition": [
        {"q": "Three reasons for bone loss with age?", "a": "Less efficient osteoblasts, less oestrogen, less calcium absorption."},
        {"q": "Taste buds lost by 75-80 years?", "a": "60%."},
        {"q": "Which taste thresholds rise?", "a": "Salty and bitter."},
        {"q": "Fall in energy needs in old age?", "a": "30%; needs for nutrients other than carbohydrate do not fall significantly."},
        {"q": "Calorie shares for the elderly?", "a": "Carbohydrate 45-65%, fat 20-35%, protein 10-35%."},
        {"q": "Fluid requirement?", "a": "30 mL/kg/day or 1 mL/kcal intake."},
        {"q": "Six factors affecting intake?", "a": "Physiologic, cognitive, oral, economic, psychological, pharmacological."},
        {"q": "Length of a diet record?", "a": "3-5 days."}
    ],
    "cd_ch01_residual_ridge_resorption": [
        {"q": "Define RRR (GPT8).", "a": "The diminishing quantity and quality of the residual ridge after teeth are removed."},
        {"q": "Atwood's Orders 1-6?", "a": "Pre-extraction, post-extraction, high well rounded, knife-edged, low well rounded, depressed."},
        {"q": "First year loss?", "a": "Maxilla 2-3 mm; mandible 4-5 mm."},
        {"q": "Later annual loss in the mandible?", "a": "0.1-0.2 mm, four times the maxilla."},
        {"q": "Direction of resorption?", "a": "Maxilla centripetal; mandible centrifugal."},
        {"q": "Three groups of causes?", "a": "Anatomic, metabolic, mechanical."},
        {"q": "Why is night wear harmful?", "a": "Continuous pressure activates osteoclasts."},
        {"q": "Best way to prevent RRR?", "a": "Osseointegrated implants."}
    ],
    "cd_ch01_definitions_surfaces_parts": [
        {"q": "Define complete denture (GPT8).", "a": "A removable dental prosthesis that replaces the entire dentition and associated structures of the maxilla or mandible."},
        {"q": "Who described the three surfaces?", "a": "Sir Wilfred Fish, 1948."},
        {"q": "Intaglio surface?", "a": "Impression surface."},
        {"q": "Cameo surface?", "a": "Polished or external surface."},
        {"q": "Four component parts?", "a": "Base, flange, border, teeth."},
        {"q": "Define denture border (GPT8).", "a": "The margin of the denture base at the junction of the polished surface and the impression surface."},
        {"q": "Why more relief for the buccal frenum?", "a": "It is attached to active muscle fibres (TP2)."},
        {"q": "One thing a metal base cannot have?", "a": "Rebasing."}
    ],
    "cd_ch01_denture_teeth_fabrication_steps": [
        {"q": "Anatomic tooth cusp angle?", "a": "33 degrees."},
        {"q": "Semi-anatomic cusp angle?", "a": "Between 0 and 30 degrees, usually around 20."},
        {"q": "First semi-anatomic tooth?", "a": "Victor Sears' channel tooth: 1922 in TP2, 1927 in TPR."},
        {"q": "First cuspless tooth?", "a": "Hall's inverted cusp tooth, 1929."},
        {"q": "Best material opposite a natural tooth (TP2)?", "a": "Gold occlusals."},
        {"q": "VO posterior?", "a": "Hardy's Vitallium occlusal with a raised zigzag ribbon."},
        {"q": "Number of steps in TPR's table?", "a": "16."},
        {"q": "Recall schedule (TP2)?", "a": "24 hours, one week, then every 3 to 6 months."}
    ],
    "cd_ch02_diagnosis_evaluation_history": [
        {"q": "What are the 4 classes of M.M. House's (1950) mental attitude classification?", "a": "Class I Philosophical (best), Class II Exacting (good if intelligent/understanding), Class III Indifferent (questionable/unfavourable), Class IV Hysterical (unfavourable; psychiatric counselling required)."},
        {"q": "How many days of food intake are recorded for nutritional history?", "a": "3 to 5 days; well-nourished oral tissues tolerate denture stresses better."},
        {"q": "How must the patient's chief complaint be documented?", "a": "In the patient's own words (verbatim)."},
        {"q": "Which medications cause xerostomia vs uncontrollable tongue/facial movements?", "a": "Antihypertensives and antidepressants cause xerostomia; psychotropic drugs cause uncontrollable tongue/facial movements; diuretics alter tissue fluids."},
        {"q": "Why are diagnostic casts mounted on an articulator with a facebow transfer?", "a": "To dynamically evaluate interarch space (interridge distance), survey undercuts, and fabricate preprosthetic surgical templates."}
    ],
    "cd_ch02_clinical_examination": [
        {"q": "Which landmarks define Leon Williams' face form classification?", "a": "Points on the temporal region, zygomatic arch, and angle of the mandible (Square, Square-tapering, Tapering, Ovoid)."},
        {"q": "List Atwood's six orders of residual alveolar ridge contour.", "a": "Order I pre-extraction, II post-extraction, III high well rounded, IV knife-edge (poorest prognosis), V low well rounded, VI depressed."},
        {"q": "In which directions do the maxilla and mandible resorb?", "a": "Maxilla resorbs upwards and inwards; mandible resorbs downwards, forwards, and laterally."},
        {"q": "Compare Soft Palate Classes I, II, and III by angle and seal width.", "a": "Class I: <10 deg, >5 mm (most favourable); Class II: 45 deg, 3-5 mm; Class III: 70 deg, <3 mm (least favourable)."},
        {"q": "What are Neil's lateral throat form and Wright's tongue position Class I?", "a": "Neil Class I: deep retromylohyoid space exerting heavy pressure on finger during tongue protrusion. Wright Class I: tongue lies on floor with tip forwards slightly below lower incisal edges (best lingual seal)."}
    ],
    "cd_ch02_radiographic_treatment_planning_pdi": [
        {"q": "State the Wical and Swoope method for estimating original alveolar crest height.", "a": "Original crest height = 3 x the distance from the inferior border of the mandible to the inferior margin of the mental foramen."},
        {"q": "What are the mandibular vertical bone height cutoffs in the ACP PDI?", "a": "Class I: >= 21 mm; Class II: 16-20 mm; Class III: 11-15 mm; Class IV: <= 10 mm (measured at least vertical height)."},
        {"q": "List the 5 steps of mouth preparation in order.", "a": "1. Elimination of infection, 2. Elimination of pathology, 3. Conditioning of tissues, 4. Nutritional counselling, 5. Preprosthetic surgery."},
        {"q": "Quote Zarb and Bolender's definition of treatment planning.", "a": "The process of matching possible treatment options with patient needs and systematically arranging the treatment in order of priority but in keeping with a logical or technically necessary sequence."}
    ],
    "chap_rapid_revision_cheat_sheet": [
        {"q": "What is the normal thickness of House Class 1 oral mucosa?", "a": "Approximately 1 mm (uniform density, firm, ideal cushion)."},
        {"q": "Which two frena most commonly require surgical repositioning?", "a": "Maxillary labial frenum and mandibular lingual frenum."},
        {"q": "What does rapid severe wear of artificial teeth on an existing denture indicate?", "a": "Bruxism."}
    ],
    "cd_ch03_denture_stomatitis": [
        {"q": "Newton's three types?", "a": "1 pin-point hyperaemia, 2 diffuse erythema, 3 granular."},
        {"q": "Which type is due to trauma?", "a": "Type 1. Types 2 and 3: denture plaque."},
        {"q": "How is Candida confirmed?", "a": "Mycelia or pseudohyphae in a smear, or more than 50 colonies."},
        {"q": "Overnight soak?", "a": "0.2-2% chlorhexidine or dilute hypochlorite; no hypochlorite on metal."},
        {"q": "Four local antifungals?", "a": "Nystatin, amphotericin B, miconazole, clotrimazole."},
        {"q": "Duration of antifungal treatment?", "a": "4 weeks."},
        {"q": "Dentures and lozenges?", "a": "TPR: remove them. TP2: retain them."},
        {"q": "Where do angular cheilitis fissures stop?", "a": "At the mucocutaneous junction."}
    ],
    "cd_ch03_hyperplasia_flabby_ulcer_cancer": [
        {"q": "Synonyms of epulis fissuratum?", "a": "Denture irritation hyperplasia, inflammatory fibrous hyperplasia, denture injury tumour, denture epulis."},
        {"q": "Leaf-like denture fibroma?", "a": "Fibroepithelial polyp on the palate; lifts with a probe."},
        {"q": "Usual site of a flabby ridge?", "a": "Anterior maxilla opposing natural lower anterior teeth."},
        {"q": "When is a flabby ridge preserved?", "a": "Severe resorption: removal would eliminate the vestibule."},
        {"q": "Who described combination syndrome?", "a": "Kelly, 1972."},
        {"q": "Five features of combination syndrome?", "a": "Anterior maxillary bone loss, large tuberosities, palatal papillary hyperplasia, extruded lower anteriors, bone loss under the lower bases."},
        {"q": "When do sore spots appear?", "a": "1-2 days after new dentures."},
        {"q": "Ulcer not healing after correction?", "a": "Check for malignancy."}
    ],
    "cd_ch03_burning_mouth_functional_indirect": [
        {"q": "Duration in the definition of BMS?", "a": "At least 4-6 months."},
        {"q": "Mucosa in BMS?", "a": "Clinically healthy."},
        {"q": "Most common systemic factor?", "a": "Menopause."},
        {"q": "Daily pattern of the pain?", "a": "Begins in the morning and increases through the day."},
        {"q": "Areas that trigger gagging?", "a": "Soft palate, posterior tongue, fauces."},
        {"q": "Remedy for temporary speech change?", "a": "Reading aloud with the dentures."},
        {"q": "Chewing strokes needed?", "a": "Seven times more than with natural teeth."},
        {"q": "Muscles with disuse atrophy (TP2)?", "a": "Masseter and medial pterygoid."}
    ],
    "cd_ch03_mouth_preparation_soft_tissue": [
        {"q": "Define preprosthetic surgery (GPT8).", "a": "Surgical procedures designed to facilitate the fabrication of a prosthesis or to improve the prognosis of prosthodontic care."},
        {"q": "Five steps of mouth preparation?", "a": "Infection, pathology, conditioning, nutrition, preprosthetic surgery."},
        {"q": "Rest from old dentures?", "a": "At least 48 hours."},
        {"q": "Root that may stay?", "a": "Deep, asymptomatic, large defect if removed; review regularly."},
        {"q": "Effect of a deep labial notch?", "a": "Loss of border seal and midline fracture."},
        {"q": "Tongue-tie test?", "a": "Tongue to the upper lip; if the denture lifts, do a frenectomy."},
        {"q": "Frenum that rarely needs surgery?", "a": "Buccal."},
        {"q": "Large papillary hyperplasia (TP2)?", "a": "Split thickness supraperiosteal excision."}
    ],
    "cd_ch03_bony_surgery_ridge_enlargement": [
        {"q": "Bilateral undercuts?", "a": "Correct at least one side."},
        {"q": "Precaution before tuberosity reduction?", "a": "Radiograph: the maxillary sinus may extend into it."},
        {"q": "Meyer's three ridges?", "a": "Saw-tooth, razor-like, discrete spiny projections."},
        {"q": "Indications to remove a maxillary torus?", "a": "Speech, posterior palatal seal, fulcrum effect, food-trapping undercut."},
        {"q": "Mandibular tori?", "a": "Remove all."},
        {"q": "Three methods of vestibuloplasty?", "a": "Mucosal advancement, secondary epithelialization, epithelial graft."},
        {"q": "Relapse in secondary epithelialization?", "a": "50%; overcorrect."},
        {"q": "Most successful vestibuloplasty?", "a": "Epithelial graft."}
    ],
    "cd_ch04_principles_objectives_classifications": [
        {"q": "State average maxillary vs mandibular denture-bearing areas.", "a": "Maxilla ~24 cm2; Mandible ~14 cm2."},
        {"q": "Write Stephan's / Stefan's formula.", "a": "TPR: F = (4.7 k r^4 / h^3) x v (r = radius). TP2: F = ((3/2 x 3.14 K r^4) / H^3) x v (r = area)."},
        {"q": "Why is interfacial surface tension mainly active in the maxillary denture?", "a": "Requires a liquid-air interface; mandibular denture borders stay immersed in saliva."},
        {"q": "Name proponents of mucostatic, mucocompressive, and selective pressure theories.", "a": "Mucostatic: Richardson / Henry Page; Mucocompressive: Carole Jones (TP2); Selective pressure: Boucher (TP2)."},
        {"q": "Quote Muller De Van's (1952) dictum.", "a": "The preservation of that which remains is of utmost importance and not the meticulous replacement of that which has been lost."}
    ],
    "cd_ch04_maxillary_landmarks_pps": [
        {"q": "How are AVL and PVL located clinically?", "a": "AVL (Cupid's bow): Valsalva / vigorous short 'ah'. PVL (tensor veli palatini aponeurosis): normal unexaggerated 'ah'."},
        {"q": "Give the functional cast scraping depths for PPS.", "a": "1-1.5 mm deepest (1/3 anterior to PVL each side); 0.5-1 mm midpalatine raphe; taper to hamular notch & AVL/PVL."},
        {"q": "State the fovea palatinae rule for thick ropy saliva.", "a": "Leave fovea uncovered in thick ropy saliva so hydrostatic mucous pressure does not displace denture (TP2)."},
        {"q": "What is the head angle and setting time for fluid wax PPS?", "a": "Frankfort horizontal 30 deg below horizontal; 4-6 min (glossy = contact, dull = void)."},
        {"q": "What pressure/time are used to add PPS to an existing denture?", "a": "Pressure pot 20 min at 30 psi; soak in water 24-36 h to remove free monomer."}
    ],
    "cd_ch04_mandibular_landmarks": [
        {"q": "List the four boundaries of the buccal shelf area.", "a": "Medial: crest of ridge; Lateral: external oblique ridge; Anterior: buccal frenum; Distal: retromolar pad."},
        {"q": "How much of the retromolar pad should the denture cover?", "a": "One-half to two-thirds (TP2 p77)."},
        {"q": "What creates the masseteric notch?", "a": "Contracting anterior masseter fibres pushing inward against buccinator."},
        {"q": "What is the thickness of the middle lingual flange on a flat ridge?", "a": "4-5 mm (TPR p213)."},
        {"q": "Which muscles attach to superior and inferior genial tubercles?", "a": "Superior: genioglossus; Inferior: geniohyoid (TP2 p79)."}
    ],
    "cd_ch04_preliminary_impressions_primary_cast": [
        {"q": "Give Lamme's 3 reasons for making the mandibular impression first.", "a": "1. Less gagging anxiety; 2. Cumulative reflex salivation pools below; 3. Upper fragments fall onto lower ridge."},
        {"q": "Give stock tray clearance for alginate vs impression compound.", "a": "Alginate: 2-3 mm; Compound: 5-6 mm (general tray 5 mm larger than ridge)."},
        {"q": "State operator position & chair height for maxilla vs mandible.", "a": "Maxilla: right rear, mouth at elbow. Mandible: right front, mouth at shoulder."},
        {"q": "Pouring window for alginate, compound, and addition silicone?", "a": "Alginate: immediately; Compound: 30 min (TP2) / 1 h (TPR); Addition silicone: up to 1 week."},
        {"q": "Primary cast dimensions?", "a": "Base 10-15 mm; width 5-6 mm beyond impression; land area 2-3 mm at 45 deg; sulcus 2 mm below land."}
    ],
    "cd_ch04_special_tray_prep_tp2_ch06": [
        {"q": "Composition and mechanism of Cold Mould Seal?", "a": "2% sodium alginate + glycerin + alcohol + Na-phosphate + preservatives; reacts with Ca2+ to form insoluble calcium alginate."},
        {"q": "Shellac percentage composition?", "a": "90.9% resin, 4% wax, 2.8% glutin, 1.8% moisture, 0.5% colour."},
        {"q": "Acrylic P:L ratio & 6 polymerization stages?", "a": "3:1 by vol. Wet sandy, early stringy, late stringy (start), dough (workable), rubbery (never touch), stiff."},
        {"q": "Special tray handle dimensions & authors?", "a": "3-4 x 8 x 8 mm parallel to long axis of teeth. Dresen = 1 anterior; Merkerly = 3 (1 ant + 2 post)."},
        {"q": "Storage for acrylic vs shellac special trays?", "a": "Acrylic: in water; Shellac: cool dry place."}
    ],
    "cd_ch04_custom_trays": [
        {"q": "Name the three types of custom tray and their indications.", "a": "With spacer: ideal ridge. With relief (close fitting): papilla on crest, tender midpalatine suture, sharp mandibular crest. With window: flabby displaceable tissue."},
        {"q": "Spacer and stop dimensions?", "a": "Spacer 2 mm thick, 2 mm short of the tray, stops at AVL (maxilla), off the retromolar pad (mandible); four 2 mm square stops, 2 canine + 2 molar on the crest."},
        {"q": "Maxillary custom tray distal outline?", "a": "Line joining the hamular notches, 2 mm posterior to the fovea palatine; frena notched 1 mm."},
        {"q": "Why wait 24 h before using a self-cure tray?", "a": "Autopolymerizing resin changes dimension for 24 h after fabrication."},
        {"q": "Tray handle dimensions and number?", "a": "8 mm high, 8 mm wide, 4 mm thick; maxilla 1 midline handle, mandible 3 (1 anterior + 2 auxiliary molar)."}
    ],
    "cd_ch04_border_moulding": [
        {"q": "Main purpose of border moulding?", "a": "To create a peripheral seal (synonym: peripheral tracing)."},
        {"q": "Greenstick sectional sequence?", "a": "Soften - place - temper (about 50 deg C) - form - insert - mould - remove - chill - trim."},
        {"q": "Material of choice for single-step border moulding?", "a": "Putty or heavy body elastomers (TPR); polyether (TP2). Greenstick cannot be used."},
        {"q": "How is the masseteric notch recorded?", "a": "Patient closes against resistance / while the dentist presses the tray down; masseter acts on buccinator."},
        {"q": "Muscles of the retromylohyoid curtain?", "a": "Superior constrictor (protrude tongue) and medial pterygoid (close forcefully against resistance)."}
    ],
    "cd_ch04_final_impressions": [
        {"q": "Three methods of final impression?", "a": "Custom trays, stock trays, record bases with occlusal rims."},
        {"q": "Tray preparation after border moulding?", "a": "Remove spacer; cut back 0.5-1 mm inner, outer, top; keep PPS material; drill escape holes."},
        {"q": "Final material for relief, spacer and window trays?", "a": "Relief: ZOE. Spacer: medium/regular or monophase elastomer. Window: impression plaster + ZOE, or light + medium body."},
        {"q": "Name four fluid waxes and proponents.", "a": "Iowa (Smith), Korecta no. 4 (Applegate), Adaptol (Kaye), H-L physiologic paste (Harkins)."},
        {"q": "How is a final impression disinfected?", "a": "Iodophor or 2% glutaraldehyde for 10 min."}
    ],
    "cd_ch04_definitive_cast_indexing": [
        {"q": "Beading and boxing dimensions?", "a": "Beading 4 mm wide, 3-4 mm below border; boxing 10-15 mm (TPR) / at least 13 mm (TP2) above highest point."},
        {"q": "Why pumice in plaster boxing?", "a": "1:1 plaster:pumice; pumice weakens the set plaster so the cast separates easily."},
        {"q": "Purposes of indexing?", "a": "Verify jaw relations (split cast); check processing errors and refine occlusion (remounting)."},
        {"q": "Groove vs notch indexing?", "a": "Groove: 2 perpendicular V grooves 5 mm deep, survive trimming. Notch: 3 V/C corner notches, lost on trimming, useful for deep sulci."},
        {"q": "Split remounting plate advantages and disadvantages?", "a": "Precise fit, rapid remount; expensive and more time to attach."}
    ],
    "cd_ch05_record_bases": [
        {"q": "Define record base (GPT8).", "a": "An interim denture base used to support the occlusal/record rim material for recording maxillomandibular records."},
        {"q": "Temporary vs permanent record base materials?", "a": "Temporary: autopolymerizing, light-cure and thermoplastic resin, shellac, baseplate wax, stabilized bases. Permanent: heat-cure acrylic, fluid resin, metal."},
        {"q": "Stone-mould method: who and key numbers?", "a": "Assadzadik and Yarmond (1975); box at least 15 mm; pressure pot 20 min at 20 psi."},
        {"q": "Wax-confined method: who and advantages?", "a": "LaVere and Freda (1974); acrylic inside for accuracy and rigidity, wax outside for attachment of the wax rim."},
        {"q": "Stabilizing materials and their drawbacks?", "a": "ZOE: thick, needs undercut blockout. Elastomer: expensive, thick. Autopolymerizing resin: warps the base."}
    ],
    "cd_ch05_occlusal_rims": [
        {"q": "Maxillary rim heights?", "a": "22 mm anteriorly from the labial flange, 18 mm posteriorly from the buccal flange (TPR)."},
        {"q": "Rim widths?", "a": "4-6 mm anterior, 8-10 mm posterior (TPR); TP2 8-12 mm posterior."},
        {"q": "Mandibular rim height?", "a": "18 mm anteriorly from the deepest point of the labial flange; posteriorly up to the retromolar pad (TP2: two-thirds of its height)."},
        {"q": "Effect of an under-extended maxillary rim?", "a": "Deep nasolabial sulcus, flat philtrum, obtuse nasolabial angle, drooping commissures."},
        {"q": "How are the cuspid lines marked?", "a": "No. 7 wax spatula at the mouth corners (distal of canine); inner canthus through the ala (canine cusp tip)."}
    ],
    "cd_ch06_tmj_mandibular_movements": [
        {"q": "Where do rotation and translation occur in the TMJ?", "a": "Rotation: lower compartment (condyle-disc). Translation: upper compartment (disc-fossa)."},
        {"q": "Determinants of mandibular movement?", "a": "Condylar path (posterior, unalterable), tooth contact and anterior guidance (anterior, alterable), neuromuscular system."},
        {"q": "How much opening is pure rotation?", "a": "About 12 mm (TPR); 10-13 deg rotation, 20-25 mm incisal opening (TP2)."},
        {"q": "Christensen's phenomenon?", "a": "Space between opposing occlusal surfaces in protrusion; abolished by balanced occlusion in dentures."},
        {"q": "Bennett angle and Hanau formula?", "a": "Angle of nonworking condyle path with sagittal plane; L = H/8 + 12; TPR 2-44 deg (mean 16); TP2 7.5-12.8 deg."}
    ],
    "cd_ch06_border_functional_movements": [
        {"q": "Define border movement.", "a": "Mandibular movement at the limits dictated by anatomic structures, as viewed in a given plane (GPT8)."},
        {"q": "Who described the envelope of motion?", "a": "Posselt (1952, TP2)."},
        {"q": "TP2 names of border tracings?", "a": "Beak (sagittal), diamond (horizontal), shield (coronal)."},
        {"q": "Murphy's six phases?", "a": "Preparatory, food contact, crushing, tooth contact, grinding, centric occlusion."},
        {"q": "Shape and rate of the chewing cycle?", "a": "Tear drop; 1-2 strokes per second."}
    ],
    "cd_ch06_orientation_facebow": [
        {"q": "Classify jaw relations.", "a": "Orientation; vertical (rest, occlusion); horizontal (centric, eccentric: protrusive, lateral)."},
        {"q": "Arbitrary facebow condylar point?", "a": "13 mm anterior to the tragus (TPR) / auditory meatus (TP2) on the canthotragal line; within 5 mm of the true axis."},
        {"q": "Parts of a facebow?", "a": "U-frame, condylar rods, bite fork, locking devices, orbital pointer."},
        {"q": "Articulator zero settings before mounting?", "a": "Horizontal condylar inclination 40 deg, Bennett angle 20 deg, incisal pin at zero."},
        {"q": "Indications of facebow in complete dentures?", "a": "Balanced occlusion desired; vertical dimension subject to change."}
    ],
    "cd_ch06_vertical_relation": [
        {"q": "Freeway space value?", "a": "1-10 mm in dentulous, average 2-4 mm; VDO = VDR - 2-4 mm."},
        {"q": "Willis guide?", "a": "Pupil to rima oris equals anterior nasal spine to lower border of the mandible at rest."},
        {"q": "Closest speaking space?", "a": "Pound: 1-2 mm between incisal edges on 's'; Silverman's speaking centric."},
        {"q": "Power point?", "a": "Boos (1940): maximum biting force on a bimeter; VDO = that position - 2 mm."},
        {"q": "Signs of decreased VD?", "a": "Inefficient chewing, cheek biting (TPR), TMJ pain, nose near chin, older look, angular cheilitis."}
    ],
    "cd_ch06_centric_relation_records": [
        {"q": "CR vs CO?", "a": "CR bone-to-bone, independent of teeth; CO tooth-to-tooth when the mandible is in CR; must coincide in dentures."},
        {"q": "Dawson's bimanual palpation?", "a": "Behind patient; fingers lift the lower border, thumbs press down on the symphysis as the patient closes."},
        {"q": "Requirements of a CR record?", "a": "Correct horizontal relation, equalized vertical pressure, undistorted till mounting."},
        {"q": "Nick vs notch?", "a": "Notch (molar, full width) stops anteroposterior movement; nick (premolar, partial width) stops lateral movement."},
        {"q": "Interocclusal check record indications?", "a": "Abnormally related jaws, flabby tissue, large tongue, uncontrolled mandibular movements."}
    ],
    "cd_ch06_graphic_eccentric_records": [
        {"q": "Gothic arch tracing: who?", "a": "Proposed by Hesse (1897), popularized by Gysi (1910); apex = CR."},
        {"q": "Functions of the central bearing device?", "a": "Maintains VD, equalizes pressure, lets the condyles dictate movement."},
        {"q": "Double arrow point means?", "a": "Habitual and retruded CR with VD altered during tracing."},
        {"q": "Intraoral vs extraoral tracer examples?", "a": "Coble (intraoral), Hight (extraoral)."},
        {"q": "Protrusive and lateral records?", "a": "Protrusive at 5-6 mm sets horizontal condylar inclination; two lateral records set the opposite side; L = H/8 + 12."}
    ],
    "cd_ch07_articulators_classification": [
        {"q": "Define articulator (GPT8).", "a": "A mechanical device which represents the temporomandibular joints and the jaw members to which maxillary and mandibular casts may be attached to simulate jaw movements."},
        {"q": "Michigan 1972 classes in one line each?", "a": "I simple holder; II eccentric motion, no facebow; III facebow, part of condylar motion; IV full three-dimensional dynamic registration."},
        {"q": "Arcon: meaning, author, year?", "a": "Articulator plus condyle; Bergstrom, 1950; condylar element on the lower member."},
        {"q": "Three theories used in articulator design?", "a": "Bonwill: 4 inch equilateral triangle. Monson: 8 inch diameter sphere, centre at the glabella. Hall: cone, 45 deg."},
        {"q": "Three limitations of articulators?", "a": "Tooling errors, fatigue and wear; cannot duplicate condylar movement exactly; cannot compensate for wrong records."}
    ],
    "cd_ch07_mounting_programming": [
        {"q": "Mean value articulator dimensions?", "a": "Condylar shafts 110 mm apart, slots 30 deg, incisal table 5 deg on all sides."},
        {"q": "Zeroing values?", "a": "TPR (Dentatus): HCI 40, LCI 20 deg. TP2 (Hanau Wide Vue): condylar track 30, Bennett 30 deg. Incisal table zero."},
        {"q": "How is HCI set?", "a": "Seat the protrusive record: loosen the locknuts and move the upper member until rims seat, pin touches the table and stylus meets the protrusive point; read the angle."},
        {"q": "Right lateral record sets which side?", "a": "The left condylar guidance, and vice versa."},
        {"q": "When is incisal guidance set?", "a": "After the anterior try-in: protrusive (edge to edge incisors), then lateral wings (edge to edge canines)."}
    ],
    "cd_ch08_denture_occlusion_requirements": [
        {"q": "Chewing centre in natural teeth and dentures?", "a": "Natural: second molar. Dentures: second premolar and first molar."},
        {"q": "Minimum contacts for stability?", "a": "Three: one anterior and two posterior (tripod)."},
        {"q": "Neutrocentric concept?", "a": "Flat occlusal plane parallel to the residual ridge, without anteroposterior or buccolingual inclines."},
        {"q": "Three occlusal units?", "a": "Incisal (four incisors), working and balancing (canine and posteriors of each side)."},
        {"q": "Sears on tilted surfaces?", "a": "Vertical force on a tilted occlusal surface or tissue support produces a nonvertical force on the denture."}
    ],
    "cd_ch08_balanced_occlusion_concepts": [
        {"q": "Define balanced occlusion (GPT8).", "a": "The bilateral, simultaneous, anterior and posterior occlusal contact of teeth in centric and eccentric positions."},
        {"q": "Enter bolus, exit balance: who?", "a": "Sheppard."},
        {"q": "Brewer's figures?", "a": "10 minutes of chewing contact against 4 hours of total contact in other functions per day."},
        {"q": "Hanau, Levin, Trapozzano: how many factors?", "a": "Nine then five (quint); four (quad); three (triad)."},
        {"q": "French's upper tooth inclinations?", "a": "First premolar 5 deg, second premolar 10 deg, molars 15 deg."},
        {"q": "Boucher on the plane of occlusion?", "a": "Orient it exactly as it was when natural teeth were present."}
    ],
    "cd_ch08_factors_balanced_occlusion": [
        {"q": "Thielman's formula?", "a": "Balanced occlusion = (condylar x incisal guidance) / (occlusal plane x cuspal inclination x compensating curve)."},
        {"q": "Only factor from the patient?", "a": "Condylar guidance."},
        {"q": "Rule for incisal guidance?", "a": "As flat as aesthetics and phonetics allow; never greater than the condylar guidance."},
        {"q": "Which curve gives protrusive balance?", "a": "Anteroposterior curve (curve of Spee, 1890)."},
        {"q": "Wilson's curve in the two books?", "a": "TPR: convex downwards, for molars. TP2: convex upwards, same as anti-Monson."},
        {"q": "Pleasure curve?", "a": "Reverse curve for premolars and first molar, Monson's curve for the second molar; for nonanatomic teeth."}
    ],
    "cd_ch08_monoplane_lingualized": [
        {"q": "Overjet and overbite in monoplane?", "a": "2 mm overjet, no overbite."},
        {"q": "Indications for monoplane?", "a": "Inaccurate centric records (muscle incoordination), skeletal malocclusion, severe ridge resorption."},
        {"q": "Teeth in lingualized occlusion?", "a": "Upper anatomic, lower nonanatomic; only the upper palatal cusps contact."},
        {"q": "MC versus CC mould?", "a": "MC for accurate centric position, taller cusps; CC for variable centric position."},
        {"q": "Upper second molar in the Jones scheme?", "a": "2 mm above the occlusal plane, out of occlusion."}
    ],
    "cd_ch09_anterior_teeth_size": [
        {"q": "Width and length of the maxillary central incisor?", "a": "Width = bizygomatic width / 16. Length = face length / 16."},
        {"q": "Combined width of the upper anterior teeth?", "a": "Bizygomatic width / 3.3 (TPR) or / 3.36 (TP2)."},
        {"q": "Lip exposure at rest?", "a": "Young female 3 mm; young male 2 mm; middle aged 1-1.5 mm; elderly 0-2 mm above the lip line."},
        {"q": "Lower anterior teeth in Class II and III?", "a": "Smaller in Class II; larger in Class III."},
        {"q": "Best pre-extraction record for size?", "a": "Preserved extracted teeth (TP2)."},
        {"q": "Neutral zone?", "a": "Zone of balance between the buccal and lingual musculature."}
    ],
    "cd_ch09_anterior_teeth_form_colour": [
        {"q": "SPA?", "a": "Sex, personality, age: dentogenic concept of Frush and Fisher, 1957."},
        {"q": "Leon Williams' facial forms?", "a": "Square, square tapering, tapering, ovoid."},
        {"q": "Dimensions of colour?", "a": "Hue, value, chroma (Munsell); translucency is the fourth."},
        {"q": "Three positions of the shade tab?", "a": "Side of the nose; under the lip with the incisal edge exposed; under the lip with only the cervical end covered, mouth open."},
        {"q": "Squint test?", "a": "Eyes half closed; the shade that fades first is in harmony with the face."}
    ],
    "cd_ch09_posterior_teeth": [
        {"q": "Mesiodistal space for posterior teeth?", "a": "Distal of the mandibular canine to the beginning of the ascending area."},
        {"q": "Why not on the slope or pad?", "a": "Slope: lower denture slides forward. Retromolar pad: denture tips."},
        {"q": "Cusp angles?", "a": "Anatomic 33 deg; Pilkington-Turner 30; semi-anatomic 20 or 10; nonanatomic 0."},
        {"q": "Indications for nonanatomic teeth?", "a": "Bruxism, poor ridges, Class II or III jaws, uncoordinated neuromuscular control."},
        {"q": "Factors controlling form (TP2)?", "a": "Condylar inclination, ridge height, age, ridge relationship, Hanau's quint."}
    ],
    "cd_ch09_tooth_materials_forms": [
        {"q": "Define diatoric.", "a": "A channel placed in denture teeth to serve as a mechanical means of retaining the teeth in a chemically dissimilar denture base material (GPT8)."},
        {"q": "Bond of resin and porcelain teeth?", "a": "Resin: chemical. Porcelain: pins (anterior) and diatorics (posterior)."},
        {"q": "First 33 deg anatomic teeth?", "a": "Trubyte, Gysi, 1914."},
        {"q": "Channel tooth?", "a": "Sears, 1927: upper mesiodistal channel, lower single ridge of half width."},
        {"q": "VO teeth?", "a": "Vitallium Occlusal, Hardy, 1946: zigzag vitallium ribbon on the occlusal surface."},
        {"q": "Shear-cusp teeth?", "a": "Myerson, 1951: first cross-linked acrylic nonanatomic teeth, 30% more wear resistant."}
    ],
    "cd_ch10_arrangement_guidelines": [
        {"q": "Five factors guiding arrangement?", "a": "Anatomical landmarks, dentogenic concept, ridge relation, balanced occlusion, neutral zone."},
        {"q": "Pound line?", "a": "Lingual border of the retromolar pad to the mesial angle of the canine."},
        {"q": "Papilla to central incisor?", "a": "8-10 mm from the middle of the papilla to the labial surface."},
        {"q": "Rugae to canine?", "a": "10.5 mm from the lateral aspect of the first large pair."},
        {"q": "Height of the occlusal plane posteriorly?", "a": "Upper two-third of the retromolar pad (TPR); junction of the upper and middle thirds (TP2)."},
        {"q": "Soft and hard lateral?", "a": "Soft: mesiolabial rotation, looks narrower. Hard: mesiolingual rotation, looks wider."}
    ],
    "cd_ch10_individual_teeth_class1": [
        {"q": "Labial slope of the maxillary central and lateral?", "a": "15 degrees and 20 degrees."},
        {"q": "Which maxillary teeth do not touch the plane?", "a": "Lateral incisor and second molar."},
        {"q": "Cusp of the maxillary first molar on the plane?", "a": "Mesiopalatal."},
        {"q": "Height of the mandibular anterior teeth?", "a": "2 mm above the occlusal plane."},
        {"q": "Molar key?", "a": "Maxillary mesiobuccal cusp in the mandibular buccal groove, first molars."},
        {"q": "Last mandibular posterior tooth set?", "a": "First premolar (TPR)."}
    ],
    "cd_ch10_class2_class3_balance": [
        {"q": "Class II overjet and overbite?", "a": "5-6 mm and 2 mm."},
        {"q": "Class III overjet and overbite?", "a": "0-1 mm, edge to edge."},
        {"q": "Premolar omitted?", "a": "Class II: one mandibular. Class III: one maxillary, trimmed or removed."},
        {"q": "Adjustable factors of balance?", "a": "Compensating curves and cusp inclination."},
        {"q": "Tilt for protrusive balance?", "a": "Maxillary mesial side down, mandibular distal side up."},
        {"q": "Balancing side contact?", "a": "Mandibular buccal with maxillary palatal cusps."}
    ],
    "cd_ch10_neutral_zone": [
        {"q": "Define neutral zone (GPT8).", "a": "The potential space between the lips and cheeks on one side and the tongue on the other; that area or position where the forces between the tongue and cheeks or lips are equal."},
        {"q": "Four indications?", "a": "Atrophic ridge, long edentulousness, enlarged tongue, abnormal anatomy."},
        {"q": "Muscles at the modiolus?", "a": "Orbicularis oris, buccinator, risorius, zygomaticus major, levator and depressor anguli oris."},
        {"q": "Material mostly used?", "a": "Low-fusing impression compound."},
        {"q": "Duration of functional movements?", "a": "10 minutes."},
        {"q": "Purpose of the index?", "a": "Preserves the recorded space while wax and teeth replace the compound."}
    ],
    "cd_ch10_waxup_characterization": [
        {"q": "Define waxing up (GPT, TP2).", "a": "The contouring of a pattern in wax generally applied to shaping in wax of the contours of a trial denture."},
        {"q": "Carver angles?", "a": "60 degrees anterior, 45 degrees posterior."},
        {"q": "Festooning?", "a": "Interdental depressions in the wax."},
        {"q": "Stippling tool?", "a": "Toothbrush."},
        {"q": "Palatal thickness?", "a": "2-2.5 mm."}
    ],
    "cd_ch11_tryin_individual": [
        {"q": "Define try-in (GPT8).", "a": "The process of placing a trial denture in the patient's mouth for evaluation."},
        {"q": "Define trial denture (GPT8).", "a": "A preliminary arrangement of denture teeth that has been prepared for placement into the patient's mouth to evaluate aesthetics and maxillomandibular relationships."},
        {"q": "Lifts at once when the tongue is raised?", "a": "Lack of tongue space. If it lifts later: lingual overextension."},
        {"q": "Stability test?", "a": "Press on one side in the premolar and molar region; a rise on the other side shows instability."},
        {"q": "Test for the posterior palatal seal?", "a": "Outward force on the palatal surface of the upper anterior teeth."},
        {"q": "Maxillary plane and parotid papilla?", "a": "1/4 inch below the papilla (TP2)."}
    ],
    "cd_ch11_tryin_both_dentures": [
        {"q": "Three signs of centric relation error?", "a": "Posterior space at first contact, sliding, shift of the lower midline."},
        {"q": "Vertical dimension wrong: what next?", "a": "Remove the posterior teeth, replace with wax rims, new record."},
        {"q": "Occlusal height compared with rest?", "a": "2-4 mm less (TP2)."},
        {"q": "Mylar strip and wax knife?", "a": "Strip compares the two sides; knife between the incisors reveals heavy molar contact."},
        {"q": "Teeth in f and v?", "a": "Upper incisal edges on the lower lip at the moist-dry junction, no posterior contact."},
        {"q": "Final mandatory step?", "a": "Patient's approval or consent to the appearance."}
    ],
    "cd_ch12_waxing_flasking": [
        {"q": "Define flasking (GPT8).", "a": "The process of investing the cast and a wax replica of the desired form in a flask preparatory to moulding the restorative material into the desired product."},
        {"q": "Carver angles?", "a": "60 degrees anterior, 45 degrees posterior."},
        {"q": "Parts of a flask?", "a": "Base, body (counter) and lid."},
        {"q": "What is cold mould seal?", "a": "2% sodium alginate; forms insoluble calcium alginate on gypsum."},
        {"q": "Why keep separator off the teeth?", "a": "It prevents bonding of the teeth with the denture base."},
        {"q": "Second pour level?", "a": "Up to the occlusal surfaces, which stay exposed."}
    ],
    "cd_ch12_dewaxing_packing_curing": [
        {"q": "Dewaxing time?", "a": "5 minutes in boiling water; soften, not melt."},
        {"q": "Polymer to monomer ratio?", "a": "3:1 by volume, 2:1 by weight."},
        {"q": "Packing stage?", "a": "Dough stage."},
        {"q": "What is trial closure?", "a": "Closing with cellophane, reopening and trimming the flash until none is seen."},
        {"q": "Boiling point of monomer?", "a": "100.8 degrees C."},
        {"q": "Two curing cycles (TPR)?", "a": "70 degrees C for 9 hours; 74 degrees C for 2 hours then 100 degrees C for 1 hour."},
        {"q": "Cooling?", "a": "30 minutes on the bench, then 15 minutes in cool tap water."}
    ],
    "cd_ch12_remounting_selective_grinding": [
        {"q": "Define remounting (GPT8).", "a": "Any method used to relate restorations to an articulator for analysis and/or to assist in development of a plan for occlusal equilibration or reshaping."},
        {"q": "Sign of raised vertical dimension?", "a": "The incisal pin does not touch the incisal table."},
        {"q": "BULL rule?", "a": "Grind buccal cusps of upper and lingual cusps of lower teeth."},
        {"q": "High pair of teeth in centric?", "a": "Deepen the fossa."},
        {"q": "Edge-to-edge in centric?", "a": "Lingual incline of the upper palatal cusp and buccal incline of the lower buccal cusp."},
        {"q": "Only lingual contact on the working side?", "a": "Grind the buccal incline of the lower lingual cusp."}
    ],
    "cd_ch12_finishing_polishing": [
        {"q": "Define finishing (GPT8).", "a": "The refinement of form prior to polishing."},
        {"q": "Define polishing (GPT8).", "a": "The act or process of making a denture or casting smooth and glossy."},
        {"q": "Shell blaster medium?", "a": "Crushed walnut shells under air pressure."},
        {"q": "Frenal relief bur?", "a": "Straight fissure bur."},
        {"q": "Uniform base thickness?", "a": "2-2.5 mm (TP2)."},
        {"q": "High shine?", "a": "Chamois wheel with gold rouge."}
    ],
    "cd_ch13_insertion_fit_function": [
        {"q": "PIP completely wiped off?", "a": "Pressure spot; trim."},
        {"q": "PIP with brush streaks?", "a": "No contact; other areas may have more pressure."},
        {"q": "PIP left without streaks?", "a": "Proper contact."},
        {"q": "Labial versus buccal frenal relief?", "a": "Labial: deep notch. Buccal: shallow notch (TP2)."},
        {"q": "Test for the posterior seal?", "a": "Press the anterior teeth perpendicular to the path of insertion."},
        {"q": "f sounds like v?", "a": "Upper teeth set too high (TP2)."},
        {"q": "Most important sounds in a complete denture?", "a": "Linguoalveolar; they depend on the base thickness (TP2)."}
    ],
    "cd_ch13_occlusal_correction_clinical_remount": [
        {"q": "Define remount cast (GPT8).", "a": "A cast formed on prosthesis for the purpose of mounting the prosthesis on an articulator."},
        {"q": "Five causes of occlusal discrepancy?", "a": "Record errors, mounting errors, tissue change, base differences, Realeff."},
        {"q": "Better than articulating paper?", "a": "Occlusal wax."},
        {"q": "Mounting of the upper remount cast?", "a": "Remounting jig or new facebow transfer."},
        {"q": "Mounting of the lower remount cast?", "a": "Interocclusal check record."},
        {"q": "When does TP2 correct the occlusion?", "a": "After 24 hours of continuous wear."}
    ],
    "cd_ch13_instructions_recall": [
        {"q": "Order of insertion and removal?", "a": "Upper in first; lower out first."},
        {"q": "Tongue position?", "a": "Forward, against the inside of the flange and the lower front teeth."},
        {"q": "Time to chew comfortably?", "a": "6-8 weeks."},
        {"q": "Home-made cleanser?", "a": "Sodium hypochlorite 15 cc, Calgon 4 cc, water 115 cc."},
        {"q": "Calculus on a denture?", "a": "Overnight soak in white vinegar."},
        {"q": "When is night wear allowed (TP2)?", "a": "Bruxism; upper complete denture opposing a lower partial denture, both worn."},
        {"q": "Recall in TPR?", "a": "1-3 days, 1 week, 3-4 months, then yearly."}
    ],
    "cd_ch13_denture_adhesives": [
        {"q": "Define denture adhesive (GPT8).", "a": "A material used to adhere a denture to the oral mucosa."},
        {"q": "Main present ingredient?", "a": "Short-acting and long-acting salts of polyvinyl methyl ether maleate."},
        {"q": "Karaya drawbacks?", "a": "Water soluble, short action, allergic potential."},
        {"q": "Contraindications?", "a": "Poorly made or ill-fitting dentures; allergy."},
        {"q": "Cream method?", "a": "Dry denture; 1 cm beads in the incisor, molar and midpalatal areas."},
        {"q": "Powder method?", "a": "Moist denture; thin even coat; shake off the excess."}
    ],
    "cd_ch14_loose_denture": [
        {"q": "Four groups of postinsertion complaints?", "a": "Looseness, discomfort, poor appearance, miscellaneous."},
        {"q": "Four causes of decreased retentive force?", "a": "Lack of seal, air beneath the impression surface, xerostomia, poor neuromuscular control."},
        {"q": "Posterior seal overextended?", "a": "Loose while talking."},
        {"q": "Posterior seal too shallow?", "a": "Loose while eating; air bubbles escape behind a wet denture."},
        {"q": "Unilateral undercut?", "a": "Rotational path of insertion."},
        {"q": "Xerostomia with some gland function?", "a": "Pilocarpine hydrochloride or sour candy."},
        {"q": "Wrong plane because of large tuberosities?", "a": "Remove the second molars."},
        {"q": "Old dentures out before impressions (TP2)?", "a": "At least 72 hours."}
    ],
    "cd_ch14_discomfort_other_complaints": [
        {"q": "Ulcer lingual to the lower anterior ridge?", "a": "Slide from CR to MIP; selective grinding."},
        {"q": "Ulcer labial to the lower ridge?", "a": "Insufficient incisal overjet; trim the labial aspect of the lower anterior teeth."},
        {"q": "Deep postdam?", "a": "Sore throat, difficulty in swallowing."},
        {"q": "What strikes a thick distobuccal flange?", "a": "The coronoid process."},
        {"q": "Tongue biting?", "a": "Teeth lingual to the lower ridge; remove the lingual cusps or reset."},
        {"q": "Limit of raised vertical dimension before a remake?", "a": "2 mm."},
        {"q": "Teeth touch on saying s?", "a": "Increased vertical dimension or excessive overbite."},
        {"q": "Drugs for gagging?", "a": "Atropine with a mild sedative during the initial period."}
    ],
    "cd_ch15_tissue_conditioners": [
        {"q": "Powder and liquid of a tissue conditioner?", "a": "Poly(ethylmethacrylate); aromatic ester with ethyl alcohol."},
        {"q": "How does it set?", "a": "Physical gelation without polymerization."},
        {"q": "Relief of the tissue surface?", "a": "1 mm; borders are kept as vertical stops."},
        {"q": "Time in centric?", "a": "5-7 minutes, then border moulding."},
        {"q": "How often is it renewed?", "a": "Every 3-4 days until the tissues recover."},
        {"q": "Changes it cannot treat?", "a": "Hyperplasia and hypertrophy."},
        {"q": "When does it harden?", "a": "Within 4 to 8 weeks, from loss of plasticizer (TP2)."}
    ],
    "cd_ch15_resilient_liners": [
        {"q": "Define resilient liners (Winkler).", "a": "They are elastomeric polymers used in the prevention of chronic soreness from dentures and preservation of supporting structures."},
        {"q": "Minimum thickness?", "a": "1.5-2 mm."},
        {"q": "Duration of use?", "a": "6 months to 5 years."},
        {"q": "Permanent liner material and example?", "a": "Silicone; Molloplast B."},
        {"q": "Average service of a denture?", "a": "7 years."}
    ],
    "cd_ch15_reline_rebase_principles": [
        {"q": "Define reline (GPT8).", "a": "The procedures used to resurface the tissue side of a removable dental prosthesis with new base material, thus producing an accurate adaptation to the denture foundation area."},
        {"q": "Define rebase (GPT8).", "a": "The laboratory process of replacing the entire denture base material on an existing prosthesis."},
        {"q": "Immediate denture: when to reline?", "a": "3 to 6 months after construction."},
        {"q": "Dentures out before the impression?", "a": "At least 2 or 3 days."},
        {"q": "Vertical dimension has changed: reline or rebase?", "a": "Rebase (TP2)."},
        {"q": "Usual movement of the upper denture after resorption?", "a": "Up and back (TP2)."},
        {"q": "Three faults that relining cannot correct?", "a": "Aesthetics, jaw relation, occlusal arrangement (TP2)."}
    ],
    "cd_ch15_reline_impression_techniques": [
        {"q": "Open-mouth technique: author?", "a": "Boucher, 1973."},
        {"q": "Purpose of tissue stops?", "a": "Maintain vertical dimension, occlusal plane and anterior tooth position."},
        {"q": "Closed-mouth: border not trimmed?", "a": "Posterior border of the maxillary denture."},
        {"q": "Spacing of palatal relief holes?", "a": "5-6 mm."},
        {"q": "Material of technique B?", "a": "Iowa wax, in two stages (TP2)."},
        {"q": "Functional method: author and material?", "a": "Winkler (TP2); tissue conditioner."},
        {"q": "When is the conditioner firm enough for the reline?", "a": "10-14 days (TP2)."}
    ],
    "cd_ch15_reline_laboratory": [
        {"q": "Define jig (GPT8).", "a": "A device used to maintain mechanically the correct positional relationship between a piece of work and a tool or between components during assembly or alteration."},
        {"q": "Three laboratory methods?", "a": "Flask, articulator, jig."},
        {"q": "Depth of the tooth index?", "a": "2 mm."},
        {"q": "Hooper's duplicator versus Jectron jig?", "a": "Three pillars versus two (TP2)."},
        {"q": "Base left in rebasing?", "a": "Teeth and about 2 mm of adjoining base."},
        {"q": "Cold cure reline in the jig?", "a": "Warm water, 15 psi, 30 minutes (TP2)."}
    ],
    "cd_ch15_denture_repair": [
        {"q": "Most common cause of denture fracture?", "a": "Accidental dropping."},
        {"q": "Tooth position that causes midline fracture?", "a": "Upper teeth set outside the ridge."},
        {"q": "Direction of the repair grooves?", "a": "Perpendicular to the fracture line."},
        {"q": "Why bevel outward?", "a": "To increase the bonding area."},
        {"q": "Curing of the repair?", "a": "30 minutes in a pressure container."},
        {"q": "Anterior versus posterior tooth replacement?", "a": "Plaster index versus articulated denture."},
        {"q": "Inclusions that concentrate stress?", "a": "Porosity, plaster dust, nylon filaments, metal meshes."}
    ],
    "cd_ch16_single_denture_occlusal_plane": [
        {"q": "Define a single complete denture.", "a": "A complete denture that occludes against some or all of the natural teeth, a fixed restoration, or a previously constructed removable partial denture or a complete denture."},
        {"q": "Primary consideration?", "a": "Preservation."},
        {"q": "Teeth retained the longest?", "a": "Mandibular canines, then mandibular incisors."},
        {"q": "Four methods of occlusal plane correction?", "a": "Swenson, Yurkstas, Bruce, Boucher."},
        {"q": "Yurkstas template?", "a": "U-shaped metal plate, slightly convex on the lower surface."},
        {"q": "Bruce technique in one line?", "a": "Acrylic template on the altered cast; grind the teeth until it seats."},
        {"q": "Why porcelain teeth in Boucher's technique?", "a": "They are hard and abrade the stone teeth."},
        {"q": "Inoperable cleft palate: which teeth are kept?", "a": "Maxillary teeth, as there is no peripheral seal (TP2)."}
    ],
    "cd_ch16_single_denture_teeth_balance": [
        {"q": "Best material to oppose natural teeth?", "a": "Gold occlusals."},
        {"q": "Amalgam stops: recommended by?", "a": "Winkler."},
        {"q": "IPN resin?", "a": "Unfilled, highly cross-linked, interpenetrating polymer network."},
        {"q": "First functional chew-in technique?", "a": "Stansbury, 1928."},
        {"q": "Vig's modification?", "a": "Acrylic resin fin instead of the compound rim (1964)."},
        {"q": "Two conditions for a chew-in?", "a": "Stable record bases and good neuromuscular control."},
        {"q": "Most commonly used balancing method?", "a": "Articulator equilibration."},
        {"q": "Teeth to oppose attrited natural teeth?", "a": "0 degree or cuspless (TP2)."},
        {"q": "Best treatment of a single edentulous mandible?", "a": "Osseointegrated implant-supported prosthesis."}
    ],
    "cd_ch16_combination_syndrome": [
        {"q": "Who described combination syndrome?", "a": "Kelly, 1972."},
        {"q": "Synonym?", "a": "Anterior hyperfunction syndrome."},
        {"q": "Five features?", "a": "Anterior maxillary bone loss, enlarged tuberosities, papillary hyperplasia, supraerupted lower anteriors, bone loss under the lower base."},
        {"q": "Who added six more?", "a": "Saunders et al., 1978."},
        {"q": "Fulcrum of rotation?", "a": "Cuspid-bicuspid region."},
        {"q": "Tilt of the occlusal plane?", "a": "Up anteriorly, down posteriorly."},
        {"q": "Sequence 2 is named after?", "a": "Craddock (TP2)."},
        {"q": "Extension of the lower base?", "a": "Up to the retromolar pad."},
        {"q": "Use of the anterior teeth?", "a": "Phonetics and aesthetics only."}
    ],
    "cd_ch17_immediate_principles": [
        {"q": "Define immediate denture (GPT8).", "a": "Any removable dental prosthesis fabricated for placement immediately following the removal of a natural tooth/teeth."},
        {"q": "Two types?", "a": "Conventional immediate and interim immediate."},
        {"q": "Which type is relined and which is replaced?", "a": "Conventional is relined; interim is replaced by a new denture."},
        {"q": "Wait after extraction without an immediate denture?", "a": "At least 6-8 weeks."},
        {"q": "Biggest disadvantage?", "a": "No anterior try-in."},
        {"q": "Why less pain and bleeding?", "a": "The denture acts as a splint or bandage."},
        {"q": "Four contraindications?", "a": "Poor general health, poor surgical risk, emotional disturbance, uncooperative patient."},
        {"q": "Which type costs more?", "a": "Interim: two dentures."}
    ],
    "cd_ch17_conventional_immediate_records": [
        {"q": "Healing before the impressions?", "a": "6-8 weeks after posterior extractions."},
        {"q": "Spacer in the single impression tray?", "a": "2 mm over the ridges, 4 mm over the teeth."},
        {"q": "Position of the stops?", "a": "One anterior, two posterior in the first molar area."},
        {"q": "Dual impression: materials?", "a": "ZOE or medium body elastomer, then irreversible hydrocolloid in a stock tray."},
        {"q": "What can be tried in?", "a": "Posterior teeth only."},
        {"q": "How is the original arrangement kept?", "a": "Alternate teeth are cut from the cast."},
        {"q": "Labial excavation?", "a": "1-2 mm; flush with the gingival margin lingually."},
        {"q": "Six steps of cast trimming by?", "a": "Jerbi, 1966."}
    ],
    "cd_ch17_immediate_insertion_care": [
        {"q": "How long is the denture kept in at first?", "a": "24 hours."},
        {"q": "Why?", "a": "Oedema prevents reinsertion for several days."},
        {"q": "Surgical guide: material?", "a": "Clear acrylic."},
        {"q": "Blanching under the guide means?", "a": "Pressure."},
        {"q": "Recall visits?", "a": "24 hours, 1 week, 1 month."},
        {"q": "Night wear?", "a": "For 1 week."},
        {"q": "Conditioner replaced?", "a": "Every week."},
        {"q": "Reline and complete healing?", "a": "6 months; 8-12 months."}
    ],
    "cd_ch17_interim_immediate_denture": [
        {"q": "Indication?", "a": "Periodontally involved teeth removable without surgical trauma."},
        {"q": "Two casts?", "a": "One with wax teeth for processing, one in stone for records."},
        {"q": "Wax is poured up to?", "a": "The gingival margin."},
        {"q": "Why remove the denture teeth from the mould?", "a": "So that all teeth have the same shade."},
        {"q": "Tooth resin?", "a": "Heat-cure in TPR; self-cure sprinkle-on in TP2."},
        {"q": "New dentures after?", "a": "4-6 months."},
        {"q": "Avoid at extraction (TP2)?", "a": "Open methods, suturing, alveoloplasty."}
    ],
    "rpd_ch18_definitions_types": [
        {"q": "Define RPD (GPT8).", "a": "Any prosthesis that replaces some teeth in a partially dentate arch and can be removed and replaced at will."},
        {"q": "Two basic types?", "a": "Acrylic and cast partial dentures."},
        {"q": "Gum stripper?", "a": "Acrylic partial denture: tissue supported, causes recession."},
        {"q": "Three temporary RPDs?", "a": "Interim, transitional, treatment."},
        {"q": "Denture to which teeth are added?", "a": "Transitional denture."},
        {"q": "Appliance or prosthesis: space maintainer?", "a": "Appliance."},
        {"q": "Cast versus model?", "a": "A cast is accurate; a model is for display."},
        {"q": "Support means?", "a": "Resistance to displacement towards the basal tissue."}
    ],
    "rpd_ch18_indications_contraindications": [
        {"q": "First choice when all factors are favourable?", "a": "Fixed partial denture."},
        {"q": "De Van's statement: year?", "a": "1952."},
        {"q": "Age limit for avoiding an FPD?", "a": "Under 17 years."},
        {"q": "Ante's law?", "a": "Pericemental area of the abutments must equal or exceed that of the teeth replaced."},
        {"q": "Vertical dimension is altered in?", "a": "Two or three increments."},
        {"q": "Why avoid an RPD in epilepsy?", "a": "Danger of swallowing it."},
        {"q": "Effect of a large tongue?", "a": "Pushes the denture away (TP2)."},
        {"q": "FPD weakness in stabilization?", "a": "Limited lateral stabilization."}
    ],
    "rpd_ch18_fabrication_steps": [
        {"q": "Number of steps in TPR?", "a": "15."},
        {"q": "Wait after preprosthetic surgery?", "a": "At least 6 weeks."},
        {"q": "Factors in the path of insertion?", "a": "Guide planes, undercuts, interferences, aesthetics."},
        {"q": "Material to duplicate the master cast?", "a": "Reversible hydrocolloid (agar)."},
        {"q": "Refractory cast material?", "a": "Investment material."},
        {"q": "Beading is for which arch?", "a": "Maxillary."},
        {"q": "Preferred casting method?", "a": "Induction casting."},
        {"q": "Tray for a functional impression?", "a": "Custom tray."}
    ],
    "rpd_ch18_component_parts_overview": [
        {"q": "Seven components?", "a": "Major and minor connector, rest, direct and indirect retainer, base, teeth."},
        {"q": "How many are cast in metal?", "a": "The first five."},
        {"q": "Largest component?", "a": "Major connector."},
        {"q": "Most critical component?", "a": "Direct retainer."},
        {"q": "Parts of a direct retainer (TPR)?", "a": "Rest, retentive arm, reciprocal arm."},
        {"q": "Types of minor connector?", "a": "Four."},
        {"q": "Indirect retainer is a must in?", "a": "Distal extension dentures."},
        {"q": "Purpose of a rest?", "a": "Sends load along the long axis of the abutment."}
    ],
    "rpd_ch19_sequelae_tooth_loss": [
        {"q": "How many sequelae does TPR list?", "a": "Ten."},
        {"q": "Commonest reason for seeking treatment?", "a": "Aesthetics."},
        {"q": "Sounds affected?", "a": "s, sh, f, v."},
        {"q": "Masticatory efficiency?", "a": "An index of food reduction."},
        {"q": "Which teeth affect chewing most?", "a": "Molars."},
        {"q": "Why does the mandible deviate?", "a": "To avoid deflective occlusal contacts."},
        {"q": "Signs of overloading?", "a": "Excessive wear and mobility."},
        {"q": "Combination syndrome: who and when?", "a": "Kelly, 1972."}
    ],
    "rpd_ch19_tipped_supraerupted_teeth": [
        {"q": "Class I supraeruption?", "a": "No treatment."},
        {"q": "Class II?", "a": "Enameloplasty."},
        {"q": "Class III?", "a": "Enamel penetrated; cast restoration."},
        {"q": "Class IV(E)?", "a": "Endodontic therapy; overdenture abutment."},
        {"q": "Class IV(O)?", "a": "Repositioning by surgery or surgical orthodontics."},
        {"q": "Usual tilt of molars?", "a": "Mesial."},
        {"q": "Upper versus lower molar tilt?", "a": "Upper buccal, lower lingual."},
        {"q": "Grinding for a moderate tilt?", "a": "5-10 degrees."}
    ],
    "rpd_ch20_need_kennedy": [
        {"q": "Kennedy: year?", "a": "1923."},
        {"q": "Class I?", "a": "Bilateral edentulous areas posterior to the remaining teeth."},
        {"q": "Class II?", "a": "Unilateral edentulous area posterior to the remaining teeth."},
        {"q": "Class III?", "a": "Unilateral, with teeth anterior and posterior."},
        {"q": "Class IV?", "a": "Single, bilateral, anterior to the remaining teeth."},
        {"q": "Most and least common?", "a": "Class I; Class IV."},
        {"q": "Four requirements?", "a": "Visualize, differentiate support, guide design, simple and accepted."},
        {"q": "Main demerit?", "a": "No assessment of the abutments."}
    ],
    "rpd_ch20_applegate_rules": [
        {"q": "Number of rules?", "a": "Eight."},
        {"q": "Rule 1?", "a": "Classify after extractions."},
        {"q": "Rule 5?", "a": "The most posterior area determines the class."},
        {"q": "Rule 7?", "a": "Count the spaces, not their extent."},
        {"q": "Rule 8?", "a": "No modifications in Class IV."},
        {"q": "Class V?", "a": "Anterior abutment unsuitable for support."},
        {"q": "Class VI?", "a": "Adjacent teeth give total support."},
        {"q": "Swenson Class I?", "a": "One free end, the reverse of Kennedy."}
    ],
    "rpd_ch20_support_based_systems": [
        {"q": "Bailyn: year and letters?", "a": "1928; A anterior, P posterior."},
        {"q": "Bailyn Class II?", "a": "Free-end saddle."},
        {"q": "Tooth limit: Bailyn and Neurohr?", "a": "Three; four."},
        {"q": "Neurohr Class III?", "a": "Complete dentures, tissue bearing."},
        {"q": "Godfrey Class B?", "a": "Anterior, mucosa-borne."},
        {"q": "Beckett: number of factors and groups?", "a": "Four factors, seven groups."},
        {"q": "Craddock Class II?", "a": "Force borne by soft tissue."},
        {"q": "Osborne and Lammie Class I?", "a": "Mucosa-borne."}
    ],
    "rpd_ch20_position_based_systems": [
        {"q": "First recognised system?", "a": "Cummer, 1920."},
        {"q": "Cummer's classes?", "a": "Diagonal, diametric, unilateral, multilateral."},
        {"q": "Mauk Class VI?", "a": "Irregular spaces."},
        {"q": "Friedman's C?", "a": "Cantilever, the free end."},
        {"q": "Skinner's number?", "a": "131,072."},
        {"q": "Skinner's commonest class?", "a": "Class III, about 72%."},
        {"q": "Austin and Lidge's number?", "a": "65,000."},
        {"q": "Wild Class II?", "a": "Shortening of the arch."}
    ],
    "rpd_ch20_acp_classification": [
        {"q": "Year?", "a": "2002."},
        {"q": "Four criteria?", "a": "Location and extent, abutments, occlusion, ridge."},
        {"q": "Bone heights?", "a": "21; 16-20; 11-15; 10 mm."},
        {"q": "Missing canine?", "a": "Class II."},
        {"q": "Sextants in Class III?", "a": "Three."},
        {"q": "Class with a change in vertical dimension?", "a": "Class IV."},
        {"q": "Maxilla in Class IV?", "a": "Type D."},
        {"q": "Maxillofacial defects?", "a": "Class IV."}
    ],
    "rpd_ch21_major_connector_design": [
        {"q": "First requirement of a major connector?", "a": "Rigidity."},
        {"q": "Clearance in the maxilla?", "a": "At least 6 mm."},
        {"q": "Clearance in the mandible?", "a": "At least 3 mm."},
        {"q": "Angle for crossing the gingival margin?", "a": "90 degrees."},
        {"q": "Beading size?", "a": "0.5 to 1 mm wide and deep."},
        {"q": "Where does beading fade out?", "a": "6 mm from the gingival margin."},
        {"q": "Is beading used in the mandible?", "a": "No, because relief is always given."},
        {"q": "Who gave five design steps, and when?", "a": "Blatterfein, 1953."},
        {"q": "How is the floor of the mouth raised for measuring?", "a": "Tongue touches the vermilion border of the upper lip."}
    ],
    "rpd_ch21_maxillary_major_connectors": [
        {"q": "Most versatile connector?", "a": "Palatal strap."},
        {"q": "Minimum strap width?", "a": "8 mm."},
        {"q": "Use of a palatal bar?", "a": "Interim denture or short Class III."},
        {"q": "Connector that flexes at its open end?", "a": "Horseshoe."},
        {"q": "Best rigidity and support?", "a": "Complete palate."},
        {"q": "Double bar is avoided when?", "a": "Weak periodontal support; high narrow vault."},
        {"q": "Horseshoe extension onto the palate?", "a": "6 to 8 mm."},
        {"q": "Many teeth lost with a torus?", "a": "Closed horseshoe."},
        {"q": "Posterior palatal seal in a complete palate connector?", "a": "Not used; bead instead."}
    ],
    "rpd_ch21_mandibular_major_connectors": [
        {"q": "Commonest mandibular connector?", "a": "Lingual bar."},
        {"q": "Space for a lingual bar?", "a": "8 mm: 5 mm bar and 3 mm clearance."},
        {"q": "Most rigid mandibular connector?", "a": "Lingual plate."},
        {"q": "Another name for the double lingual bar?", "a": "Kennedy's bar."},
        {"q": "Upper bar size?", "a": "2 to 3 mm high, 1 mm thick."},
        {"q": "Rest limit for a lingual plate?", "a": "Mesial fossa of the first premolar."},
        {"q": "Purpose of the step-back?", "a": "Hides metal at a diastema or recession."},
        {"q": "Last choice of connector?", "a": "Labial bar."},
        {"q": "Swing-lock is a modified what?", "a": "Labial bar."}
    ],
    "rpd_ch21_minor_connectors": [
        {"q": "Four types?", "a": "Clasp assembly, auxiliary rest, denture base, approach arm."},
        {"q": "Only one that is not rigid?", "a": "Approach arm of a bar clasp."},
        {"q": "Thickest part next to a space?", "a": "Lingual line angle."},
        {"q": "Length on a mandibular free-end ridge?", "a": "Two-thirds."},
        {"q": "Strongest attachment?", "a": "Latticework."},
        {"q": "Attachment that cannot be relined?", "a": "Bead, wire or nail head."},
        {"q": "Tissue stop size?", "a": "2 mm square (TPR)."},
        {"q": "Angle of the external finish line?", "a": "Less than 90 degrees."},
        {"q": "What forms the internal finish line?", "a": "Margin of the relief wax."}
    ],
    "rpd_ch21_rests_occlusal_rest": [
        {"q": "Primary function of a rest?", "a": "Support."},
        {"q": "Secondary rest gives?", "a": "Indirect retention."},
        {"q": "Outline of an occlusal seat?", "a": "Rounded triangle, base at the marginal ridge."},
        {"q": "Mesiodistal size?", "a": "One-third to one-half of the tooth."},
        {"q": "Buccolingual size?", "a": "One-half of the intercuspal width."},
        {"q": "Thickness at the marginal ridge?", "a": "1 to 1.5 mm."},
        {"q": "Angle with the minor connector?", "a": "Less than 90 degrees."},
        {"q": "Rest seat in amalgam?", "a": "Interim denture only."}
    ],
    "rpd_ch21_canine_lingual_incisal_rests": [
        {"q": "Order of preference of rests?", "a": "Occlusal, lingual, incisal."},
        {"q": "Usual tooth for a lingual rest?", "a": "Maxillary canine."},
        {"q": "Lingual seat size?", "a": "2.5 to 3 mm by 2 mm, 1.5 mm deep."},
        {"q": "Incisal seat size?", "a": "2.5 mm wide, 1.5 mm deep."},
        {"q": "Distance from the incisal angle?", "a": "1.5 to 2 mm."},
        {"q": "Incisal rest with a bar clasp?", "a": "Mesioincisal angle."},
        {"q": "Incisal rest without a clasp?", "a": "Distoincisal angle."},
        {"q": "Rests on incisors?", "a": "Several, never one."}
    ],
    "rpd_ch21_direct_retainers_clasp_assembly": [
        {"q": "Two groups of direct retainers?", "a": "Intracoronal and extracoronal."},
        {"q": "Principle of a clasp?", "a": "Resistance of metal to deformation."},
        {"q": "Cone theory: who and when?", "a": "Prothero, 1916."},
        {"q": "Who coined height of contour?", "a": "Kennedy."},
        {"q": "Suprabulge and infrabulge: who?", "a": "DeVan, 1955."},
        {"q": "Only flexible part of a cast clasp?", "a": "Retentive terminal."},
        {"q": "Four parts of a clasp assembly?", "a": "Rest, retentive arm, reciprocal arm, minor connector."},
        {"q": "Which arm touches the tooth first?", "a": "Reciprocal arm."},
        {"q": "Position of the reciprocal arm?", "a": "Junction of gingival and middle thirds, above the height of contour."}
    ],
    "rpd_ch21_clasp_requirements_retention": [
        {"q": "Six requirements of a clasp?", "a": "Retention, stability, support, reciprocation, encirclement, passivity."},
        {"q": "Undercut for chrome?", "a": "0.010 inch."},
        {"q": "Undercut for gold?", "a": "0.015 inch."},
        {"q": "Undercut for wrought wire?", "a": "0.020 inch."},
        {"q": "Flexure and length?", "a": "Proportional to the cube of the length."},
        {"q": "Taper of the arm?", "a": "Tip half as thick as the origin."},
        {"q": "Clasp with most stability?", "a": "Cast circumferential."},
        {"q": "Encirclement?", "a": "More than 180 degrees."},
        {"q": "Contacts of a bar clasp?", "a": "Retentive terminal, rest, reciprocal terminal."}
    ],
    "rpd_ch21_cast_circumferential_clasps": [
        {"q": "Other name of the cast circumferential clasp?", "a": "Akers' clasp."},
        {"q": "Clasp of choice in Class III?", "a": "Simple circlet."},
        {"q": "Distal extension, bar clasp not possible?", "a": "Reverse circlet."},
        {"q": "Joined at the ends of the reciprocal arms?", "a": "Multiple circlet."},
        {"q": "Joined at the body?", "a": "Embrasure clasp."},
        {"q": "Clasp for a tipped molar?", "a": "Ring clasp."},
        {"q": "Clasp whose rest is unsupported?", "a": "Back action clasp."},
        {"q": "Clasp that loops back?", "a": "Hairpin (fish hook)."},
        {"q": "Alloy for an onlay clasp?", "a": "Gold."}
    ],
    "rpd_ch21_combination_bar_clasps": [
        {"q": "Combination clasp?", "a": "Wrought retentive arm, cast reciprocal arm."},
        {"q": "Its undercut in a distal extension?", "a": "Mesiobuccal."},
        {"q": "Bar clasp undercut in a distal extension?", "a": "Distobuccal."},
        {"q": "Retention of a bar clasp?", "a": "Push type."},
        {"q": "Depth of undercut for a bar clasp?", "a": "0.01 inch, cervical third."},
        {"q": "Four bar clasps?", "a": "T, modified T, Y, I."},
        {"q": "Finger removed in a modified T?", "a": "Non-retentive, usually mesial."},
        {"q": "Who introduced the I-bar?", "a": "Kratochvil."},
        {"q": "Approach arm crosses the margin at?", "a": "90 degrees."}
    ],
    "rpd_ch21_intracoronal_retainers_attachments": [
        {"q": "Female part?", "a": "Matrix, in the tooth."},
        {"q": "Male part?", "a": "Patrix, on the denture."},
        {"q": "Developed by?", "a": "Dr Herman E.S. Chayes, 1906."},
        {"q": "Retention?", "a": "Friction."},
        {"q": "Three contraindications?", "a": "Large pulp, short teeth, distal extension."},
        {"q": "What does a distal extension need?", "a": "A stress-breaker."},
        {"q": "Bar attachments?", "a": "Dolder, Hader."},
        {"q": "Stud attachments?", "a": "Gerber, Dalla Bona, Rotherman."},
        {"q": "Nylon male post?", "a": "Zest anchor."}
    ],
    "rpd_ch21_indirect_retainers": [
        {"q": "Prevents what?", "a": "Rotation, not displacement."},
        {"q": "Ideal position?", "a": "Perpendicular to the midpoint of the fulcrum line, as far away as possible."},
        {"q": "Class I position?", "a": "Both first premolars."},
        {"q": "Class II position?", "a": "First premolar of the opposite side."},
        {"q": "Finger from a premolar rest to the canine?", "a": "Canine extension, or lug seat."},
        {"q": "What makes a linguoplate an indirect retainer?", "a": "Its terminal rests."},
        {"q": "Sign that relining is needed?", "a": "It lifts when the base is pressed."},
        {"q": "Retentive fulcrum line joins?", "a": "Retentive points of the clasp arms."},
        {"q": "Stabilizing fulcrum line joins?", "a": "Occlusal rests."}
    ],
    "rpd_ch21_denture_base": [
        {"q": "Three types of base?", "a": "Acrylic, metal-acrylic, metal."},
        {"q": "Most commonly used?", "a": "Metal-acrylic."},
        {"q": "Base for a distal extension?", "a": "Acrylic on the framework."},
        {"q": "Base for a tooth-supported denture?", "a": "Metal."},
        {"q": "Least acrylic thickness?", "a": "1.5 mm (TP2)."},
        {"q": "Main fault of metal?", "a": "Difficult to reline."},
        {"q": "Why is tissue healthy under metal?", "a": "Dense and bacteriostatic."},
        {"q": "All-acrylic base is used for?", "a": "Interim dentures."}
    ],
    "rpd_ch21_tooth_replacements": [
        {"q": "Commonest artificial tooth?", "a": "Acrylic."},
        {"q": "Porcelain is used against?", "a": "A complete denture."},
        {"q": "Retention of porcelain teeth?", "a": "Pins in front, diatoric holes behind."},
        {"q": "Strongest replacement?", "a": "Facing on metal backing."},
        {"q": "Tube tooth is best for?", "a": "A single premolar."},
        {"q": "RAP?", "a": "Reinforced acrylic pontic."},
        {"q": "Which cannot be relined?", "a": "Facings, tube teeth, RAPs."},
        {"q": "Metal pontics are used where?", "a": "Posterior teeth only."},
        {"q": "Cover for a chrome occlusal surface?", "a": "Tooth-coloured resin."}
    ],
    "rpd_ch22_history_examination": [
        {"q": "Clinical diagnosis includes?", "a": "Personality evaluation, clinical and radiographic examination."},
        {"q": "Diabetes in the mouth?", "a": "Xerostomia, macroglossia, rapid periodontal breakdown."},
        {"q": "Denture material in epilepsy?", "a": "Must be radiopaque."},
        {"q": "Drug causing gingival hypertrophy?", "a": "Diphenylhydantoin."},
        {"q": "Side effect of antihypertensives?", "a": "Postural hypotension; dry mouth."},
        {"q": "Atropine is contraindicated in?", "a": "Cardiac disease, prostatic hypertrophy, glaucoma."},
        {"q": "Worse prognosis: caries or periodontal loss?", "a": "Periodontal loss."},
        {"q": "Definitive examination is done when?", "a": "Second appointment, with radiographs and mounted casts."},
        {"q": "Index for mobility and breakdown?", "a": "Russell's index (TP2)."},
        {"q": "Mobility that can be reversed?", "a": "From trauma from occlusion."}
    ],
    "rpd_ch22_diagnostic_impressions_casts": [
        {"q": "Alginate W:P ratio?", "a": "38 mL:16 g (TPR); 40 mL:15 g (TP2)."},
        {"q": "Reactor in alginate?", "a": "Calcium sulphate, 16%."},
        {"q": "Accelerator?", "a": "Potassium titanium fluoride, 3%."},
        {"q": "Largest component?", "a": "Diatomaceous earth, 60%."},
        {"q": "Tray clearance?", "a": "5-7 mm (TPR); 2 mm (TP2)."},
        {"q": "Spatulation?", "a": "45 seconds, figure of eight."},
        {"q": "Pour within?", "a": "12 minutes."},
        {"q": "Stone and water?", "a": "150 g to 42 mL."},
        {"q": "First layer of stone?", "a": "6-8 mm."},
        {"q": "Separate the cast at?", "a": "45-60 minutes."},
        {"q": "Base thickness?", "a": "10 mm at the thinnest point."},
        {"q": "Sides of the bases?", "a": "Seven maxillary, six mandibular."}
    ],
    "rpd_ch22_treatment_planning": [
        {"q": "Two ways to evaluate a cast?", "a": "Survey it and mount it."},
        {"q": "Mock surgery?", "a": "Reducing the cast to find the surgical reduction needed."},
        {"q": "Limit of altering the path?", "a": "10 degrees."},
        {"q": "Centric stops missing: which position?", "a": "Intercuspation in harmony with centric relation."},
        {"q": "Phases of treatment?", "a": "Six."},
        {"q": "Insertion is which phase?", "a": "V (TPR), VI (TP2)."},
        {"q": "Design is made in?", "a": "Phase I (TPR), Phase III (TP2)."},
        {"q": "Primary cast is used for?", "a": "Designing the RPD."},
        {"q": "Wait after surgery?", "a": "At least six weeks."}
    ],
    "rpd_ch23_surveyor_parts_uses": [
        {"q": "Who first used a surveyor?", "a": "Dr A.J. Fortunati, 1918."},
        {"q": "First commercial surveyor?", "a": "Ney, 1923."},
        {"q": "Three types?", "a": "Ney, Jelenko (Wills), Williams."},
        {"q": "Fixed horizontal arm?", "a": "Ney."},
        {"q": "Spring-loaded surveying arm?", "a": "Jelenko."},
        {"q": "Split and jointed arm?", "a": "Williams."},
        {"q": "First tool used?", "a": "Analysing rod."},
        {"q": "Holder for tools?", "a": "Mandrel."},
        {"q": "Triangular carbon marker?", "a": "Jelenko."},
        {"q": "Undercut gauge sizes?", "a": "0.010, 0.020, 0.030 inch."},
        {"q": "Undercut for chrome?", "a": "0.010 inch."}
    ],
    "rpd_ch23_surveying_tripoding": [
        {"q": "Zero tilt?", "a": "Occlusal plane parallel to the base."},
        {"q": "Tilt is viewed from?", "a": "Behind the cast."},
        {"q": "Anterior tilt?", "a": "Front of the cast is lowered."},
        {"q": "Anteroposterior tilt changes?", "a": "Guiding planes."},
        {"q": "Lateral tilt changes?", "a": "Retentive undercuts."},
        {"q": "Maximum tilt?", "a": "10 degrees."},
        {"q": "Purpose of tripoding?", "a": "To reposition the cast at the same tilt."},
        {"q": "Two methods?", "a": "Tissue surface and art portion indexing."},
        {"q": "Three transfer landmarks?", "a": "Distal marginal ridge, lingual cusp tip, incisal edge of lateral incisor."},
        {"q": "Why score the marks?", "a": "They transfer on duplication."}
    ],
    "rpd_ch23_path_of_insertion": [
        {"q": "Path is parallel to?", "a": "The vertical arm of the surveyor."},
        {"q": "Class with multiple paths?", "a": "Class I."},
        {"q": "Four factors (TPR)?", "a": "Undercuts, interferences, aesthetics, guiding planes."},
        {"q": "Three extra factors (TP2)?", "a": "Denture base, vertical minor connector, approach arm origin."},
        {"q": "Undercut must be present at?", "a": "0 degree tilt."},
        {"q": "Bilateral lingual tilt of molars?", "a": "Labial bar, recontour, crown or upright."},
        {"q": "Palatal torus?", "a": "Horseshoe connector or surgery."},
        {"q": "Anterior ridge undercut?", "a": "Posterior tilt or gum fit denture."},
        {"q": "Most aesthetic clasp?", "a": "I-bar."},
        {"q": "Space beside a front tooth?", "a": "Posterior tilt."}
    ],
    "rpd_ch23_guiding_planes": [
        {"q": "Are guide planes natural?", "a": "No, they are prepared."},
        {"q": "Height?", "a": "2-3 mm."},
        {"q": "Width?", "a": "Two-thirds of the distance between cusp tips."},
        {"q": "What slides on them?", "a": "The proximal plate."},
        {"q": "Preferred contact?", "a": "Occlusal third, near the marginal ridge."},
        {"q": "Tilt used to find them?", "a": "Anteroposterior."},
        {"q": "Retention they add?", "a": "Frictional and indirect (TP2)."},
        {"q": "Reciprocal arm plane in a crown?", "a": "A lingual ledge."}
    ],
    "rpd_ch23_survey_lines": [
        {"q": "Who described the zones?", "a": "Blatterfein."},
        {"q": "Near zone?", "a": "Next to the edentulous space."},
        {"q": "Most desirable line?", "a": "Medium."},
        {"q": "Medium line (TPR)?", "a": "Middle third to gingival third."},
        {"q": "Medium line (TP2)?", "a": "Occlusal third to middle third."},
        {"q": "Diagonal line is common on?", "a": "Canines and premolars."},
        {"q": "Clasp for a high line?", "a": "Wrought wire combination."},
        {"q": "Ring clasp is for?", "a": "Lone-standing tilted abutment."},
        {"q": "Low line can carry?", "a": "A reciprocal arm."},
        {"q": "No undercut at all?", "a": "Dimple or crown."}
    ],
    "rpd_ch23_master_cast_blockout_relief": [
        {"q": "Order on the master cast?", "a": "Retripod, transfer design, bead, block out, relief."},
        {"q": "Three types of block out?", "a": "Parallel, arbitrary, shaped."},
        {"q": "0 degree stylus?", "a": "Tooth-bound denture."},
        {"q": "Tapered stylus?", "a": "Distal extension."},
        {"q": "Block out that is not essential?", "a": "Shaped."},
        {"q": "Relief under mesh gives?", "a": "Space for acrylic."},
        {"q": "When is a crown glazed?", "a": "After resurveying."},
        {"q": "Internal rest shape?", "a": "Box, vertical walls, flat floor."},
        {"q": "Internal rest is contraindicated in?", "a": "Distal extension."},
        {"q": "Attachments must be?", "a": "Absolutely parallel."}
    ]
}
