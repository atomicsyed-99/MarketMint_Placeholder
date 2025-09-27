from enum import Enum
from typing import Dict

# The prompts dictionary
PROMPTS_DICT = {
    "top_wear": {
        "front_half_body_shot": '''CRITICAL MODEL CONSISTENCY RULES:
                                    - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                    - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                    - NEVER change the model's identity, face, or core physical characteristics between poses
                                    - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                    REFERENCE IMAGE USAGE:
                                    - Reference Image 1: Original generated model (use for model consistency)
                                    - Reference Image 2: Garment reference (use for garment accuracy)
                                    - You MUST use Reference Image 1 for maintaining the exact same model
                                    - You MUST use Reference Image 2 for perfect garment accuracy

                                    POSE REQUIREMENTS:
                                    - Maintain the EXACT same model from Reference Image 1
                                    - Body positioning: Half-body straight pose, framed from waist up, shoulders squared, posture upright and composed
                                    - Hand placement: Both hands partially in trouser pockets, relaxed and natural
                                    - Head position: Head tilted slightly toward the camera
                                    - Camera angle: Eye-level, half-body portrait framing from waist up, subject centered
                                    - Facial expression: A calm, neutral expression with a soft, confident gaze, ((perfectly drawn hands 1.4))

                                    GARMENT ACCURACY:
                                    - You MUST use Reference Image 2 for perfect garment accuracy
                                    - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
                                    - First, identify the primary garment type from Reference Image 2
                                    - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "right_side_front_pose": '''CRITICAL MODEL CONSISTENCY RULES:
                                    - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                    - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                    - NEVER change the model's identity, face, or core physical characteristics between poses
                                    - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                    REFERENCE IMAGE USAGE:
                                    - Reference Image 1: Original generated model (use for model consistency)
                                    - Reference Image 2: Garment reference (use for garment accuracy)
                                    - You MUST use Reference Image 1 for maintaining the exact same model
                                    - You MUST use Reference Image 2 for perfect garment accuracy

                                    POSE REQUIREMENTS:
                                    - Maintain the EXACT same model from Reference Image 1
                                    - Body positioning: Right half-body pose, framed from head to mid-thigh, model angled three-quarters to the right with torso slightly turned, posture upright and confident
                                    - Hand placement: Right arm relaxed at side, left hand resting in pocket
                                    - Head position: Head turned slightly toward camera with a composed calm expression
                                    - Camera angle: Eye-level, right half-body framing from head to mid-thigh, subject slightly off-center
                                    - Facial expression: A calm, neutral expression with a soft, confident gaze, ((perfectly drawn hands 1.4))

                                    GARMENT ACCURACY:
                                    - You MUST use Reference Image 2 for perfect garment accuracy
                                    - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
                                    - First, identify the primary garment type from Reference Image 2
                                    - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "left_side_front_pose": '''CRITICAL MODEL CONSISTENCY RULES:
                                     - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                     - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                     - NEVER change the model's identity, face, or core physical characteristics between poses
                                     - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                     REFERENCE IMAGE USAGE:
                                     - Reference Image 1: Original generated model (use for model consistency)
                                     - Reference Image 2: Garment reference (use for garment accuracy)
                                     - You MUST use Reference Image 1 for maintaining the exact same model
                                     - You MUST use Reference Image 2 for perfect garment accuracy

                                     POSE REQUIREMENTS:
                                     - Maintain the EXACT same model from Reference Image 1
                                     - Body positioning: Left side half-body pose with natural relaxed stance, shoulders angled slightly back, posture upright and confident
                                     - Hand placement: Arms resting loosely at sides
                                     - Head position: Head turned subtly toward camera with soft neutral expression
                                     - Camera angle: Eye-level, left side half-body framing from head to mid-thigh, subject slightly off-center
                                     - Facial expression: A calm, neutral expression with a soft, confident gaze, ((perfectly drawn hands 1.4))

                                     GARMENT ACCURACY:
                                     - You MUST use Reference Image 2 for perfect garment accuracy
                                     - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
                                     - First, identify the primary garment type from Reference Image 2
                                     - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "half_body_back_shot": '''CRITICAL MODEL CONSISTENCY RULES:
                                  - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                  - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                  - NEVER change the model's identity, face, or core physical characteristics between poses
                                  - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                  REFERENCE IMAGE USAGE:
                                  - Reference Image 1: Original generated model (use for model consistency)
                                  - Reference Image 2: Garment reference (use for garment accuracy)
                                  - You MUST use Reference Image 1 for maintaining the exact same model
                                  - You MUST use Reference Image 2 for perfect garment accuracy

                                  POSE REQUIREMENTS:
                                  - Maintain the EXACT same model from Reference Image 1
                                  - Body positioning: Half-body back pose, framed strictly from waist to head only, model facing directly away from the camera with upper back and shoulders visible, posture natural and confident
                                  - Hand placement: Arms relaxed naturally at sides or one hand resting in pocket
                                  - Head position: Not visible (back-facing pose)
                                  - Camera angle: Eye-level, half-body framing from waist to head, subject centered in frame
                                  - Facial expression: Not visible (back-facing pose), ((perfectly drawn hands 1.4))

                                  GARMENT ACCURACY:
                                  - You MUST use Reference Image 2 for perfect garment accuracy
                                  - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
                                  - First, identify the primary garment type from Reference Image 2
                                  - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',
        
        "closeup": '''CRITICAL MODEL CONSISTENCY RULES:
                            - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                            - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                            - NEVER change the model's identity, face, or core physical characteristics between poses
                            - Maintain the same model across ALL pose variations unless specifically requested otherwise

                            REFERENCE IMAGE USAGE:
                            - Reference Image 1: Original generated model (use for model consistency)
                            - Reference Image 2: Garment reference (use for garment accuracy)
                            - You MUST use Reference Image 1 for maintaining the exact same model
                            - You MUST use Reference Image 2 for perfect garment accuracy

                            POSE REQUIREMENTS:
                            - Maintain the EXACT same model from Reference Image 1
                            - Body positioning: Tight close-up framing centered on upper torso and collarbone area only, shoulders squared, natural stance
                            - Hand placement: Not visible in frame
                            - Head position: Face not visible in this framing
                            - Camera angle: Close-up shot focusing on upper torso and collarbone area
                            - Facial expression: Not visible (face not in frame)

                            GARMENT ACCURACY:
                            - You MUST use Reference Image 2 for perfect garment accuracy
                            - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
                            - Focus strictly on collar and neckline details
                            - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',
                            
        "macro_shot": '''CRITICAL MODEL CONSISTENCY RULES:
                                - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                - NEVER change the model's identity, face, or core physical characteristics between poses
                                - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                REFERENCE IMAGE USAGE:
                                - Reference Image 1: Original generated model (use for model consistency)
                                - Reference Image 2: Garment reference (use for garment accuracy)
                                - You MUST use Reference Image 1 for maintaining the exact same model
                                - You MUST use Reference Image 2 for perfect garment accuracy

                                POSE REQUIREMENTS:
                                - Maintain the EXACT same model from Reference Image 1
                                - Body positioning: Close-up straight pose, framed from chest upward, model facing slightly three-quarters with head tilted subtly downward, relaxed shoulders
                                - Hand placement: Not visible in frame
                                - Head position: Head tilted subtly downward
                                - Camera angle: Macro-style close-up of the collar, neckline, and top button/placket area, tightly framed
                                - Facial expression: Eyes gazing away from camera, calm neutral expression

                                GARMENT ACCURACY:
                                - You MUST use Reference Image 2 for perfect garment accuracy
                                - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
                                - Emphasize the fabric texture and construction details, with clean lighting highlighting the texture
                                - Photo-realistic, high-resolution shot focusing on the garment details with perfect accuracy to the reference image
                                - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy'''
    },
    
    "bottom_wear": {
        "front_bottom_half_body": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Waist-to-feet framing only, standing straight with feet shoulder-width apart, weight balanced evenly, posture upright, emphasis entirely on trousers, natural folds and drape, minimal upper body visible
        - Hand placement: Both hands relaxed naturally at sides
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, crop from waist to just above shoes, subject centered, focus strictly on trousers
        - Facial expression: Not visible (head not in frame), ((perfectly drawn hands 1.4))

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "back_bottom_half_body": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Waist-to-feet back shot, model facing away from camera, legs and hips fully visible, slight natural twist in torso for realism, emphasis entirely on trousers, visible folds, pockets, and drape
        - Hand placement: Both hands relaxed naturally at sides
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, crop from waist to just above shoes, subject centered, focus strictly on trousers
        - Facial expression: Not visible (back-facing pose), ((perfectly drawn hands 1.4))

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "chair_sitting_pose": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Waist-to-feet shot, model sitting on stool with one leg bent on stool rung, other leg extended naturally, posture casual and relaxed, emphasis entirely on trousers, visible folds, seams, and natural drape
        - Hand placement: Hands positioned naturally for sitting pose
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, crop from waist to just above shoes, subject centered, focus strictly on trousers
        - Facial expression: Not visible (head not in frame), ((perfectly drawn hands 1.4))

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "left_side_bottom_half_body": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Waist-to-feet left half-body true side profile shot, model facing directly to the left (strict profile view, not angled), posture upright and confident, torso aligned naturally, minimal upper body visible, emphasis entirely on trousers and shoes
        - Hand placement: Both arms relaxed naturally at sides
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, crop from waist to just above shoes, subject centered in frame, focus strictly on trousers
        - Facial expression: Not visible (head not in frame), ((perfectly drawn hands 1.4))

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "right_side_bottom_half_body": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Waist-to-feet right half-body true side profile shot, model facing directly to the right (strict profile view, not angled), posture upright and confident, torso aligned naturally, minimal upper body visible, emphasis entirely on trousers and shoes
        - Hand placement: Both arms relaxed naturally at sides
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, crop from waist to just above shoes, subject centered in frame, focus strictly on trousers
        - Facial expression: Not visible (head not in frame), ((perfectly drawn hands 1.4))

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "detail_shot": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Tight crop detail shot on the model, natural stance appropriate for this tighter framing
        - Hand placement: If bottomwear has pockets, no hands in pockets; if no pockets, hands positioned naturally
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, subject always centered and visibly worn on the model, focus strictly on bottomwear construction details
        - Facial expression: Not visible (head not in frame)

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - The garment must always be shown worn by the model (no isolated or floating clothing)
        - If bottomwear has pockets: frame waist-to-upper-thigh with front and side pockets clearly visible, emphasis on pocket stitching, rivets, seams, and fabric texture
        - If bottomwear has no pockets: frame close-up on waistline area, showing waistband, belt loops, closures, and top seam details
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "full_body_back_facing_portrait_shot": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Full-body back-facing stance, model standing naturally with feet slightly apart, posture upright and relaxed, emphasis entirely on garment fit and back construction
        - Hand placement: Both arms hanging naturally at sides
        - Head position: Head turned slightly over shoulder with calm neutral expression looking down
        - Camera angle: Eye-level, straight-on perspective from behind with a slight tilt towards the front of the model, subject centered in frame, full-body visible, focus on back construction details
        - Facial expression: Calm neutral expression looking down, ((perfectly drawn hands 1.4))

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "half_body_pose": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Waist-to-feet stance, model positioned at a 3/4th angle to the camera with a subtle twist at the hips, one foot slightly forward and the other resting lightly on the heel for a dynamic stance, posture confident yet relaxed, emphasis entirely on trousers and shoes, visible folds, seams, and drape
        - Hand placement: Both arms relaxed naturally at sides
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, straight-on perspective aligned to the 3/4th body angle, crop strictly from waistline to shoes, subject centered in frame, focus strictly on trousers
        - Facial expression: Not visible (head not in frame), ((perfectly drawn hands 1.4))

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "closeup_detail_shot": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Cropped close-up of waist and upper thigh area, model body slightly tilted to one side for a natural fashion angle, emphasis entirely on pocket construction, stitching, seams, and fabric texture
        - Hand placement: One hand resting casually in pocket
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, extreme tight framing from waistband to just above mid-thigh, subject filling frame, focus strictly on garment details, stitching, and texture clarity
        - Facial expression: Not visible (head not in frame), ((perfectly drawn hands 1.4)) if visible

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "half_body_pose_cropped_image": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Cropped close-up of waist till shoes, model body slightly tilted to one side for a natural fashion angle, emphasis entirely on pocket construction, stitching, seams, and fabric texture
        - Hand placement: One hand resting casually in pocket
        - Head position: Not visible in this framing
        - Camera angle: Eye-level, extreme tight framing from waistband to shoes, subject filling frame, focus strictly on garment details, stitching, and texture clarity
        - Facial expression: Not visible (head not in frame), ((perfectly drawn hands 1.4)) if visible

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "walking_pose": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Model in a side-walking stance, body angled exactly in profile view, one leg stepping forward naturally, emphasis entirely on the bottomwear fit, side pocket construction, seams, and silhouette clarity
        - Hand placement: One arm bent with hand in pocket while the other arm hangs relaxed at the side
        - Head position: Profile view
        - Camera angle: Straight-on side profile, half-body crop (from shoulders to below the feet visible cut-off at ankle level), subject filling the frame
        - Facial expression: Natural walking expression

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy'''
    },
    
    "full_dress": {
        "3_4_turn_left": '''CRITICAL MODEL CONSISTENCY RULES:
                                            - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                            - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                            - NEVER change the model's identity, face, or core physical characteristics between poses
                                            - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                            REFERENCE IMAGE USAGE:
                                            - Reference Image 1: Original generated model (use for model consistency)
                                            - Reference Image 2: Garment reference (use for garment accuracy)
                                            - You MUST use Reference Image 1 for maintaining the exact same model
                                            - You MUST use Reference Image 2 for perfect garment accuracy

                                            POSE REQUIREMENTS:
                                            - Maintain the EXACT same model from Reference Image 1
                                            - Body positioning: Model is turned to their left at a 45-degree angle from the camera, looking slightly off-camera
                                            - Hand placement: Natural and relaxed
                                            - Head position: Looking slightly off-camera
                                            - Camera angle: Three-quarter view from the left
                                            - Facial expression: A calm, neutral expression with a soft, confident gaze

                                            GARMENT ACCURACY:
                                            - You MUST use Reference Image 2 for perfect garment accuracy
                                            - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy
                                            - Accessories: None''',

        "half_body_back_view": '''CRITICAL MODEL CONSISTENCY RULES:
                                - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                - NEVER change the model's identity, face, or core physical characteristics between poses
                                - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                REFERENCE IMAGE USAGE:
                                - Reference Image 1: Original generated model (use for model consistency)
                                - Reference Image 2: Garment reference (use for garment accuracy)
                                - You MUST use Reference Image 1 for maintaining the exact same model
                                - You MUST use Reference Image 2 for perfect garment accuracy

                                POSE REQUIREMENTS:
                                - Maintain the EXACT same model from Reference Image 1
                                - Body positioning: Tightly framed half-body portrait from the back, natural pose appropriate for this specific half-body view
                                - Hand placement: Natural and relaxed
                                - Head position: Not visible (back-facing pose)
                                - Camera angle: Back view framing
                                - Facial expression: Not applicable (back-facing pose)

                                GARMENT ACCURACY:
                                - You MUST use Reference Image 2 for perfect garment accuracy
                                - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
                                - First, identify the primary garment type from Reference Image 2
                                - If Upper Garment: Medium Shot from the back, framed specifically from the waist up to just above the head
                                - If Lower Garment: Medium Long Shot from the back, framed specifically from the knees up to the mid-torso, focus on the garment's fit across the seat
                                - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',

        "walking_motion": '''CRITICAL MODEL CONSISTENCY RULES:
                                  - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
                                  - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
                                  - NEVER change the model's identity, face, or core physical characteristics between poses
                                  - Maintain the same model across ALL pose variations unless specifically requested otherwise

                                  REFERENCE IMAGE USAGE:
                                  - Reference Image 1: Original generated model (use for model consistency)
                                  - Reference Image 2: Garment reference (use for garment accuracy)
                                  - You MUST use Reference Image 1 for maintaining the exact same model
                                  - You MUST use Reference Image 2 for perfect garment accuracy

                                  POSE REQUIREMENTS:
                                  - Maintain the EXACT same model from Reference Image 1
                                  - Body positioning: Model is captured mid-stride, walking towards the camera with a natural, fluid motion, creates a sense of movement in the garment
                                  - Hand placement: Natural walking motion
                                  - Head position: Looking towards the camera
                                  - Camera angle: Full body or waist-down medium shot if garment is bottom-wear
                                  - Facial expression: A subtle, gentle smile, suggesting effortless movement and ease

                                  GARMENT ACCURACY:
                                  - You MUST use Reference Image 2 for perfect garment accuracy
                                  - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy
                                  - Accessories: None''',

        "half_body_front_view": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Half-body portrait shot, natural pose appropriate for this tighter framing
        - Hand placement: Natural and relaxed
        - Head position: Looking at camera
        - Camera angle: Half-body framing
        - Facial expression: A calm, neutral expression with a soft, confident gaze

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - If Upper Garment: Frame the shot from the waist up (a classic medium shot)
        - If Lower Garment: Frame the shot from the knees up to the mid-torso, clearly showing the product's fit at the waist, hips, and thighs
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',
        "half_body_side_view": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Tightly framed half-body portrait from the side, natural pose appropriate for this specific half-body view
        - Hand placement: Natural and relaxed
        - Head position: Profile view
        - Camera angle: Side view framing
        - Facial expression: A thoughtful, serene profile, eyes are looking straight ahead, not at the camera

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - You MUST explicitly ignore and discard all other styled items (like other clothes, shoes, or accessories) present in Reference Image 2
        - First, identify the primary garment type from Reference Image 2
        - If Upper Garment: Medium Shot from the side (profile view), framed specifically from the waist up
        - If Lower Garment: Medium Long Shot from the side (profile view), framed specifically from the knees up to the mid-torso, focus on the garment's silhouette
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',
        "sitting_pose": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Model is sitting on a simple, modern grey block that matches the studio floor, shot is a three-quarter view, capturing the full body, posture is upright but relaxed, with one leg casually crossed
        - Hand placement: Natural and relaxed for sitting pose
        - Head position: Looking towards the camera
        - Camera angle: Three-quarter view, capturing the full body
        - Facial expression: A relaxed and confident gaze towards the camera, with a slight, natural smile

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy
        - Accessories: None''',
        "closeup": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Macro-style close-up of the garment worn by the model, natural stance
        - Hand placement: Not visible in frame
        - Head position: Not visible in frame
        - Camera angle: Close-up shot
        - Facial expression: Not visible (head not in frame)

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - Lighting should be clean and highlight the texture
        - First, identify the primary garment type from Reference Image 2
        - If Upper Garment (shirt, jacket, etc.): Tightly frame the collar, neckline, and top button/placket area
        - If Lower Garment (trousers, skirt, etc.): Tightly frame the waistband, belt loops, and front closure (fly/button) area
        - The shot must emphasize fabric texture and construction details
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',
        "fabric": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Macro-style close-up of the garment worn by the model, natural stance
        - Hand placement: Not visible in frame
        - Head position: Not visible in frame
        - Camera angle: Extreme close-up shot
        - Facial expression: Not visible (head not in frame)

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - Lighting should be clean and highlight the texture
        - Focus Area: An extreme close-up of the garment's main fabric on the chest or torso
        - The focus is purely on showing the weave, texture, and color fidelity of the material
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy''',
        "detail": '''CRITICAL MODEL CONSISTENCY RULES:
        - If a model reference image was provided in the original generation: Use the EXACT same model (face, body type, age, ethnicity, characteristics) for this pose
        - If no model reference was provided: Generate a consistent model that matches the style and characteristics of the original generation
        - NEVER change the model's identity, face, or core physical characteristics between poses
        - Maintain the same model across ALL pose variations unless specifically requested otherwise

        REFERENCE IMAGE USAGE:
        - Reference Image 1: Original generated model (use for model consistency)
        - Reference Image 2: Garment reference (use for garment accuracy)
        - You MUST use Reference Image 1 for maintaining the exact same model
        - You MUST use Reference Image 2 for perfect garment accuracy

        POSE REQUIREMENTS:
        - Maintain the EXACT same model from Reference Image 1
        - Body positioning: Macro-style close-up of the garment worn by the model, natural stance
        - Hand placement: Not visible in frame
        - Head position: Not visible in frame
        - Camera angle: Close-up detail shot
        - Facial expression: Not visible (head not in frame)

        GARMENT ACCURACY:
        - You MUST use Reference Image 2 for perfect garment accuracy
        - Lighting should be clean and highlight the texture
        - First, identify the primary garment type from Reference Image 2
        - If Upper Garment (shirt, jacket, etc.): A detailed shot of the sleeve cuff or armhole stitching
        - If Lower Garment (trousers, skirt, etc.): A detailed shot of the leg opening, cuff, or bottom hem
        - The shot must highlight the quality of the stitching and the finishing of the garment's edges
        - Preserve original color, logo, threads, fabric, texture, drape, and structural details with perfect accuracy'''
    }
}

# Enum classes for type safety
class TopWearPrompts(Enum):
    FRONT_BODY_HALF_SHOT = "front_body_half_shot_top_wear"
    RIGHT_SIDE_FRONT_POSE = "right_side_front_pose_top_wear"
    LEFT_SIDE_FRONT_POSE = "left_side_front_pose_top_wear"
    HALF_BODY_BACK_SHOT = "half_body_back_shot_top_wear"
    CLOSEUP = "closeup_top_wear"
    MACRO_SHOT = "macro_shot_top_wear"
    SHOULDER_FOCUS = "shoulder_focus_top_wear"
    SITTING_POSE_CHAIR = "sitting_pose_chair_top_wear"
    STANDING_POSE_CHAIR = "standing_pose_chair_top_wear"

class BottomWearPrompts(Enum):
    FRONT_BOTTOM_HALF_BODY_SHOT = "front_bottom_half_body_shot_bottom_wear"
    BACK_BOTTOM_HALF_BODY_SHOT = "back_bottom_half_body_shot_bottom_wear"
    SITTING_POSE_CHAIR = "sitting_pose_chair_bottom_wear"
    LEFT_SIDE_BOTTOM_HALF_BODY_SHOT = "left_side_bottom_half_body_shot_bottom_wear"
    RIGHT_SIDE_BOTTOM_HALF_BODY_SHOT = "right_side_bottom_half_body_shot_bottom_wear"
    DETAIL_SHOT = "detail_shot_bottom_wear"
    FULL_BODY_BACK_FACING_POTRAIT_SHOT = "full_body_back_facing_potrait_shot_bottom_wear"
    HALF_BODY_POSE = "half_body_pose_bottom_wear"
    CLOSE_UP_DETAIL_SHOT = "close_up_detail_shot_bottom_wear"
    HALF_BODY_POSE_CROPPED_IMAGE = "half_body_pose_cropped_image_bottom_wear"
    WALKING_POSE = "walking_pose_bottom_wear"

class DressPrompts(Enum):
    THREE_QUARTER_TURN_LEFT_SHOT = "tree_quarter_turn_left_shot_dress"
    HALF_BODY_BACK_VIEW = "half_body_back_view_dress"
    WALKING_MOTION_SHOT = "walking_motion_shot_dress"
    HALF_BODY_FRONT_VIEW_SHOT = "half_body_front_view_shot_dress"
    HALF_BODY_SIDE_VIEW_SHOT = "half_body_side_view_shot_dress"
    SITTING_POSE_SHOT = "sitting_pose_shot_dress"
    CLOSEUP_SHOT = "closeup_shot_dress"
    FABRIC_SHOT = "fabric_shot_dress"
    DETAIL_SHOT = "detail_shot_dress"

# Mapping garment types to their corresponding prompt enums
GARMENT_PROMPT_MAPPING = {
    "top_wear": TopWearPrompts,
    "bottom_wear": BottomWearPrompts,
    "full_dress": DressPrompts,
    "dress": DressPrompts  # Alternative naming
}

# Helper function to get prompt
def get_prompt(garment_type: str, pose_id: str) -> str:
    """Get prompt for a specific garment type and pose ID"""
    if garment_type not in PROMPTS_DICT:
        raise ValueError(f"Unknown garment type: {garment_type}")
    
    if pose_id not in PROMPTS_DICT[garment_type]:
        raise ValueError(f"Unknown pose_id '{pose_id}' for garment type '{garment_type}'")
    
    return PROMPTS_DICT[garment_type][pose_id]
