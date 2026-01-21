
# ClimSystems Azure Demo

## Local run
docker build -t climsystems-azure-demo .
docker run -p 8000:8000 -e DATA_DIR=/data -v $(pwd)/data:/data climsystems-azure-demo

## Health
http://localhost:8000/api/health

## Azure
Deploy with Azure Container Apps, mount Azure Files at /data.
