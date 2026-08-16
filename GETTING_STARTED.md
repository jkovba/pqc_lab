# Getting Started — PQC Migration Lab

Welcome to the PQC Migration Lab. This guide gets the lab running on your computer before you begin the student exercises.

## What you need

### Required

- A laptop or desktop running Windows 10/11, macOS, or Linux
- Internet access for the first Docker build
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) on Windows or macOS, or Docker Engine + Docker Compose on Linux
- Git, if you are cloning the repository

You do **not** need to install Python, OpenSSL, or `liboqs` on your host computer when using the recommended Docker workflow.

> **Important:** The lab contains intentionally vulnerable cryptographic code. Run it locally and do not expose it to the public Internet.

## 1. Get the lab

Clone the course repository:

```bash
git clone <YOUR-COURSE-REPOSITORY-URL>
cd pqc-lab
```

If your instructor provided a ZIP file instead, extract it and open a terminal in the extracted `pqc-lab` folder.

## 2. Start the lab

### Windows

Double-click:

```text
START-LAB.bat
```

or run:

```bat
start-lab.bat
```

### macOS / Linux

Run:

```bash
./start-lab.sh
```

or use Docker Compose directly:

```bash
docker compose up --build
```

The first build may take several minutes because the container installs and builds the native PQC dependencies.

## 3. Open the application

Once the terminal shows that Flask is running, open:

**http://127.0.0.1:5000**

The application should display the PQC Migration Lab landing page.

Keep the terminal running while you use the application.

## 4. Verify the lab is working

Open a second terminal in the `pqc-lab` directory and run:

```bash
docker compose run --rm test
```

The baseline tests should pass, while the migration tests are expected to fail until you complete the student exercise.

You may see output similar to:

```text
2 passed, 2 failed
```

That is expected at the beginning of the lab.

## 5. Your first task

Before changing anything, inspect the application source code.

Start with:

```text
app/app.py
app/vulnerable_crypto.py
app/crypto.py
```

Do **not** immediately implement the TODOs in `app/crypto.py`. The first part of the lab asks you to identify and explain the vulnerable cryptography before performing the migration.

## 6. Running tests while you work

Run the full test suite:

```bash
docker compose run --rm test
```

Or run only the migration tests:

```bash
docker compose run --rm test pytest -q tests/test_pqc_migration.py
```

The tests are your feedback mechanism. Your goal is to make the migration tests pass without weakening the security requirements.

## 7. Stop the lab

When you are finished for the day:

```bash
docker compose down
```

Your source-code changes remain on your computer.

## 8. Reset to the original lab state

If you want to start the coding portion over, use:

### Windows

```bat
reset-lab.bat
```

### macOS / Linux

```bash
./reset-lab.sh
```

The reset scripts restore the committed starter versions of the application files. **Any changes you made to those files will be discarded.** Commit or copy your work first if you want to keep it.

## Common problems

### Docker command not found

Install Docker Desktop and restart your terminal. On Windows, make sure Docker Desktop is running.

### Port 5000 is already in use

Another program is using port 5000. Stop that program and restart the lab, or ask your instructor for the course-approved port configuration.

### The Docker build fails while installing `liboqs`

Try rebuilding without the Docker cache:

```bash
docker compose build --no-cache
```

Then:

```bash
docker compose up
```

### The browser says it cannot connect

Make sure the container is still running and that the terminal shows Flask listening on port 5000. Then visit:

```text
http://127.0.0.1:5000
```

### Windows script will not run

Use Command Prompt or PowerShell from the repository directory and run:

```bat
start-lab.bat
```

If Docker Desktop is not running, start it first.

## The workflow in one picture

```text
             COURSE GITHUB REPOSITORY
                       |
                       v
                 Clone / Download
                       |
                       v
              +-------------------+
              |   Docker Desktop  |
              +---------+---------+
                        |
                        v
              +-------------------+
              |   PQC Lab         |
              |                   |
              | Python + Flask    |
              | liboqs            |
              | OpenSSL           |
              | pytest             |
              +---------+---------+
                        |
                        v
                 localhost:5000
                        |
                        v
                 Complete Lab
                        |
                        v
                 Run Test Suite
                        |
                        v
                 Submit Results
```

## Need help?

When asking for help, include:

1. Your operating system
2. Whether you are using Docker Desktop
3. The exact command you ran
4. The complete error message
5. Whether the application or test container was running

Do not post passwords, private keys, or other secrets in course discussion boards.
