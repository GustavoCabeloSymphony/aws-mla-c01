# Domain 1 – Data Preparation for ML (28%)
## AWS Services In-Scope

Source: Official MLA-C01 Exam Guide (PDF, pages 5–7, 15–19)

---

### Storage / Data Sources
| Service | Role in Domain 1 |
|---------|-----------------|
| Amazon S3 | Primary dataset store; Transfer Acceleration for ingestion |
| Amazon EBS | Block storage extraction; Provisioned IOPS for high-throughput reads |
| Amazon EFS | Shared file system; mount to training instances |
| Amazon FSx | High-perf file system (NetApp ONTAP); load data into training resource |
| Amazon RDS | Extract structured data for ML pipelines |
| Amazon DynamoDB | Extract semi-structured data |
| Amazon S3 Glacier | Cold/archival data tier |

### Ingestion / Streaming
| Service | Role in Domain 1 |
|---------|-----------------|
| Amazon Kinesis | Streaming data ingestion |
| Amazon Data Firehose | Streaming delivery to S3/Redshift/OpenSearch |
| Amazon Managed Service for Apache Flink | Streaming data transformation |
| Amazon Kinesis Video Streams | Video data ingestion |
| AWS DataSync | Bulk data migration into AWS storage |

### Transformation / Feature Engineering
| Service | Role in Domain 1 |
|---------|-----------------|
| AWS Glue | ETL, data catalog, Spark-based transformation |
| AWS Glue DataBrew | No-code data cleaning and preparation |
| AWS Glue Data Quality | Validating data quality rules |
| Amazon EMR | Spark/Hadoop at scale for large transformations |
| AWS Lambda | Lightweight streaming data transforms |
| Amazon SageMaker Data Wrangler | Visual data prep and feature engineering |
| Amazon SageMaker Feature Store | Feature creation, storage, and retrieval |

### Labeling / Annotation
| Service | Role in Domain 1 |
|---------|-----------------|
| Amazon SageMaker Ground Truth | Managed data labeling with ML-assisted annotation |
| Amazon Mechanical Turk | Human workforce for data labeling |
| Amazon Augmented AI (A2I) | Human review workflows for ML predictions |

### Data Integrity / Bias / Compliance
| Service | Role in Domain 1 |
|---------|-----------------|
| Amazon SageMaker Clarify | Pre-training bias metrics (CI, DPL) |
| Amazon Macie | PII/PHI detection in S3 |
| AWS Key Management Service (KMS) | Data encryption at rest |
| AWS Secrets Manager | Credential management for data access |
| AWS IAM | Access control to data sources |

### Query / Analytics
| Service | Role in Domain 1 |
|---------|-----------------|
| Amazon Athena | Serverless SQL over S3 data |
| Amazon Redshift | Data warehouse for structured ML datasets |
| Amazon OpenSearch Service | Search and analytics on ingested data |
| AWS Lake Formation | Data lake governance and access control |

---

## Key Concepts per Task

### Task 1.1 – Ingest and store data
- Data formats: Parquet, JSON, CSV, ORC, Avro, RecordIO
- Storage tradeoffs: S3 (object) vs EBS (block) vs EFS (file) vs FSx (HPC file)
- Streaming vs batch ingestion patterns

### Task 1.2 – Transform data and feature engineering
- Techniques: outlier treatment, imputation, one-hot encoding, normalization, tokenization
- Tools: Glue, DataBrew, EMR Spark, SageMaker Data Wrangler, Feature Store

### Task 1.3 – Ensure data integrity
- Bias metrics: Class Imbalance (CI), Difference in Proportions of Labels (DPL)
- Strategies: synthetic data generation, resampling, shuffling, augmentation
- Compliance: PII (Macie), PHI, data residency, encryption (KMS)
