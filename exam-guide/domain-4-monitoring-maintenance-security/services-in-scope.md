# Domain 4 – ML Solution Monitoring, Maintenance, and Security (24%)
## AWS Services In-Scope

Source: Official MLA-C01 Exam Guide (PDF, pages 12–14, 18–19)

---

### Model Monitoring
| Service | Role in Domain 4 |
|---------|-----------------|
| Amazon SageMaker Model Monitor | Data quality, model quality, bias drift, feature attribution drift |
| Amazon SageMaker Clarify | Detect distribution shift; explainability monitoring in production |
| Amazon SageMaker (A/B testing) | Shadow variants and production variant comparison |

### Observability / Logging
| Service | Role in Domain 4 |
|---------|-----------------|
| Amazon CloudWatch | Metrics, alarms, dashboards for infrastructure and endpoints |
| Amazon CloudWatch Logs | Structured log aggregation; Logs Insights queries |
| AWS CloudTrail | Audit trail; trigger retraining on data change events |
| AWS X-Ray | Distributed tracing for latency in inference pipelines |
| Amazon EventBridge | Event-driven monitoring; invoke retraining on drift detection |

### Dashboarding / Visualization
| Service | Role in Domain 4 |
|---------|-----------------|
| Amazon QuickSight | Business dashboards for model performance KPIs |
| Amazon CloudWatch Dashboards | Operational real-time monitoring |

### Cost Management
| Service | Role in Domain 4 |
|---------|-----------------|
| AWS Cost Explorer | Analyze and visualize ML spending trends |
| AWS Budgets | Set cost/usage thresholds; alert on overruns |
| AWS Billing and Cost Management | Consolidated billing; cost allocation reports |
| AWS Trusted Advisor | Cost optimization recommendations; rightsizing |
| AWS Compute Optimizer | Instance type rightsizing for EC2 and SageMaker |
| SageMaker AI Inference Recommender | Benchmark and select optimal instance type for inference |

### Infrastructure Optimization
| Service | Role in Domain 4 |
|---------|-----------------|
| AWS Auto Scaling | Scale endpoints to match demand |
| Amazon EC2 (Spot/Reserved/On-Demand) | Purchasing option optimization for training |
| SageMaker AI Savings Plans | Committed use discounts for SageMaker |

### Security / IAM
| Service | Role in Domain 4 |
|---------|-----------------|
| AWS IAM | Least-privilege roles and policies; SageMaker Role Manager |
| AWS KMS | Encryption at rest for model artifacts, S3, EBS |
| AWS Secrets Manager | Manage credentials for ML pipeline integrations |
| Amazon Macie | Detect PII/PHI in S3 data used for training/inference |
| Amazon VPC | Network isolation; private endpoints; security groups; subnets |

### Audit / Compliance
| Service | Role in Domain 4 |
|---------|-----------------|
| AWS Config | Continuous compliance monitoring of resource configurations |
| AWS CloudTrail | Immutable audit log for all AWS API activity |
| AWS Organizations | Multi-account governance and SCP enforcement |
| AWS Service Catalog | Approved ML infrastructure templates |
| AWS Systems Manager | Parameter Store; patch management for ML instances |

### Notifications
| Service | Role in Domain 4 |
|---------|-----------------|
| AWS Chatbot | CloudWatch alarm notifications to Slack/Teams |
| Amazon SNS | Alerting on pipeline failures and drift detection |

---

## Key Concepts per Task

### Task 4.1 – Monitor model inference
- Drift types: data drift (covariate shift), concept drift, label drift
- SageMaker Model Monitor schedule types: data quality, model quality, bias drift, feature attribution drift
- Baselining: capture baseline statistics from training data
- A/B testing with shadow variants
- Anomaly detection in inference workflows

### Task 4.2 – Monitor and optimize infrastructure
- Key metrics: CPU/GPU utilization, invocations/instance, model latency, error rate
- CloudWatch alarms → Auto Scaling triggers
- CloudTrail → EventBridge → retraining pipeline
- Rightsizing: Compute Optimizer + SageMaker Inference Recommender
- Cost levers: Spot Instances (training), Reserved Instances, Savings Plans
- Tagging strategy for cost allocation

### Task 4.3 – Secure AWS resources
- IAM least privilege: SageMaker Role Manager, resource-based policies, bucket policies
- Network: VPC with private subnets, VPC endpoints, no public internet for SageMaker endpoints
- Encryption: KMS CMKs for S3/EBS/SageMaker artifacts; Secrets Manager for credentials
- Monitoring/auditing: CloudTrail + CloudWatch Logs + Config rules
- CI/CD security: secrets in Secrets Manager, signed container images
