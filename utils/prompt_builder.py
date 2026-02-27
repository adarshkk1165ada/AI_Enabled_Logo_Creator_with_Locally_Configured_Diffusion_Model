# -----------------------------
# PROMPT BUILDER
# -----------------------------

def build_prompts(data):

    industry = data.get("industry", "")
    style = data.get("style", "Minimal")

    base_symbol = map_concept_to_symbol(industry)

    positive_prompt = f"""
    clean minimal vector logo of a {base_symbol},
    isolated centered symbol on pure white canvas,
    flat 2D SVG style,
    solid black silhouette,
    bold geometric shape,
    high contrast,
    sharp edges,
    no depth,
    no perspective,
    no lighting effects,
    no shadows,
    no surface,
    no environment,
    no background elements,
    professional {style.lower()} branding,
    logo mark only
    """

    negative_prompt = """
    realistic, photo, photograph,
    3D render, cinematic lighting,
    table, wall, floor, room, studio,
    background texture, fabric texture,
    shadow, reflection, gradient,
    multiple objects, icon pack,
    watermark, text, letters, typography,
    border, badge, frame,
    cluttered composition,
    object placed on surface,
    environmental scene
    """

    return positive_prompt.strip(), negative_prompt.strip()
