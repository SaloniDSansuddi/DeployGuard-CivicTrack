# DeployGuard – Automated Self-Healing Application Deployment System

## 1. Project Overview

DeployGuard is an automated application deployment and self-healing system built around CivicTrack, a Flask-based civic complaint management website.

The project uses Docker, Kubernetes, Helm, Jenkins, and GitHub to automate application deployment, monitor application health, detect failures, and recover from unhealthy containers.

The main objective is to reduce manual intervention during application failures and demonstrate automated recovery in a containerized environment.

## 2. Project Objectives

- Develop a web application using Python Flask.
- Containerize the application using Docker.
- Deploy the application on Kubernetes.
- Maintain multiple application replicas.
- Monitor application health using liveness and readiness probes.
- Automatically restart unhealthy containers.
- Manage Kubernetes resources using Helm.
- Automate build and deployment using Jenkins.
- Demonstrate deployment rollback when an update fails.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Web framework |
| HTML, CSS, JavaScript | Frontend |
| Docker | Application containerization |
| Kubernetes | Container orchestration and self-healing |
| Helm | Kubernetes package management |
| Jenkins | CI/CD automation |
| Git and GitHub | Version control and source repository |
| ngrok | Exposing local Jenkins for GitHub webhook testing |

## 4. System Architecture

```text
Developer
    |
    v
GitHub Repository
    |
    | GitHub Webhook
    v
Jenkins CI/CD Pipeline
    |
    v
Build Docker Image
    |
    v
Kubernetes Deployment
    |
    v
CivicTrack Application
    |
    v
Kubernetes Service
    |
    v
User Browser
```

Kubernetes monitors the application using health probes. If a container fails its liveness check repeatedly, Kubernetes restarts it automatically.

## 5. Application Features

CivicTrack provides a simple civic complaint submission website.

- Submit a complaint.
- Enter the complainant's name.
- Select a complaint category.
- Enter the location.
- Provide a complaint description.
- View the complaint submission confirmation.

The application also provides a `/health` endpoint for Kubernetes health monitoring.

## 6. Kubernetes Self-Healing

The Kubernetes Deployment is configured with two replicas.

### Liveness Probe

The liveness probe checks the `/health` endpoint.

If the application repeatedly fails this check, Kubernetes restarts the affected container.

### Readiness Probe

The readiness probe checks whether the application is ready to receive traffic.

### Pod Replacement Demonstration

A running pod was manually deleted during testing. Kubernetes automatically created a replacement pod to maintain the desired replica count.

### Failed Health Check Demonstration

The liveness endpoint was temporarily changed from `/health` to `/unhealthy`.

Kubernetes detected repeated failed health checks and restarted the application containers.

After restoring `/health` and upgrading the Helm release, both application pods returned to a healthy state.

## 7. Helm Deployment

A Helm chart was created to manage CivicTrack Kubernetes resources.

Chart location:

`civictrack/civictrack-chart/`

The chart manages resources such as:

- Deployment
- Service
- ServiceAccount

The application is exposed through a NodePort service.

Application URL:

http://localhost:30081

Helm validation and deployment were performed using the Helm Docker image because the local Windows Helm executable was blocked by the system's application-control policy.

## 8. Jenkins CI/CD Pipeline

The Jenkins pipeline performs the following stages:

1. Checkout source code from GitHub.
2. Build a Docker image.
3. Update the Kubernetes Deployment image.
4. Wait for the Kubernetes rollout.
5. Verify the deployed pods.

The Jenkinsfile also includes a rollback mechanism.

If the deployment fails, Jenkins attempts to restore the previous Kubernetes Deployment revision.

A deliberately incorrect image deployment was tested, and the rollback mechanism successfully restored the previous deployment.

## 9. Project Directory Structure

```text
DeployGuard/
└── civictrack/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── Jenkinsfile
    ├── .gitignore
    ├── static/
    │   ├── script.js
    │   └── style.css
    ├── templates/
    │   ├── index.html
    │   └── success.html
    ├── k8s/
    │   ├── deployment.yaml
    │   └── service.yaml
    └── civictrack-chart/
        ├── Chart.yaml
        ├── values.yaml
        └── templates/
            ├── deployment.yaml
            ├── service.yaml
            ├── hpa.yaml
            ├── ingress.yaml
            ├── httproute.yaml
            ├── serviceaccount.yaml
            └── other Helm templates
```

## 10. Running the Application

### Run locally

```powershell
cd civictrack
python app.py
```

Open:

http://localhost:5000

### Run using Docker

```powershell
docker build -t civictrack:v1 .
docker run -d -p 5001:5000 --name civictrack-container civictrack:v1
```

Open:

http://localhost:5001

### Deploy using Kubernetes

```powershell
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Open:

http://localhost:30080

### Check Kubernetes pods

```powershell
kubectl get pods
```

### Check Helm deployment

```powershell
kubectl get deployments,pods,services -l app.kubernetes.io/instance=civictrack-helm
```

## 11. Testing and Results

The following demonstrations were successfully performed:

| Test | Result |
|---|---|
| Local Flask application | Successful |
| Docker image build | Successful |
| Docker container execution | Successful |
| Kubernetes deployment | Successful |
| Two-replica deployment | Successful |
| Automatic pod replacement | Successful |
| Liveness probe failure and restart | Successful |
| Helm installation and upgrade | Successful |
| Recovery after restoring health endpoint | Successful |
| Jenkins deployment rollback test | Successful |

## 12. Conclusion

DeployGuard demonstrates how modern DevOps tools can be combined to automate application deployment and improve application availability.

By integrating Docker, Kubernetes, Helm, Jenkins, and GitHub, the project demonstrates containerization, continuous integration and deployment, health monitoring, automatic container recovery, and deployment rollback.

The project provides a practical demonstration of automated self-healing for a Flask-based web application.

## 13. Future Enhancements

- Integrate Prometheus and Grafana for monitoring and visualization.
- Add alert notifications for application failures.
- Configure Horizontal Pod Autoscaling.
- Add automated application testing to the Jenkins pipeline.
- Deploy the application to a cloud Kubernetes environment.
- Add persistent database storage for civic complaints.