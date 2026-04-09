# Domain 2 – ML Model Development (26%)
## AWS Services In-Scope

Source: Official MLA-C01 Exam Guide (PDF, pages 7–9, 17)

---

### Core ML Platform
| Service | Role in Domain 2 |
|---------|-----------------|
| Amazon SageMaker | Training jobs, script mode, built-in algorithms, model registry, AMT, Debugger, Clarify |
| SageMaker JumpStart | Foundation models, pre-built solution templates, fine-tuning |
| SageMaker Automatic Model Tuning (AMT) | Hyperparameter optimization (random search, Bayesian) |
| SageMaker Model Debugger | Debug training convergence; tensor analysis |
| SageMaker Clarify | Bias detection, explainability, SHAP values |
| SageMaker Model Registry | Model versioning, approval workflows, audit trail |

### Foundation Models / Generative AI
| Service | Role in Domain 2 |
|---------|-----------------|
| Amazon Bedrock | Foundation models, fine-tuning with custom datasets, model evaluation |

### AI Services (pre-built, no custom training required)
| Service | Use case |
|---------|---------|
| Amazon Comprehend | NLP: entity recognition, sentiment, classification |
| Amazon Comprehend Medical | Clinical NLP, PHI detection |
| Amazon Rekognition | Image/video analysis |
| Amazon Translate | Machine translation |
| Amazon Transcribe | Speech-to-text |
| Amazon Textract | Document text and form extraction |
| Amazon Polly | Text-to-speech |
| Amazon Lex | Conversational AI / chatbots |
| Amazon Kendra | Intelligent enterprise search |
| Amazon Personalize | Recommendation systems |
| Amazon Fraud Detector | Fraud detection ML |
| Amazon Lookout for Metrics | Anomaly detection in metrics |
| Amazon Lookout for Equipment | Industrial equipment anomaly detection |
| Amazon Lookout for Vision | Visual inspection anomaly detection |
| Amazon DevOps Guru | Operational anomaly detection |
| Amazon CodeGuru | Code quality and profiling |
| Amazon Q | Generative AI assistant |

### Human-in-the-Loop
| Service | Role in Domain 2 |
|---------|-----------------|
| Amazon Augmented AI (A2I) | Human review of low-confidence model predictions |
| Amazon Mechanical Turk | Human workforce for evaluation datasets |

### Compute / Storage for Training
| Service | Role in Domain 2 |
|---------|-----------------|
| Amazon EC2 | Custom training instances (GPU/CPU) |
| Amazon EFS | Shared storage mounted across training cluster |
| Amazon FSx | High-performance training data loading |
| Amazon S3 | Model artifact storage |
| AWS Batch | Batch training job management |
| AWS HealthLake | FHIR-compliant health data for medical ML |

---

## Key Concepts per Task

### Task 2.1 – Choose a modeling approach
- SageMaker built-in algorithms: XGBoost, Linear Learner, BlazingText, DeepAR, etc.
- Buy vs build vs use foundation model decision
- Interpretability considerations during algorithm selection
- Cost vs performance tradeoffs

### Task 2.2 – Train and refine models
- Training elements: epoch, steps, batch size, learning rate
- Distributed training: data parallelism, model parallelism
- Regularization: dropout, weight decay, L1/L2
- Hyperparameter tuning: SageMaker AMT (random search, Bayesian optimization)
- Fine-tuning: Bedrock, SageMaker JumpStart with custom datasets
- Model compression: pruning, feature selection, data type alteration
- Ensemble methods: stacking, boosting
- Model versioning: SageMaker Model Registry

### Task 2.3 – Analyze model performance
- Metrics: F1, precision, recall, RMSE, ROC-AUC, confusion matrix
- Overfitting vs underfitting detection
- SageMaker Clarify: bias report, explainability (SHAP)
- SageMaker Debugger: convergence debugging
- Shadow variants for A/B comparison
- Reproducible experiments
