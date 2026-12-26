231001082 - Kailash T S - Devops capstone project

Initial setup
1. Create project directory
   ```
   mkdir devops-final
   ```
2. Create starter files
   ```
   touch app.py requirements.txt
   ```
3. Add the contents of app.py
   
```
import os
from flask import Flask

app = Flask(__name__)

DATA_FILE = os.path.join(os.getenv("DATA_DIR", "/data"), "visits.txt")

@app.route("/")
def hello():
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    count = 0

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            count = int(f.read() or 0)

    count += 1

    with open(DATA_FILE, "w") as f:
        f.write(str(count))

    greeting = os.getenv("GREETING", "Hello from Python")

    return f"{greeting}! Visits: {count}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```
4. Add requirements.txt
```
flask
```
<img width="1505" height="436" alt="image" src="https://github.com/user-attachments/assets/03bc2636-ac60-4880-a73c-e466111b3905" />
<img width="1918" height="663" alt="image" src="https://github.com/user-attachments/assets/19f37b9a-76a4-4f34-b528-aaacdf910ee6" />
<img width="1918" height="52" alt="image" src="https://github.com/user-attachments/assets/5ad9466a-5cd3-4b94-abb8-94bc591cadb7" />

Question 1:
1. Backlog screenshot with 6 user stories
   <img width="1918" height="907" alt="image" src="https://github.com/user-attachments/assets/241e96ac-fedc-4864-bf5a-a1d87fe1ab9e" />

2. Board screenshot before completion
   <img width="1918" height="886" alt="image" src="https://github.com/user-attachments/assets/888ca3b8-d33e-4348-8f8b-80bddbf9631d" />

3. Board screenshot after completion
   <img width="1918" height="896" alt="image" src="https://github.com/user-attachments/assets/377d62a4-9a28-4203-a7d0-0bdb893caa6a" />

Question 2:
1. Docker version and system configuration
   ```
   docker --version
   docker info
   ```
2. We can run nginx container named web-test with host port 8081 with the following command
   ```
   docker run -d --name web-test -p 8081:80 nginx:alpine
   ```
3. Listing the containers, its logs and can open the shell inside it using the following command
   ```
   docker ps
   docker logs web-test
   docker exec -it web-test sh
   docker inspect web-test
   ```
4. To stop, restart and remove the container, the following command is used
   ```
   docker stop web-test
   docker start web-test
   docker restart web-test
   docker rm web-test
   ```
5. Difference between Image and Container\
   A Docker image is a read-only template containing the application code, dependencies and instructions required to run an application.\
   A container is a running instance of a Docker image. It provides an isolated environment where the application executes.\
   Example:
   - Image: Nginx image.
   - Container: A running Nginx server created from that image.

   <img width="1812" height="848" alt="image" src="https://github.com/user-attachments/assets/7ca54d9d-2df4-4e1d-a9c0-614a8dbc5dcc" />
   <img width="1875" height="958" alt="image" src="https://github.com/user-attachments/assets/c1a99401-be71-47bb-b7d2-161f1949ca2c" />
   <img width="1915" height="935" alt="image" src="https://github.com/user-attachments/assets/a65f960c-e2e2-4747-8b7c-0ff4791f370b" />
   <img width="1918" height="636" alt="image" src="https://github.com/user-attachments/assets/25e57b40-9d0f-400a-8b3d-f0270febc8ac" />

Question 3:
1. To pull python slim image and nginx image
   ```
   docker pull python:3.12-slim
   docker pull nginx:alpine
   ```
2. To pull python image and compare the size
   ```
   docker pull python:3.12
   docker images
   ```
3. Show image digest
   ```
   docker image inspect python:3.12-slim --format '{{index .RepoDigests 0}}'
   DIGEST=$(docker image inspect python:3.12-slim --format '{{index .RepoDigests 0}}')
   docker pull "$DIGEST"
   ```
