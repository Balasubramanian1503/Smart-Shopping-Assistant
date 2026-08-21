from sqlalchemy import func
from app.db import db_session
from app.models import User, Product, Order, SearchAnalytics, Category

def log_search_query(user_id, query, extracted_category=None, budget=None, intent=None, result_count=0):
    try:
        analytics_entry = SearchAnalytics(
            user_id=user_id,
            query=query,
            extracted_category=extracted_category,
            budget=budget,
            intent=intent,
            result_count=result_count
        )
        db_session.add(analytics_entry)
        db_session.commit()
    except Exception as e:
        db_session.rollback()
        print(f"Error logging search analytics: {e}")

def get_admin_dashboard_stats():
    total_users = db_session.query(User).filter(User.role == 'CUSTOMER').count()
    total_products = db_session.query(Product).count()
    total_orders = db_session.query(Order).count()
    
    total_sales_res = db_session.query(func.sum(Order.total_amount)).filter(Order.status != 'Cancelled').scalar()
    total_sales = round(total_sales_res or 0.0, 2)

    # Popular categories searched
    top_categories = db_session.query(
        SearchAnalytics.extracted_category, func.count(SearchAnalytics.id)
    ).filter(
        SearchAnalytics.extracted_category.isnot(None)
    ).group_by(
        SearchAnalytics.extracted_category
    ).order_by(
        func.count(SearchAnalytics.id).desc()
    ).limit(5).all()

    formatted_categories = [
        {'category': cat or 'General', 'count': count} for cat, count in top_categories
    ]

    # Most common budgets searched
    searched_budgets = db_session.query(
        SearchAnalytics.budget
    ).filter(
        SearchAnalytics.budget.isnot(None)
    ).limit(50).all()

    budget_ranges = {
        '< ₹10,000': 0,
        '₹10,000 - ₹30,000': 0,
        '₹30,000 - ₹60,000': 0,
        '₹60,000 - ₹100,000': 0,
        '> ₹100,000': 0
    }
    for (b,) in searched_budgets:
        if b < 10000:
            budget_ranges['< ₹10,000'] += 1
        elif b <= 30000:
            budget_ranges['₹10,000 - ₹30,000'] += 1
        elif b <= 60000:
            budget_ranges['₹30,000 - ₹60,000'] += 1
        elif b <= 100000:
            budget_ranges['₹60,000 - ₹100,000'] += 1
        else:
            budget_ranges['> ₹100,000'] += 1

    # Failed searches (result_count == 0)
    failed_searches = db_session.query(SearchAnalytics).filter(SearchAnalytics.result_count == 0).order_by(SearchAnalytics.created_at.desc()).limit(10).all()

    # Recent queries
    recent_queries = db_session.query(SearchAnalytics).order_by(SearchAnalytics.created_at.desc()).limit(10).all()

    return {
        'total_users': total_users,
        'total_products': total_products,
        'total_orders': total_orders,
        'total_sales': total_sales,
        'top_searched_categories': formatted_categories,
        'budget_distribution': [{'range': k, 'count': v} for k, v in budget_ranges.items()],
        'failed_searches': [f.to_dict() for f in failed_searches],
        'recent_queries': [q.to_dict() for q in recent_queries]
    }
