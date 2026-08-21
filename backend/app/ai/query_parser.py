import re

# Domain mappings for categories and aliases
CATEGORY_MAP = {
    'laptop': 'Laptops',
    'laptops': 'Laptops',
    'notebook': 'Laptops',
    'macbook': 'Laptops',
    'phone': 'Smartphones',
    'phones': 'Smartphones',
    'smartphone': 'Smartphones',
    'smartphones': 'Smartphones',
    'mobile': 'Smartphones',
    'mobiles': 'Smartphones',
    'headphone': 'Headphones',
    'headphones': 'Headphones',
    'earphone': 'Headphones',
    'earphones': 'Headphones',
    'earbuds': 'Headphones',
    'airpods': 'Headphones',
    'headset': 'Headphones',
    'smartwatch': 'Smartwatches',
    'smartwatches': 'Smartwatches',
    'watch': 'Smartwatches',
    'watches': 'Smartwatches',
    'fitness band': 'Smartwatches',
    'shoe': 'Shoes',
    'shoes': 'Shoes',
    'sneakers': 'Shoes',
    'running shoes': 'Shoes',
    'backpack': 'Backpacks',
    'backpacks': 'Backpacks',
    'bag': 'Backpacks',
    'bags': 'Backpacks',
    'apparel': 'Clothing',
    'clothing': 'Clothing',
    'tshirt': 'Clothing',
    't-shirt': 'Clothing',
    'shirt': 'Clothing',
    'jacket': 'Clothing',
    'appliance': 'Home Appliances',
    'appliances': 'Home Appliances',
    'refrigerator': 'Home Appliances',
    'fridge': 'Home Appliances',
    'washing machine': 'Home Appliances',
    'microwave': 'Home Appliances',
    'air conditioner': 'Home Appliances',
    'ac': 'Home Appliances',
    'tv': 'Home Appliances',
    'television': 'Home Appliances'
}

KNOWN_BRANDS = [
    'samsung', 'apple', 'asus', 'dell', 'hp', 'lenovo', 'sony', 'boat',
    'nike', 'adidas', 'puma', 'realme', 'xiaomi', 'redmi', 'oneplus',
    'lg', 'whirlpool', 'bose', 'wildcraft', 'skybags', 'american tourister',
    'jbl', 'amazfit', 'noise', 'fire-boltt', 'acer', 'msi', 'levi\'s', 'under armour'
]

PURPOSE_KEYWORDS = {
    'gaming': ['gaming', 'game', 'gamer', 'play station', 'gpu', 'rtx'],
    'programming': ['programming', 'coding', 'developer', 'software', 'code'],
    'fitness': ['fitness', 'workout', 'running', 'gym', 'sports', 'health'],
    'college': ['college', 'student', 'school', 'university', 'study'],
    'photography': ['photography', 'camera', 'photo', 'video', 'vlogging'],
    'battery': ['battery', 'battery life', 'long backup', 'mah'],
    'business': ['office', 'business', 'work', 'corporate', 'professional']
}

def normalize_price(val_str, unit=''):
    """Convert price text like 60k, 70,000, 2.5k to float."""
    try:
        clean_str = val_str.replace(',', '').strip().lower()
        if 'k' in clean_str or unit.lower() == 'k':
            clean_str = clean_str.replace('k', '')
            return float(clean_str) * 1000.0
        return float(clean_str)
    except Exception:
        return None

