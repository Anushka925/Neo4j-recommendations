import json, os
from django.conf import settings
from product_recommendation.services.neo4j_service import neo4j_service
from product_recommendation.services.data_generator import generate_data

def seed_data():
    path = os.path.join(settings.BASE_DIR, 'sample_data', 'data.json')
    if not os.path.exists(path):
        generate_data(num_customers=1000, num_products=200, num_orders=100000)
    
    with open(path) as f:
        data = json.load(f)

    # 1. Customers, Categories & Products
    _batch(data["customers"], "customers", "UNWIND $customers AS c MERGE (:Customer {id: c.id, name: c.name})")

    neo4j_service.run_query("""
        UNWIND $products AS p
        MERGE (cat:Category {name: p.category})
        MERGE (prod:Product {id: p.id, name: p.name})
        MERGE (prod)-[:BELONGS_TO]->(cat)
    """, {"products": data["products"]})

    # 2. Orders & Relationships (Direct Customer -> Order -> Product)
    _batch(data["orders"], "orders", """
        UNWIND $orders AS o
        MERGE (ord:Order {id: o.id})
        SET ord.timestamp = o.timestamp
        WITH ord, o
        MATCH (c:Customer {id: o.customer_id})
        MERGE (c)-[:PLACED]->(ord)
    """, 10000)

    _batch(data["order_items"], "items", """
        UNWIND $items AS i
        MATCH (ord:Order {id: i.order_id})
        MATCH (prod:Product {id: i.product_id})
        MERGE (ord)-[:CONTAINS]->(prod)
        WITH i, prod
        MATCH (c:Customer {id: i.customer_id})
        MERGE (c)-[:PURCHASED]->(prod)
    """, 10000)

    # 3. Referrals
    if "referrals" in data:
        _batch(data["referrals"], "refs", """
            UNWIND $refs AS r
            MATCH (c1:Customer {id: r.referrer_id})
            MATCH (c2:Customer {id: r.referred_id})
            MERGE (c2)-[:REFERRED_BY]->(c1)
        """, 5000)

def _batch(items, key, query, size=5000):
    for i in range(0, len(items), size):
        neo4j_service.run_query(query, {key: items[i:i+size]})
