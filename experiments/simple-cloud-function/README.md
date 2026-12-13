# simple-cloud-function

A private HTTP endpoint that greets you, run as a container on Cloud Run. Without a token it answers 403.

## Run it locally

```powershell
pip install -r requirements.txt -r requirements-dev.txt
```

```powershell
pytest
```

## Try it in GCP

```powershell
$url = gcloud run services describe simple-cloud-function --region us-central1 --project bala-tf-dev-2026 --format "value(status.url)"
```

```powershell
curl.exe -H "Authorization: Bearer $(gcloud auth print-identity-token)" "$url/?name=you"
```
