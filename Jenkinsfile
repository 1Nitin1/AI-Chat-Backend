@Library("Shared") _
pipeline {
    agent {label 'X'}

    stages {
        stage('Hello') {
            steps{
                script{
                    hello()
                }
            }
        }
        stage('Clone') {
            steps {
                clone("https://github.com/1Nitin1/AI-Chat-Backend.git","master")
            }
        }
        stage('Build') {
            steps {
                docker_build("ai-chat-backend:latest")
            }
        }
        stage('Push') {
            steps {
                dockerhub_push("ai-chat-backend:latest")
            }
        }
        stage('Deploy') {
            steps {
                echo 'Deploying FastAPI AI Chat Backend'

                withCredentials([
                    string(credentialsId: 'groq-api-key', variable: 'GROQ_API_KEY')
                ]) {
                    sh '''
                        docker compose up -d
                    '''
                }
            }
        }
    }
}
