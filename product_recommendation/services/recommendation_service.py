from product_recommendation.services.neo4j_service import neo4j_service

def get_recommendations(customer_id):
    try:
        query = """
        MATCH (c:Customer {id: $id})-[:PURCHASED]->(p)<-[:PURCHASED]-(other:Customer)
        WITH c, other, count(p) AS intersection_size ORDER BY intersection_size DESC LIMIT 100
        MATCH (other)-[:PURCHASED]->(rec:Product)
        WHERE NOT (c)-[:PURCHASED]->(rec)
        RETURN rec.name AS product, sum(intersection_size) AS score ORDER BY score DESC LIMIT 3
        """
        return [r["product"] for r in neo4j_service.run_query(query, {"id": customer_id})]
    except Exception as e:
        print(f"Error getting recommendations: {str(e)}")
        return []

def get_similar_customers(customer_id):
    try:
        query = """
        MATCH (c:Customer {id: $id})-[:PURCHASED]->(p)<-[:PURCHASED]-(other:Customer)
        WHERE c <> other
        RETURN other.id AS customer, count(p) AS common ORDER BY common DESC LIMIT 3
        """
        return [{"customer": r["customer"], "common": r["common"]} for r in neo4j_service.run_query(query, {"id": customer_id})]
    except Exception as e:
        print(f"Error getting similar customers: {str(e)}")
        return []

def get_top_products():
    try:
        res = {}
        g_query = "MATCH (:Customer)-[:PURCHASED]->(p:Product) RETURN p.name AS product, count(*) AS count ORDER BY count DESC LIMIT 5"
        res["global_top_5"] = [{"product": r["product"], "count": r["count"]} for r in neo4j_service.run_query(g_query)]
        
        c_query = """
        MATCH (cat:Category)<-[:BELONGS_TO]-(p:Product)<-[r:PURCHASED]-()
        WITH cat, p, count(r) AS p_count ORDER BY cat.name, p_count DESC
        WITH cat, collect({product: p.name, count: p_count})[0..5] AS top
        RETURN cat.name AS category, top
        """
        res["category_top_5"] = [{"category": r["category"], "products": r["top"]} for r in neo4j_service.run_query(c_query)]
        return res
    except Exception as e:
        print(f"Error getting top products: {str(e)}")
        return {"global_top_5": [], "category_top_5": []}
