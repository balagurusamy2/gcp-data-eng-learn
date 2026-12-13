# simple-gcs-trigger-cloudrun

Uploading a file to a bucket calls a private Cloud Run service through Eventarc, which logs the file name.

## Run it locally

```powershell
pip install -r requirements.txt -r requirements-dev.txt
```

```powershell
pytest
```

## Try it in GCP

```powershell
gcloud storage cp README.md gs://bala-tf-dev-2026-exp-gcs-trigger/
```

```powershell
gcloud logging read "jsonPayload.message:received" --project bala-tf-dev-2026 --freshness 10m --limit 5
```
