# MLOps Demo Project – Churn Prediction API

## Estrutura
| Pasta | Conteúdo |
|-------|----------|
| train/ | Script reprodutível + artifact versioning |
| serve/ | FastAPI app (/predict + /health) |
| infra/ | Dockerfile, configs AWS |
| .github/workflows/ | CI pipeline |

## Como rodar
```bash
make build && make run
curl http://localhost:8080/health
```