4. The latest tag does not necessarily mean the newest stable or safest version.

   Its main problem is that it can point to different image versions over time.
   
   For example:
   - Today, latest may point to version 1.
   - Tomorrow, it may point to version 2.
   - The new version may introduce bugs or compatibility issues.
   Therefore, production environments should use specific version tags or image digests to ensure consistent deployments.

   <img width="1386" height="732" alt="image" src="https://github.com/user-attachments/assets/ede9feb9-b699-4f39-89f4-9c3ea4e3d301" />
   <img width="1918" height="157" alt="image" src="https://github.com/user-attachments/assets/8200a89a-5952-477f-a1c7-8d65da2257bf" />

Question 4:
1. Dockerfile
   <img width="660" height="517" alt="image" src="https://github.com/user-attachments/assets/127f5790-f16f-405d-8206-eb4300989151" />
2. .dockerignore file
   <img width="793" height="123" alt="image" src="https://github.com/user-attachments/assets/e1be5f13-1785-45a1-945a-0c56f9464aa6" />
3. Building the application
   ```
   docker build -t hello-app:v1 .
   ```
4. Running the application
   ```
   docker run -d --name hello-v1 -p 5000:5000 hello-app:v1
   ```
5. Testing the application
   ```
   curl http://localhost:5000
   ```
6. Building the next version
   ```
   docker build -t hello-app:v2 .
   ```
7. Tagging the application
   ```
   docker tag hello-app:v2 kailashts/hello-app:v2
   ```
8. Pusshing the application
   ```
   docker push kailashts/hello-app:v2
   ```
<img width="1918" height="462" alt="image" src="https://github.com/user-attachments/assets/38e65dc2-2955-4a77-a6ca-1f5b09db1e2f" />
<img width="1918" height="103" alt="image" src="https://github.com/user-attachments/assets/19034b6c-5b45-4eb7-8020-ab378d4f8ed0" />
<img width="1918" height="693" alt="image" src="https://github.com/user-attachments/assets/290e848a-a485-4835-9703-a81ea0020e24" />

