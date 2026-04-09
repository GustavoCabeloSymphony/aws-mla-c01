# Domain 3 – Deployment and Orchestration of ML Workflows (22%)
## AWS Services In-Scope

Source: Official MLA-C01 Exam Guide (PDF, pages 10–12, 16–17)

---

### Model Serving / Inference Endpoints
| Service | Role in Domain 3 |
|---------|-----------------|
| Amazon SageMaker | Real-time, serverless, async, batch endpoints; multi-model/multi-container; Neo (edge) |
| AWS Lambda | Serverless inference; lightweight models behind endpoints |
| Amazon EC2 | Custom inference servers (GPU/CPU) |
| AWS Batch | Batch inference at scale |
| AWS Serverless Application Repository | Pre-built serverless inference patterns |

### Containers
| Service | Role in Domain 3 |
|---------|-----------------|
| Amazon ECR | Container image registry (BYOC for SageMaker) |
| Amazon ECS | Managed container deployment for inference |
| Amazon EKS | Kubernetes-based ML serving |

### IaC / Infrastructure Scripting
| Service | Role in Domain 3 |
|---------|-----------------|
| AWS CloudFormation | Infrastructure as code; stack provisioning and communication |
| AWS CDK | Programmatic IaC with type-safe constructs |

### CI/CD Pipelines
| Service | Role in Domain 3 |
|---------|-----------------|
| AWS CodePipeline | End-to-end CI/CD pipeline orchestration |
| AWS CodeBuild | Build and test automation (Docker build, unit/integration tests) |
| AWS CodeDeploy | Deployment automation; blue/green, canary, linear strategies |
| AWS CodeArtifact | Artifact/package registry for ML dependencies |

### ML Workflow Orchestration
| Service | Role in Domain 3 |
|---------|-----------------|
| Amazon SageMaker Pipelines | Native ML pipeline DAGs (train → eval → register → deploy) |
| Amazon MWAA (Apache Airflow) | General-purpose workflow orchestration for ML |
| AWS Step Functions | Serverless workflow; model retraining triggers |
| Amazon EventBridge | Event-driven triggers for retraining and pipeline invocation |

### Networking
| Service | Role in Domain 3 |
|---------|-----------------|
| Amazon VPC | Isolate SageMaker endpoints; private subnets; security groups |
| Amazon API Gateway | REST/HTTP API in front of Lambda or SageMaker endpoints |
| Amazon CloudFront | Edge caching for model-serving APIs |
| AWS Direct Connect | Dedicated network for on-premises to AWS |

### Messaging / Event-Driven
| Service | Role in Domain 3 |
|---------|-----------------|
| Amazon SQS | Queue for async inference requests |
| Amazon SNS | Notifications for pipeline events (success/failure) |

### Auto Scaling
| Service | Role in Domain 3 |
|---------|-----------------|
| AWS Auto Scaling | Endpoint scaling policies (demand-based, time-based) |
| Amazon CloudWatch | Metrics for scaling triggers (CPU, invocations/instance, latency) |

---

## Key Concepts per Task

### Task 3.1 – Select deployment infrastructure
- Endpoint types: real-time, serverless, asynchronous, batch
- Multi-model endpoints vs multi-container
- Edge deployment: SageMaker Neo
- Orchestrator selection: Airflow (MWAA) vs SageMaker Pipelines
- Deploy targets: SageMaker, ECS, EKS, Lambda, Kubernetes

### Task 3.2 – Create and script infrastructure
- On-demand vs provisioned resources tradeoff
- Auto scaling policies: target tracking, step scaling
- BYOC with SageMaker: ECR + custom Docker
- CloudFormation vs CDK: when to use each
- VPC endpoint configuration for SageMaker (no public internet)

### Task 3.3 – CI/CD pipelines
- Deployment strategies: blue/green, canary, linear
- Git branching models: Gitflow, GitHub Flow
- Pipeline stages: source → build → test → deploy
- Automated retraining triggers via EventBridge
- Integration, unit, and end-to-end test automation in CodeBuild
