def compare_products(products_list):
    """
    Takes a list of 2 to 4 product dictionaries and produces a side-by-side comparison structure.
    Includes specs breakdown, advantages, disadvantages, and an AI recommendation choice.
    """
    if not products_list or len(products_list) < 2:
        return {
            'error': 'At least 2 products are required for comparison.',
            'comparison_table': [],
            'recommendation': 'Please select at least two products to compare.'
        }

    # Cap to top 3 products for UI clarity
    products = products_list[:3]
    
    # Extract all specification keys present across items
    spec_keys = set()
    for p in products:
        specs = p.get('specifications', {})
        if isinstance(specs, dict):
            for k in specs.keys():
                spec_keys.add(k)
    
    spec_keys = sorted(list(spec_keys))

    # Build comparison rows
    comparison_rows = [
        {
            'attribute': 'Price',
            'values': {p['id']: f"₹{p['price']:,.0f}" + (f" ({p['discount']}% OFF)" if p.get('discount') else "") for p in products}
        },
        {
            'attribute': 'Rating',
            'values': {p['id']: f"⭐ {p['rating']} / 5.0" for p in products}
        },
        {
            'attribute': 'Brand',
            'values': {p['id']: p['brand'] for p in products}
        },
        {
            'attribute': 'Category',
            'values': {p['id']: p['category'] for p in products}
        }
    ]

    for key in spec_keys:
        row_vals = {}
        for p in products:
            specs = p.get('specifications', {})
            val = specs.get(key, 'N/A') if isinstance(specs, dict) else 'N/A'
            row_vals[p['id']] = str(val)
        comparison_rows.append({
            'attribute': key.capitalize(),
            'values': row_vals
        })

    # Evaluate pros/cons & determine recommended winner
    pros_cons = {}
    
    # Find best price and highest rating
    min_price_prod = min(products, key=lambda x: x['price'])
    max_rating_prod = max(products, key=lambda x: x['rating'])

    for p in products:
        pid = p['id']
        pros = []
        cons = []

        if p['id'] == min_price_prod['id']:
            pros.append("Lowest price among compared items")
        else:
            cons.append("Higher price")

        if p['id'] == max_rating_prod['id']:
            pros.append(f"Highest customer rating ({p['rating']}⭐)")
        
        if p.get('discount', 0) > 10:
            pros.append(f"Great discount value ({p['discount']}% OFF)")

        # Specs pros
        specs = p.get('specifications', {})
        if isinstance(specs, dict):
            if 'ram' in specs and any(r in str(specs['ram']).lower() for r in ['16gb', '32gb']):
                pros.append("High RAM capacity for multitasking")
            if 'battery' in specs and ('5000' in str(specs['battery']) or '6000' in str(specs['battery'])):
                pros.append("Long-lasting battery capacity")
            if 'camera' in specs and any(c in str(specs['camera']).lower() for c in ['50mp', '64mp', '108mp']):
                pros.append("High-resolution camera system")

        if not pros:
            pros.append("Reliable performance in its tier")
        if not cons:
            cons.append("Standard market specifications")

        pros_cons[pid] = {
            'advantages': pros,
            'disadvantages': cons
        }

    # Best recommendation logic
    # Score = rating * 20 - price_normalized * 10
    max_price = max(p['price'] for p in products) or 1
    scored_prods = []
    for p in products:
        norm_price = p['price'] / max_price
        score = (p['rating'] * 2.0) - (norm_price * 1.0)
        scored_prods.append((score, p))

    scored_prods.sort(key=lambda x: x[0], reverse=True)
    winner = scored_prods[0][1]

    ai_recommendation_text = (
        f"**{winner['name']}** is the overall recommended pick! "
        f"It offers the best balance of customer rating ({winner['rating']}⭐) and value at ₹{winner['price']:,.0f}."
    )

    return {
        'products': [
            {
                'id': p['id'],
                'name': p['name'],
                'brand': p['brand'],
                'price': p['price'],
                'rating': p['rating'],
                'image_url': p['image_url']
            }
            for p in products
        ],
        'comparison_table': comparison_rows,
        'analysis': pros_cons,
        'winner_id': winner['id'],
        'recommendation': ai_recommendation_text
    }
