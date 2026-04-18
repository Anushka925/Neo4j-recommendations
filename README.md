# Graph-Based Product Recommendation System

A robust, Django-powered backend service using **Neo4j** to provide high-performance product recommendations and social graph analysis.

## Key Features
- **Complex Graph Schema**: Models Customers, Products, Categories, and **Order Entities**.
- **Social Graph**: Realistic customer-to-customer referral tracking (`REFERRED_BY`).
- **High-Performance Recommendations**: Collaborative filtering query optimized for **<1s response times** using path sampling.
- **Deep Analytics**: Trending products globally and per-category.
- **Transactional Integrity**: Every purchase is linked to a specific `Order` event.

---

## Tech Stack
- **Framework**: Django 5.1 + Django REST Framework
- **Primary Database**: Neo4j (Graph)
- **Secondary Database**: SQLite (Django Internal Metadata)
- **Language**: Python 3.13

---

## Setup & Installation

### 1. Configure Neo4j
Ensure you have a local Neo4j instance running (e.g., via Neo4j Desktop or Docker).
- **Default Port**: `7687` (Bolt)
- **Browser Port**: `7474` (HTTP)

### 2. Environment Variables
Create a `.env` file in the root directory:
```env
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=neo4j123
```

### 3. Install Dependencies
```bash
pip install django djangorestframework neo4j python-dotenv
```

### 4. Initialize Database
```bash
python manage.py migrate
```

---

##  Graph Schema
- `(Customer)-[:PLACED]->(Order)-[:CONTAINS]->(Product)`
- `(Product)-[:BELONGS_TO]->(Category)`
- `(Customer)-[:REFERRED_BY]->(Customer)`
- `(Customer)-[:PURCHASED]->(Product)` (Shortcut relationship for fast recommendations)

---

## API Endpoints & Examples

### Data Management
| Method | Endpoint | Description |
| `POST` | `/seed-data/` | Generates 40,000+ orders and imports them into Neo4j in optimized batches. |

### Customer Insights
| Method | Endpoint | Description |
| `GET` | `/customers/{id}/` | **Enriched Customer Detail**: Returns name, total orders, shopped categories, products, and referral data. |
| `GET` | `/customers/{id}/recommendations/` | **Collaborative Filtering**: Suggests top 3 products based on what similar shoppers bought. |
| `GET` | `/customers/{id}/similar-customers/` | **Customer Discovery**: Finds top 3 users with the most overlapped purchase patterns. |

### Analytics
| Method | Endpoint | Description |
| `GET` | `/analytics/top-products/` | **Trending Analytics**: Lists top 5 products globally and top 5 within each category. |

---

## Sample CURL Commands

**Get Recommendations for Customer C_1:**
```bash
curl http://127.0.0.1:8000/customers/C_1/recommendations/
```

**View Top Products Analytics:**
```bash
curl http://127.0.0.1:8000/analytics/top-products/
```

**Seed Fresh Data:**
```bash
curl -X POST http://127.0.0.1:8000/seed-data/
```

---

## Performance Optimization
- **Connection Pooling**: Driver configured with `max_connection_pool_size=200`.
- **Existence Sampling**: Collaborative filtering visits only the top 100 similar users to keep response times under 1 second, regardless of total graph size.
- **Batching**: Data ingestion uses `UNWIND` and batch sizes of 10,000 to maximize throughput.