def parse_query(user_query, previous_filters=None):
    """
    Parses a user query in natural language and extracts structured metadata.
    Supports merging with previous_filters for follow-up context.
    """
    query_lower = user_query.lower()
    
    # Initialize parsed result (or copy from previous filters if merging)
    filters = {
        'category': None,
        'max_price': None,
        'min_price': None,
        'brand': None,
        'purpose': None,
        'min_rating': None,
        'specs': {},
        'color': None,
        'raw_query': user_query
    }

    if previous_filters and isinstance(previous_filters, dict):
        # Carry over previous context as defaults
        for k in ['category', 'max_price', 'min_price', 'brand', 'purpose', 'min_rating', 'color']:
            if k in previous_filters and previous_filters[k] is not None:
                filters[k] = previous_filters[k]
        if 'specs' in previous_filters and isinstance(previous_filters['specs'], dict):
            filters['specs'] = dict(previous_filters['specs'])

    # 1. Category extraction
    for keyword, cat_name in CATEGORY_MAP.items():
        # Match whole word or phrase
        pattern = r'\b' + re.escape(keyword) + r'\b'
        if re.search(pattern, query_lower):
            filters['category'] = cat_name
            break

    # 2. Brand extraction
    for brand in KNOWN_BRANDS:
        pattern = r'\b' + re.escape(brand) + r'\b'
        if re.search(pattern, query_lower):
            filters['brand'] = brand.capitalize()
            if brand == 'oneplus':
                filters['brand'] = 'OnePlus'
            elif brand == 'hp':
                filters['brand'] = 'HP'
            elif brand == 'lg':
                filters['brand'] = 'LG'
            elif brand == 'msi':
                filters['brand'] = 'MSI'
            elif brand == 'jbl':
                filters['brand'] = 'JBL'
            break

    # 3. Budget / Max Price / Min Price extraction
    # Patterns like: "under 60000", "below 70k", "under ₹50,000", "less than 25000", "budget 30000"
    under_match = re.search(r'(?:under|below|less than|within|max|budget|up to|around|sub)\s*(?:₹|rs\.?|inr)?\s*(\d+(?:,\d+)*(?:\.\d+)?)\s*(k)?\b', query_lower)
    if under_match:
        val = normalize_price(under_match.group(1), under_match.group(2) or '')
        if val and val > 10: # avoid small numbers matching rating
            filters['max_price'] = val

    # Patterns like "above 10000", "more than 5000", "min 20k"
    above_match = re.search(r'(?:above|more than|greater than|min|atleast|starting from)\s*(?:₹|rs\.?|inr)?\s*(\d+(?:,\d+)*(?:\.\d+)?)\s*(k)?\b', query_lower)
    if above_match:
        val = normalize_price(above_match.group(1), above_match.group(2) or '')
        if val and val > 10:
            filters['min_price'] = val

    # Pattern like "between 20000 and 40000"
    between_match = re.search(r'between\s*(?:₹|rs\.?|inr)?\s*(\d+k?)\s*(?:and|to|-)\s*(?:₹|rs\.?|inr)?\s*(\d+k?)\b', query_lower)
    if between_match:
        p1 = normalize_price(between_match.group(1))
        p2 = normalize_price(between_match.group(2))
        if p1 and p2:
            filters['min_price'] = min(p1, p2)
            filters['max_price'] = max(p1, p2)

    # Bare number with 'k' or large number e.g. "laptop 70k" or "phone 25000"
    if not filters['max_price']:
        bare_price = re.search(r'\b(\d{1,3}(?:,\d{3})+|\d+k|\d{4,6})\b', query_lower)
        if bare_price:
            match_str = bare_price.group(1)
            # Avoid matching specs like 5000mAh, 16gb, 50mp
            if not re.search(r'\b' + re.escape(match_str) + r'\s*(?:gb|tb|mp|mah|hz|inch|star)\b', query_lower):
                val = normalize_price(match_str)
                if val and val >= 1000:
                    filters['max_price'] = val

    # 4. Rating extraction
    rating_match = re.search(r'(?:rating|stars?|star)\s*(?:above|over|>=|>)?\s*([345](?:\.\d)?)\b', query_lower)
    if not rating_match:
        rating_match = re.search(r'([345](?:\.\d)?)\s*(?:stars?|\+?\s*stars?)\b', query_lower)
    if rating_match:
        try:
            filters['min_rating'] = float(rating_match.group(1))
        except Exception:
            pass

    # 5. Purpose extraction
    for purpose, keywords in PURPOSE_KEYWORDS.items():
        for kw in keywords:
            if re.search(r'\b' + re.escape(kw) + r'\b', query_lower):
                filters['purpose'] = purpose.capitalize()
                break
        if filters['purpose']:
            break

    # 6. Specific Specs extraction
    # RAM: 8GB RAM, 16GB, 32GB RAM
    ram_match = re.search(r'\b(4|8|12|16|24|32|64)\s*gb\s*(?:ram)?\b', query_lower)
    if ram_match:
        filters['specs']['ram'] = f"{ram_match.group(1)}GB"

    # Storage: 128GB, 256GB, 512GB, 1TB
    storage_match = re.search(r'\b(128|256|512)\s*gb\b|\b(1|2)\s*tb\b', query_lower)
    if storage_match:
        if storage_match.group(1):
            filters['specs']['storage'] = f"{storage_match.group(1)}GB"
        elif storage_match.group(2):
            filters['specs']['storage'] = f"{storage_match.group(2)}TB"

    # Battery: 5000mAh, 6000mAh
    battery_match = re.search(r'\b(\d{4,5})\s*mah\b', query_lower)
    if battery_match:
        filters['specs']['battery'] = f"{battery_match.group(1)}mAh"

    # Camera: 50MP, 64MP, 108MP
    camera_match = re.search(r'\b(\d{2,3})\s*mp\b', query_lower)
    if camera_match:
        filters['specs']['camera'] = f"{camera_match.group(1)}MP"

    # 7. Color extraction
    for color in ['black', 'white', 'blue', 'silver', 'red', 'grey', 'gray', 'gold']:
        if re.search(r'\b' + color + r'\b', query_lower):
            filters['color'] = color.capitalize()
            break

    return filters