Docker hub link:
[Hello-app](https://hub.docker.com/r/kailashts/hello-app)

Question 5:
1. Create a named volume hello-data
   ```
   docker volume create hello-data
   ```
2. Run the application with volume
   ```
   docker run -d --name volume-test1 -p 5004:5000 -v hello-data:/data hello-app:v2
   ```
3. Calling the application 5 times
   ```
   curl http://localhost:5004
   curl http://localhost:5004
   curl http://localhost:5004
   curl http://localhost:5004
   curl http://localhost:5004
   ```
4. Remove the container
   ```
   docker stop volume-test1
   docker rm volume-test1
   ```
5. Create another with same volume
   ```
   docker run -d --name volume-test2 -p 5004:5000 -v hello-data:/data hello-app:v2
   ```
6. Call the application
   ```
   curl http://localhost:5004
   ```
   The count should continue from the previous removed container
7. Inspect the volume
   ```
   docker volume inspect hello-data
   ```
8. Test bind mount
   ```
   echo "Hello from host machine" > host-file.txt
   docker run --rm -v "$(pwd)":/app -w /app python:3.12-slim
   cat host-file.txt
   ```
9. Update the host message and run the same run command. Now we will get the updated message
10. Comparision of Named volume and Bind Mount
    | Named Volume |	Bind Mount |
    | --- | --- |
    | Managed by Docker	| Managed by the user |
    | Stored in Docker's storage location	| Stored at a specified host path |
    | Suitable for persistent application data	| Suitable for development |
    | Easier to manage	| Gives direct access to host files |

    <img width="1918" height="342" alt="image" src="https://github.com/user-attachments/assets/92c41779-de23-4601-aea5-2cc6b3298000" />

    <img width="1918" height="237" alt="image" src="https://github.com/user-attachments/assets/cf79c366-5d79-4ade-be84-02c83098e01b" />

    <img width="1918" height="501" alt="image" src="https://github.com/user-attachments/assets/c53cd239-b9ed-4e2c-bcd4-5973c3ca4e03" />

Question 6:
1. Create a custom bridge network
   ```
   docker network create hello-net
   ```
2. Run the application using the created network
   ```
   docker run -d --name web1 --network hello-net hello-app:v2
   ```
3. Run the second application container
   ```
   docker run -d --name web2 --network hello-net hello-app:v2
   ```
4. Access web1 from web2
   ```
   docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
   ```
5. Stop and remove the containers
   ```
   docker rm -f web1 web2
   ```
6. Create both containers from default network
   ```
   docker run -d --name web1 hello-app:v2
   docker run -d --name web2 hello-app:v2
   ```
7. Trying accessing web1 from web 2
   ```
   docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
   ```
   This command won't pass
8. Inspecting hello-net
   ```
   docker network inspect hello-net
   ```

Explanation on why name resolution failed on default bridge:
 - Docker's default bridge network does not provide automatic container-name DNS resolution in the same way as user-defined bridge networks.
 - User-defined bridge networks provide automatic DNS resolution, allowing containers to communicate using their container names.

<img width="1918" height="383" alt="image" src="https://github.com/user-attachments/assets/544b7ddc-9ece-4a0e-99d7-b79ea550f804" />

<img width="1918" height="957" alt="image" src="https://github.com/user-attachments/assets/575c6fe1-1995-43dd-be75-a552c4622b37" />

Question 7:
1. Create required files
   ```
   touch docker-compose.yml .env
   ```
2. Configure .env and add the file contents
   ```
   GREETING=Hello from Docker Compose
   ```
3. Configure docker-compose.yml
   <img width="1918" height="887" alt="image" src="https://github.com/user-attachments/assets/018cff03-478a-42a4-a611-44ad71356881" />
4. Start the application
   ```
   docker compose up -d --build
   ```
5. Test both services
   ```
   curl http://localhost:5000
   curl http://localhost:5003
   ```

   Building image
   <img width="1918" height="807" alt="image" src="https://github.com/user-attachments/assets/3b8dfebd-2d17-47d2-a923-7e461688d6f7" />

   Checking logs
   <img width="1918" height="152" alt="image" src="https://github.com/user-attachments/assets/2bebea87-a992-4733-bd80-598a477193c4" />

   <img width="1918" height="491" alt="image" src="https://github.com/user-attachments/assets/e90ae4c5-b09f-4d87-86c3-f54ebe5e3ce4" />

   Response from both services:
   <img width="1918" height="77" alt="image" src="https://github.com/user-attachments/assets/ac0566f5-7ab7-440c-aed3-cc7ce12fea5b" />

Question 8:
1. Start Minikube
   ```
   minikube start --driver=docker
   ```
2. Show cluster information
   ```
   kubectl cluster-info
   ```
3. Show nodes and system pods
   ```
   kubectl get nodes
   kubectl get pods -n kube-system
   ```
4. Create namespace named capstone
   ```
   kubectl create namespace capstone
   ```
5. Load Docker image into Minikube
   ```
   minikube image load hello-app:v2
   minikube image ls
   ```
6. Explanation: Kubernetes Components
   
   API Server\
   The API Server is the main entry point for Kubernetes. It receives and processes requests from users and other components.
   
   Scheduler\
   The Scheduler decides which worker node should run a newly created pod.
   
   etcd\
   etcd is a distributed key-value store that maintains Kubernetes cluster configuration and state.
   
   Kubelet\
   Kubelet runs on each worker node and ensures that the containers specified in pod definitions are running properly.

   Initial setup of minikube
   <img width="1918" height="856" alt="image" src="https://github.com/user-attachments/assets/fb2e474b-f118-4143-ab5b-c47c670e3303" />

   Loading the app to minikube and verification
   <img width="1918" height="348" alt="image" src="https://github.com/user-attachments/assets/f0f2486d-ad2b-4d28-aac0-afca99cadb10" />

Question 9:
1. Create kubernetes directory
   ```
   mkdir -p kubernetes
   cd kubernetes
   ```
2. Create deployment.yaml
   ```
   vim deployement.yaml
   ```
   <img width="1775" height="937" alt="image" src="https://github.com/user-attachments/assets/454c01c7-20ef-4499-ae8f-9b9cb31b41a3" />
3. Apply deployement and verify
   ```
   kubectl apply -f deployment.yaml
   kubectl get deployments -n capstone
   ```
4. Show pods
   ```
   kubectl get pods -n capstone
   ```
5. Create service.yaml
   <img width="765" height="372" alt="image" src="https://github.com/user-attachments/assets/f5be58ae-df22-40a9-90ef-8184a9490223" />
6. Apply and verify service
   ```
   kubectl apply -f service.yaml
   kubectl get services -n capstone
   ```
7. Open application
   ```
   minikube service hello-service -n capstone
   ```
8. Scale to 4 replicas
   ```
   kubectl scale deployment hello-app --replicas=4 -n capstone
   kubectl get pods -n capstone
   ```
9. Delete one pod
    ```
    kubectl get pods -n capstone
    kubectl delete pod hello-app-77f55ddcd6-d5wsn -n capstone
    ```
10. Verify again with the same command. The deleted pod will be replaced by another new pod which is automatically created
11. Perform rollout update
    ```
    docker build -t hello-app:v3 .
    minikube image load hello-app:v3
    kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
    kubectl rollout status deployment/hello-app -n capstone
    kubectl rollout history deployment/hello-app -n capstone
    kubectl rollout undo deployment/hello-app -n capstone
    kubectl rollout status deployment/hello-app -n capstone
    kubectl describe deployment hello-app -n capstone
    ```

    <img width="1911" height="697" alt="image" src="https://github.com/user-attachments/assets/515436e3-b06a-42c6-a650-ebb01a47e202" />
    Scaling
    <img width="1918" height="563" alt="image" src="https://github.com/user-attachments/assets/ae19cb57-53d4-455c-bfa0-640e3d1d7e88" />

    Performing rollout update
    <img width="1918" height="645" alt="image" src="https://github.com/user-attachments/assets/5ea8a2ce-8aef-4531-a9e3-2e0d47134aae" />
    <img width="1918" height="398" alt="image" src="https://github.com/user-attachments/assets/a3f21ffe-37e1-4eac-b695-5f178d3de0ae" />

    App respomse
    <img width="1918" height="966" alt="image" src="https://github.com/user-attachments/assets/93301a85-d3b5-44d2-b072-b8c7b568e751" />
    <img width="1918" height="192" alt="image" src="https://github.com/user-attachments/assets/205355dc-a370-465a-bc41-1c5060f14c27" />

Question 10:
1. Create PVC file inside kubernetes directory
   ```
   cd kubernetes
   nano pvc.yaml
   ```
   <img width="1147" height="327" alt="image" src="https://github.com/user-attachments/assets/4ea18807-4b9b-482f-b472-7ad1f375f997" />

2. Apply PVC and verify
   ```
   kubectl apply -f pvc.yaml
   kubectl get pvc -n capstone
   ```
3. Scale deployment to one replica
   ```
   kubectl scale deployment hello-app --replicas=1 -n capstone
   ```
4. Update deployment.yaml by making it use the DATA_DIR /data volume

5. Create config map
   ```
   echo "This is Kubernetes ConfigMap data" > config.txt
   kubectl create configmap hello-config --from-file=config.txt -n capstone
   kubectl get configmaps -n capstone
   ```
6. Apply modified deployement
   ```
   kubectl apply -f deployment.yaml
   kubectl rollout status deployment/hello-app -n capstone
   ```
7. Test persistent storage
   ```
   kubectl get pods -n capstone
   curl httpcurl http://127.0.0.1:8080
   ```
   We can see Hello from DOCKER version 2! Visits: 46\

   Now delete the pod
   ```
   kubectl delete pod hello-app-6b78fd5646-gm47p -n capstone
   kubectl get pods -n capstone
   ```
   Now wait for replacement and test again\
   The visit count should continue from the previous value because /data is mounted using the PVC.

8. emptyDir vs PersistentVolumeClaim

   | emptyDir | PersistentVolumeClaim |
   | --- | --- |
   | Temporary storage	| Persistent storage |
   | Created when a pod starts |	Requests storage from a PersistentVolume |
   | Deleted when the pod is removed |	Data can survive pod deletion 
   | Shared between containers in the same pod | Can be used by pods according to access mode |\

   <img width="1918" height="606" alt="image" src="https://github.com/user-attachments/assets/b10f6afe-7b33-4393-8c5f-58e242283947" />

Question 11:
1. Create ansible directory
   ```
   mkdir ansible
   cd ansible
   ```
2. Create required files
   ```
   touch inventory deploy.yml
   ```
3. Add the contents in inventory
   <img width="968" height="91" alt="image" src="https://github.com/user-attachments/assets/b518bd27-fbd3-4241-bdb1-2757b5d0442e" />
4. Add the contents to deploy.yml
   <img width="742" height="938" alt="image" src="https://github.com/user-attachments/assets/24c7eb5e-476d-451c-bf29-f93478dbc275" />
5. Install required Ansible collection
   ```
   ansible-galaxy collection install community.docker
   ```
6. Run the playbook
   ```
   ansible-playbook -i inventory deploy.yml --ask-become-pass
   ```
7. Test the application
   ```
   curl http://localhost:5002
   ```
8. Run the playbook again
   ```
   ansible-playbook -i inventory deploy.yml --ask-become-pass
   ```
   We should see changed=0 because it doesn't make unnecessary changes
9. What is Ansible?
    Ansible is an automation tool used to configure servers and deploy applications.
   
   It uses YAML playbooks to define tasks such as:
   - Installing packages.
   - Creating directories.
   - Copying files.
   - Building Docker images.
   - Starting containers.
   It helps automate repetitive tasks and maintain consistent environments.

   Initialization and first running of playbook
   <img width="1918" height="958" alt="image" src="https://github.com/user-attachments/assets/58cbd1df-e734-492f-8b0f-c282308546cc" />

   Testing and second time running of playbook
   <img width="1918" height="626" alt="image" src="https://github.com/user-attachments/assets/8f65498a-e602-4f46-9b66-442dc31d4c89" />

Question 12:
1. Start jenkins and install python in it
   ```
   docker start jenkins
   apt-get install -y python3 python3-venv python3-pip git curl
   ```
2. Add test_app.py
   <img width="1278" height="347" alt="image" src="https://github.com/user-attachments/assets/644c78fa-4677-4345-8fc6-b99f2e7a58bc" />
3. Add Jenkinsfile
   <img width="1918" height="955" alt="image" src="https://github.com/user-attachments/assets/aaa9b764-7bab-448c-9d36-9e9f5a116851" />
   <img width="1915" height="836" alt="image" src="https://github.com/user-attachments/assets/0166c082-583e-4726-822c-34029500b498" />
4. Add all the files to github
   <img width="1440" height="846" alt="image" src="https://github.com/user-attachments/assets/aef9518a-0e76-4beb-a2d8-539e63ce8930" />
   <img width="1888" height="231" alt="image" src="https://github.com/user-attachments/assets/2d21dc47-dc61-4863-acd1-12d625507321" />
5. Go to jenkins dashboard and create a new pipeline. Then link the repository using the repository url.
6. Click the build now button and wait for it to finish
   ```
   Started by user Kailash T S

   Obtained Jenkinsfile from git https://github.com/TSKailash/devops-capstone-project.git
   [Pipeline] Start of Pipeline
   [Pipeline] node
   Running on Jenkins
    in /var/jenkins_home/workspace/devops-capstone-pipeline
   [Pipeline] {
   [Pipeline] stage
   [Pipeline] { (Declarative: Checkout SCM)
   [Pipeline] checkout
   Selected Git installation does not exist. Using Default
   The recommended git tool is: NONE
   No credentials specified
   Cloning the remote Git repository
   Cloning repository https://github.com/TSKailash/devops-capstone-project.git
    > git init /var/jenkins_home/workspace/devops-capstone-pipeline # timeout=10
   Fetching upstream changes from https://github.com/TSKailash/devops-capstone-project.git
    > git --version # timeout=10
    > git --version # 'git version 2.47.3'
    > git fetch --tags --force --progress -- https://github.com/TSKailash/devops-capstone-project.git +refs/heads/*:refs/remotes/origin/* # timeout=10
    > git config remote.origin.url https://github.com/TSKailash/devops-capstone-project.git # timeout=10
    > git config --add remote.origin.fetch +refs/heads/*:refs/remotes/origin/* # timeout=10
   Avoid second fetch
    > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
   Checking out Revision c1b1bc3070d6874df067fffdb7cb69c4f8bf362a (refs/remotes/origin/main)
    > git config core.sparsecheckout # timeout=10
    > git checkout -f c1b1bc3070d6874df067fffdb7cb69c4f8bf362a # timeout=10
   Commit message: "Add Jenkins pipeline and application tests"
   First time build. Skipping changelog.
   [Pipeline] }
   [Pipeline] // stage
   [Pipeline] withEnv
   [Pipeline] {
   [Pipeline] withEnv
   [Pipeline] {
   [Pipeline] stage
   [Pipeline] { (Checkout)
   [Pipeline] echo
   Checking out source code
   [Pipeline] checkout
   Selected Git installation does not exist. Using Default
   The recommended git tool is: NONE
   No credentials specified
    > git rev-parse --resolve-git-dir /var/jenkins_home/workspace/devops-capstone-pipeline/.git # timeout=10
   Fetching changes from the remote Git repository
    > git config remote.origin.url https://github.com/TSKailash/devops-capstone-project.git # timeout=10
   Fetching upstream changes from https://github.com/TSKailash/devops-capstone-project.git
    > git --version # timeout=10
    > git --version # 'git version 2.47.3'
    > git fetch --tags --force --progress -- https://github.com/TSKailash/devops-capstone-project.git +refs/heads/*:refs/remotes/origin/* # timeout=10
    > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
   Checking out Revision c1b1bc3070d6874df067fffdb7cb69c4f8bf362a (refs/remotes/origin/main)
    > git config core.sparsecheckout # timeout=10
    > git checkout -f c1b1bc3070d6874df067fffdb7cb69c4f8bf362a # timeout=10
   Commit message: "Add Jenkins pipeline and application tests"
   [Pipeline] }
   [Pipeline] // stage
   [Pipeline] stage
   [Pipeline] { (Setup)
   [Pipeline] echo
   Setting up Python environment
   [Pipeline] sh
   + python3 -m venv .venv
   + .venv/bin/pip install -r requirements.txt
   Collecting flask (from -r requirements.txt (line 1))
     Downloading flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
   Collecting blinker>=1.9.0 (from flask->-r requirements.txt (line 1))
     Downloading blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
   Collecting click>=8.1.3 (from flask->-r requirements.txt (line 1))
     Downloading click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
   Collecting itsdangerous>=2.2.0 (from flask->-r requirements.txt (line 1))
     Downloading itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
   Collecting jinja2>=3.1.2 (from flask->-r requirements.txt (line 1))
     Downloading jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
   Collecting markupsafe>=2.1.1 (from flask->-r requirements.txt (line 1))
     Downloading markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
   Collecting werkzeug>=3.1.0 (from flask->-r requirements.txt (line 1))
     Downloading werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
   Downloading flask-3.1.3-py3-none-any.whl (103 kB)
   Downloading blinker-1.9.0-py3-none-any.whl (8.5 kB)
   Downloading click-8.5.1-py3-none-any.whl (126 kB)
   Downloading itsdangerous-2.2.0-py3-none-any.whl (16 kB)
   Downloading jinja2-3.1.6-py3-none-any.whl (134 kB)
   Downloading markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
   Downloading werkzeug-3.1.9-py3-none-any.whl (228 kB)
   Installing collected packages: markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, flask
   
   Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 werkzeug-3.1.9
   + .venv/bin/pip install pytest
   Collecting pytest
     Downloading pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
   Collecting iniconfig>=2 (from pytest)
     Downloading iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
   Collecting packaging>=24 (from pytest)
     Downloading packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
   Collecting pluggy<2,>=1.6 (from pytest)
     Downloading pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)
   Collecting pygments>=2.15 (from pytest)
     Downloading pygments-2.21.1-py3-none-any.whl.metadata (2.5 kB)
   Downloading pytest-9.2.0-py3-none-any.whl (411 kB)
   Downloading pluggy-1.7.0-py3-none-any.whl (27 kB)
   Downloading iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
   Downloading packaging-26.4-py3-none-any.whl (140 kB)
   Downloading pygments-2.21.1-py3-none-any.whl (1.3 MB)
      ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.3/1.3 MB 5.4 MB/s eta 0:00:00
   Installing collected packages: pygments, pluggy, packaging, iniconfig, pytest
   
   Successfully installed iniconfig-2.3.1 packaging-26.4 pluggy-1.7.0 pygments-2.21.1 pytest-9.2.0
   [Pipeline] }
   [Pipeline] // stage
   [Pipeline] stage
   [Pipeline] { (Test)
   [Pipeline] echo
   Running application tests
   [Pipeline] sh
   + .venv/bin/pytest -v
   ============================= test session starts ==============================
   platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /var/jenkins_home/workspace/devops-capstone-pipeline/.venv/bin/python3
   cachedir: .pytest_cache
   rootdir: /var/jenkins_home/workspace/devops-capstone-pipeline
   collecting ... collected 1 item
   
   test_app.py::test_home_route PASSED                                      [100%]
   
   ============================== 1 passed in 0.26s ===============================
   [Pipeline] }
   [Pipeline] // stage
   [Pipeline] stage
   [Pipeline] { (Deploy)
   [Pipeline] echo
   Deploying Flask application
   [Pipeline] sh
   + mkdir -p /var/jenkins_home/workspace/devops-capstone-pipeline/jenkins-data
   + [ -f /var/jenkins_home/workspace/devops-capstone-pipeline/jenkins-data/app.pid ]
   + echo 1623
   + nohup env DATA_DIR=/var/jenkins_home/workspace/devops-capstone-pipeline/jenkins-data JENKINS_NODE_COOKIE=dontKillMe .venv/bin/flask --app app run --host 0.0.0.0 --port 5001
   [Pipeline] }
   [Pipeline] // stage
   [Pipeline] stage
   [Pipeline] { (Verify)
   [Pipeline] echo
   Verifying deployed application
   [Pipeline] sh
   + RESPONSE=
   + seq 1 15
   + curl -fsS http://localhost:5001
   + RESPONSE=Hello from Kubernetes version 3! Visits: 1
   + break
   + [ -z Hello from Kubernetes version 3! Visits: 1 ]
   + echo Application response:
   Application response:
   + echo Hello from Kubernetes version 3! Visits: 1
   Hello from Kubernetes version 3! Visits: 1
   + echo 1
   [Pipeline] archiveArtifacts
   Archiving artifacts
   Recording fingerprints
   [Pipeline] }
   [Pipeline] // stage
   [Pipeline] }
   [Pipeline] // withEnv
   [Pipeline] }
   [Pipeline] // withEnv
   [Pipeline] }
   [Pipeline] // node
   [Pipeline] End of Pipeline
   Finished: SUCCESS
   ```
   Testing the application
   ```
   docker exec jenkins curl http://localhost:5001
   ```
   It will show the result as Hello from Kubernetes version 3! Visits: 3
8. Test the greeting change by changing the greeting in app.py
   ```
   git add app.py
   git commit -m "Update application greeting"
   git push
   ```
   After building in the jenkins again, we can test using
   ```
   docker exec jenkins curl http://localhost:5001
   ```
   We will get the updated output:\
   Hello from Jenkins version 4! Visits: 5

   <img width="1643" height="471" alt="image" src="https://github.com/user-attachments/assets/d19abf5a-e542-4775-a808-d3b7fc9d8b82" />

   
