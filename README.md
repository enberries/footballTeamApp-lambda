# footballTeamApp-lambda

Flask API structured for AWS Lambda behind API Gateway using Zappa.

- WSGI entrypoint: `run.app`
- Config from env/SSM
- DB via SQLAlchemy (RDS + optional RDS Proxy)
