import re
from app.models import Product

def calculate_product_relevance(product, filters):
    """
    Computes a relevance score (0.0 to 1.0) and match percentage (0% to 100%) for a product given parsed query filters.
    Formula:
      Category Match (30%) + Feature/Spec Match (30%) + Budget Match (20%) + Rating (10%) + Popularity (10%)
    """
    # 1. Category Match (30%)
    cat_score = 0.0
    req_cat = filters.get('category')
    if req_cat:
        if product.category.lower() == req_cat.lower():
            cat_score = 1.0
        elif req_cat.lower() in product.category.lower():
            cat_score = 0.8
        else:
            cat_score = 0.0
    else:
        # If user didn't specify a category, all categories are neutral (0.8)
        cat_score = 0.8

    # 2. Feature / Spec / Brand Match (30%)
    feature_score = 0.5 # default base
    matches = 0
    total_checks = 0

    # Brand match
    req_brand = filters.get('brand')
    if req_brand:
        total_checks += 1
        if product.brand.lower() == req_brand.lower():
            matches += 1

    # Purpose match
    req_purpose = filters.get('purpose')
    if req_purpose:
        total_checks += 1
        p_desc = (product.name + " " + (product.description or "")).lower()
        specs_str = str(product.get_specs_dict()).lower()
        if req_purpose.lower() in p_desc or req_purpose.lower() in specs_str:
            matches += 1

    # Specs match (RAM, storage, camera, etc.)
    req_specs = filters.get('specs', {})
    if isinstance(req_specs, dict):
        p_specs = product.get_specs_dict()
        for k, v in req_specs.items():
            total_checks += 1
            spec_val = str(p_specs.get(k, '')).lower()
            if v.lower() in spec_val or v.lower() in (product.name + " " + (product.description or '')).lower():
                matches += 1

    if total_checks > 0:
        feature_score = matches / float(total_checks)

    # 3. Budget Match (20%)
    budget_score = 1.0
    max_price = filters.get('max_price')
    min_price = filters.get('min_price')
    price = product.price

    if max_price:
        if price <= max_price:
            budget_score = 1.0
        else:
            # Over budget penalization
            over_diff = price - max_price
            ratio = over_diff / float(max_price)
            if ratio <= 0.15: # slightly over (e.g. 15%)
                budget_score = 0.7
            elif ratio <= 0.30:
                budget_score = 0.4
            else:
                budget_score = 0.0

    if min_price and price < min_price:
        budget_score *= 0.7

    # 4. Rating Match (10%)
    rating = product.rating or 4.0
    rating_score = min(rating / 5.0, 1.0)
    req_min_rating = filters.get('min_rating')
    if req_min_rating and rating < req_min_rating:
        rating_score *= 0.5

    # 5. Preference / Stock Popularity Match (10%)
    pop_score = min((product.stock or 10) / 100.0, 1.0)
    if product.discount and product.discount > 0:
        pop_score = min(pop_score + 0.2, 1.0)

    # Weighted Sum calculation
    total_score = (
        (cat_score * 0.30) +
        (feature_score * 0.30) +
        (budget_score * 0.20) +
        (rating_score * 0.10) +
        (pop_score * 0.10)
    )

    match_percentage = int(round(total_score * 100))
    # Cap between 40% and 99% for visual realism
    match_percentage = max(40, min(99, match_percentage))

    return total_score, match_percentage

