pipeline {
    agent any

    environment {
        DATA_DIR = "${WORKSPACE}/jenkins-data"
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code'
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                echo 'Setting up Python environment'
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/pip install pytest
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running application tests'
                sh '.venv/bin/pytest -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying Flask application'

                sh '''
                    mkdir -p "$DATA_DIR"

                    if [ -f "$DATA_DIR/app.pid" ]; then
                        OLD_PID=$(cat "$DATA_DIR/app.pid")
                        kill "$OLD_PID" 2>/dev/null || true
                        sleep 2
                    fi

                    nohup env \
                        DATA_DIR="$DATA_DIR" \
                        JENKINS_NODE_COOKIE=dontKillMe \
                        .venv/bin/flask --app app run \
                        --host 0.0.0.0 \
                        --port 5001 \
                        > "$DATA_DIR/app.log" 2>&1 &

                    echo $! > "$DATA_DIR/app.pid"
                '''
            }
        }

        stage('Verify') {
            steps {
                echo 'Verifying deployed application'

                sh '''
                    RESPONSE=""

                    for i in $(seq 1 15); do
                        if RESPONSE=$(curl -fsS http://localhost:5001); then
                            break
                        fi
                        sleep 2
                    done

                    if [ -z "$RESPONSE" ]; then
                        echo "Application verification failed"
                        cat "$DATA_DIR/app.log"
                        exit 1
                    fi

                    echo "Application response:"
                    echo "$RESPONSE"

                    echo "$BUILD_NUMBER" > version.txt
                '''

                archiveArtifacts artifacts: 'app.py,requirements.txt,test_app.py,Jenkinsfile,version.txt,jenkins-data/app.log',
                                 fingerprint: true
            }
        }
    }
}
