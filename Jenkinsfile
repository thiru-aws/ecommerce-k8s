pipeline {
    agent any

    environment {
        REGISTRY = 'docker.io/thiruaws'
        KUBECONFIG = '/var/lib/jenkins/.kube/config'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Images') {
            steps {
                sh '''
                    buildah bud --network=host \
                      -t ${REGISTRY}/ecommerce-frontend:${BUILD_NUMBER} \
                      docker/frontend

                    buildah bud --network=host \
                      -t ${REGISTRY}/ecommerce-backend:${BUILD_NUMBER} \
                      docker/backend
                '''
            }
        }

        stage('Push Images') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKERHUB_USER',
                    passwordVariable: 'DOCKERHUB_TOKEN'
                )]) {
                    sh '''
                        set +x
                        echo "$DOCKERHUB_TOKEN" | buildah login \
                          --username "$DOCKERHUB_USER" \
                          --password-stdin docker.io

                        buildah push \
                          ${REGISTRY}/ecommerce-frontend:${BUILD_NUMBER}

                        buildah push \
                          ${REGISTRY}/ecommerce-backend:${BUILD_NUMBER}

                        buildah logout docker.io
                    '''
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                    helm upgrade --install ecommerce-helm ./ecommerce \
                      --namespace ecommerce-helm \
                      --set-string frontend.image.tag=${BUILD_NUMBER} \
                      --set-string backend.image.tag=${BUILD_NUMBER} \
                      --wait --timeout 5m

                    kubectl rollout status deployment/ecommerce-helm-frontend \
                      -n ecommerce-helm --timeout=180s

                    kubectl rollout status deployment/ecommerce-helm-backend \
                      -n ecommerce-helm --timeout=180s
                '''
            }
        }
    }
}
