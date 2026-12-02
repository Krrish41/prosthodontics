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
    }
}

FLASHCARDS = {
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
    ]
}
