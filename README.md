# NovaLakehouse-ETL

A fully integrated Data Engineering platform that initializes a Hadoop Lakehouse ecosystem using Docker. This platform connects SQL Server, Spark, Hive, and Jupyter Notebooks to orchestrate a complete multi-layered (Bronze, Silver, Gold) ETL pipeline.

---

## 🏗️ Architecture & Data Flow

This project implements a standard **Medallion Architecture** using PySpark and Apache Hive:

1. **Bronze Layer (Raw Ingestion)**: Ingests raw data from SQL Server (AdventureWorks) into the Bronze Hive database with minimal transformations.
2. **Silver Layer (Enriched & Cleaned)**: Joins raw tables, applies primary/foreign keys, extracts the date dimensions, and creates standard dimension/fact tables in the Silver Hive database.
3. **Gold Layer (Business DWH & Aggregations)**: Cleans null values, formats records, and stores query-ready tables.
4. **Gold Business Analytics**: Computes downstream analytical metrics such as Customer Churn (90 days), Customer Lifetime Value (CLV), Employee Sales Performance, and Monthly Product Trends.

---

## 🛠️ Cluster Components & Interfaces

| Component | Web UI Port / Connection | Service Name |
| :--- | :--- | :--- |
| **Namenode (HDFS)** | [http://localhost:9870](http://localhost:9870) | `namenode` |
| **Datanode (HDFS)** | [http://localhost:9864](http://localhost:9864) | `datanode` |
| **YARN ResourceManager** | [http://localhost:8088](http://localhost:8088) | `resourcemanager` |
| **YARN NodeManager** | [http://localhost:8042](http://localhost:8042) | `nodemanager` |
| **YARN HistoryServer** | [http://localhost:8188](http://localhost:8188) | `historyserver` |
| **HiveServer2 WebUI** | [http://localhost:10002](http://localhost:10002) | `hive-server` |
| **Spark Master** | [http://localhost:8080](http://localhost:8080) | `spark-master` |
| **Spark Worker** | [http://localhost:8081](http://localhost:8081) | `spark-worker` |
| **Spark History Server** | [http://localhost:18080](http://localhost:18080) | `spark-master` (History service) |
| **Jupyter Lab / Notebook** | [http://localhost:8888](http://localhost:8888) | `jupyter` |
| **SQL Server (2022)** | Port `1433` | `sql-server` |

---

## 🚀 Quick Start

### 1. Prerequisites
- Docker & Docker Compose installed.
- Minimum 8GB memory allocated to Docker (12GB+ recommended for smooth Spark execution).

### 2. Startup the Platform
Run the setup script. It pulls images, builds the containers, creates the HDFS log directories, and copies Spark configurations:
```bash
./start_demo.sh
```

### 3. Shut down the Platform
To safely tear down the containers:
```bash
./stop_demo.sh
```

---

## 🔄 Running the ETL Pipeline

### Option A: Run Unified Pipeline Orchestrator (Recommended)
We have added a unified Python orchestrator script that triggers the entire Medallion pipeline (Bronze ➔ Silver ➔ Gold ➔ Analytics) sequentially with timing and progress logging.

To run it inside the Spark Master container:
```bash
docker exec -it spark-master python /Spark-ETL-Scripts/orchestrate.py
```
*(Make sure to copy the scripts to the container or map the volume if needed).*

### Option B: Run via Jupyter Notebooks
1. Access the Jupyter environment at [http://localhost:8888](http://localhost:8888).
2. Open the files in the `work/` directory (`notebooks/` locally).
3. Execute the notebooks in sequence:
   - `Bronze-Schema/` notebooks (DimCustomer, DimDate, DimEmployee, DimProduct, FactSales)
   - `Silver-Schema/` notebooks
   - `Gold-Schema/Business-Logic.ipynb`

---

## 🔌 Connecting to the Cluster

### Hive (Beeline CLI)
Connect to HiveServer2 inside the cluster:
```bash
beeline -u jdbc:hive2://localhost:10000/default -n hive -p hive
```

### Spark Shell
Open the Scala-based interactive Spark terminal:
```bash
docker exec -it spark-master spark/bin/spark-shell
```

To verify metastore tables inside the Spark Shell:
```scala
spark.sql("SHOW DATABASES").show()
spark.sql("USE silver")
spark.sql("SHOW TABLES").show()
```

---

## 📂 Configuration Files
Custom Spark/Hive configuration files are located under:
- `images/spark-master/config/hive-site.xml` — Configures Spark connection to Hive Metastore via Thrift (`thrift://hive-metastore:9083`).
- `images/spark-master/config/spark-defaults.conf` — Configures Spark session memory allocation and Spark History log locations in HDFS (`hdfs://namenode:9000/user/spark/applicationHistory`).
