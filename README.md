# BestBuy Staff-Service Microservice

## Overview
The **Staff-Service Microservice** is a lightweight RESTful API designed to manage staff information for Best Buy’s internal system. This microservice provides functionality to create, read, update, and delete (CRUD) staff member records. It is built using Flask, containerized with Docker, and deployed to Azure Kubernetes Service (AKS) with CI/CD integration via GitHub Actions.

---

## Features
- **CRUD Operations**:
  - Create new staff members.
  - Retrieve details of a specific staff member or all staff members.
  - Update existing staff member information.
  - Delete staff members.
- **12-Factor Principles**: Configuration and deployment are externalized for scalability.
- **Cloud-Native Deployment**: Containerized using Docker and deployed to AKS.
- **CI/CD Pipeline**: Automated build, test, and deployment using GitHub Actions.

---

## Endpoints
### Base URL: `http://<host>:5000`

### **1. Create a Staff Member**
- **Endpoint**: `POST /staff`
- **Description**: Adds a new staff member to the system.
- **Request Body**:
  ```json
  {
    "name": "John Doe",
    "position": "Sales Manager",
    "department": "Sales",
    "email": "johndoe@example.com",
    "phone": "123-456-7890"
  }
  ```
- **Response**:
  ```json
  {
    "id": "1",
    "message": "Staff added successfully"
  }
  ```

### **2. Get All Staff Members**
- **Endpoint**: `GET /staff`
- **Description**: Retrieves a list of all staff members.
- **Response**:
  ```json
  {
    "1": {
      "name": "John Doe",
      "position": "Sales Manager",
      "department": "Sales",
      "email": "johndoe@example.com",
      "phone": "123-456-7890"
    }
  }
  ```

### **3. Get a Specific Staff Member**
- **Endpoint**: `GET /staff/<id>`
- **Description**: Retrieves the details of a specific staff member by ID.
- **Response**:
  ```json
  {
    "name": "John Doe",
    "position": "Sales Manager",
    "department": "Sales",
    "email": "johndoe@example.com",
    "phone": "123-456-7890"
  }
  ```

### **4. Update a Staff Member**
- **Endpoint**: `PUT /staff/<id>`
- **Description**: Updates the details of an existing staff member.
- **Request Body**:
  ```json
  {
    "position": "Regional Sales Manager",
    "phone": "987-654-3210"
  }
  ```
- **Response**:
  ```json
  {
    "message": "Staff updated successfully"
  }
  ```

### **5. Delete a Staff Member**
- **Endpoint**: `DELETE /staff/<id>`
- **Description**: Deletes a staff member by ID.
- **Response**:
  ```json
  {
    "message": "Staff deleted successfully"
  }
  ```

---

## Tasks Completed
1. **Developed the Microservice**:
   - Built using Flask with in-memory storage for staff information.
   - Implemented RESTful endpoints for CRUD operations.
2. **Containerized the Microservice**:
   - Created a Dockerfile to containerize the application.
   - Pushed the Docker image to Docker Hub.
3. **Deployed to AKS**:
   - Configured an AKS cluster with one master node and one worker node.
   - Wrote a deployment YAML file to deploy and expose the service via a LoadBalancer.
4. **CI/CD Pipeline**:
   - Configured a GitHub Actions workflow for automated build, test, and deployment.
5. **Testing**:
   - Verified all endpoints using Postman.

---

## Technical Issues Encountered
1. **Environment Configuration**:
   - **Issue**: Flask app failed to run in Docker due to incorrect `FLASK_APP` configuration.
   - **Solution**: Added the `FLASK_APP` environment variable in the Dockerfile and YAML file.

2. **LoadBalancer External IP**:
   - **Issue**: Delay in assigning an external IP to the AKS LoadBalancer.
   - **Solution**: Used `kubectl describe service` to troubleshoot and monitored until the IP was assigned.

3. **CI/CD Permissions**:
   - **Issue**: GitHub Actions failed to push the Docker image to Docker Hub.
   - **Solution**: Added Docker Hub credentials as GitHub Secrets and updated the workflow file.

---

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd bestbuy-staff-service
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the service:
   ```bash
   python app.py
   ```
4. Test the endpoints using Postman or `curl`.

---

## Docker Deployment
1. Build the Docker image:
   ```bash
   docker build -t staff-service .
   ```
2. Run the container:
   ```bash
   docker run -p 5000:5000 staff-service
   ```
3. Access the service at `http://localhost:5000`.

---

## Kubernetes Deployment
1. Apply the deployment YAML file:
   ```bash
   kubectl apply -f staff-service-deployment.yaml
   ```
2. Get the external IP:
   ```bash
   kubectl get service staff-service
   ```
3. Access the service at the external IP address.

---

## CI/CD Pipeline
1. Trigger the workflow by pushing changes to the repository.
2. Monitor the workflow progress on GitHub Actions.

## Additional Links
- Docker Hub Image: [https://hub.docker.com/repository/docker/scottx18/bestbuy-staff-service/general]
- GitHub Repository: [[Your GitHub Repository URL](https://github.com/scot8/bestbuy-staff-service)]

##Screenshots

![Capture](https://github.com/user-attachments/assets/72f97dbd-f140-4746-a6a6-a5062d5fa674)
![Capture2](https://github.com/user-attachments/assets/f424a18d-c397-451e-be39-baa52c14a026)
![Capture3](https://github.com/user-attachments/assets/d9bee67b-34db-4087-bcf1-e4bd532b4597)
![Capture4](https://github.com/user-attachments/assets/70897d04-1c10-43fd-961e-318b8a6a5819)


