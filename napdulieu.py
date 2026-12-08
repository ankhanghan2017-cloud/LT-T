import pandas as pd
from gqlalchemy import Memgraph

def ingest_data():
    # Kết nối tới Memgraph đang chạy trên Docker
    db = Memgraph(host="127.0.0.1", port=7687)

    # 1. Xóa sạch dữ liệu cũ để tránh trùng lặp khi chạy lại
    print("Đang làm sạch cơ sở dữ liệu Memgraph...")
    db.drop_database()

    # 2. Tạo Index cho thuộc tính code của đỉnh Airport
    db.execute("CREATE INDEX ON :Airport(code);")

    # 3. Đọc dữ liệu từ CSV
    airports_df = pd.read_csv("data/airports.csv")
    routes_df = pd.read_csv("data/routes.csv")

    # 4. Nạp các đỉnh (Nodes: :Airport)
    print("Đang nạp danh sách sân bay (Nodes)...")
    create_airport_query = """
    CREATE (:Airport {
        code: $code,
        name: $name,
        city: $city,
        region: $region,
        type: $type,
        lat: $lat,
        lng: $lng
    });
    """
    for _, row in airports_df.iterrows():
        db.execute(create_airport_query, {
            "code": row["code"],
            "name": row["name"],
            "city": row["city"],
            "region": row["region"],
            "type": row["type"],
            "lat": float(row["lat"]),
            "lng": float(row["lng"])
        })

    # 5. Nạp các cạnh có hướng & trọng số (Relationships: -[:FLIGHT_TO]->)
    print("Đang nạp mạng lưới đường bay (Relationships)...")
    create_route_query = """
    MATCH (a:Airport {code: $source}), (b:Airport {code: $target})
    CREATE (a)-[:FLIGHT_TO {
        distance_km: $distance_km,
        duration_min: $duration_min,
        price_vnd: $price_vnd,
        weekly_flights: $weekly_flights
    }]->(b);
    """
    for _, row in routes_df.iterrows():
        db.execute(create_route_query, {
            "source": row["source"],
            "target": row["target"],
            "distance_km": int(row["distance_km"]),
            "duration_min": int(row["duration_min"]),
            "price_vnd": int(row["price_vnd"]),
            "weekly_flights": int(row["weekly_flights"])
        })

    # Kiểm tra thống kê sau khi nạp
    node_count = list(db.execute_and_fetch("MATCH (n:Airport) RETURN count(n) AS total;"))[0]["total"]
    edge_count = list(db.execute_and_fetch("MATCH ()-[r:FLIGHT_TO]->() RETURN count(r) AS total;"))[0]["total"]
    print(f"Hoàn tất! Hệ thống hiện có {node_count} đỉnh (Sân bay) và {edge_count} cung có hướng (Đường bay).")

if __name__ == "__main__":
    ingest_data()