def generate_ai_explanation(product, filters, is_relaxed=False):
    """
    Generates a natural language explanation for why a product was recommended.
    """
    reasons = []
    max_p = filters.get('max_price')
    req_brand = filters.get('brand')
    req_purpose = filters.get('purpose')
    req_specs = filters.get('specs', {})

    if max_p:
        if product.price <= max_p:
            reasons.append(f"is within your ₹{max_p:,.0f} budget at ₹{product.price:,.0f}")
        elif is_relaxed:
            reasons.append(f"is slightly above budget at ₹{product.price:,.0f} but offers outstanding specifications")

    if req_brand and product.brand.lower() == req_brand.lower():
        reasons.append(f"matches your preferred brand ({product.brand})")

    if req_purpose:
        reasons.append(f"is well-suited for {req_purpose.lower()}")

    specs_dict = product.get_specs_dict()
    spec_highlights = []
    if isinstance(req_specs, dict):
        for k, v in req_specs.items():
            if k in specs_dict:
                spec_highlights.append(f"{k.upper()}: {specs_dict[k]}")

    if not spec_highlights and isinstance(specs_dict, dict):
        # Pick 2 key specs
        for k in ['ram', 'processor', 'camera', 'battery', 'storage']:
            if k in specs_dict:
                spec_highlights.append(f"{specs_dict[k]}")
                if len(spec_highlights) >= 2:
                    break

    if spec_highlights:
        reasons.append(f"features {', '.join(spec_highlights)}")

    reasons.append(f"has a high {product.rating}⭐ rating")

    if is_relaxed:
        explanation = f"Recommended alternative: {product.brand} {product.name} because it " + ", ".join(reasons) + "."
    else:
        explanation = f"I recommend the {product.name} because it " + ", ".join(reasons) + "."

    return explanation

def rank_products_for_query(all_products, filters):
    """
    Filters and ranks products based on parsed natural language query parameters.
    Handles Smart No-Result constraint relaxation if exact matches are 0.
    """
    scored_products = []
    
    # Strictly filter category if specified
    req_cat = filters.get('category')
    candidate_products = all_products
    if req_cat:
        matching_cat = [p for p in candidate_products if p.category.lower() == req_cat.lower()]
        if matching_cat:
            candidate_products = matching_cat
        else:
            # Substring match fallback
            matching_cat = [p for p in candidate_products if req_cat.lower() in p.category.lower()]
            if matching_cat:
                candidate_products = matching_cat

    # Filter by min_price / max_price if possible
    exact_matches = []
    relaxed_matches = []

    for product in candidate_products:
        score, match_pct = calculate_product_relevance(product, filters)
        
        # Check strict budget
        pass_budget = True
        if filters.get('max_price') and product.price > filters['max_price']:
            pass_budget = False
        
        # Check strict brand
        pass_brand = True
        if filters.get('brand') and product.brand.lower() != filters['brand'].lower():
            pass_brand = False

        explanation = generate_ai_explanation(product, filters, is_relaxed=not pass_budget)

        prod_data = product.to_dict()
        prod_data['ai_match'] = match_pct
        prod_data['ai_score'] = round(score, 3)
        prod_data['ai_explanation'] = explanation

        if pass_budget and pass_brand and score >= 0.4:
            exact_matches.append((score, prod_data))
        else:
            relaxed_matches.append((score, prod_data))

    exact_matches.sort(key=lambda x: x[0], reverse=True)
    relaxed_matches.sort(key=lambda x: x[0], reverse=True)

    is_relaxed_result = False
    relaxation_message = None

    if exact_matches:
        final_list = [item[1] for item in exact_matches]
    else:
        # Smart No-Result Constraint Relaxation!
        is_relaxed_result = True
        final_list = [item[1] for item in relaxed_matches[:6]]
        
        max_p = filters.get('max_price')
        if max_p:
            relaxation_message = (
                f"I couldn't find an exact match under ₹{max_p:,.0f} matching all your requirements. "
                "Here are the closest alternative options slightly above your budget or with similar top-tier specifications:"
            )
        else:
            relaxation_message = (
                "I couldn't find an exact match with all requested constraints. "
                "Here are the most relevant available alternatives from our catalog:"
            )

    return {
        'products': final_list[:8], # Cap to top 8 recommendations
        'is_relaxed': is_relaxed_result,
        'relaxation_message': relaxation_message
    }
