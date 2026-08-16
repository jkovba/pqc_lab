# Docker Desktop Workflow — Instructor Note

This repository intentionally uses Docker Desktop as the student-facing management interface.

## Important implementation detail

Docker Desktop provides a GUI for managing containers and Compose applications, including start/stop/restart, logs, inspection, and opening published ports. Current Docker documentation still describes the creation/start of a Compose application through Docker Compose. Therefore, the lab uses a one-click launcher (`START-LAB.bat`) for the initial bootstrap rather than asking students to type Docker commands. Once the stack exists, students can manage it from Docker Desktop. citeturn0search5turn2search6

## Student-facing workflow

1. Install Docker Desktop.
2. Start Docker Desktop.
3. Download/clone the repository.
4. Double-click `START-LAB.bat`.
5. Open Docker Desktop → Containers.
6. Manage the PQC lab from the GUI.
7. Use the published port to open `http://127.0.0.1:5000`.
8. Use `RUN-TESTS.bat` when the student wants to run the automated tests.

## Why not tell students to install Docker Compose separately?

They should not. Docker Desktop includes Docker Compose. Docker's installation documentation identifies Docker Desktop as the recommended installation path for Compose. citeturn0search10

## Why not require students to use the Docker CLI?

They do not need to know Docker commands for the instructional objectives. The one-click launcher hides the initial Compose bootstrap, while Docker Desktop provides the normal GUI workflow afterward.
