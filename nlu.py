# -----------------------------------------------------------
# Natural Language Understanding (NLU) using spaCy
# Extracts concepts and relations from user questions
# -----------------------------------------------------------
try:
    import spacy
except ImportError:
    print("⚠️  spaCy not installed. Run: pip install spacy python -m spacy download en_core_web_sm")
    exit(1)

# Load spaCy model (lightweight English model)
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("⚠️  spaCy model not found. Run: python -m spacy download en_core_web_sm")
    exit(1)


def extract_concept(doc):
    """
    Extract the main concept (subject/noun) from the question.
    Returns the most important noun as the concept.
    """
    # Look for proper nouns or regular nouns
    for token in doc:
        if token.pos_ == "PROPN" and not token.is_stop:
            return token.text.lower()
    
    for token in doc:
        if token.pos_ == "NOUN" and not token.is_stop:
            return token.text.lower()
    
    return None


def extract_relation(doc):
    """
    Extract the relation type from the question.
    Returns a relation type based on verbs and patterns.
    Comprehensive mapping covering most question patterns.
    """
    # Convert to lowercase string for matching
    text = doc.text.lower()
    
    # COMPREHENSIVE RELATION MAPPING - Covers almost all question types
    
    relation_map = {
        # ========== LOCATION / PLACE ==========
        "where": "grown_in",
        "where is": "located_in",
        "where are": "grown_in",
        "where does": "grown_in",
        "located": "located_in",
        "location": "located_in",
        "located in": "located_in",
        "found in": "found_in",
        "present in": "present_in",
        
        # ========== GROWING / CULTIVATION ==========
        "grow": "grown_in",
        "grown": "grown_in",
        "grows": "grown_in",
        "cultivated": "cultivated_in",
        "farmed": "farmed_in",
        
        # ========== COLOR / APPEARANCE ==========
        "color": "has_color",
        "what color": "has_color",
        "colour": "has_color",
        "appearance": "has_color",
        "look like": "has_color",
        "what color is": "has_color",
        
        # ========== TYPE / CATEGORY / CLASSIFICATION ==========
        "type": "is_a",
        "kind": "is_a",
        "category": "is_a",
        "what type": "is_a",
        "what kind": "is_a",
        "what category": "is_a",
        "classification": "is_a",
        "class": "is_a",
        "is": "is_a",
        "are": "is_a",
        "what is": "is_a",
        "what are": "is_a",
        
        # ========== PEOPLE / CREATION ==========
        "who created": "created_by",
        "who invented": "created_by",
        "who made": "created_by",
        "who developed": "created_by",
        "who designed": "created_by",
        "creator": "created_by",
        "inventor": "created_by",
        "author": "authored_by",
        "directed": "directed_by",
        "who directed": "directed_by",
        "director": "directed_by",
        "directed by": "directed_by",
        "founder": "founded_by",
        "who founded": "founded_by",
        "composer": "composed_by",
        "who composed": "composed_by",
        
        # ========== USAGE / PURPOSE ==========
        "used": "used_in",
        "used for": "used_for",
        "used in": "used_in",
        "purpose": "used_for",
        "used to": "used_for",
        "used as": "used_as",
        "utilized": "used_in",
        "applied": "applied_in",
        
        # ========== ORIGIN / SOURCE ==========
        "from": "from",
        "originated": "originated_in",
        "origin": "originated_in",
        "came from": "originated_in",
        "native to": "native_to",
        
        # ========== TIME / DATE ==========
        "year": "year",
        "when": "year",
        "created in": "year_created",
        "invented in": "year_invented",
        "established in": "year_established",
        "founded in": "year_founded",
        "released in": "year_released",
        "released": "year_released",
        "published": "year_published",
        "born": "year_born",
        "when born": "year_born",
        "when was": "year_created",
        "when did": "year_created",
        
        # ========== PART-OF / RELATIONSHIP ==========
        "part of": "part_of",
        "belongs to": "belongs_to",
        "member of": "member_of",
        "component of": "component_of",
        "contains": "contains",
        "includes": "includes",
        
        # ========== SIZE / MEASUREMENTS ==========
        "size": "has_size",
        "height": "has_height",
        "width": "has_width",
        "length": "has_length",
        "weight": "has_weight",
        "mass": "has_mass",
        "how tall": "has_height",
        "how big": "has_size",
        "how heavy": "has_weight",
        
        # ========== QUANTITY / AMOUNT ==========
        "how many": "has_count",
        "count": "has_count",
        "number": "has_number",
        "quantity": "has_quantity",
        
        # ========== PROPERTIES / ATTRIBUTES ==========
        "properties": "has_properties",
        "features": "has_features",
        "attributes": "has_attributes",
        "characteristics": "has_characteristics",
        "nature": "has_nature",
        "quality": "has_quality",
        
        # ========== MATERIAL / COMPOSITION ==========
        "made of": "made_of",
        "composed of": "composed_of",
        "material": "made_of",
        "consists of": "consists_of",
        "ingredients": "has_ingredients",
        "ingredient": "has_ingredients",
        
        # ========== PRICE / COST ==========
        "price": "has_price",
        "cost": "has_price",
        "costs": "has_price",
        "worth": "has_price",
        "value": "has_price",
        "how much": "has_price",
        
        # ========== TEMPERATURE / WEATHER ==========
        "temperature": "has_temperature",
        "temp": "has_temperature",
        "degrees": "has_temperature",
        "weather": "has_weather",
        "climate": "has_climate",
        
        # ========== SPEED / RATE ==========
        "speed": "has_speed",
        "velocity": "has_velocity",
        "how fast": "has_speed",
        
        # ========== OCCUPATION / WORK ==========
        "occupation": "has_occupation",
        "job": "has_occupation",
        "profession": "has_occupation",
        "works as": "works_as",
        "employed as": "employed_as",
        "career": "has_career",
        
        # ========== EDUCATION ==========
        "education": "has_education",
        "educated": "educated_at",
        "studied": "studied_at",
        "degree": "has_degree",
        "graduated": "graduated_from",
        "university": "university",
        "college": "college",
        "school": "school",
        
        # ========== FAMILY / RELATIONSHIPS ==========
        "parent": "parent_of",
        "child": "child_of",
        "sibling": "sibling_of",
        "spouse": "spouse_of",
        "married to": "married_to",
        "father": "father_of",
        "mother": "mother_of",
        "son": "son_of",
        "daughter": "daughter_of",
        
        # ========== NATIONALITY / PLACE ==========
        "nationality": "has_nationality",
        "citizen of": "citizen_of",
        "born in": "born_in",
        "from": "from",
        "country": "country_of",
        
        # ========== LANGUAGE ==========
        "language": "has_language",
        "speaks": "speaks",
        "written in": "written_in",
        "programming language": "is_programming_language",
        
        # ========== CAPITAL / CITY ==========
        "capital": "is_capital_of",
        "capital of": "is_capital_of",
        
        # ========== OWNERSHIP ==========
        "owned by": "owned_by",
        "belongs to": "belongs_to",
        "property of": "property_of",
        
        # ========== RESULT / OUTCOME ==========
        "result": "has_result",
        "outcome": "has_outcome",
        "produces": "produces",
        "leads to": "leads_to",
        
        # ========== CAUSE / REASON ==========
        "caused by": "caused_by",
        "reason": "has_reason",
        "because of": "caused_by",
        "due to": "caused_by",
        
        # ========== EFFECT / IMPACT ==========
        "effect": "has_effect",
        "affects": "affects",
        "influences": "influences",
        "impact": "has_impact",
        
        # ========== AGE / DURATION ==========
        "age": "has_age",
        "how old": "has_age",
        "duration": "has_duration",
        "how long": "has_duration",
        "lifespan": "has_lifespan",
        "lasts": "has_duration",
        
        # ========== DIFFICULTY / LEVEL ==========
        "difficulty": "has_difficulty",
        "level": "has_level",
        "complexity": "has_complexity",
        "hard": "has_difficulty",
        "easy": "has_difficulty",
        
        # ========== STATUS / STATE ==========
        "status": "has_status",
        "state": "has_state",
        "condition": "has_condition",
        "current": "has_status",
        
        # ========== ASSOCIATION / CONNECTION ==========
        "associated with": "associated_with",
        "connected to": "connected_to",
        "related to": "related_to",
        "linked to": "linked_to",
        
        # ========== SIMILARITY / DIFFERENCE ==========
        "similar to": "similar_to",
        "like": "similar_to",
        "different from": "different_from",
        "unlike": "different_from",
        
        # ========== POPULARITY / RATING ==========
        "popular": "is_popular",
        "rating": "has_rating",
        "ranked": "ranked",
        "famous": "is_famous",
        
        # ========== NO MATCH ==========
    }
    
    # Try to find the best match
    for keyword, relation in relation_map.items():
        if keyword in text:
            return relation
    
    # If no match, return None
    return None


def parse_question(text):
    """
    Parse a natural language question and extract:
    - concept: the subject of the question (e.g., "apple")
    - relation: what aspect is being asked about (e.g., "grown_in")
    
    Returns: (concept, relation)
    """
    doc = nlp(text)
    
    concept = extract_concept(doc)
    relation = extract_relation(doc)
    
    return concept, relation

