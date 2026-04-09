# Semana 2 – Pipeline de Produção

## Stack AWS
- S3 – artefatos do modelo
- ECR – imagem Docker
- ECS/Fargate ou SageMaker Endpoint – inferência

## Tarefas
- [ ] Script de treinamento reprodutível
- [ ] Separação train/ serve/ infra/
- [ ] Versionamento de artefatos
- [ ] Makefile padronizado
- [ ] CI com GitHub Actions (build + push ECR)
- [ ] Deploy funcional (ECS ou SageMaker)
- [ ] SageMaker Pipelines hands-on básico
