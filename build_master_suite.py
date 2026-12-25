# -*- coding: utf-8 -*-
"""Builds the Prosthodontics portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, LAYMAN_ANALOGIES, generate_svg_schematic
from content.interactive_data import CLASSIFICATION_PRESETS, EXAM_RUBRIC_CRITERIA, SPOTTER_HOTSPOTS
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    cd_introduction cd_diagnosis_treatment_planning cd_mouth_preparation cd_impressions_part1 cd_impressions_part2 cd_record_bases_occlusal_rims
    cd_maxillomandibular_relations cd_articulation cd_occlusion cd_selection_of_teeth cd_teeth_arrangement cd_try_in cd_processing_remounting
    cd_denture_insertion cd_postinsertion_problems cd_refitting_repair cd_single_complete_denture cd_immediate_dentures rpd_introduction
    rpd_sequelae_partial_edentulism rpd_classification rpd_component_parts_part1 rpd_component_parts_part2 rpd_diagnosis_treatment_planning
    rpd_surveying rpd_principles_design rpd_mouth_preparation rpd_impressions_master_cast rpd_fabrication rpd_denture_insertion rpd_refitting_repair
    rpd_forms fpd_introduction fpd_component_parts fpd_diagnosis_treatment_planning fpd_occlusion fpd_tooth_preparation
    fpd_fluid_control_gingival_displacement fpd_impression_making fpd_provisional_restorations fpd_shade_selection fpd_lab_procedures
    fpd_tryin_cementation fpd_failures fpd_metal_free_ceramics fpd_resin_bonded fpd_endodontic_restoration misc_ceramic_veneers
    misc_attachment_dentures misc_overdentures misc_oral_implantology misc_maxillofacial misc_smile_design cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
    "GPT": "Glossary of Prosthodontic Terms", "PDI": "Prosthodontic Diagnostic Index", "ACP": "American College of Prosthodontics",
    "TMJ": "temporomandibular joint", "CD": "complete denture", "RPD": "removable partial denture", "FPD": "fixed partial denture",
    "PPS": "posterior palatal seal", "ZOE": "zinc oxide eugenol", "VDO": "vertical dimension of occlusion", "VDR": "vertical dimension at rest",
    "OPG": "orthopantomogram", "CR": "centric relation", "CO": "centric occlusion", "FWS": "freeway space", "IOD": "implant overdenture",
    "TPR": "T P R", "CVA": "cerebrovascular accident", "RA": "rheumatoid arthritis", "OA": "osteoarthritis", "TB": "tuberculosis",
}

if __name__ == "__main__":
    Portal("prosthodontics", BASE).build(
        load_topics(TOPIC_FILES), "Prosthodontics", EXAM_RUBRIC_CRITERIA,
        analogies=LAYMAN_ANALOGIES, flashcards=FLASHCARDS, presets=CLASSIFICATION_PRESETS, diagram=generate_svg_schematic,
        spotters=SPOTTER_HOTSPOTS, speech=SPEECH.items(),
    )
