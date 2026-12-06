// Jenkinsfile - Entrega 2 (Escenario 5) - Grupo 3
// Pipeline de integración continua para app-clientes (Flask + PostgreSQL)
 
pipeline {
    agent any
 
    // Revisa el repositorio cada 2 minutos y lanza el build solo si hay commits nuevos
    triggers {
        pollSCM('H/2 * * * *')
    }
 
    options {
        disableConcurrentBuilds()   // nombres de contenedor fijos: un build a la vez
        timeout(time: 20, unit: 'MINUTES')
        timestamps()
    }
 
    environment {
        APP_PORT = '5000'
        // Las credenciales se sacan de Jenkins (Manage Jenkins > Credentials), nunca del código
        POSTGRES_DB       = credentials('POSTGRES_DB')        // Secret text
        POSTGRES_USER     = credentials('POSTGRES_USER')      // Secret text
        POSTGRES_PASSWORD = credentials('POSTGRES_PASSWORD')  // Secret text
    }
 
    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git log -1 --pretty="Commit: %h - %s (%an)"'
            }
        }
 
        stage('Build') {
            steps {
                sh 'docker compose version'
                sh 'docker compose build'
                sh 'docker images | grep -E "app|db" || true'
            }
        }
 
        stage('Test') {
            stages {
                stage('Levantar servicios') {
                    steps {
                        // Limpia restos de un build anterior y levanta db y app
                        sh 'docker compose down -v --remove-orphans || true'
                        sh 'docker compose up -d --wait'
                        sh 'docker compose ps'
                    }
                }
                stage('Pruebas unitarias') {
                    steps {
                        sh 'docker compose exec -T app python - < tests/test_unitarias.py'
                    }
                },
                stage('Pruebas de integración') {
                    steps { sh 'docker compose exec -T app python - < tests/test_integracion.py' }
                }
            }
        }
    }
 
    post {
        failure {
            echo 'El build falló. Logs de los contenedores:'
            sh 'docker compose logs --no-color || true'
        }
        success {
            echo 'Build exitoso: imágenes construidas y pruebas aprobadas.'
        }
        always {
            sh 'docker compose down -v --remove-orphans || true'
        }
    }
}
