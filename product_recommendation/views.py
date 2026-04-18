from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from product_recommendation.services import etl_service, recommendation_service, neo4j_service

class RecommendationViewSet(viewsets.ViewSet):
    lookup_field = 'customer_id'

    @action(detail=False, methods=['get'])
    def health(self, r): return Response({"status": "OK"})

    @action(detail=False, methods=['post'], url_path='seed-data')
    def seed(self, r):
        try:
            etl_service.seed_data()
            return Response({"message": "Success"})
        except Exception as e:
            return Response({"error": str(e)}, 500)

    def retrieve(self, r, customer_id=None):
        try:
            # 1. Validation check
            check = neo4j_service.neo4j_service.run_query("MATCH (c:Customer {id: $id}) RETURN c.name AS name", {"id": customer_id})
            if not check: return Response({"error": f"Customer {customer_id} not found"}, 404)

            # 2. Rich details query
            q = """
            MATCH (c:Customer {id: $id})
            OPTIONAL MATCH (c)-[:PURCHASED]->(p:Product)-[:BELONGS_TO]->(cat:Category)
            OPTIONAL MATCH (c)-[:REFERRED_BY]->(referer:Customer)
            OPTIONAL MATCH (referred:Customer)-[:REFERRED_BY]->(c)
            RETURN 
                c.name AS name,
                collect(DISTINCT p.name) AS products,
                collect(DISTINCT cat.name) AS categories,
                count(DISTINCT p) AS purchase_count,
                referer.id AS referred_by_id,
                collect(DISTINCT referred.id) AS referrals_list
            """
            res = neo4j_service.neo4j_service.run_query(q, {"id": customer_id})[0]
            return Response({
                "name": res["name"],
                "order_count": res["purchase_count"],
                "categories": res["categories"],
                "products": res["products"],
                "referred_by": res["referred_by_id"],
                "referrals": res["referrals_list"]
            })
        except Exception as e:
            return Response({"error": str(e)}, 500)

    @action(detail=True, methods=['get'])
    def recommendations(self, r, customer_id=None):
        try:
            return Response({"recommendations": recommendation_service.get_recommendations(customer_id)})
        except Exception as e:
            return Response({"error": str(e)}, 500)

    @action(detail=True, methods=['get'], url_path='similar-customers')
    def similar_customers(self, r, customer_id=None):
        try:
            return Response(recommendation_service.get_similar_customers(customer_id))
        except Exception as e:
            return Response({"error": str(e)}, 500)

    @action(detail=False, methods=['get'], url_path='analytics/top-products')
    def top_products(self, r):
        try:
            return Response(recommendation_service.get_top_products())
        except Exception as e:
            return Response({"error": str(e)}, 500)

    def list(self, r):
        try:
            ps, p = int(r.query_params.get('page_size', 20)), int(r.query_params.get('page', 1))
            q = "MATCH (c:Customer) OPTIONAL MATCH (c)-[:PURCHASED]->(p) WITH c, collect(p.name) AS products RETURN c.id AS id, c.name AS n, products ORDER BY id SKIP $s LIMIT $l"
            res = neo4j_service.neo4j_service.run_query(q, {"s": (p-1)*ps, "l": ps})
            return Response({"page": p, "results": [{"id": row["id"], "name": row["n"], "orders": row["products"]} for row in res]})
        except Exception as e:
            return Response({"error": str(e)}, 500)
