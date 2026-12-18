
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t civictrack:${BUILD_NUMBER} .'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                script {
                    try {
                        sh 'kubectl set image deployment/civictrack civictrack=civictrack:${BUILD_NUMBER}-bad'
                        sh 'kubectl rollout status deployment/civictrack --timeout=120s'
                    } catch (Exception e) {
                        echo 'Deployment failed! Starting automatic rollback...'
                        sh 'kubectl rollout undo deployment/civictrack'
                        sh 'kubectl rollout status deployment/civictrack --timeout=120s'
                        error 'Deployment failed. Previous version restored.'
                    }
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                sh 'kubectl get pods -l app=civictrack'
            }
        }
    }
}
