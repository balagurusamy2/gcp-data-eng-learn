# gcp-data-eng-learn

Small GCP experiments, one folder each. Every experiment has its own code,
container and pipelines, and runs as a private Cloud Run service in the dev
project.

| Experiment | What it shows |
| --- | --- |
| [simple-cloud-function](experiments/simple-cloud-function) | A private HTTP endpoint |
| [simple-gcs-trigger-cloudrun](experiments/simple-gcs-trigger-cloudrun) | A file upload that triggers a service |

Infrastructure and access are not here: they are Terraform in the
`gcp-terraform` repository.

## Add an experiment

1. **Infrastructure first.** In `gcp-terraform`, add `envs/dev/exp_<name>.tf`
   and merge it, so the service exists.
2. **Then code, here.** Copy an experiment folder to `experiments/<name>`.
3. Copy `templates/experiment/ci.yml` and `cd.yml` to
   `.github/workflows/<name>-ci.yml` and `<name>-cd.yml`, and copy the
   `Dockerfile` into the folder.
4. Replace `__NAME__` with the folder name, `__TARGET__` with your function and
   `__SIGNATURE__` with `http` or `cloudevent`.

The service name must equal the folder name. Each experiment's pipelines run only
when its own files change.

## Repository variables

Set these under Settings, Secrets and variables, Actions, Variables. They come
from `terraform output app_repository_variables` in `gcp-terraform`, and are
identifiers, not secrets: `GCP_APPS_WIF_PROVIDER`, `GCP_CICD_SA`,
`DEV_PROJECT_ID`, `GCP_REGION`, `ARTIFACT_REGISTRY`.
