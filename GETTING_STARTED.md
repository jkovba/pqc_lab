# Getting Started — PQC Migration Lab

Welcome to the PQC Migration Lab. This guide is designed for students using **Docker Desktop**. You do not need to install Python, OpenSSL, liboqs, or pytest on your computer.

> **Important:** The application intentionally contains vulnerable cryptography. Run it only on your own computer. Do not expose the lab to the public Internet.

## What you need

- Windows 10/11, macOS, or Linux
- Docker Desktop
- Internet access for the first build
- A code editor such as VS Code, PyCharm, or another editor
- The course GitHub repository

[Install Docker Desktop](https://www.docker.com/products/docker-desktop/)

Docker Desktop includes Docker Engine, Docker CLI, and Docker Compose. Current Docker documentation recommends Docker Desktop as the easiest way to obtain Compose. 

## 1. Download the lab

Clone or download the course repository. You should have a folder containing files similar to:

```text
pqc-migration-lab/
├── app/
├── tests/
├── certificate_challenge/
├── docs/
├── Dockerfile
├── docker-compose.yml
└── START-LAB.bat
```

You may use GitHub's **Code → Download ZIP** option if you do not use Git.

## 2. Start Docker Desktop

Open **Docker Desktop** and wait until it reports that Docker is running.

You do not need to open a terminal for the normal lab workflow.

## 3. Start the lab

### Windows

Double-click:

```text
START-LAB.bat
```

This is the only setup command you need to run. The script starts the Compose application using the Docker software already included with Docker Desktop. You will see a small command window while Docker builds the lab the first time.

### macOS / Linux

Grant execution rights to the file 'start-lab.sh' by running:
chmod +x start-lab.sh

Use the included `start-lab.sh` script from a terminal, or ask your instructor for the course's preferred macOS/Linux launcher.

> **Why is a small command window used?** Docker Desktop provides the graphical interface for managing containers and Compose applications, but Docker's current Compose workflow still uses the Compose command to create/start a Compose application. Once the lab is running, you can manage it entirely from Docker Desktop. 

## 4. Use Docker Desktop to manage the lab

Open Docker Desktop and select **Containers**.

You should see a Compose application for the PQC lab. Docker Desktop groups Compose applications and provides GUI controls for starting, stopping, restarting, viewing logs, inspecting containers, and opening published application ports. 

You should see an application similar to:

```text
PQC Migration Lab
└── app
    ● Running
```

If you expand the application, you can see the lab container.

### Start

Select the lab and choose **Start** if it is stopped.

### Stop

Select the lab and choose **Stop**.

### Restart

Use **Restart** after you make a change that requires the container to restart.

### Logs

Select the application/container and open **Logs** if you need to see what the Flask application is doing.

### Open the application

Docker Desktop displays the published port for the container. Select the port link to open the application in your browser. Docker documents this workflow in the Containers view. 

The expected address is:

**http://127.0.0.1:5000**

## 5. Verify the application

The browser should display the **PQC Migration Lab** landing page.

If the page opens, your environment is ready.

## 6. Begin the lab

Before changing any code, inspect:

```text
app/app.py
app/vulnerable_crypto.py
app/crypto.py
tests/
```

Do not immediately fill in the TODOs in `app/crypto.py`. The first exercise is to identify the existing cryptography and explain why it is vulnerable in a future quantum threat model.

## 7. Running the automated tests

The lab includes automated tests so you can check your work.

### Windows

Double-click:

```text
RUN-TESTS.bat
```

### macOS / Linux

Use:

```text
run-tests.sh
```

The tests run inside the Docker environment, so you do not need to install pytest or the PQC libraries on your computer.

At the beginning of the lab, some migration tests are expected to fail. That is intentional.

Your goal is to make the migration tests pass without weakening the security requirements.

## 8. Editing your code

Edit the files in the repository with your preferred editor. Your source files remain on your computer outside the container.

If you have made changes to the source code, you'll need to rebuild and restart the application before your changes are incorporated into the container. 

To rebuild and restart the application:
- Windows: 
```text
START-LAB.bat
```
- macOS/Linux: 
```text
start-lab.sh
```

## 9. Stop the lab

When you are finished, open Docker Desktop → **Containers**, select the PQC lab, and choose **Stop**.

You do not need to run a Docker command.

## 10. Reset the lab

If you need to return to the original vulnerable starter code, use the provided reset script:

Windows:
```text
RESET-LAB.bat
```

macOS / Linux:
```text
reset-lab.sh
```

**Warning:** Resetting discards changes to the files restored by the script. Save or copy your work first if you want to keep it.

## Common problems

### Docker Desktop is not running

Open Docker Desktop and wait until Docker is ready. Then run `START-LAB.bat` again.

### The application does not open

In Docker Desktop → **Containers**, verify that the PQC lab container is running. Open **Logs** and look for an error message.

Then try:

```text
http://127.0.0.1:5000
```

### Port 5000 is already in use

Another application may already be using port 5000. Ask your instructor before changing the lab's port configuration so that everyone in the class uses the same setup.

### The first build takes a long time

This is normal. The lab image builds native PQC dependencies the first time. Subsequent starts should be faster because Docker can reuse the build cache.

### Docker Desktop shows the container but it immediately stops

Open the container's **Logs** view in Docker Desktop and provide the error message to your instructor.

## The normal student workflow

```text
        Course GitHub Repository
                  │
                  ▼
          Download / Clone Lab
                  │
                  ▼
            Docker Desktop
                  │
                  ▼
          START-LAB.bat (once)
                  │
                  ▼
          Containers → PQC Lab
                  │
          ┌───────┴────────┐
          ▼                ▼
       Start/Stop       Logs/Port
          │                │
          └───────┬────────┘
                  ▼
           http://127.0.0.1:5000
                  │
                  ▼
             Complete Lab
                  │
                  ▼
             Run Tests
```

### What you should NOT need to install

| Software | Install on your computer? |
|---|---|
| Python | No |
| Flask | No |
| OpenSSL | No |
| liboqs | No |
| pytest | No |
| Docker Engine | No — included with Docker Desktop |
| Docker Compose | No — included with Docker Desktop |

The lab container supplies the software required for the exercises.

### Setup Complete

Once the application is running and you can open http://127.0.0.1:5000/ in your browser, the setup is complete. 

Continue with docs/STUDENT_LAB.md and follow the assignment instructions beginning with Part 1. You should not need to return to this guide unless you need to troubleshoot your Docker setup.

